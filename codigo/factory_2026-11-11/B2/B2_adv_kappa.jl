# Frente B2. Adversario del perfil de Psi en grafones escalonados de K partes (densidades en [0,1]):
#   MAXIMIZA  kappa*(mu0) = min{ ventana(x) / (s * masa(x)) : masa(x) >= mu0 }.
# kappa*(mu0) >= 1/(1+eps) implica: resiste el halving a nivel eps (si mu0 <= (1+eps)/2) y ningun inducido de masa
# rho >= mu0 tiene spread relativo theta < rho/(1+eps), o sea ningun paso (rho, theta) mejor que el submuestreo uniforme.
# A1 y sus versiones debiles (masa >= c0) predicen kappa*(mu0) acotado lejos de 1 para mu0 <= 1/2 - C eps.
# Busqueda (1+1)-ES; la aceptacion es una decision exacta (no existe x con razon <= kappa_padre), el valor por biseccion.
# Arranque: rand (uniforme), anclas (iterado de la extension por anclas con masas de ancla aleatorias, partes gemelas
# para completar K, llevado a [0,1] y con ruido) o mix: control de poder contra los testigos conocidos.
# Uso: julia -t 4 B2_adv_kappa.jl K mu0 TMAX SEED [rand|anclas|mix]
include(joinpath(@__DIR__, "B2_lib.jl"))
const SMIN = 0.02

function unpack!(w, Q, th, K)
    sw = 0.0
    @inbounds for i in 1:K; w[i] = abs(th[i]) + 1e-12; sw += w[i]; end
    @inbounds for i in 1:K; w[i] /= sw; end
    p = K
    @inbounds for i in 1:K, j in i:K
        p += 1; v = clamp(th[p], 0.0, 1.0); Q[i, j] = v; Q[j, i] = v
    end
end

function jline(K, mu0, seed, t, nev, run, kap, rho, s, w, Q)
    @sprintf("{\"K\": %d, \"mu0\": %.4f, \"seed\": %d, \"t\": %d, \"nev\": %d, \"run\": %d, \"kappa\": %.9f, \"rho\": %.9f, \"s\": %.6f, \"w\": [%s], \"Q\": [%s]}",
        K, mu0, seed, round(Int, t), nev, run, kap, rho, s,
        join((@sprintf("%.12f", x) for x in w), ", "),
        join(("[" * join((@sprintf("%.12f", Q[i, j]) for j in 1:K), ", ") * "]" for i in 1:K), ", "))
end

function arr_anclas!(th, rng, K)
    w = [0.5, 0.5]; Q = [-1.0 0.0; 0.0 1.0]; tipo = [-1, 1]
    nit = rand(rng, 1:max(1, (K - 2) ÷ 2))
    for _ in 1:nit
        a = 0.03 + 0.3 * rand(rng); k = length(w); phi = (1 + 2a) / (1 - 2a)
        Q2 = zeros(k + 2, k + 2); Q2[1:k, 1:k] .= phi .* Q
        for i in 1:k
            Q2[k + 2, i] = Q2[i, k + 2] = tipo[i] == -1 ? 1.0 : 0.0
            Q2[k + 1, i] = Q2[i, k + 1] = tipo[i] == -1 ? 0.0 : -1.0
        end
        Q2[k + 1, k + 1] = -1.0; Q2[k + 2, k + 2] = 1.0
        w = vcat(w .* (1 - 2a), [a, a]); tipo = vcat(tipo, [-1, 1]); Q = Q2
    end
    while length(w) < K          # parte gemela: divide la mayor en dos
        k = length(w); i = argmax(w); f = 0.3 + 0.4 * rand(rng)
        Q2 = zeros(k + 1, k + 1); Q2[1:k, 1:k] .= Q; Q2[k + 1, 1:k] .= Q[i, :]; Q2[1:k, k + 1] .= Q[:, i]; Q2[k + 1, k + 1] = Q[i, i]
        w = vcat(w, [w[i] * (1 - f)]); w[i] *= f; Q = Q2
    end
    mx = maximum(abs.(Q)); sg = rand(rng, [0.0, 0.002, 0.01, 0.03])
    for i in 1:K; th[i] = w[i]; end
    p = K
    for i in 1:K, j in i:K
        p += 1; th[p] = clamp(0.5 + Q[i, j] / (2mx) + sg * randn(rng), 0.0, 1.0)
    end
end

function cadena(tid, K, mu0, TMAX, seed, lk, gbest, t0, arr)
    rng = MersenneTwister(seed * 1000 + tid)
    n = K + K * (K + 1) ÷ 2
    ws = WS(K); w = zeros(K); Q = zeros(K, K)
    th = zeros(n); th2 = zeros(n); nev = 0; nrun = 0
    while time() - t0 < TMAX
        if arr == :anclas || (arr == :mix && rand(rng) < 0.5)
            arr_anclas!(th, rng, K)
        else
            for i in 1:K; th[i] = 1.0 + 0.5 * rand(rng); end
            for p in K + 1:n; th[p] = rand(rng); end
        end
        unpack!(w, Q, th, K); s = spread(w, Q, K); nev += 1
        s < SMIN && continue
        prep!(ws, w, K); kap = kappa_star!(ws, w, Q, K, s, mu0)
        kap <= 1e-6 && continue
        nrun += 1; sg = 0.1; fails = 0; f = 0
        while time() - t0 < TMAX && sg > 1e-6 && fails < 600
            tipo = rand(rng, 1:3)
            for p in 1:n
                d = sg * randn(rng)
                if tipo == 2; d *= (rand(rng) < 3.0 / n); elseif tipo == 3; d *= (rand(rng) < 0.3); end
                if p <= K; th2[p] = abs(th[p] + 0.5 * d); else; th2[p] = clamp(th[p] + d, 0.0, 1.0); end
            end
            unpack!(w, Q, th2, K); s = spread(w, Q, K); nev += 1
            ok = false
            if s >= SMIN
                prep!(ws, w, K)
                g = kappa_feasible!(ws, w, Q, K, s, mu0, kap + 1e-7; first = f)
                if g == 0
                    ok = true; kap = kappa_star!(ws, w, Q, K, s, mu0; lo = kap + 1e-7)
                else
                    f = g
                end
            end
            if ok
                th, th2 = th2, th; sg = min(sg * 1.5, 0.3); fails = 0
            else
                sg *= 0.98; fails += 1
            end
        end
        lock(lk) do
            if kap > gbest[] + 1e-7
                gbest[] = kap
                unpack!(w, Q, th, K); prep!(ws, w, K); s = spread(w, Q, K)
                println(jline(K, mu0, seed, time() - t0, nev, nrun, kap, rho_star!(ws, w, Q, K, s), s, w, Q)); flush(stdout)
            end
        end
    end
    (nev, nrun)
end

function main()
    K = parse(Int, ARGS[1]); mu0 = parse(Float64, ARGS[2]); TMAX = parse(Float64, ARGS[3]); seed = parse(Int, ARGS[4]); arr = length(ARGS) >= 5 ? Symbol(ARGS[5]) : :rand
    lk = ReentrantLock(); gbest = Ref(-Inf); t0 = time(); nt = Threads.nthreads()
    res = Vector{Any}(undef, nt)
    Threads.@threads for tid in 1:nt
        res[tid] = cadena(tid, K, mu0, TMAX, seed, lk, gbest, t0, arr)
    end
    @printf("{\"FINAL\": true, \"K\": %d, \"mu0\": %.4f, \"seed\": %d, \"hilos\": %d, \"nev\": %d, \"runs\": %d, \"kappa\": %.9f}\n",
        K, mu0, seed, nt, sum(r[1] for r in res), sum(r[2] for r in res), gbest[])
end
main()
