# Frente B2. Controles numericos de los enunciados del lado prueba (instancias aleatorias, nucleo B2_lib.jl).
#  (T-ad)  aditivo Q_ij = f_i + f_j:  eps = 2 rho* - 1  =>  chi_{1/2 - eps/2} <= eps (1+eps)/2.
#  (T-r1)  rango uno Q_ij = u_i u_j, u > 0, <u,w> = 1:  eps >= E|u-1| / 2.
#  (T-ext) nucleo bimodal C = doble de un nucleo M (grados -1/2, +1/2):  rho*(Ext_a(C)) <= a + (1-2a) rho*(C), y >= 1/2.
#  (T-dob) doble D(M, pi): spread de la mitad L = rango(T pi)/2 (relativo a s = 1).
include(joinpath(@__DIR__, "B2_lib.jl"))
function ext(w, Q, tipo, a)
    K = length(w); phi = (1 + 2a) / (1 - 2a)
    w2 = vcat(w .* (1 - 2a), [a, a]); t2 = vcat(tipo, [-1, 1])
    Q2 = zeros(K + 2, K + 2); Q2[1:K, 1:K] .= phi .* Q
    for i in 1:K
        Q2[K + 2, i] = Q2[i, K + 2] = tipo[i] == -1 ? 1.0 : 0.0
        Q2[K + 1, i] = Q2[i, K + 1] = tipo[i] == -1 ? 0.0 : -1.0
    end
    Q2[K + 1, K + 1] = -1.0; Q2[K + 2, K + 2] = 1.0
    w2, Q2, t2
end
function doble(rng, k)
    p = rand(rng, k) .+ 0.1; p ./= sum(p)
    M = randn(rng, k, k) .- 1.0
    M .-= (M * p .+ 1.0) * ones(k)'
    N = (M + M') / 2; T = (M - M') / 2
    Q = [N T; T' -N]; w = vcat(p, p) ./ 2; tipo = vcat(fill(-1, k), fill(1, k))
    w, Q, tipo, T, p
end
function rho(w, Q)
    K = length(w); ws = WS(K); prep!(ws, w, K); s = spread(w, Q, K); (rho_star!(ws, w, Q, K, s), s, ws)
end
function main()
    rng = MersenneTwister(2026)
    nad = 0; vad = 0; worst = -Inf
    for rep in 1:3000
        K = rand(rng, 2:6); w = rand(rng, K) .+ 0.02; w ./= sum(w); f = rand(rng, K)
        rand(rng) < 0.5 && (f = round.(f .* 3) ./ 3 .+ 0.02 .* rand(rng, K))
        Q = [f[i] + f[j] for i in 1:K, j in 1:K]
        r, s, ws = rho(w, Q); s < 1e-3 && continue
        e = 2r - 1; ch = chi!(ws, w, Q, K, s, 0.5 - e / 2 - 1e-9)
        nad += 1; worst = max(worst, ch - e * (1 + e) / 2); ch > e * (1 + e) / 2 + 1e-7 && (vad += 1)
    end
    println("(T-ad)  instancias=", nad, " violaciones=", vad, "  max(chi - eps(1+eps)/2)=", worst)
    n1 = 0; v1 = 0; w1 = -Inf
    for rep in 1:3000
        K = rand(rng, 2:6); w = rand(rng, K) .+ 0.02; w ./= sum(w); u = rand(rng, K) .* rand(rng, [0.05, 0.3, 1.0, 3.0]) .+ 0.2; u ./= sum(u .* w)
        Q = [u[i] * u[j] for i in 1:K, j in 1:K]
        r, s, ws = rho(w, Q); s < 1e-4 && continue
        e = 2r - 1; g = sum(w .* abs.(u .- 1)) / 2
        n1 += 1; w1 = max(w1, g - e); g > e + 1e-7 && (v1 += 1)
    end
    println("(T-r1)  instancias=", n1, " violaciones=", v1, "  max(E|u-1|/2 - eps)=", w1)
    ne = 0; ve = 0; we = -Inf; vd = 0; nres = 0
    for rep in 1:1500
        k = rand(rng, 1:3); w, Q, tipo, T, p = doble(rng, k)
        rc, s, _ = rho(w, Q); abs(s - 1) > 1e-9 && continue
        # (T-dob)
        K = 2k; ws = WS(K); prep!(ws, w, K)
        g = [sum(Q[i, j] * w[j] for j in 1:k) for i in 1:k]; tp = T * p
        abs((maximum(g) - minimum(g)) - (maximum(tp) - minimum(tp)) / 2) > 1e-9 && (vd += 1)
        a = 0.02 + 0.45 * rand(rng); w2, Q2, _ = ext(w, Q, tipo, a)
        r2, s2, _ = rho(w2, Q2)
        ne += 1; rc < 0.5 + 1e-7 && (nres += 1)
        we = max(we, r2 - (a + (1 - 2a) * rc)); (r2 > a + (1 - 2a) * rc + 1e-7 || r2 < 0.5 - 1e-7 || abs(s2 - 1) > 1e-9) && (ve += 1)
    end
    println("(T-ext) instancias=", ne, " (nucleos con rho*=1/2: ", nres, ") violaciones=", ve, "  max(rho*(Ext) - a - (1-2a) rho*(C))=", we)
    println("(T-dob) violaciones=", vd)
end
main()
