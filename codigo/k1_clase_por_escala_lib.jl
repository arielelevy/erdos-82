using LinearAlgebra, Random, Statistics, Printf
BLAS.set_num_threads(8)

const B0 = 0.20

function host_perfil(m, seed, eta)
    rng = MersenneTwister(seed)
    f = [0.5 + eta*(2*(i-1)/(m-1) - 1) for i in 1:m]; fb = sum(f)/m
    A = zeros(Int8, m, m)
    for u in 1:m, v in (u+1):m
        p = clamp(f[u]*f[v]/fb, 0.0, 1.0)
        e = rand(rng) < p ? Int8(1) : Int8(0); A[u,v]=e; A[v,u]=e
    end
    A
end
function host_bloques(m, seed)
    rng = MersenneTwister(seed); A = zeros(Int8, m, m)
    for u in 1:m, v in (u+1):m
        pu_ = u <= m÷2 ? 0.50 : 0.544; pv_ = v <= m÷2 ? 0.50 : 0.544
        e = rand(rng) < (pu_+pv_)/2 ? Int8(1) : Int8(0); A[u,v]=e; A[v,u]=e
    end
    A
end

"""B_spec del re-centrado por pares ESTIMADO (f_u = grado/m, q_uv = f_u f_v / fbar), y el numero de
autovalores con lambda^2 > m^{1+b0}."""
function bspec_est(A)
    m = size(A,1)
    deg = vec(sum(Int.(A), dims=1)); f = deg ./ m; fb = sum(f)/m
    X = zeros(Float64, m, m)
    @inbounds for u in 1:m, v in 1:m
        u == v && continue
        c = clamp(f[u]*f[v]/fb, 1e-6, 1-1e-6)
        X[u,v] = (Float64(A[u,v]) - c)/sqrt(c*(1-c))
    end
    ev = eigvals(Symmetric((X + X')/2))
    lam2 = ev.^2
    (maximum(lam2)/m, count(>(m^(1+B0)), lam2))
end
function bspec_signos(A)
    m = size(A,1)
    X = 2.0 .* Float64.(A) .- 1.0; for i in 1:m; X[i,i] = 0.0; end
    maximum(abs.(eigvals(Symmetric(X))))^2/m
end

"""El par mas casi-gemelo (max acuerdo) y su lado comun mayor (both-red o both-blue)."""
function lado_comun(A)
    m = size(A,1)
    Ai = Int.(A)
    G = Ai * Ai                       # both-red
    deg = vec(sum(Ai, dims=1))
    best = (-1, 0, 0)
    for u in 1:m, v in (u+1):m
        # acuerdo = m - dist. Hamming de las filas (los indices u,v aportan O(1))
        acuerdo = m - (deg[u] + deg[v] - 2*G[u,v])
        if acuerdo > best[1]; best = (acuerdo, u, v); end
    end
    _, u, v = best
    red = [w for w in 1:m if w != u && w != v && Ai[u,w] == 1 && Ai[v,w] == 1]
    blue = [w for w in 1:m if w != u && w != v && Ai[u,w] == 0 && Ai[v,w] == 0]
    T = length(red) >= length(blue) ? red : blue
    (u, v, best[1]/(m-2), length(red) >= length(blue) ? "red" : "blue", T)
end

