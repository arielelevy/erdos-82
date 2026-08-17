# R1 — TECHO de la ruta, version VM: grilla FINA de bandas, m grande, checkpoint por m.
#
# Uso:  julia R1_techo_vm.jl <perfil> <m1,m2,...>
#       perfil = plano | aks | spread | dosclases | logistica | worst
#
# La pregunta: si la rigidez de escalas vale, F(G) >~ y*(G) = max{y : N_y^pred >= 1}.
# Entonces el exponente de y* en m dice QUE PUEDE DAR la ruta:
#     y* ~ m^c con c > 0   ⟹  f(n) = n^{Omega(1)}  — #82 resuelto y de sobra
#     y* ~ polylog         ⟹  la ruta solo sube la constante del log
#
# ⚠ Dos correcciones que cambian el resultado y estan pagadas acá:
#   (1) acumular en LOG (el clamp a 1e-300 hacia que log N_pred CRECIERA con y);
#   (2) maximizar sobre BANDAS de densidad — promediar sobre S uniforme es el ensemble
#       equivocado en un host heterogeneo, y subestima el techo (AKS: 44 -> 95 a m=1024).
#       Restringir a una banda casi plana es exactamente lo que hace AKS Teor 1.2.

include("R1_llt.jl")

lbinom(n, k) = sum(log(n - k + i) - log(i) for i in 1:k)

"""log N_y^pred para un perfil. Costo ADAPTATIVO: a y grande bastan pocas muestras de S
   y pocos nodos de Gauss-Hermite (el factor comun es suave)."""
function log_pred(p::Vector{Float64}, m::Int, y::Int, r::RNG)
    muestras = clamp(40000 ÷ max(y, 1), 80, 1500)
    ngh = y > 200 ? 10 : GH_N
    sp = sum(p)
    d = [(p[v] * (m - 1) + (sp - p[v])) / 2 for v in 1:m]
    p1 = (y - 1) / (m - 1)
    p2 = (y - 1) * (y - 2) / ((m - 1) * (m - 2))
    muv = [d[v] * p1 for v in 1:m]
    s2v = [max(d[v] * p1 + d[v] * (d[v] - 1) * p2 - muv[v]^2, 1e-9) for v in 1:m]
    mu = sum(muv) / m
    rho = min(max(sum((muv[v] - mu)^2 for v in 1:m) / m, 0.0), 0.98 * minimum(s2v))
    sq = sqrt(rho)
    sig = sqrt(maximum(s2v))
    idx = zeros(Int, y)
    lmax = -Inf; lsum = 0.0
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
        for gi in 1:ngh
            k = ngh == GH_N ? gi : 1 + (gi - 1) * (GH_N ÷ ngh)
            w = sqrt(2.0) * GHX[k]
            lpw = log(GHW[k]) - 0.5 * log(π) + (ngh == GH_N ? 0.0 : log(GH_N / ngh))
            rlo = max(0, floor(Int, mlo + sq * w - 6.0 * sig))
            rhi = min(y - 1, ceil(Int, mhi + sq * w + 6.0 * sig))
            for rr in rlo:rhi
                lpr = 0.0
                @inbounds for i in 1:y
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
    lmax + log(lsum) - log(muestras) + lbinom(m, y)
end

function y_estrella(p::Vector{Float64}, m::Int, r::RNG)
    hi = min(m - 2, max(8, 4 * round(Int, m^0.7)))
    lo = 3
    log_pred(p, m, lo, r) < 0 && return 0
    while lo + 1 < hi
        mid = (lo + hi) ÷ 2
        if log_pred(p, m, mid, r) >= 0
            lo = mid
        else
            hi = mid
        end
    end
    lo
end

"""grilla FINA de bandas: anchos en potencias de 2 hasta 2^-9, centros con paso w/4."""
function techo_bandas(p::Vector{Float64}, m::Int, r::RNG)
    pmin, pmax = minimum(p), maximum(p)
    mejor = 0; mejorb = (pmin, pmax); mejorm = m
    if pmax - pmin < 1e-12
        y = y_estrella(p, m, r)
        return (y, (pmin, pmax), m)
    end
    for k in 0:9
        w = (pmax - pmin) / 2^k
        c = pmin + w / 2
        while c <= pmax - w / 2 + 1e-12
            sel = [p[v] for v in 1:m if c - w/2 - 1e-12 <= p[v] <= c + w/2 + 1e-12]
            mp = length(sel)
            if mp >= 32
                y = y_estrella(sel, mp, r)
                if y > mejor
                    mejor = y; mejorb = (c - w/2, c + w/2); mejorm = mp
                end
            end
            c += w / 4
        end
    end
    (mejor, mejorb, mejorm)
end

perfiles = Dict(
    "plano"      => m -> fill(0.5, m),
    "aks"        => m -> [0.25 + i / (2m) for i in 1:m],
    "spread"     => m -> [0.05 + 0.90 * (i - 1) / (m - 1) for i in 1:m],
    "dosclases"  => m -> [i <= m ÷ 2 ? 0.1 : 0.9 for i in 1:m],
    "logistica"  => m -> [0.15 + 0.70 / (1 + exp(-(i - m/2) / (m/8))) for i in 1:m],
)


# --- familia parametrica de perfiles, para buscar el PEOR (el que minimiza y*) ---
# p(x) = a + (b-a) * x^gamma   sobre x = (i-1)/(m-1),  mas mezclas de dos clases.
for (nm, aa, bb, gg) in [("pot025", 0.05, 0.95, 0.25), ("pot05", 0.05, 0.95, 0.5),
                         ("pot2", 0.05, 0.95, 2.0), ("pot4", 0.05, 0.95, 4.0),
                         ("ancho", 0.02, 0.98, 1.0), ("angosto", 0.35, 0.65, 1.0),
                         ("medio", 0.20, 0.80, 1.0)]
    local a = aa; local b = bb; local g = gg
    perfiles[nm] = m -> [a + (b - a) * ((i - 1) / (m - 1))^g for i in 1:m]
end
for (nm, frac, lo, hi) in [("dc10", 0.1, 0.1, 0.9), ("dc25", 0.25, 0.1, 0.9),
                           ("dc50g", 0.5, 0.02, 0.98)]
    local fr = frac; local l = lo; local h = hi
    perfiles[nm] = m -> [i <= round(Int, fr * m) ? l : h for i in 1:m]
end

function main9()
    nb = ARGS[1]
    ms = parse.(Int, split(ARGS[2], ","))
    f = perfiles[nb]
    r = RNG(UInt64(20260816))
    ruta = "resultados_funsearch/R1_techo_$(nb).json"
    filas = String[]
    println("R1/techo  perfil=$nb  m=$ms   (grilla fina de bandas, costo adaptativo)")
    flush(stdout)
    for m in ms
        t0 = time()
        (y, b, mp) = techo_bandas(f(m), m, r)
        dt = round(time() - t0, digits = 1)
        println("  m=$m  y*=$y  banda=[$(round(b[1],digits=3)),$(round(b[2],digits=3))]",
                "  |banda|=$mp  ($(dt)s)")
        flush(stdout)
        push!(filas, "{\"m\":$m,\"y\":$y,\"banda_lo\":$(b[1]),\"banda_hi\":$(b[2])," *
                     "\"m_banda\":$mp,\"seg\":$dt}")
        open(ruta, "w") do io
            println(io, "{\"perfil\":\"", nb, "\",\"filas\":[", join(filas, ","), "]}")
        end
    end
    # exponente
    ys = [parse(Float64, match(r"\"y\":(\d+)", s).captures[1]) for s in filas]
    xs = [log(m) for m in ms[1:length(ys)]]
    ls = [log(max(y, 1.0)) for y in ys]
    if length(xs) >= 2
        mx = sum(xs) / length(xs); my = sum(ls) / length(ls)
        c = sum((x - mx) * (l - my) for (x, l) in zip(xs, ls)) / sum((x - mx)^2 for x in xs)
        println("EXPONENTE  y* ~ m^", round(c, digits = 4))
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main9()
end
