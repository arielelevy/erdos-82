# Frente T (factory 2026-11-11) -- exhaustivo de grafos de spread EXACTAMENTE 2.
#   julia -t 8 T_exh.jl NMAX OUTDIR
# Para n = 4..NMAX: todas las clases de isomorfismo con Delta - delta = 2, con
#   F  = max orden de inducido regular,   h1 = max orden de inducido de spread <= 1   (barrido 2^n).
# Generacion: lista completa de orden n-1 (aumento por vertice de grado maximo, censo_lib.jl de D,
# validada contra A000088) y extension filtrada: el vertice nuevo es de grado maximo k y todos los
# grados quedan en [k-2, k] con minimo exactamente k-2. Para n <= 10 se compara el conteo contra el
# filtro directo de la lista completa de orden n (dos generadores).
# Salidas:  OUTDIR/exh_tabla_n{n}.csv   (dmin,F,h1,cuenta)
#           OUTDIR/exh_min_n{n}.csv     (por cada F: los grafos de h1 minimo, hasta 40)
include(joinpath(@__DIR__, "censo_lib.jl"))
const A000088 = [1, 2, 4, 11, 34, 156, 1044, 12346, 274668, 12005168]

# (F, h1) por barrido de subconjuntos
function f_h1(adj::Vector{UInt32}, n::Int, Fsub::Vector{UInt8})
    full = UInt32((1 << n) - 1)
    Fsub[1] = 0
    h1 = 0
    @inbounds for mask in UInt32(1):full
        lo = 99; hi = 0; best = 0
        a = mask
        while a != 0
            v = trailing_zeros(a) + 1
            a &= a - UInt32(1)
            d = count_ones(adj[v] & mask)
            lo = min(lo, d); hi = max(hi, d)
            f = Int(Fsub[(mask⊻(UInt32(1)<<(v-1)))+1])
            best = max(best, f)
        end
        s = hi - lo
        sz = count_ones(mask)
        Fsub[mask+1] = UInt8(s == 0 ? sz : best)
        if s <= 1 && sz > h1
            h1 = sz
        end
    end
    return Int(Fsub[full+1]), h1
end

function spread2_keys(keys_prev::Vector{UInt64}, n::Int, nch::Int)
    np = length(keys_prev)
    sets = [Set{UInt64}() for _ in 1:nch]
    Threads.@threads for c in 1:nch
        ws = CanonWS()
        adjp = zeros(UInt32, 16); adj = zeros(UInt32, 16); dp = zeros(Int, 16)
        loc = sets[c]
        for idx in c:nch:np
            key_to_adj!(adjp, keys_prev[idx], n - 1)
            lo = 99; hi = 0
            for u in 1:n-1
                dp[u] = count_ones(adjp[u]); lo = min(lo, dp[u]); hi = max(hi, dp[u])
            end
            hi - lo > 3 && continue
            for N in UInt32(0):UInt32((1 << (n - 1)) - 1)
                k = count_ones(N)
                (k < hi || k > lo + 3) && continue
                ok = true; mn = k
                for u in 1:n-1
                    d = dp[u] + Int((N >> (u - 1)) & 1)
                    if d > k || d < k - 2
                        ok = false; break
                    end
                    mn = min(mn, d)
                end
                (ok && mn == k - 2) || continue
                for u in 1:n-1
                    adj[u] = adjp[u] | (((N >> (u - 1)) & 1) << (n - 1))
                end
                adj[n] = N
                push!(loc, canon(adj, n, ws))
            end
        end
    end
    all = Set{UInt64}()
    for s in sets
        union!(all, s); empty!(s)
    end
    v = collect(all); sort!(v)
    return v
end

function count_spread2_direct(keys::Vector{UInt64}, n::Int)
    cnt = Threads.Atomic{Int}(0)
    Threads.@threads for c in 1:Threads.nthreads()
        adj = zeros(UInt32, 16); loc = 0
        for idx in c:Threads.nthreads():length(keys)
            key_to_adj!(adj, keys[idx], n)
            lo = 99; hi = 0
            for u in 1:n
                d = count_ones(adj[u]); lo = min(lo, d); hi = max(hi, d)
            end
            hi - lo == 2 && (loc += 1)
        end
        Threads.atomic_add!(cnt, loc)
    end
    return cnt[]
end

function stats_chunk!(lt, lm, s2::Vector{UInt64}, c::Int, nch::Int, n::Int)
    adj = zeros(UInt32, 16); Fsub = zeros(UInt8, 1 << n)
    for idx in c:nch:length(s2)
        key_to_adj!(adj, s2[idx], n)
        F, h1 = f_h1(adj, n, Fsub)
        dmin = minimum(count_ones(adj[u]) for u in 1:n)
        k = (dmin, F, h1)
        lt[k] = get(lt, k, 0) + 1
        cu = get(lm, F, (99, UInt64[]))
        if h1 < cu[1]
            lm[F] = (h1, UInt64[s2[idx]])
        elseif h1 == cu[1] && length(cu[2]) < 40
            push!(cu[2], s2[idx])
        end
    end
    return
end

function main()
    nmax = parse(Int, ARGS[1]); outdir = ARGS[2]
    mkpath(outdir)
    nth = Threads.nthreads()
    println("hilos = ", nth); flush(stdout)
    keys = UInt64[0]            # lista completa de orden n-1
    for n in 2:nmax
        t0 = time()
        s2 = spread2_keys(keys, n, 8 * nth)
        println("n=", n, " spread2=", length(s2), " t_gen=", round(time() - t0, digits=1), "s"); flush(stdout)
        if n <= 10
            t0 = time()
            keys = extend_level(keys, n, 4 * nth)
            okc = length(keys) == A000088[n]
            d = count_spread2_direct(keys, n)
            println("   lista completa n=", n, ": ", length(keys), okc ? " = A000088 OK" : " ***DISTINTO***",
                "; spread 2 por filtro directo = ", d, d == length(s2) ? " OK" : " ***DISTINTO***",
                " t=", round(time() - t0, digits=1), "s"); flush(stdout)
            (okc && d == length(s2)) || error("validacion de generadores")
        end
        n < 4 && continue
        t1 = time()
        ng = length(s2); nch = 8 * nth
        tabs = [Dict{NTuple{3,Int},Int}() for _ in 1:nch]
        mins = [Dict{Int,Tuple{Int,Vector{UInt64}}}() for _ in 1:nch]   # F => (h1min, claves)
        Threads.@threads for c in 1:nch
            stats_chunk!(tabs[c], mins[c], s2, c, nch, n)
        end
        tab = Dict{NTuple{3,Int},Int}()
        for t in tabs, (k, v) in t
            tab[k] = get(tab, k, 0) + v
        end
        mn = Dict{Int,Tuple{Int,Vector{UInt64}}}()
        for m in mins, (F, (h, ks)) in m
            cur = get(mn, F, (99, UInt64[]))
            if h < cur[1]
                mn[F] = (h, copy(ks))
            elseif h == cur[1]
                append!(cur[2], ks)
            end
        end
        open(joinpath(outdir, "exh_tabla_n$(n).csv"), "w") do io
            println(io, "n,dmin,F,h1,cuenta")
            for k in sort(collect(Base.keys(tab)))
                println(io, n, ",", k[1], ",", k[2], ",", k[3], ",", tab[k])
            end
        end
        adj = zeros(UInt32, 16)
        open(joinpath(outdir, "exh_min_n$(n).csv"), "w") do io
            println(io, "n,F,h1min,g6,grados")
            for F in sort(collect(Base.keys(mn)))
                h, ks = mn[F]
                sort!(ks)
                for kk in ks[1:min(40, length(ks))]
                    key_to_adj!(adj, kk, n)
                    println(io, n, ",", F, ",", h, ",", adj_to_g6(adj, n), ",", join(sort([count_ones(adj[u]) for u in 1:n]), ""))
                end
            end
        end
        h1min = minimum(k[3] for k in Base.keys(tab)); Fmin = minimum(k[2] for k in Base.keys(tab))
        println("n=", n, " spread2=", ng, " Fmin=", Fmin, " h1min=", h1min, " (n/2=", n / 2, ") control h1>=n/2: ",
            2 * h1min >= n ? "OK" : "***FALLA***", " t_stats=", round(time() - t1, digits=1), "s")
        # curva: min h1 con F <= c
        cur = 99
        for F in sort(collect(Base.keys(mn)))
            cur = min(cur, mn[F][1])
            println("   CURVA n=", n, " F<=", F, " min_h1=", cur, " (min con F==", F, ": ", mn[F][1], ")")
        end
        flush(stdout)
    end
end
if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
