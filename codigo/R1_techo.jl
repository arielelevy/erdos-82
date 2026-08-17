# R1 — ¿CUANTO PUEDE DAR? El techo de la ruta, calculado sin contar nada.
#
# Si la rigidez de escalas vale, entonces  F(G) >~ y*(G) := max{ y : N_y^pred(G) >= 1 },
# porque la rigidez convierte la prediccion en EXISTENCIA. Y y* se calcula solo con la
# formula: es una optimizacion sobre PERFILES DE GRADO, no un problema de conteo.
#
# Control de verdad (los dos casos donde la respuesta se conoce):
#   perfil plano (host regular / gnp)   debe dar y* ~ m^{2/3}   (KSW)
#   perfil con spread constante          debe dar y* ~ sqrt(m)   (AKS / Dyson-McKay)
# Si el script no reproduce esos dos exponentes, el script esta mal.
#
# Despues: minimizar y* sobre perfiles. El minimo ES el techo de R1.
#   y*_min ~ m^c con c > 0  ⟹  la ruta da f(n) = n^{Omega(1)}: #82 resuelto y de sobra
#   y*_min ~ polylog        ⟹  el perfil que lo logra es EL enemigo, y queda identificado

include("R1_llt.jl")

"""Prediccion de log N_y para un host descrito por su perfil de densidades p (m valores).
   Usa el modelo consciente del perfil: medias y varianzas por vertice + un factor comun."""
function log_pred_perfil(p::Vector{Float64}, m::Int, y::Int; muestras = 3000,
                         r::RNG = RNG(UInt64(4242)))
    # grado esperado de v: d_v = sum_w p_vw, con p_vw = (p_v + p_w)/2
    pbar = sum(p) / m
    d = [(p[v] * (m - 1) + (sum(p) - p[v])) / 2 for v in 1:m]   # sum_w (p_v+p_w)/2
    p1 = (y - 1) / (m - 1)
    p2 = (y - 1) * (y - 2) / ((m - 1) * (m - 2))
    muv = [d[v] * p1 for v in 1:m]
    s2v = [max(d[v] * p1 + d[v] * (d[v] - 1) * p2 - muv[v]^2, 1e-9) for v in 1:m]
    # correlacion entre coordenadas (aprox: la parte comun viene de la varianza del perfil)
    mu = sum(muv) / m
    rho = max(sum((muv[v] - mu)^2 for v in 1:m) / m, 0.0)
    rho = min(rho, 0.98 * minimum(s2v))
    sq = sqrt(rho)
    idx = zeros(Int, y)
    lmax = -Inf
    lsum = 0.0
    for _ in 1:muestras
        for i in 1:y
            while true
                v = 1 + Int(nextu(r) % UInt64(m))
                rep = false
                for j in 1:(i-1)
                    if idx[j] == v
                        rep = true
                        break
                    end
                end
                if !rep
                    idx[i] = v
                    break
                end
            end
        end
        mlo = Inf; mhi = -Inf
        for i in 1:y
            mlo = min(mlo, muv[idx[i]]); mhi = max(mhi, muv[idx[i]])
        end
        # ⚠ TODO en log: el clamp multiplicativo hacia 1e-300 hacia que la prediccion
        #   TOQUE FONDO y creciera con y (log N_pred subia en vez de colapsar). Acumular
        #   con log-sum-exp es lo unico que sirve en este rango.
        for gi in 1:GH_N
            w = sqrt(2.0) * GHX[gi]
            lpw = log(GHW[gi]) - 0.5 * log(π)
            rlo = max(0, floor(Int, mlo + sq * w - 8.0))
            rhi = min(y - 1, ceil(Int, mhi + sq * w + 8.0))
            for rr in rlo:rhi
                lpr = 0.0
                for i in 1:y
                    vv = s2v[idx[i]] - rho
                    vv <= 0 && (vv = 1e-9)
                    z = (rr - muv[idx[i]] - sq * w)
                    lpr += -z * z / (2vv) - 0.5 * log(2π * vv)
                end
                lt = lpw + lpr
                if lt > lmax
                    lsum = lsum * exp(lmax - lt) + 1.0
                    lmax = lt
                else
                    lsum += exp(lt - lmax)
                end
            end
        end
    end
    lmax == -Inf && return -Inf
    (lmax + log(lsum) - log(muestras)) + lbinom(m, y)
end

lbinom(n, k) = sum(log(n - k + i) - log(i) for i in 1:k)

"""y* = la mayor y con log N_y^pred >= 0, por busqueda binaria."""
function y_estrella(p::Vector{Float64}, m::Int; ymax = 0, muestras = 2000)
    hi = ymax > 0 ? ymax : min(m - 2, 4000)
    lo = 3
    log_pred_perfil(p, m, lo; muestras = muestras) < 0 && return 0
    while lo + 1 < hi
        mid = (lo + hi) ÷ 2
        if log_pred_perfil(p, m, mid; muestras = muestras) >= 0
            lo = mid
        else
            hi = mid
        end
    end
    lo
end

"""★ y* MAXIMIZADO SOBRE BANDAS DE DENSIDAD.

⚠ Promediar sobre S uniforme es el ensemble EQUIVOCADO en un host heterogeneo: los
vertices de densidad 0,25 y 0,75 no pueden tener el mismo grado interno salvo por una
desviacion grande, asi que el conteo muere por una razon que la prueba NO tiene por que
pagar — puede restringirse a una banda de densidad casi plana. Eso es exactamente lo que
hace la normalizacion de AKS (Teor 1.2), y sin esto el techo sale subestimado.

Para cada banda [a,b] del perfil: sub-host con m' = #vertices en la banda y su propio
perfil; y* de ese sub-host. El techo es el MAXIMO sobre bandas."""
function y_estrella_bandas(p::Vector{Float64}, m::Int; muestras = 1200, nb = 14)
    pmin, pmax = minimum(p), maximum(p)
    mejor = 0; mejorb = (pmin, pmax)
    anchos = pmax > pmin ? [(pmax - pmin) / 2^k for k in 0:(nb ÷ 2)] : [0.0]
    for w in anchos
        centros = w > 0 ? collect((pmin + w/2):(w/2):(pmax - w/2 + 1e-12)) :
                          [(pmin + pmax) / 2]
        for c in centros
            sel = [p[v] for v in 1:m if c - w/2 - 1e-12 <= p[v] <= c + w/2 + 1e-12]
            mp = length(sel)
            mp < 16 && continue
            y = y_estrella(sel, mp; ymax = min(mp - 2, 3 * round(Int, mp^0.7)),
                           muestras = muestras)
            if y > mejor
                mejor = y; mejorb = (c - w/2, c + w/2)
            end
        end
    end
    (mejor, mejorb)
end

perfil_plano(m) = fill(0.5, m)
perfil_spread(m, a, b) = [a + (b - a) * (i - 1) / (m - 1) for i in 1:m]
perfil_dosclases(m, a, b) = [i <= m ÷ 2 ? a : b for i in 1:m]

function main8()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [256, 1024, 4096, 16384]
    println("R1 — TECHO de la ruta: y* = max{y : N_y^pred >= 1}, por perfil de grados.")
    println("control de verdad: plano -> m^{2/3} (KSW) · spread constante -> m^{1/2} (AKS)\n")
    perfiles = [
        ("plano p=1/2",        m -> perfil_plano(m)),
        ("AKS 1/4..3/4",       m -> perfil_spread(m, 0.25, 0.75)),
        ("spread 0,05..0,95",  m -> perfil_spread(m, 0.05, 0.95)),
        ("dos clases 0,1/0,9", m -> perfil_dosclases(m, 0.1, 0.9)),
        ("logistica D-M",      m -> [0.15 + 0.70 / (1 + exp(-(i - m/2) / (m/8))) for i in 1:m]),
    ]
    println(rpad("perfil", 22), join([rpad("m=$m (banda)", 18) for m in ms]), "exponente")
    for (nb, f) in perfiles
        ys = Int[]
        print(rpad(nb, 22))
        for m in ms
            (y, b) = y_estrella_bandas(f(m), m)
            push!(ys, y)
            print(rpad("$(y) [$(round(b[1],digits=2)),$(round(b[2],digits=2))]", 18))
        end
        # exponente: ajuste de log y* contra log m
        xs = [log(m) for m in ms]; ls = [log(max(y, 1)) for y in ys]
        mx = sum(xs) / length(xs); my = sum(ls) / length(ls)
        c = sum((x - mx) * (l - my) for (x, l) in zip(xs, ls)) / sum((x - mx)^2 for x in xs)
        println("  m^", round(c, digits = 3))
        flush(stdout)
    end
    println("\nLECTURA: el MINIMO de la columna de exponentes es el techo de R1.")
    println("  > 0 con margen  ⟹  la ruta da n^{Omega(1)}: #82 resuelto y de sobra")
    println("  ~ 0             ⟹  ese perfil es EL enemigo y queda identificado")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main8()
end
