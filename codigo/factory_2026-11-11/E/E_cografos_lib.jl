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

