# Frente D -- censo exacto. Uso: julia -t 4 censo.jl NMAX OUTDIR [NFULL]
# Genera todos los grafos no isomorfos de orden 1..NMAX, valida contra A000088 y, para n >= 4:
#   OUTDIR/tabla_n{n}.csv       tabla de contingencia exacta (todas las clases de isomorfismo)
#   OUTDIR/extremales_n{n}.csv  hosts de h minimo (todos) y hosts PRIMOS de h minimo entre primos
#   OUTDIR/censo_n{n}.csv       fila por grafo (solo si n <= NFULL, por defecto 9)
include(joinpath(@__DIR__, "censo_lib.jl"))

const A000088 = [1, 2, 4, 11, 34, 156, 1044, 12346, 274668, 12005168]
const TKey = NTuple{10,Int}  # spread,F,h,prime,twin(mindist==0),mindist,maxmod,dhalf,dquart,m

function main()
    nmax = parse(Int, ARGS[1])
    outdir = ARGS[2]
    nfull = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 9
    mkpath(outdir)
    nth = Threads.nthreads()
    println("hilos = ", nth); flush(stdout)
    keys = UInt64[0]
    for n in 2:nmax
        t0 = time()
        keys = extend_level(keys, n, 4 * nth)
        okc = length(keys) == A000088[n]
        println("n=", n, " grafos=", length(keys), " A000088=", A000088[n], okc ? " OK" : " ***DISTINTO***",
            " t_gen=", round(time() - t0, digits=1), "s"); flush(stdout)
        okc || error("conteo no coincide con A000088")
        n < 4 && continue
        t1 = time()
        ng = length(keys)
        nch = 4 * nth
        full = n <= nfull
        rows = full ? Vector{String}(undef, ng) : String[]
        tabs = [Dict{TKey,Int}() for _ in 1:nch]
        exall = [String[] for _ in 1:nch]; hall = fill(99, nch)
        expr = [String[] for _ in 1:nch]; hpr = fill(99, nch)
        Threads.@threads for c in 1:nch
            adj = zeros(UInt32, 16)
            Fsub = zeros(UInt8, 1 << n)
            sp = zeros(UInt8, 1 << n)
            loctab = tabs[c]
            for idx in c:nch:ng
                key_to_adj!(adj, keys[idx], n)
                s = gstats(adj, n, Fsub, sp)
                k = (s.spread, s.F, s.h, s.prime ? 1 : 0, s.mindist == 0 ? 1 : 0, s.mindist, s.maxmod, s.dhalf, s.dquart, s.m)
                loctab[k] = get(loctab, k, 0) + 1
                if full
                    rows[idx] = csv_row(adj_to_g6(adj, n), n, s)
                end
                if s.spread > 1
                    if s.h < hall[c]
                        hall[c] = s.h
                        empty!(exall[c])
                    end
                    if s.h == hall[c]
                        push!(exall[c], csv_row(adj_to_g6(adj, n), n, s))
                    end
                    if s.prime
                        if s.h < hpr[c]
                            hpr[c] = s.h
                            empty!(expr[c])
                        end
                        if s.h == hpr[c]
                            push!(expr[c], csv_row(adj_to_g6(adj, n), n, s))
                        end
                    end
                end
            end
        end
        tab = Dict{TKey,Int}()
        for t in tabs, (k, v) in t
            tab[k] = get(tab, k, 0) + v
        end
        open(joinpath(outdir, "tabla_n$(n).csv"), "w") do io
            println(io, "n,spread,F,h,prime,twin,mindist,maxmod,dhalf,dquart,m,count")
            for k in sort(collect(Base.keys(tab)))
                println(io, n, ",", join(k, ","), ",", tab[k])
            end
        end
        open(joinpath(outdir, "extremales_n$(n).csv"), "w") do io
            println(io, "grupo,", CSV_HEADER)
            hm = minimum(hall)
            for c in 1:nch
                hall[c] == hm || continue
                for r in exall[c]
                    println(io, "todos,", r)
                end
            end
            hm = minimum(hpr)
            for c in 1:nch
                hpr[c] == hm || continue
                for r in expr[c]
                    println(io, "primos,", r)
                end
            end
        end
        if full
            open(joinpath(outdir, "censo_n$(n).csv"), "w") do io
                println(io, CSV_HEADER)
                for r in rows
                    println(io, r)
                end
            end
        end
        println("n=", n, " estadisticas escritas, t_stats=", round(time() - t1, digits=1), "s"); flush(stdout)
    end
    println("FIN"); flush(stdout)
end

main()
