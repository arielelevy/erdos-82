# Frente G1. El host "terminal mas un vertice" de T3 de C2.
# Para TODO grafo etiquetado T de orden M (3..7) con spread exactamente 1 (grados d, d+1)
# y TODO conjunto X de vecinos de x permitido por la receta (|X| = d+1, contiene un vertice
# de grado d+1, omite uno de grado d), se chequea:
#   (1) la receta es posible (d+1 <= M-1 y existe X)
#   (2) spr(T + x) == 2 exactamente
#   (3) F(T + x) <= F(T) + 1
#   (4) todo inducido de T+x con spread < 1 es regular (trivial por enteros; se cuenta h_0 = F)
# Controles (deben fallar a veces): quitar la condicion "contiene uno de grado d+1" o
# "omite uno de grado d".
include(joinpath(@__DIR__, "g1_common.jl"))

function Freg(adj::Vector{UInt64}, M::Int)
    best = 0
    for S in UInt64(1):(UInt64(1)<<M)-UInt64(1)
        sz = count_ones(S)
        sz <= best && continue
        T = S
        v0 = trailing_zeros(T)
        d0 = count_ones(adj[v0+1] & S)
        ok = true
        T &= T - UInt64(1)
        while T != 0
            v = trailing_zeros(T)
            T &= T - UInt64(1)
            if count_ones(adj[v+1] & S) != d0
                ok = false
                break
            end
        end
        if ok
            best = sz
        end
    end
    return best
end

function main()
    for M in 3:7
        ne = M * (M - 1) ÷ 2
        nT = 0
        nX = 0
        v_pos = 0
        v_spr = 0
        v_F = 0
        c1_tot = 0
        c1_bad = 0
        c2_tot = 0
        c2_bad = 0
        for em in 0:(1<<ne)-1
            g = graph_from_mask(M, em)
            ds = [count_ones(x) for x in g]
            d = minimum(ds)
            maximum(ds) - d == 1 || continue
            nT += 1
            if d + 1 > M - 1
                v_pos += 1
                continue
            end
            lowm = UInt64(0)
            highm = UInt64(0)
            for v in 0:M-1
                if ds[v+1] == d
                    lowm |= UInt64(1) << v
                else
                    highm |= UInt64(1) << v
                end
            end
            FT = Freg(g, M)
            found = false
            for X in UInt64(1):(UInt64(1)<<M)-UInt64(1)
                count_ones(X) == d + 1 || continue
                hasHigh = (X & highm) != 0
                missLow = (lowm & ~X) != 0
                adj = copy(g)
                push!(adj, X)
                for v in 0:M-1
                    if (X >> v) & 1 == 1
                        adj[v+1] |= UInt64(1) << M
                    end
                end
                dd = [count_ones(a) for a in adj]
                sp = maximum(dd) - minimum(dd)
                if hasHigh && missLow
                    found = true
                    nX += 1
                    if sp != 2
                        v_spr += 1
                    end
                    if Freg(adj, M + 1) > FT + 1
                        v_F += 1
                    end
                elseif !hasHigh && missLow
                    c1_tot += 1
                    if sp != 2
                        c1_bad += 1
                    end
                elseif hasHigh && !missLow
                    c2_tot += 1
                    if sp != 2
                        c2_bad += 1
                    end
                end
            end
            if !found
                v_pos += 1
            end
        end
        println("M=", M, " terminales(spr=1)=", nT, " pares(T,X)=", nX,
            " receta_imposible=", v_pos, " spr!=2: ", v_spr, " F(T+x)>F(T)+1: ", v_F,
            " | control sin grado d+1 en X: spr!=2 en ", c1_bad, "/", c1_tot,
            " ; control sin omitir grado d: spr!=2 en ", c2_bad, "/", c2_tot)
        flush(stdout)
    end
end

main()
