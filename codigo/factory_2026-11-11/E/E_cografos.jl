# Frente E, factory 2026-11-11. Censo exacto del halving en COGRAFOS (no etiquetados).
# h(H) = max |S| con spread(H[S]) <= floor(spread(H)/2); F(H) = max inducido regular.
# Uso: julia E_cografos.jl NMAX
# Generación: D(n) = uniones disjuntas de >=2 cografos conexos; C(n) = complementos de D(n).
const NMAX = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 10

# grafo = Vector{UInt32} de máscaras de adyacencia
function dunion(gs)
    adj = UInt32[]; off = 0
    for g in gs
        for a in g; push!(adj, a << off); end
        off += length(g)
    end
    adj
end
function compl(g)
    n = length(g); full = (UInt32(1) << n) - UInt32(1)
    [(~g[i]) & full & ~(UInt32(1) << (i-1)) for i in 1:n]
end

# multiconjuntos de conexos (por orden no creciente de tamaño, índice no creciente dentro de tamaño)
function gen(nmax)
    C = Dict{Int,Vector{Vector{UInt32}}}(); D = Dict{Int,Vector{Vector{UInt32}}}()
    C[1] = [UInt32[0]]; D[1] = Vector{UInt32}[]
    for n in 2:nmax
        res = Vector{Vector{UInt32}}()
        # partes: lista de (tam, idx) no creciente lexicográficamente
        function rec(rem, maxsz, maxidx, parts)
            if rem == 0
                if length(parts) >= 2
                    push!(res, dunion([C[s][i] for (s,i) in parts]))
                end
                return
            end
            for s in min(rem, maxsz):-1:1
                s == n && continue
                top = (s == maxsz) ? min(maxidx, length(C[s])) : length(C[s])
                for i in top:-1:1
                    push!(parts, (s,i)); rec(rem - s, s, i, parts); pop!(parts)
                end
            end
        end
        rec(n, n-1, typemax(Int), Tuple{Int,Int}[])
        D[n] = res
        C[n] = [compl(g) for g in res]
    end
    C, D
end

function analiza(g)
    n = length(g)
    deg = [count_ones(a) for a in g]
    s = maximum(deg) - minimum(deg)
    D = s ÷ 2
    h = 0; F = 0; hS = UInt32(0)
    full = (UInt32(1) << n) - UInt32(1)
    for S in UInt32(1):full
        k = count_ones(S)
        (k <= h && k <= F) && continue
        lo = n; hi = 0
        T = S
        while T != 0
            v = trailing_zeros(T) + 1; T &= T - UInt32(1)
            d = count_ones(g[v] & S)
            d < lo && (lo = d); d > hi && (hi = d)
            hi - lo > D && break
        end
        sp = hi - lo
        if sp <= D && k > h; h = k; hS = S; end
        if sp == 0 && k > F; F = k; end
    end
    s, h, F, hS
end

function main()
    C, D = gen(NMAX)
    println("n  #cografos  min h/n (s>=2)  [h n s F] testigo | min h/n (s>=4) | min h/n (s>=n/4)")
    for n in 2:NMAX
        gs = vcat(C[n], D[n])
        best = (2.0, 0, 0, 0, UInt32[]); best4 = (2.0,0,0,0,UInt32[]); bestL = (2.0,0,0,0,UInt32[])
        cnt = Dict{Int,Tuple{Float64,Int}}()
        for g in gs
            s, h, F, _ = analiza(g)
            s < 2 && continue
            r = h / n
            r < best[1] && (best = (r, h, s, F, g))
            (s >= 4 && r < best4[1]) && (best4 = (r, h, s, F, g))
            (4s >= n && r < bestL[1]) && (bestL = (r, h, s, F, g))
            old = get(cnt, s, (2.0, 0))
            cnt[s] = (min(old[1], r), old[2] + 1)
        end
        println("$n  $(length(gs))  $(round(best[1],digits=4)) [h=$(best[2]) s=$(best[3]) F=$(best[4])] adj=$(Int.(best[5])) | s>=4: $(round(best4[1],digits=4)) [h=$(best4[2]) s=$(best4[3]) F=$(best4[4])] adj=$(Int.(best4[5])) | s>=n/4: $(round(bestL[1],digits=4)) [h=$(bestL[2]) s=$(bestL[3])]")
        println("    por spread: ", join(["s=$s:$(round(cnt[s][1],digits=3))($(cnt[s][2]))" for s in sort(collect(keys(cnt)))], " "))
        flush(stdout)
    end
end
main()
