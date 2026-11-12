# Frente B2. Adversario de A1 (COLAPSO) en grafones escalonados de K partes con densidades en [0,1].
# Minimiza  J = (rho* - 1/2) + LAM * max(0, c - chi_{1/2-eta})      (rho*, chi exactos: B2_lib.jl)
#   modo frontera: lo de arriba.
#   modo sinchi (control de poder 1): J = rho* - 1/2 (debe reencontrar los resistentes, rho* -> 1/2).
#   modo sinrho (control de poder 2): J = -chi (debe encontrar no-colapso).
# Busqueda: (1+1)-ES, paso adaptativo, mutaciones densas/ralas, reinicios; arranque rand o seed
# (seed = resistente de dos mitades refinado en K partes y perturbado). Un hilo = una cadena de reinicios.
# Uso: julia -t 4 B2_adv.jl K c eta TMAX SEED modo arranque [LAM]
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

# devuelve (J, rho, chi, s); J = Inf si no mejora a Jpar (corte temprano) o si es degenerado
function evalua!(ws, w, Q, th, K, cc, eta, lam, modo, Jpar)
    unpack!(w, Q, th, K)
    s = spread(w, Q, K)
    s < SMIN && return (Inf, NaN, NaN, s)
    prep!(ws, w, K)
    if modo == :sinrho
        ch = chi!(ws, w, Q, K, s, 0.5 - eta; cut = -Jpar)
        return (ch <= -Jpar ? Inf : -ch, NaN, ch, s)
    end
    r = rho_star!(ws, w, Q, K, s; cutoff = 0.5 + Jpar)
    r - 0.5 >= Jpar && return (Inf, r, NaN, s)
    modo == :sinchi && return (r - 0.5, r, NaN, s)
    cut = cc - (Jpar - (r - 0.5)) / lam
    ch = chi!(ws, w, Q, K, s, 0.5 - eta; cut = cut)
    J = (r - 0.5) + lam * max(0.0, cc - ch)
    J >= Jpar && return (Inf, r, ch, s)
    (J, r, ch, s)
end

function arranque!(th, rng, K, arr)
    n = length(th)
    if arr == :rand
        for i in 1:K; th[i] = 0.2 + rand(rng); end
        for p in K + 1:n; th[p] = rand(rng); end
    else
        kh = K ÷ 2; a = 0.1 + 0.4 * rand(rng); sg = rand(rng, [0.01, 0.03, 0.1, 0.2])
        for i in 1:K; th[i] = 0.2 + rand(rng); end
        sh = sum(th[1:kh]); sl = sum(th[kh + 1:K])
        for i in 1:kh; th[i] *= 0.5 / sh; end
        for i in kh + 1:K; th[i] *= 0.5 / sl; end
        p = K
        for i in 1:K, j in i:K
            p += 1
            base = (i <= kh && j <= kh) ? 0.5 + a : (i > kh && j > kh) ? 0.5 - a : 0.5
            th[p] = clamp(base + sg * randn(rng), 0.0, 1.0)
        end
    end
end

function jline(K, cc, eta, modo, arr, seed, t, nev, run, v, w, Q)
    @sprintf("{\"K\": %d, \"c\": %.4f, \"eta\": %.4f, \"modo\": \"%s\", \"arr\": \"%s\", \"seed\": %d, \"t\": %d, \"nev\": %d, \"run\": %d, \"J\": %.9f, \"rho\": %.9f, \"chi\": %.9f, \"s\": %.6f, \"w\": [%s], \"Q\": [%s]}",
        K, cc, eta, modo, arr, seed, round(Int, t), nev, run, v[1], v[2], isnan(v[3]) ? -1.0 : v[3], v[4],
        join((@sprintf("%.12f", x) for x in w), ", "),
        join(("[" * join((@sprintf("%.12f", Q[i, j]) for j in 1:K), ", ") * "]" for i in 1:K), ", "))
end

function cadena(tid, K, cc, eta, TMAX, seed, modo, arr, lam, lk, gbest, t0)
    rng = MersenneTwister(seed * 1000 + tid)
    n = K + K * (K + 1) ÷ 2
    ws = WS(K); w = zeros(K); Q = zeros(K, K)
    th = zeros(n); th2 = zeros(n); nev = 0; nrun = 0
    while time() - t0 < TMAX
        arranque!(th, rng, K, arr)
        v = evalua!(ws, w, Q, th, K, cc, eta, lam, modo, Inf); nev += 1
        isinf(v[1]) && continue
        nrun += 1; sg = 0.1; fails = 0
        while time() - t0 < TMAX && sg > 1e-6 && fails < 600
            tipo = rand(rng, 1:3)
            for p in 1:n
                d = sg * randn(rng)
                if tipo == 2; d *= (rand(rng) < 3.0 / n); elseif tipo == 3; d *= (rand(rng) < 0.3); end
                if p <= K; th2[p] = abs(th[p] + 0.5 * d); else; th2[p] = clamp(th[p] + d, 0.0, 1.0); end
            end
            v2 = evalua!(ws, w, Q, th2, K, cc, eta, lam, modo, v[1] - 1e-10); nev += 1
            if isfinite(v2[1])
                th, th2 = th2, th; v = v2; sg = min(sg * 1.5, 0.3); fails = 0
            else
                sg *= 0.98; fails += 1
            end
        end
        lock(lk) do
            if v[1] < gbest[] - 1e-9
                gbest[] = v[1]
                unpack!(w, Q, th, K); prep!(ws, w, K); s = spread(w, Q, K)
                r = rho_star!(ws, w, Q, K, s); ch = chi!(ws, w, Q, K, s, 0.5 - eta)
                println(jline(K, cc, eta, modo, arr, seed, time() - t0, nev, nrun, (v[1], r, ch, s), w, Q)); flush(stdout)
            end
        end
    end
    (nev, nrun)
end

function main()
    K = parse(Int, ARGS[1]); cc = parse(Float64, ARGS[2]); eta = parse(Float64, ARGS[3]); TMAX = parse(Float64, ARGS[4])
    seed = parse(Int, ARGS[5]); modo = Symbol(ARGS[6]); arr = Symbol(ARGS[7]); lam = length(ARGS) >= 8 ? parse(Float64, ARGS[8]) : 3.0
    lk = ReentrantLock(); gbest = Ref(Inf); t0 = time()
    nt = Threads.nthreads()
    res = Vector{Any}(undef, nt)
    Threads.@threads for tid in 1:nt
        res[tid] = cadena(tid, K, cc, eta, TMAX, seed, modo, arr, lam, lk, gbest, t0)
    end
    @printf("{\"FINAL\": true, \"K\": %d, \"c\": %.4f, \"eta\": %.4f, \"modo\": \"%s\", \"arr\": \"%s\", \"seed\": %d, \"hilos\": %d, \"nev\": %d, \"runs\": %d, \"J\": %.9f}\n",
        K, cc, eta, modo, arr, seed, nt, sum(r[1] for r in res), sum(r[2] for r in res), gbest[])
end
main()
