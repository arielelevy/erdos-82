# Driver de celda: calco 1:1 de verificar_TD_sigma_curva.py (estima_x, analiza_plantilla,
# celda, agregacion) sobre el nucleo ya validado + el MT19937 de Python.
# 2026-08-13.
#
# Con pyrandom.jl el stream de sorteos es IDENTICO al de Python, asi que todos los
# acumuladores enteros coinciden bit a bit y la aceptacion de la spec es con tolerancia 0
# (no +-0.01 estadistico). Lo unico que difiere en los ultimos bits es lgamma.
#
# Uso: julia sigma_celda.jl [gnp|spread|twin] [--rapido|--normal|--vm|--humo] [--celda=N]
# Salida: resultados_funsearch/TD_sigma_curva_{host}[_{modo}][_mN].jl.json

include(joinpath(@__DIR__, "sigma_core.jl"))
include(joinpath(@__DIR__, "pyrandom.jl"))

const C_PAR = 0.52
const DELTA = 0.02
const VARA = 2.0^(1.0 - DELTA / C_PAR)
const VARA_Q = VARA / sqrt(2.0)

# ------------------------------------------------------------------ lgamma (Lanczos g=607/128)
const _LANC = (0.99999999999999709182, 57.156235665862923517, -59.597960355475491248,
    14.136097974741747174, -0.49191381609762019978, 0.33994649984811888699e-4,
    0.46523628927048575665e-4, -0.98374475304879564677e-4, 0.15808870322491248884e-3,
    -0.21026444172410488319e-3, 0.21743961811521264320e-3, -0.16431810653676389022e-3,
    0.84418223983852743293e-4, -0.26190838401581408670e-4, 0.36899182659531622704e-5)
const _G = 607.0 / 128.0
const _LOGSQRT2PI = 0.9189385332046727417803297

function lgam(x::Float64)
    z = 0.0
    @inbounds for i in 15:-1:2
        z += _LANC[i] / (x + (i - 2))
    end
    z += _LANC[1]
    t = x + _G - 0.5
    (x - 0.5) * log(t) - t + _LOGSQRT2PI + log(z)
end

"log C(n,r); nothing si no existe. n puede ser Float64 (m ~ 2^20)."
function lcomb(n::Float64, r::Float64)
    (r < 0 || r > n) && return nothing
    lgam(n + 1.0) - lgam(r + 1.0) - lgam(n - r + 1.0)
end

# ------------------------------------------------------------------ utilidades
function mediana(v)
    s = sort([z for z in v if z !== nothing])
    isempty(s) ? nothing : s[length(s) ÷ 2 + 1]
end

function jack_ratio(xs::Vector{Float64}, ys::Vector{Float64})
    n = length(xs); X = sum(xs); Y = sum(ys)
    Y <= 0 && return (nothing, nothing)
    th = X / Y
    n < 3 && return (th, nothing)
    reps = Float64[]
    for i in 1:n
        Yi = Y - ys[i]
        Yi > 0 && push!(reps, (X - xs[i]) / Yi)
    end
    length(reps) < 3 && return (th, nothing)
    mb = sum(reps) / length(reps)
    var = (length(reps) - 1) / length(reps) * sum((t - mb)^2 for t in reps)
    (th, sqrt(max(var, 0.0)))
end

function pend(ks::Vector{Float64}, ys::Vector{Float64})
    n = length(ks); n < 3 && return NaN
    mk = sum(ks) / n; my = sum(ys) / n
    sxx = sum((k - mk)^2 for k in ks)
    sxx == 0 ? 0.0 : sum((ks[i] - mk) * (ys[i] - my) for i in 1:n) / sxx
end

# ------------------------------------------------------------------ plantilla / estima_x
function plantilla(H::Host, rng)
    m = H.m
    for _ in 1:200
        a = randrange(rng, m)
        c = randrange(rng, m)
        c == a && continue
        for _ in 1:60
            b = randrange(rng, m)
            (b == a || b == c) && continue
            if adj(H, c, b) == 1 && adj(H, a, b) == 0
                return (a, b, c)
            end
        end
    end
    nothing
end

function estima_x(H::Host, a::Int, b::Int, c::Int, rng, n::Int)
    d = 0; tot = 0
    for _ in 1:n
        u = randrange(rng, H.m)
        (u == a || u == b || u == c) && continue
        tot += 1
        adj(H, a, u) != adj(H, c, u) && (d += 1)
    end
    tot > 0 ? d / tot : 0.0
end

# ------------------------------------------------------------------ analiza_plantilla
struct Cfg
    nJ0::Int; ncomp::Int; mult::Int; nx::Int; npl::Dict{Int,Int}
end

function analiza_plantilla(H::Host, a::Int, b::Int, c::Int, k::Int, rng, cfg::Cfg,
                           chk::Vector{Int})
    m = H.m
    x = estima_x(H, a, b, c, rng, cfg.nx)
    (x < 0.05 || x > 0.95) && return nothing
    z = min(max(Int(round(x * k)), 0), k)
    U0 = m - 3.0
    D = x * U0
    Ecomp = U0 - D
    maxdraw = Int(floor(cfg.mult * cfg.ncomp * (4.8^(k - 3)) / 0.163))

    lam_c = Vector{Union{Nothing,Float64}}(nothing, k + 1)
    lam_p = Vector{Union{Nothing,Float64}}(nothing, k + 1)
    lam_cur = Vector{Union{Nothing,Float64}}(nothing, k + 1)
    se_w = Vector{Union{Nothing,Float64}}(nothing, k + 1)
    med_w = Vector{Union{Nothing,Float64}}(nothing, k + 1)
    piso_ok = fill(false, k + 1)
    vivo = fill(false, k + 1)
    tot_alpha = 0; tot_pb = 0; tot_npi = 0
    tot_draw = 0; tot_comp = 0; topes = 0

    for w in 0:(k-1)
        nj = w > 0 ? cfg.nJ0 : min(8, cfg.nJ0)
        nc = cfg.ncomp
        packs = Any[]; logs = Float64[]
        intentos = 0
        while length(packs) < nj && intentos < nj * 6
            intentos += 1
            J0 = w > 0 ? pysample(rng, m, w) : Int[]
            any(u -> u == a || u == b || u == c, J0) && continue
            length(Set(J0)) != w && continue
            pk = muestrea_J0(H, a, b, c, k, z, J0, rng, nc, maxdraw, chk)
            pk === nothing && continue
            pk.ncomp < nc && (topes += 1)
            l1 = lcomb(D - pk.w_in, Float64(z - pk.w_in))
            l2 = lcomb(Ecomp - (w - pk.w_in), Float64((k - z) - (w - pk.w_in)))
            (l1 === nothing || l2 === nothing) && continue
            push!(logs, l1 + l2)
            push!(packs, pk)
        end
        length(packs) < 3 && continue
        vivo[w+1] = true
        lmax = maximum(logs)
        xs_c = Float64[]; ys_c = Float64[]; xs_p = Float64[]
        xs_cur = Float64[]; ys_cur = Float64[]; xs_med = Float64[]
        pisos = Float64[]; senales = Float64[]
        for (pk, lg) in zip(packs, logs)
            W = exp(min(2.0 * (lg - lmax), 0.0))
            nA = pk.nA; nB = pk.nB; nT = nA + nB
            tot_draw += pk.ndraw; tot_comp += pk.ncomp
            tot_alpha += pk.s_alpha; tot_pb += pk.s_pb; tot_npi += pk.s_npi
            num_c = 0.0; num_p = 0.0; den_e = 0.0; med = 0.0
            piso_t = 0.0; sen_t = 0.0
            for tau in 1:4
                muA = pk.SA[tau] / nA
                muB = pk.SB[tau] / nB
                mu = (pk.SA[tau] + pk.SB[tau]) / nT
                nu = pk.T[tau] / nT
                var = max(pk.Q[tau] / nT - mu * mu, 0.0)
                piso = var / nT
                num_c += muA * muB
                num_p += mu * mu - piso
                den_e += nu * nu
                med += nu * mu
                piso_t += piso
                sen_t += mu * mu
            end
            nu_cur = (pk.TpA + pk.TpB) / nT
            num_cur = (pk.SA[1] / nA) * (pk.SB[1] / nB)
            den_cur = nu_cur * nu_cur
            push!(xs_c, W * num_c); push!(ys_c, W * den_e)
            push!(xs_p, W * num_p)
            push!(xs_cur, W * num_cur); push!(ys_cur, W * den_cur)
            push!(xs_med, W * med)
            push!(pisos, piso_t); push!(senales, sen_t)
        end
        lc, sc = jack_ratio(xs_c, ys_c)
        lp, _ = jack_ratio(xs_p, ys_c)
        lcur, _ = jack_ratio(xs_cur, ys_cur)
        den_tot = sum(ys_c)
        lam_c[w+1] = lc; se_w[w+1] = sc; lam_p[w+1] = lp; lam_cur[w+1] = lcur
        med_w[w+1] = den_tot > 0 ? sum(xs_med) / den_tot : nothing
        p_med = mediana(pisos); s_med = mediana(senales)
        piso_ok[w+1] = (p_med !== nothing && s_med !== nothing && s_med >= 3.0 * p_med)
    end
    # w = k: analitico
    vivo[k+1] = true
    lam_c[k+1] = 1.0; se_w[k+1] = 0.0; lam_p[k+1] = 1.0; lam_cur[k+1] = 1.0
    med_w[k+1] = 1.0; piso_ok[k+1] = true

    SIG = 0.0; SIG_hi = 0.0; SIG_lo = 0.0; SIG_cur = 0.0; SIG_opt = 0.0; SIG_med = 0.0
    noresu = Int[]
    for w in 0:k
        cw = Float64(binomial(k, w))
        if !vivo[w+1] || lam_c[w+1] === nothing
            push!(noresu, w)
            SIG += cw; SIG_hi += cw; SIG_cur += cw; SIG_opt += cw
            continue
        end
        med_w[w+1] !== nothing && (SIG_med += cw * abs(med_w[w+1]))
        SIG_opt += cw * sqrt(min(max(lam_c[w+1], 0.0), 1.0))
        lc = min(max(lam_c[w+1], 0.0), 1.0)
        lpv = lam_p[w+1] === nothing ? lc : lam_p[w+1]
        lp = min(max(lpv, 0.0), 1.0)
        se = se_w[w+1] === nothing ? 0.0 : se_w[w+1]
        coher = (lam_p[w+1] !== nothing &&
                 abs(lam_p[w+1] - lam_c[w+1]) <= max(0.5 * max(lam_c[w+1], 1e-12), 3.0 * se))
        if !(piso_ok[w+1] && coher) && w != 0 && w != k
            push!(noresu, w)
            SIG += cw; SIG_hi += cw
            SIG_lo += cw * max(sqrt(lc) - 2 * se / (2 * sqrt(max(lc, 1e-12))), 0.0)
            SIG_cur += cw
            continue
        end
        rms = sqrt(lp); rms_c = sqrt(lc)
        dse = se / (2 * sqrt(max(lc, 1e-12)))
        SIG += cw * rms
        SIG_hi += cw * min(1.0, rms_c + 2 * dse)
        SIG_lo += cw * max(0.0, rms_c - 2 * dse)
        lcv = lam_cur[w+1] === nothing ? lc : lam_cur[w+1]
        SIG_cur += cw * sqrt(min(max(lcv, 0.0), 1.0))
    end

    Ealpha = tot_alpha / max(tot_npi, 1)
    Epb = tot_pb / max(tot_npi, 1)
    L = Ealpha + 1.0 - Epb
    (k = k, m = m, x = x, z = z, L = L,
     SIG = SIG, SIG_med = SIG_med,
     SIG_1k = SIG^(1.0 / k), SIG_opt_1k = SIG_opt^(1.0 / k),
     SIG_hi_1k = SIG_hi^(1.0 / k), SIG_lo_1k = SIG_lo > 0 ? SIG_lo^(1.0 / k) : 0.0,
     SIG_cur_1k = SIG_cur^(1.0 / k),
     SIG_med_1k = SIG_med > 0 ? SIG_med^(1.0 / k) : 0.0,
     escala_firmada = 2.0^(1.0 - L / k),
     Q_limpio = SIG_med > 0 ? SIG / SIG_med : nothing,
     lam = lam_c, lam_p = lam_p, lam_cur = lam_cur, se = se_w, med = med_w,
     no_resueltos = noresu, draws = tot_draw, comp = tot_comp,
     topes = topes, maxdraw = maxdraw)
end

# ------------------------------------------------------------------ celda
function celda(tipo::Symbol, lg::Int, k::Int, cfg::Cfg, chk::Vector{Int}, seed::Int)
    H = Host(1 << lg, UInt64(4000 + lg), tipo, 8)
    rng = PyRandom(seed * 7919 + k)
    res = Any[]
    t0 = time()
    intentos = 0
    while length(res) < cfg.npl[k] && intentos < cfg.npl[k] * 8
        intentos += 1
        pl = plantilla(H, rng)
        pl === nothing && continue
        r = analiza_plantilla(H, pl[1], pl[2], pl[3], k, rng, cfg, chk)
        r !== nothing && push!(res, r)
    end
    dt = time() - t0
    if isempty(res)
        println("  m=2^$lg k=$k SIN PLANTILLAS UTILES"); flush(stdout)
        return nothing
    end
    ag = Dict{String,Any}()
    ag["m_log"] = lg; ag["k"] = k; ag["npl"] = length(res); ag["seg"] = dt
    ag["draws"] = sum(r.draws for r in res); ag["comp"] = sum(r.comp for r in res)
    ag["topes"] = sum(r.topes for r in res); ag["maxdraw"] = res[1].maxdraw
    for campo in (:SIG_1k, :SIG_opt_1k, :SIG_hi_1k, :SIG_lo_1k, :SIG_cur_1k,
                  :escala_firmada, :Q_limpio, :L, :x)
        ag[String(campo)] = mediana([getfield(r, campo) for r in res])
    end
    lam1 = mediana([r.lam[2] for r in res])
    lam1c = mediana([r.lam_cur[2] for r in res])
    ag["lam1"] = lam1; ag["lam1_cur"] = lam1c
    ag["rho_typ"] = (lam1c !== nothing && lam1c > 0) ? lam1c^(1.0 / (2 * (k - 1))) : nothing
    ag["lam_perfil"] = [mediana([r.lam[w+1] for r in res]) for w in 0:k]
    cnt = Dict{Int,Int}()
    for r in res, w in r.no_resueltos
        cnt[w] = get(cnt, w, 0) + 1
    end
    ag["noresu"] = Dict(w => [cnt[w], length(res)] for w in sort(collect(keys(cnt))))
    ag["S4"] = ag["escala_firmada"] !== nothing ? ag["SIG_1k"] / ag["escala_firmada"] : nothing
    num_ag = sum(r.SIG for r in res) / length(res)
    den_limpio = sum(r.SIG_med for r in res) / length(res)
    den_cont = 0.0
    for w in 0:k
        v = [r.med[w+1] for r in res if r.med[w+1] !== nothing]
        !isempty(v) && (den_cont += binomial(k, w) * abs(sum(v) / length(v)))
    end
    ag["Q_limpio_ag"] = den_limpio > 0 ? num_ag / den_limpio : nothing
    ag["Q_contaminado"] = den_cont > 0 ? num_ag / den_cont : nothing
    ag["factor_contam"] = (ag["Q_contaminado"] !== nothing && ag["Q_limpio_ag"] !== nothing) ?
                          ag["Q_contaminado"] / ag["Q_limpio_ag"] : nothing
    f2(v) = v === nothing ? "nan" : string(round(v, digits=2))
    perf = join([f2(v) for v in ag["lam_perfil"]], " ")
    nr = join(["$w: $(v[1])/$(v[2])" for (w, v) in sort(collect(ag["noresu"]))], ", ")
    println("  m=2^$lg k=$k npl=$(length(res)) x=$(round(ag["x"],digits=3)) z=$(res[1].z) | Lam_w: $perf")
    println("          SIG^1/k=$(round(ag["SIG_1k"],digits=4)) (pt $(round(ag["SIG_opt_1k"],digits=3))) " *
            "[lo $(round(ag["SIG_lo_1k"],digits=3)), hi $(round(ag["SIG_hi_1k"],digits=3))] " *
            "curva=$(round(ag["SIG_cur_1k"],digits=4)) | 2^(1-L/k)=$(round(ag["escala_firmada"],digits=3)) " *
            "| S4=$(round(ag["S4"],digits=3)) | Lam1=$(round(lam1,digits=4)) (curva $(round(lam1c,digits=4))) " *
            "| noresu={$nr} | $(round(Int,dt))s $(round(Int,ag["draws"]/1000))k draws topes=$(ag["topes"])")
    flush(stdout)
    ag
end

# ------------------------------------------------------------------ JSON minimo
jsonval(x::Nothing) = "null"
jsonval(x::Bool) = x ? "true" : "false"
jsonval(x::Integer) = string(x)
jsonval(x::AbstractFloat) = (isfinite(x) ? string(x) : "null")
jsonval(x::AbstractString) = "\"" * x * "\""
jsonval(x::Symbol) = "\"" * String(x) * "\""
jsonval(v::AbstractVector) = "[" * join([jsonval(z) for z in v], ",") * "]"
function jsonval(d::AbstractDict)
    prs = sort([(string(k), v) for (k, v) in d], by = first)
    "{" * join(["\"$(p[1])\":" * jsonval(p[2]) for p in prs], ",") * "}"
end

# ------------------------------------------------------------------ main
const CFG = Dict(
    "humo"   => Cfg(6, 30, 8, 1500, Dict(3=>2, 4=>2, 5=>2, 6=>2, 7=>2)),
    "rapido" => Cfg(12, 80, 12, 4000, Dict(3=>12, 4=>10, 5=>8, 6=>8, 7=>6, 8=>6, 9=>4, 10=>4, 11=>4)),
    "normal" => Cfg(20, 150, 12, 4000, Dict(3=>16, 4=>12, 5=>10, 6=>8, 7=>8, 8=>6, 9=>6, 10=>4, 11=>4)),
    "vm"     => Cfg(40, 300, 16, 8000, Dict(3=>24, 4=>20, 5=>16, 6=>12, 7=>12, 8=>10, 9=>8, 10=>8, 11=>6)),
    # NUEVO (2026-08-13): presupuestos que solo existen porque Julia da ~100x. El cuello
    # de w=1,2 es el PISO (var/nT), asi que lo que hay que subir es ncomp, no npl.
    "bestia" => Cfg(60, 2000, 32, 8000, Dict(3=>16, 4=>16, 5=>16, 6=>12, 7=>10, 8=>8, 9=>8, 10=>6, 11=>6)),
    "titan"  => Cfg(80, 8000, 64, 8000, Dict(3=>12, 4=>12, 5=>12, 6=>10, 7=>8, 8=>6, 9=>6, 10=>6, 11=>4)),
)

function main()
    tipo = "gnp"; modo = "normal"; solo = nothing
    for arg in ARGS
        if startswith(arg, "--celda=")
            solo = parse(Int, split(arg, "=")[2])
        elseif startswith(arg, "--")
            modo = arg[3:end]
        else
            tipo = arg
        end
    end
    haskey(CFG, modo) || (modo = "normal")
    cfg = CFG[modo]
    chk = [0, modo == "humo" ? 300 : 2000, 0, 0, 0, 0]

    println("[JULIA] host=$tipo modo=$modo | SIGMA^(1/k) COMPLETA sobre la curva k = $C_PAR*log2(m) - 3")
    println("vara S1/S2 = $(round(VARA,digits=5)) | vara S4/S5b = $(round(VARA_Q,digits=5))")
    println("RNG: MT19937 de CPython replicado (val_pyrandom 20/20) => stream identico al de Python\n")
    flush(stdout)

    lgs = modo == "humo" ? (12, 14) : (12, 14, 16, 18, 20)
    solo !== nothing && (lgs = (solo,))
    filas = Any[]
    for lg in lgs
        k = Int(round(C_PAR * lg - 3))
        k < 3 && continue
        r = celda(Symbol(tipo), lg, k, cfg, chk, 4000 + lg)
        r !== nothing && push!(filas, r)
        modo == "humo" && break
    end

    println("\n=== IDENTIDADES (tolerancia 0) ===")
    println("  G0 nucleo perfiles_core == perfiles_local : $(chk[3]) fallas / $(chk[1]) cores   " *
            (chk[3] == 0 ? "OK" : "FALLA"))
    println("  G2 identidad de Krawtchouk (fuerza bruta) : $(chk[4]) fallas / $(chk[6]) perfiles   " *
            (chk[4] == 0 ? "OK" : "FALLA"))
    println("  G2 cota sum_w|K_w| <= 2^(k-L)             : $(chk[5]) fallas   " *
            (chk[5] == 0 ? "OK" : "FALLA"))
    if !isempty(filas)
        g1 = sum(count(v -> v !== nothing && v > 1.0 + 1e-9, f["lam_perfil"]) for f in filas)
        println("  G1 Lambda_w <= 1 (mediana por celda)      : $g1 celdas por encima   " *
                (g1 == 0 ? "OK" : "revisar contra 3*SE"))
    end

    if !isempty(filas)
        println("\n=== MEDICION ===")
        ks = [Float64(f["k"]) for f in filas]
        s1 = [f["SIG_1k"] for f in filas]
        shi = [f["SIG_hi_1k"] for f in filas]
        sop = [f["SIG_opt_1k"] for f in filas]
        fmt(v) = join(["k=$(Int(ks[i])):$(round(v[i],digits=3))" for i in eachindex(v)], " ")
        okS1 = count(<=(VARA), s1); okOpt = count(<=(VARA), sop); okS2 = count(<=(VARA), shi)
        ver1 = okS1 == length(s1) ? "CUMPLE" :
               (okOpt == length(sop) ? "NO RESUELTO (falta presupuesto: el puntual cumple)" : "FALLA")
        println("  S1 SIGMA^(1/k) <= $(round(VARA,digits=5)) : $(fmt(s1))  -> $okS1/$(length(s1))  $ver1")
        println("     (puntual, sin reemplazo conservador): $(fmt(sop))")
        println("  S2 cota superior (hi)   : $(fmt(shi))  -> $okS2/$(length(shi))  " *
                (okS2 == length(shi) ? "RESUELTO" : "NO RESUELTO"))
        rt = [1.0 + f["rho_typ"] for f in filas if f["rho_typ"] !== nothing]
        if length(ks) >= 3 && length(rt) == length(ks)
            p1 = pend(ks, s1); p2 = pend(ks, rt)
            println("  S3 tendencia            : pend(SIGMA^1/k)=$(round(p1,digits=4)) " *
                    "pend(1+rho_typ)=$(round(p2,digits=4)) dif=$(round(p1-p2,digits=4))  " *
                    (p1 - p2 <= 0.015 ? "CUMPLE" : "FALLA"))
        end
        s4 = [f["S4"] for f in filas if f["S4"] !== nothing]
        println("  S4 ventana 2.7%         : SIGMA^1/k / 2^(1-L/k) = " *
                join(["k=$(f["k"]):$(round(f["S4"],digits=3))" for f in filas if f["S4"] !== nothing], " ") *
                "  (vara $(round(VARA_Q,digits=3)))  " *
                (!isempty(s4) && maximum(s4) <= VARA_Q ? "CUMPLE" : "FALLA"))
        q5 = [(f["k"], f["Q_limpio"]^(1.0 / f["k"])) for f in filas if f["Q_limpio"] !== nothing]
        println("  S5 RMS/media limpio^1/k : " * join(["k=$(z[1]):$(round(z[2],digits=3))" for z in q5], " ") *
                "  (vara $(round(VARA_Q,digits=3)))  " *
                (!isempty(q5) && maximum(z[2] for z in q5) <= VARA_Q ? "CUMPLE" : "FALLA"))
        fc = [f["factor_contam"] for f in filas if f["factor_contam"] !== nothing]
        println("     S5c factor de contaminacion: " *
                join(["k=$(f["k"]):$(round(f["factor_contam"],digits=2))" for f in filas
                      if f["factor_contam"] !== nothing], " ") * "   " *
                (!isempty(fc) && minimum(fc) >= 1.0 - 1e-9 ? "OK (>=1, triangular)" : "FALLA (debe ser >=1)"))
        nrs = [("k=$(f["k"]):{" * join(["$w: $(v[1])/$(v[2])" for (w, v) in sort(collect(f["noresu"]))], ", ") * "}")
               for f in filas if !isempty(f["noresu"])]
        println("  S7 piso                 : " * (isempty(nrs) ? "ninguna" : join(nrs, " ")))
    end

    suf = (modo == "normal" ? "" : "_" * modo) * (solo === nothing ? "" : "_m$solo")
    sal = joinpath(@__DIR__, "resultados_funsearch", "TD_sigma_curva_$(tipo)$(suf).jl.json")
    open(sal, "w") do fh
        write(fh, "{\"host\":\"$tipo\",\"modo\":\"$modo\",\"motor\":\"julia\"," *
                  "\"VARA\":$(VARA),\"VARA_Q\":$(VARA_Q)," *
                  "\"G\":{\"tests\":$(chk[1]),\"G0\":$(chk[3]),\"G2_id\":$(chk[4])," *
                  "\"G2_cota\":$(chk[5]),\"perfiles\":$(chk[6])}," *
                  "\"celdas\":" * jsonval(filas) * "}")
    end
    println("\n-> $sal")
    flush(stdout)
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
