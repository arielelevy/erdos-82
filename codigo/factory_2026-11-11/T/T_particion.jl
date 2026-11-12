# Frente T -- control "tipo Lovasz" exhaustivo: todo grafo de spread exactamente 2 de orden n <= NMAX
# admite una particion V = S1 ⊔ S2 con spread(H[S1]) <= 1 y spread(H[S2]) <= 1 ?  (implica h1 >= n/2)
#   julia -t 8 T_particion.jl NMAX
# Reporta por n: grafos, cuantos SIN particion, y el minimo sobre grafos de  max_{particiones validas} min(|S1|,|S2|).
include(joinpath(@__DIR__, "T_exh.jl"))   # generador spread2_keys (su main no corre: guarda PROGRAM_FILE)

function spr_le1(adj::Vector{UInt32}, T::UInt32)
    l = 1000; u = -1; a = T
    @inbounds while a != 0
        v = trailing_zeros(a) + 1; a &= a - UInt32(1)
        d = count_ones(adj[v] & T); d < l && (l = d); d > u && (u = d)
        u - l > 1 && return false
    end
    return true
end

function chunk(s2, c, nch, n)
    adj = zeros(UInt32, 16); full = UInt32((1 << n) - 1)
    nopart = 0; minbal = 99; ex = UInt64(0)
    for idx in c:nch:length(s2)
        key_to_adj!(adj, s2[idx], n)
        found = false; bal = -1
        for mask in UInt32(0):UInt32((1 << (n - 1)) - 1)
            b = min(count_ones(mask), n - count_ones(mask))
            b <= bal && continue
            if spr_le1(adj, mask) && spr_le1(adj, full & ~mask)
                found = true; bal = b
            end
        end
        if !found
            nopart += 1; ex = s2[idx]
        else
            minbal = min(minbal, bal)
        end
    end
    return nopart, minbal, ex
end

function main()
    nmax = parse(Int, ARGS[1]); nth = Threads.nthreads()
    keys = UInt64[0]
    for n in 2:nmax
        s2 = spread2_keys(keys, n, 8 * nth)
        n <= 10 && n < nmax && (keys = extend_level(keys, n, 4 * nth))
        n < 4 && continue
        nch = 8 * nth
        res = Vector{Tuple{Int,Int,UInt64}}(undef, nch)
        Threads.@threads for c in 1:nch
            res[c] = chunk(s2, c, nch, n)
        end
        np = sum(r[1] for r in res); mb = minimum(r[2] for r in res)
        println("PARTICION n=", n, " grafos=", length(s2), " sin_particion=", np, " min_sobre_grafos del mejor balance min(|S1|,|S2|)=", mb, "  (n/2=", n / 2, ")")
        flush(stdout)
    end
end
if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
