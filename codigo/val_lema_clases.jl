# Verificacion con tolerancia 0 de la identidad del Lema 1 (clases de patron):
#     deg_S(v_i) = e_i + sum_c |T ∩ C_c| * c_i ,    e_i = #{j != i : v_i ~ v_j}
# Regla del repo: toda idea se testea con codigo antes de creerla.

include("R1_llt.jl")

function main11()
    r = RNG(UInt64(31337))
    fallas = 0
    casos = 0
    for m in (20, 28, 36), w in (1, 2, 3), y in (6, 9, 12)
        y <= w + 2 && continue
        adj = host("gnp", m, UInt64(hash((m, w, y)) | 1))
        for _ in 1:400
            S = Int[]
            while length(S) < y
                v = 1 + Int(nextu(r) % UInt64(m))
                v in S || push!(S, v)
            end
            vs = S[1:w]
            T = S[w+1:end]
            mask = UInt64(0)
            for v in S
                mask |= UInt64(1) << (v - 1)
            end
            izq = [count_ones(adj[v] & mask) for v in vs]
            der = zeros(Int, w)
            for i in 1:w, j in 1:w
                j == i && continue
                ((adj[vs[i]] >> (vs[j] - 1)) & 1) == 1 && (der[i] += 1)
            end
            cuenta = Dict{Int,Int}()
            for u in T
                c = 0
                for i in 1:w
                    c = (c << 1) | Int((adj[vs[i]] >> (u - 1)) & 1)
                end
                cuenta[c] = get(cuenta, c, 0) + 1
            end
            for (c, n) in cuenta, i in 1:w
                ((c >> (w - i)) & 1) == 1 && (der[i] += n)
            end
            casos += 1
            izq == der || (fallas += 1)
        end
    end
    println("Lema 1 (identidad de clases de patron): ", casos - fallas, "/", casos,
            fallas == 0 ? "   EXACTO, 0 fallas" : "   FALLA")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main11()
end
