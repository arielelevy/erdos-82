# Nucleo numerico de la conjunta de (RAM), portado a Julia.
#
# POR QUE JULIA ACA (el criterio cambio, 2026-08-13): la version numpy alcanzaba
# mientras el trabajo era UNA grilla densa 2D. Ahora es optimizacion ANIDADA
# —para cada p, max sobre mu con un min sobre lambda adentro; encima biseccion en
# delta sobre un doble loop (s,t)— o sea trabajo escalar secuencial. precio_boost.py
# no terminaba y techo_Kp_v2.py tuvo que usar grillas gruesas (ns=120, nt=900).
#
# VALIDACION EXIGIDA antes de leer cualquier numero nuevo:
#   K(0.614)  = 0.557317      (numpy, grilla del repo)
#   delta*    = 0.02489 (g=0.01) / 0.03024 (g=0.005), peor s = 0.500
#
# Uso:  julia --threads=N conjunta.jl [modo]
#   modo = validar | precio | techo | lambda

const VARA = 1 / log2(3.7992)
const VARA_GNNW = 0.01929

G(l) = (-0.25l + 0.03l^2 + 0.08l^3) * exp(-l)

# Teorema 1 de GNNW vale para ell <= k, o sea lambda <= 1. Para lambda > 1 se usa
# la simetria R(k,l) = R(l,k): el exponente por k pasa a ser lambda*G(1/lambda).
logh(l) = -(l <= 1 ? G(l) : l * G(1 / l)) + l * log(l) - (1 + l) * log1p(l)

struct Grid
    lam::Vector{Float64}
    logh::Vector{Float64}
    nmu::Int
end

function Grid(lam::AbstractVector, nmu::Int)
    lv = collect(Float64, lam)
    Grid(lv, [logh(l) for l in lv], nmu)
end

"log de ymax(x) = min_lambda (logh - logx)/lambda, capado en 0 (y <= 1)."
@inline function logymax(g::Grid, logx::Float64)
    best = 0.0
    @inbounds for i in eachindex(g.lam)
        v = (g.logh[i] - logx) / g.lam[i]
        v < best && (best = v)
    end
    best
end

"K(p) del Lema 11: 2 ln2 / (-max_mu [logx + logymax + log mu]). Devuelve (K, mu*, lambda*)."
function Kfull(g::Grid, p::Float64)
    bo, bmu = -Inf, 0.0
    @inbounds for i in 1:(g.nmu - 1)
        mu = i / g.nmu
        logx = log(p) / (1 - mu) + log1p(-mu)
        logx >= 0 && continue
        o = logx + logymax(g, logx) + log(mu)
        if o > bo
            bo, bmu = o, mu
        end
    end
    # lambda que ata, en el mu optimo
    logx = log(p) / (1 - bmu) + log1p(-bmu)
    jb, vb = 0, Inf
    @inbounds for i in eachindex(g.lam)
        v = (g.logh[i] - logx) / g.lam[i]
        if v < vb
            vb, jb = v, i
        end
    end
    (2 * log(2) / (-bo), bmu, g.lam[jb])
end

K(g::Grid, p::Float64) = Kfull(g, p)[1]

# --- cache de K(p): sin esto cubre() recomputa K miles de veces por biseccion ---
const PLO, PHI, PSTEP = 0.5, 0.99999, 0.0002
const NP = Int(floor((PHI - PLO) / PSTEP)) + 1

struct KCache
    g::Grid
    v::Vector{Float64}
end

function KCache(g::Grid)
    v = Vector{Float64}(undef, NP)
    Threads.@threads for i in 1:NP
        v[i] = K(g, min(PLO + (i - 1) * PSTEP, 0.99999))
    end
    KCache(g, v)
end

@inline function Kc(kc::KCache, p::Float64)
    p <= PLO && return kc.v[1]
    p >= PHI && return kc.v[NP]
    x = (p - PLO) / PSTEP
    i = min(floor(Int, x) + 1, NP - 1)
    w = x - (i - 1)
    kc.v[i] * (1 - w) + kc.v[i + 1] * w
end

Hb(s) = (s <= 0 || s >= 1) ? 0.0 : -s * log2(s) - (1 - s) * log2(1 - s)
cake(s, t, c, gam) = c * (Hb(s) - max(s, 1 - s) * log2(1 / t)) + 4gam

"C_boost con levante uniforme D y mejora theta de K desde p0 (ambos opcionales)."
@inline function cboost(kc::KCache, t, delta; D = 0.0, theta = 0.0, p0 = 1.0, piso = false)
    p = 0.5 + t / 2
    (p <= 0 || p >= 1) && return -9.9
    k = Kc(kc, p)
    piso && (k = max(k, VARA))
    if theta > 0 && p > p0
        k += theta * ((p - p0) / (1 - p0)) * (1 - k)
    end
    2 * (k - 0.5 - delta) / k + D
end

function cubre(kc::KCache, delta, gam, ns, nt; kw...)
    c = 0.5 + delta
    # cache de cboost por t (no depende de s)
    cb = Vector{Float64}(undef, nt - 1)
    Threads.@threads for j in 1:(nt - 1)
        cb[j] = cboost(kc, j / nt, delta; kw...)
    end
    @inbounds for i in 1:(ns - 1)
        s = i / ns
        for j in 1:(nt - 1)
            t = j / nt
            cc = cake(s, t, c, gam)
            cc <= 0 && continue
            cb[j] < cc && return false
        end
    end
    true
end

function dstar(kc::KCache, gam, ns, nt; lo = 0.0, hi = 0.9, iters = 40, kw...)
    cubre(kc, lo, gam, ns, nt; kw...) || return 0.0
    for _ in 1:iters
        mid = (lo + hi) / 2
        cubre(kc, mid, gam, ns, nt; kw...) ? (lo = mid) : (hi = mid)
    end
    lo
end

function binding(kc::KCache, delta, gam, ns, nt; kw...)
    c = 0.5 + delta
    best, bs, bt = Inf, 0.0, 0.0
    for i in 1:(ns - 1), j in 1:(nt - 1)
        s, t = i / ns, j / nt
        cc = cake(s, t, c, gam)
        cc <= 0 && continue
        gp = cboost(kc, t, delta; kw...) - cc
        if gp < best
            best, bs, bt = gp, s, t
        end
    end
    (bs, bt, best)
end

# ---------------------------------------------------------------- modos

const G_REPO = Grid([0.05i for i in 1:199], 100)
const G_FINO = Grid(0.01:0.01:40.0, 500)
const KC_REPO = Ref{KCache}()
const KC_FINO = Ref{KCache}()

function modo_validar()
    KC_REPO[] = KCache(G_REPO)
    println("== VALIDACION contra numpy (grilla del repo) ==")
    k, mu, ls = Kfull(G_REPO, 0.614)
    println("  K(0.614)   = ", round(k, digits = 6), "   (numpy: 0.557317)   ",
            abs(k - 0.557317) < 2e-6 ? "OK" : "MISMATCH")
    println("  mu* = ", round(mu, digits = 4), "   lambda* = ", round(ls, digits = 3),
            "   (numpy: 0.4280 / 3.592)")
    for (gam, esp) in ((0.010, 0.02489), (0.005, 0.03024))
        d = dstar(KC_REPO[], gam, 200, 1200)
        s, t, _ = binding(KC_REPO[], d, gam, 200, 1200)
        println("  gamma=", gam, "  delta* = ", round(d, digits = 5), "  (esperado ", esp,
                ")  peor s = ", round(s, digits = 3), " t = ", round(t, digits = 3), "   ",
                abs(d - esp) < 5e-5 ? "OK" : "MISMATCH")
    end
    println("\njulia $VERSION, threads = $(Threads.nthreads())")
end

function modo_precio()
    KC_FINO[] = KCache(G_FINO)
    println("== PRECIO: levante uniforme D de C_boost -> delta*  (grilla FINA) ==")
    println(rpad("D", 8), lpad("d*(g=.01)", 12), lpad("d*(g=.005)", 12))
    for D in (0.0, 0.005, 0.01, 0.02, 0.05, 0.10, 0.20)
        a = dstar(KC_FINO[], 0.010, 400, 3000; D = D)
        b = dstar(KC_FINO[], 0.005, 400, 3000; D = D)
        println(rpad(D, 8), lpad(round(a, digits = 5), 12), lpad(round(b, digits = 5), 12))
        flush(stdout)
    end
    println("\nD necesario para cada objetivo (biseccion):")
    for obj in (0.030, 0.050, 0.0970)
        lo, hi = 0.0, 1.5
        for _ in 1:30
            mid = (lo + hi) / 2
            dstar(KC_FINO[], 0.010, 250, 1500; D = mid) >= obj ? (hi = mid) : (lo = mid)
        end
        println("  delta* = ", obj, "  =>  D = ", round(hi, digits = 4),
                "   (", round(100hi / 0.386, digits = 0), " % del C_boost del binding)")
        flush(stdout)
    end
end

function modo_techo()
    KC_FINO[] = KCache(G_FINO)
    println("== TECHO de mejorar K(p) desde p0, con grilla FINA ==")
    println(rpad("p0", 7), lpad("d*(theta=1)", 13), lpad("binding p", 12), lpad("vs vara", 10))
    for p0 in (0.70, 0.65, 0.62, 0.60, 0.58, 0.55)
        d = dstar(KC_FINO[], 0.010, 400, 3000; theta = 1.0, p0 = p0, piso = true)
        s, t, _ = binding(KC_FINO[], d, 0.010, 400, 3000; theta = 1.0, p0 = p0, piso = true)
        println(rpad(p0, 7), lpad(round(d, digits = 5), 13),
                lpad(round(0.5 + t / 2, digits = 4), 12),
                lpad(string(round(d / 0.01929, digits = 2), "x"), 10))
        flush(stdout)
    end
end

function modo_lambda()
    println("== lambda que ATA la region, por p (grilla FINA) ==")
    println(rpad("p", 8), lpad("K(p)", 10), lpad("mu*", 9), lpad("lambda*", 10),
            lpad("1/h(lam*)", 12))
    for p in (0.55, 0.58, 0.60, 0.6125, 0.614, 0.63, 0.65, 0.70, 0.812)
        k, mu, ls = Kfull(G_FINO, p)
        println(rpad(p, 8), lpad(round(k, digits = 6), 10), lpad(round(mu, digits = 4), 9),
                lpad(round(ls, digits = 4), 10), lpad(round(exp(-logh(ls)), digits = 5), 12))
        flush(stdout)
    end
end

"""
★ BARRIDO EN gamma — la palanca que el repo AUTORIZO POR ESCRITO y nunca barrio.

`Hcola_layercake` §3, textual:  "gamma -> 0, r = 2:  C > c + 4gamma -> c   (w3 = O(c/gamma)
crece)".  `perfil_capas` §5 lo repite: "gamma arbitrariamente chico pagando w3 = O(c/gamma)
constante".  Pero delta* SOLO se evaluo en gamma = 0.02 / 0.01 / 0.005, y el par
0.0249/0.0302 que circula por todo el repo son esas dos elecciones ARBITRARIAS.

⚠ Trampa de simbolos que hay que tener escrita: en el min de `Hcola_layercake` §2(v),
    delta = min(2*gamma_0, 1/2, C-c-1/2, w3/16-c, 3/2-c)
el `gamma_0 = c*kappa/4` es el GAP DE GEMELOS (sale de eps_0), NO la gamma de la torta.
Al bajar gamma:  2*gamma_0 no se mueve,  C-c-4gamma se RELAJA,  w3/16-c MEJORA.
O sea que ningun termino se degrada. El unico precio es y^{w3} en los extremos (iv), que
sigue siendo polylog con w3 constante.

CRITERIO PREFIJADO (antes de correr): si delta*(gamma->0) se queda en <= 0.031 el par
publicado esta bien y no hay nada; si sube por encima, el delta* del repo esta subvaluado.
"""
function modo_gamma()
    KC_REPO[] = KCache(G_REPO)
    KC_FINO[] = KCache(G_FINO)
    println("== CONTROLES OBLIGATORIOS (nada se lee antes de que pasen) ==")
    k, mu, ls = Kfull(G_REPO, 0.614)
    println("  K(0.614) = ", round(k, digits = 6), " (numpy 0.557317) ",
            abs(k - 0.557317) < 2e-6 ? "OK" : "MISMATCH",
            " | mu* = ", round(mu, digits = 4), " lambda* = ", round(ls, digits = 3))
    okc = true
    for (gam, esp) in ((0.010, 0.02489), (0.005, 0.03024))
        d = dstar(KC_REPO[], gam, 200, 1200)
        ok = abs(d - esp) < 5e-5; okc &= ok
        println("  gamma=", gam, " -> delta* = ", round(d, digits = 5),
                " (publicado ", esp, ") ", ok ? "OK" : "MISMATCH")
    end
    okc || (println("\n!! CONTROLES FALLADOS: no leer nada de abajo."); return)

    println("\n== delta*(gamma), grilla FINA, con el lambda del binding VERDADERO ==")
    println(rpad("gamma", 9), lpad("delta*", 10), lpad("peor s", 8), lpad("peor t", 9),
            lpad("p=1/2+t/2", 11), lpad("lambda*", 9), lpad("1/h(lam*)", 11),
            lpad("w3~c/gam", 10), lpad("vs vara", 9))
    for gam in (0.02, 0.01, 0.005, 0.002, 0.001, 0.0005, 0.0002, 0.0001, 0.0)
        d = dstar(KC_FINO[], gam, 800, 4000)
        s, t, _ = binding(KC_FINO[], d, gam, 800, 4000)
        p = 0.5 + t / 2
        _, _, lb = Kfull(G_FINO, p)
        w3 = gam > 0 ? string(round(Int, (0.5 + d) / gam)) : "inf"
        println(rpad(gam, 9), lpad(round(d, digits = 6), 10), lpad(round(s, digits = 3), 8),
                lpad(round(t, digits = 4), 9), lpad(round(p, digits = 4), 11),
                lpad(round(lb, digits = 3), 9), lpad(round(exp(-logh(lb)), digits = 4), 11),
                lpad(w3, 10), lpad(string(round(d / VARA_GNNW, digits = 2), "x"), 9))
        flush(stdout)
    end

    println("\n== control de grilla en los extremos del barrido ==")
    for gam in (0.01, 0.001, 0.0)
        a = dstar(KC_FINO[], gam, 400, 2000)
        b = dstar(KC_FINO[], gam, 800, 4000)
        c = dstar(KC_FINO[], gam, 1200, 6000)
        println("  gamma=", rpad(gam, 8), " ns/nt 400/2000: ", round(a, digits = 6),
                "   800/4000: ", round(b, digits = 6), "   1200/6000: ", round(c, digits = 6),
                "   spread = ", round(maximum((a,b,c)) - minimum((a,b,c)), digits = 7))
        flush(stdout)
    end

    println("\n== holgura por lambda en el binding VERDADERO vs el borde de la zona libre ==")
    for (etq, p) in (("binding (t=0.624)", 0.8121), ("borde zona libre (t=0.225)", 0.6125))
        _, bmu, _ = Kfull(G_FINO, p)
        logx = log(p) / (1 - bmu) + log1p(-bmu)
        ymin = minimum((logh(l) - logx) / l for l in G_FINO.lam)
        println("  ", etq, "   p=", p, "  mu*=", round(bmu, digits = 3))
        for l in (1.0, 1.5, 2.0, 2.5, 3.0, 3.6, 4.0, 5.0)
            y = (logh(l) - logx) / l
            println("     lambda=", rpad(l, 5), "  holgura = ",
                    lpad(round(100 * (exp(y - ymin) - 1), digits = 3), 9), " %")
        end
    end
end



# guard: permite `include("conjunta.jl")` como libreria sin disparar los modos
if abspath(PROGRAM_FILE) == @__FILE__
    MODO = length(ARGS) >= 1 ? ARGS[1] : "validar"
    MODO == "validar" ? modo_validar() :
    MODO == "precio"  ? modo_precio()  :
    MODO == "techo"   ? modo_techo()   :
    MODO == "gamma"   ? modo_gamma()   :
    MODO == "lambda"  ? modo_lambda()  :
    println("modos: validar | precio | techo | gamma | lambda")
end
