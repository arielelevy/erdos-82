# Frente B (factory 2026-11-11) -- censo exhaustivo etiquetado, n chico.
# Por grafo: perfil F_d (maximo inducido d-regular, d=0..n-1), F=max_d F_d, spread,
# halving optimo h = max|S| con spread(H[S]) <= floor(spread/2).
# Salidas:
#  (T2) f(n); retencion minima entre TODOS los hosts de spread>1, entre los F-minimizadores
#       (F=f(n)) y entre los casi-minimizadores (F<=f(n)+1).
#  (T1) conjunto de perfiles distintos; para k=2,3(,4): min sobre k-uplas de
#       F(G_1 u ... u G_k)/min_i F(G_i) con F(union disjunta)=max_d sum_i F_d(G_i),
#       global y restringido a perfiles de casi-minimizadores.
# Uso: julia B_censo_perfiles.jl n

function main()
    n = parse(Int, ARGS[1])
    pairs = [(i, j) for i in 1:n for j in i+1:n]
    ne = length(pairs)
    nsub = (1 << n) - 1
    prof = zeros(Int, n)
    adj = zeros(Int, n)
    profiles = Dict{Vector{Int},Int}()          # perfil => F
    retmin = Dict{Int,Tuple{Int,Int}}()         # F => (h, n) minimo de h entre spread>1
    cntF = Dict{Int,Int}()
    for g in 0:(1<<ne)-1
        fill!(adj, 0)
        for (k, (i, j)) in enumerate(pairs)
            if (g >> (k - 1)) & 1 == 1
                adj[i] |= 1 << (j - 1); adj[j] |= 1 << (i - 1)
            end
        end
        s = maximum(count_ones, adj) - minimum(count_ones, adj)
        D = s ÷ 2
        fill!(prof, 0)
        h = 0
        for S in 1:nsub
            lo = 99; hi = -1; T = S
            while T != 0
                v = trailing_zeros(T) + 1; T &= T - 1
                d = count_ones(adj[v] & S)
                d < lo && (lo = d); d > hi && (hi = d)
            end
            sz = count_ones(S)
            if lo == hi && sz > prof[lo+1]
                prof[lo+1] = sz
            end
            if hi - lo <= D && sz > h
                h = sz
            end
        end
        F = maximum(prof)
        cntF[F] = get(cntF, F, 0) + 1
        haskey(profiles, prof) || (profiles[copy(prof)] = F)
        if s > 1
            cur = get(retmin, F, (n + 1, n))
            h < cur[1] && (retmin[F] = (h, n))
        end
    end
    f = minimum(keys(cntF))
    println("n=$n  f(n)=$f  grafos etiquetados por F: ", sort(collect(cntF)))
    println("  retencion minima (halving optimo exacto, hosts spread>1), por valor de F:")
    for F in sort(collect(keys(retmin)))
        println("    F=$F: h_min=$(retmin[F][1])/$n = $(round(retmin[F][1]/n, digits=4))")
    end
    P = collect(keys(profiles)); FP = [profiles[p] for p in P]
    println("  perfiles distintos: $(length(P))")
    function minratio(idx, k)
        best = Inf; arg = nothing
        m = length(idx)
        function rec(depth, start, acc, minF, chosen)
            if depth > k
                val = maximum(acc) / minF
                if val < best
                    best = val; arg = copy(chosen)
                end
                return
            end
            for a in start:m
                p = P[idx[a]]
                push!(chosen, idx[a])
                rec(depth + 1, a, acc .+ p, min(minF, FP[idx[a]]), chosen)
                pop!(chosen)
            end
        end
        rec(1, 1, zeros(Int, n), typemax(Int), Int[])
        return best, arg
    end
    all = collect(1:length(P))
    near = [i for i in all if FP[i] <= f + 1]
    for (name, idx) in (("todos", all), ("F<=f+1", near))
        for k in 2:4
            length(idx)^k > 3 * 10^8 && continue
            b, arg = minratio(idx, k)
            println("  [$name, $(length(idx)) perfiles] k=$k: min F(union)/min_i F = $(round(b, digits=4))  testigo perfiles=", [P[i] for i in arg])
        end
    end
end
main()
