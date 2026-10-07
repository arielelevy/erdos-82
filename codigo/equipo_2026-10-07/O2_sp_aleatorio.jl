# O2_sp_aleatorio.jl — PIDO de O1 (21:15): U = n puntos al azar de Sp(2r,2) (N = 4^r - 1 puntos),
# T esperado ~ n^3/(6N). Mide T0, T1, F exacto, alpha, omega, R = 6(T0+T1)/(nF^2), perfil C3(h) h<=4,
# y el estadistico ANCLADO de COORD 21:30: S = sum_u (d_u - dbar)(M_u - Mbar), M_u = sum_v |r_u xor r_v|.
# O2 (Claude Opus 5.5), sin gate. uso: julia O2_sp_aleatorio.jl n r reps seed
include("O2_xor.jl")

simp(u, v, r) = (m = (1 << r) - 1; isodd(count_ones(((u & m) & (v >> r)) ⊻ ((u >> r) & (v & m)))))
function sp_sub(n, r, rng)
    N = (1 << (2r)) - 1
    pts = randperm(rng, N)[1:n]
    g = Grafo(n, zeros(W, n))
    for a in 1:n, b in a+1:n
        simp(pts[a], pts[b], r) && flip!(g, a, b)
    end
    g
end
function anclado(g)
    n = g.n; d = [pc(g.adj[u]) for u in 1:n]
    M = [sum(pc(g.adj[u] ⊻ g.adj[v]) for v in 1:n) for u in 1:n]
    db = sum(d) / n; Mb = sum(M) / n
    sum((d[u] - db) * (M[u] - Mb) for u in 1:n), maximum(d) - minimum(d)
end

function main(n, r, reps, seed)
    rng = MersenneTwister(seed)
    for k in 1:reps
        g = sp_sub(n, r, rng)
        T0, T1 = ternas(g); t = @elapsed (F, _, dF) = Fexacto(g)
        a = alpha(g); w = alpha(complemento(g)); P = perfil(g); S, spr = anclado(g)
        R = 6(T0 + T1) / (n * F^2)
        println("{\"n\":$n,\"r\":$r,\"N\":$((1<<(2r))-1),\"rep\":$k,\"seed\":$seed,\"T0\":$T0,\"T1\":$T1,\"Tpred\":$(round(n^3/(6*((1<<(2r))-1)),digits=1)),\"F\":$F,\"dF\":$dF,\"alpha\":$a,\"omega\":$w,\"R\":$(round(R,digits=4)),\"C3_0a4\":$([C3(P,h) for h in 0:4]),\"S\":$(round(S,digits=1)),\"spread\":$spr,\"tF\":$(round(t,digits=2))}")
        flush(stdout)
    end
end
main(parse.(Int, ARGS)...)
