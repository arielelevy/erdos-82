# Frente G1. (1) Cuantifica la falla del paso "F(T+x) <= F(T)+1" de T3 de C2.
#            (2) Verifica el lema de reparacion (G1): todo T con spr <= 1 y orden M tiene un
#                inducido regular de orden >= M/4 o un inducido de spread EXACTAMENTE 2 de
#                orden >= M/2 + 1, por el procedimiento: pasar al complemento si d > (M-2)/2,
#                tomar u de grado minimo y borrar sus vecinos de a uno.
include(joinpath(@__DIR__, "g1_common.jl"))

function Freg(adj::Vector{UInt64}, M::Int, alive::UInt64)
    best = 0
    S = alive
    # recorre los subconjuntos no vacios de alive
    while true
        sz = count_ones(S)
        if sz > best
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
        S = (S - UInt64(1)) & alive
        S == 0 && break
    end
    return best
end

function spr_alive(adj::Vector{UInt64}, alive::UInt64)
    mn = 64
    mx = -1
    T = alive
    while T != 0
        v = trailing_zeros(T)
        T &= T - UInt64(1)
        d = count_ones(adj[v+1] & alive)
        mn = min(mn, d)
        mx = max(mx, d)
    end
    return mx - mn, mn, mx
end

function part1()
    println("== (1) paso de C2: F(T+x) <= F(T)+1 ==")
    for M in 3:7
        ne = M * (M - 1) ÷ 2
        full = (UInt64(1) << M) - UInt64(1)
        nT = 0
        nTbad_all = 0       # terminales donde NINGUN X admisible cumple F(T+x) <= F(T)+1
        nTbad_some = 0
        maxgap = 0
        ex = nothing
        for em in 0:(1<<ne)-1
            g = graph_from_mask(M, em)
            ds = [count_ones(x) for x in g]
            d = minimum(ds)
            maximum(ds) - d == 1 || continue
            nT += 1
            lowm = UInt64(0)
            for v in 0:M-1
                if ds[v+1] == d
                    lowm |= UInt64(1) << v
                end
            end
            highm = full & ~lowm
            FT = Freg(g, M, full)
            anygood = false
            anybad = false
            for X in UInt64(1):full
                count_ones(X) == d + 1 || continue
                ((X & highm) != 0 && (lowm & ~X) != 0) || continue
                adj = copy(g)
                push!(adj, X)
                for v in 0:M-1
                    if (X >> v) & 1 == 1
                        adj[v+1] |= UInt64(1) << M
                    end
                end
                gap = Freg(adj, M + 1, (UInt64(1) << (M + 1)) - UInt64(1)) - FT
                if gap <= 1
                    anygood = true
                else
                    anybad = true
                    if gap > maxgap
                        maxgap = gap
                        ex = (em, X, FT, FT + gap)
                    end
                end
            end
            if !anygood
                nTbad_all += 1
            end
            if anybad
                nTbad_some += 1
            end
        end
        println("M=", M, " terminales=", nT, " con algun X que viola=", nTbad_some,
            " con TODO X admisible violando=", nTbad_all, " max F(T+x)-F(T)=", maxgap,
            " ejemplo (mascara aristas T, X, F(T), F(T+x))=", ex)
        flush(stdout)
    end
end

function part2()
    println("== (2) lema de reparacion por borrado ==")
    for M in 2:7
        ne = M * (M - 1) ÷ 2
        full = (UInt64(1) << M) - UInt64(1)
        nT = 0
        runs = 0
        outA = 0
        outB = 0
        v_step = 0
        v_sizeA = 0
        v_B = 0
        v_univ = 0
        for em in 0:(1<<ne)-1
            g0 = graph_from_mask(M, em)
            ds0 = [count_ones(x) for x in g0]
            maximum(ds0) - minimum(ds0) <= 1 || continue
            nT += 1
            g = g0
            if 2 * minimum(ds0) > M - 2
                g = complement_graph(g0, M)
            end
            ds = [count_ones(x) for x in g]
            d = minimum(ds)
            @assert 2d <= M - 2 || maximum(ds) == d   # regular: puede no bajar
            if maximum(ds) == d
                continue                              # regular: caso trivial (orden M)
            end
            # enunciado universal, independiente del procedimiento
            b = curve(g0, M)
            if !(b[1] * 4 >= M || (M >= 3 && b[3] * 2 >= M + 2))
                v_univ += 1
            end
            for u in 0:M-1
                ds[u+1] == d || continue
                nb = [w for w in 0:M-1 if (g[u+1] >> w) & 1 == 1]
                for ord in (nb, reverse(nb))
                    runs += 1
                    alive = full
                    sprev, _, _ = spr_alive(g, alive)
                    hit = false
                    for w in ord
                        alive &= ~(UInt64(1) << w)
                        s, _, _ = spr_alive(g, alive)
                        if s > sprev + 1
                            v_step += 1
                        end
                        sprev = s
                        if s == 2
                            hit = true
                            outA += 1
                            if 2 * count_ones(alive) < M + 2
                                v_sizeA += 1
                            end
                            break
                        elseif s > 2
                            v_step += 1
                        end
                    end
                    if !hit
                        outB += 1
                        s, mn, mx = spr_alive(g, alive)
                        Fa = Freg(g, M, alive)
                        if !(mx <= 1 && 2 * Fa >= count_ones(alive) && 4 * Fa >= M)
                            v_B += 1
                        end
                    end
                end
            end
        end
        println("M=", M, " T con spr<=1: ", nT, " corridas=", runs, " salida spread2=", outA,
            " salida regular=", outB, " | viol: salto>1 ", v_step, ", orden<M/2+1 ", v_sizeA,
            ", rama regular ", v_B, ", enunciado universal ", v_univ)
        flush(stdout)
    end
end

part1()
part2()
