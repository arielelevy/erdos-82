# ¿El adversario de R1 dispara el estadistico propio de la cadena de (RAM)? — VERSION CON PODER
#
# La primera pasada fue INCONCLUYENTE y el control lo dijo: con 4 puntos y un solo grafo
# por m, E_rel fluctua un orden de magnitud y hasta gnp "falla" el criterio de pendiente
# (-4,67). Regla del repo: si el control de verdad falla, no se lee nada.
#
# Esta version PROMEDIA sobre varias semillas por m, que es lo unico que le da poder:
#   gnp   : 6 semillas por m          (control sano)
#   twin  : 6 semillas por m          (control patologico)
#   advers: todos los guardados por m (9 a m=28, 7 a m=32, 3 a m=36 y 40)
#
# Criterio (el del repo, R2): E_rel debe DECAER ~1/m en sanos (pendiente log-log en
# [-1.4,-0.6]). Se lee SOLO si el control gnp cae en la banda; si no, no se lee.
#
# Y lo que ya quedo firme de la pasada anterior, que no depende de esto:
#   el adversario CUMPLE (H1) (gap 0,42-0,71 contra umbral 0,912) y CUMPLE (H2)
#   (B_spec 0,57-1,45 contra umbral m^0,20 = 1,95).

using Base.Threads, Printf, Random

include("../paper/validaciones/e2_reparacion_vm.jl")

function desde_hex_mat(hx::String, m::Int)
    cod = parse(BigInt, hx, base = 16)
    A = zeros(Int, m, m); k = 0
    for i in 1:m, j in (i+1):m
        e = ((cod >> k) & 1) == 1 ? 1 : 0
        A[i, j] = e; A[j, i] = e; k += 1
    end
    A
end

function gap_gemelos(A::Matrix{Int}, m::Int)
    q = [sum(A[u, :]) / m for u in 1:m]
    peor = -Inf
    for u in 1:m, v in (u+1):m
        num = 0.0; nu = 0.0; nv = 0.0
        for w in 1:m
            (w == u || w == v) && continue
            zu = A[u, w] - q[u]; zv = A[v, w] - q[v]
            num += zu * zv; nu += zu^2; nv += zv^2
        end
        c = num / sqrt(max(nu * nv, 1e-12)); c > peor && (peor = c)
    end
    peor
end

function lambda_max(A::Matrix{Int}, m::Int)
    p = sum(A) / (m * (m - 1))
    M = [i == j ? 0.0 : A[i, j] - p for i in 1:m, j in 1:m]
    x = randn(MersenneTwister(7), m); lam = 0.0
    for _ in 1:3000
        y = M * x; n = sqrt(sum(y .^ 2)); n < 1e-300 && break
        x = y / n; lam = n
    end
    lam
end

# ⚠ E_rel NO discrimina: el criterio R4 del propio validador FALLA y
# E2_reparacion_2026-08-16.md lo dice — "con la omega simplificada de este test, E_rel no
# discrimina". El estadistico CON PODER, segun esa misma nota, es Sigma|lambda*corr|:
# twin 9-43 contra sanos 0,12-0,88 (separacion 30x). Es el que se mide aca.
function estadisticos(A, m, k1)
    wadm = max(1, div(binomial(k1, 2), 2))
    nb, num, lam, den, W, WD, N = corrida(A, m, k1, wadm)
    W == 0 && return (NaN, NaN)
    E_rel = abs((WD / W) / (den / N) - 1)
    lam0 = lam[1]
    sabs = 0.0
    @inbounds for T in 2:(1 << nb)
        sabs += abs((lam[T] / lam0) * (num[T] / den))
    end
    (E_rel, sabs)
end

function main15()
    advs = Dict{Int,Vector{String}}()
    for ln in eachline("resultados_funsearch/R1_adv_todos.txt")
        isempty(strip(ln)) && continue
        p = split(strip(ln))
        mm = parse(Int, split(String(p[1]), "_")[2][2:end])
        push!(get!(advs, mm, String[]), String(p[2]))
    end
    ms = sort(collect(keys(advs)))
    println("R1 vs la cadena — version con poder (promedio sobre semillas). threads=", nthreads())
    println("criterio R2 del repo: pendiente log-log de E_rel en m dentro de [-1,4 , -0,6]\n")
    @printf(" %-11s %4s %3s %6s %11s %11s %9s %9s\n",
            "host", "m", "k1", "n", "E_rel", "S|lam*corr|", "B_spec", "gap(H1)")
    serie = Dict{Tuple{String,Int},Vector{Tuple{Int,Float64}}}()
    for m in ms, k1 in (3, 4)
        (k1 == 4 && m > 36) && continue   # el validador original tiene este guard: NT=16384 es prohibitivo
        grupos = Tuple{String,Vector{Matrix{Int}}}[
            ("gnp",  [gnp_host(m, 100 + s) for s in 1:6]),
            ("twin", [twin_host(m, 200 + s) for s in 1:6]),
            ("adver", [desde_hex_mat(h, m) for h in advs[m]]),
        ]
        for (nb, As) in grupos
            vs = Float64[]; bs = Float64[]; gs = Float64[]; sa = Float64[]
            for A in As
                (v, s2) = estadisticos(A, m, k1); isnan(v) && continue
                push!(vs, v); push!(sa, s2)
                push!(bs, lambda_max(A, m)^2 / m); push!(gs, gap_gemelos(A, m))
            end
            isempty(vs) && continue
            mu = sum(vs) / length(vs)
            sd = length(vs) > 1 ? sqrt(sum((x - mu)^2 for x in vs) / (length(vs) - 1)) : 0.0
            push!(get!(serie, (nb, k1), Tuple{Int,Float64}[]), (m, mu))
            msa = sum(sa) / length(sa)
            samin = minimum(sa); samax = maximum(sa)
            @printf(" %-11s %4d %3d %6d %9.5f %9.3f [%.2f,%.2f] %8.3f %8.4f\n", nb, m, k1,
                    length(vs), mu, msa, samin, samax,
                    sum(bs) / length(bs), sum(gs) / length(gs))
            flush(stdout)
        end
    end
    println("\n=== PENDIENTE log-log de E_rel medio contra m ===")
    ok = true
    for k1 in (3, 4)
        for nb in ("gnp", "twin", "adver")
            v = get(serie, (nb, k1), Tuple{Int,Float64}[])
            length(v) < 3 && continue
            xs = [log(x[1]) for x in v]; ys = [log(max(x[2], 1e-12)) for x in v]
            mx = sum(xs) / length(xs); my = sum(ys) / length(ys)
            pend = sum((x - mx) * (y - my) for (x, y) in zip(xs, ys)) / sum((x - mx)^2 for x in xs)
            est = (-1.4 <= pend <= -0.6) ? "en banda" : "fuera de banda"
            nb == "gnp" && (ok &= (-1.4 <= pend <= -0.6))
            @printf("  k1=%d  %-6s pendiente %+7.3f   %s\n", k1, nb, pend, est)
        end
    end
    println("\nCONTROL: si gnp no cae en banda, el test NO TIENE PODER y no se lee ",
            "la del adversario.  gnp en banda: ", ok)
end

if abspath(PROGRAM_FILE) == @__FILE__
    main15()
end
