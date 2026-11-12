# Frente D2 -- validacion del B&B contra fuerza bruta y tiempos.  julia D2_valida.jl
include(joinpath(@__DIR__, "D2_lib.jl"))
function main()
    x = XS(20261111)
    fails = 0; tests = 0
    for n in (8, 10, 12, 14, 16), rep in 1:40
        p = (0.2, 0.35, 0.5, 0.65, 0.8)[mod(rep, 5)+1]
        adj = random_graph(x, n, p)
        for D in 0:3
            b, c = brute_max_count(adj, n, D)
            h, cc, m, _ = win_max_count(adj, n, D; countcap=typemax(Int))
            tests += 1
            (b == h && c == cc) || (fails += 1; println("FALLA max n=$n D=$D bruto=($b,$c) bb=($h,$cc)"))
            hh = win_max(adj, n, D)[1]
            tests += 1
            hh == b || (fails += 1; println("FALLA win_max n=$n D=$D"))
            for k in (b, b + 1)
                e = win_exists(adj, n, D, k)[1]
                tests += 1
                e == (k <= b) || (fails += 1; println("FALLA exists n=$n D=$D k=$k"))
            end
        end
        if n <= 14
            u = randint!(x, n); v = randint!(x, n)
            u == v && continue
            f = bit(u) | bit(v)
            for (D, K) in ((0, 3), (0, 4), (1, 5))
                b = brute_count_all(adj, n, D, K, f)
                c = win_count_all(adj, n, D, K; forced=f)[1]
                tests += 1
                b == c || (fails += 1; println("FALLA count_all n=$n D=$D K=$K bruto=$b bb=$c"))
            end
        end
    end
    println("validacion: $tests pruebas, $fails fallas")
    # Q_t: h = t, F = t
    for t in (4, 6, 8, 10, 12, 14)
        adj, n = build_Qt(t)
        s, D, h, c, m = halving(adj, n)
        println("Q_$t orden $n spread $s D $D h $h nopt $c F $(Fmax(adj, n)) primo $(is_prime(adj, n)[1])")
    end
    # tiempos
    for n in (16, 20, 24, 28)
        tt = 0.0; nodes = 0; hs = Int[]; tF = 0.0
        for rep in 1:10
            adj = random_graph(x, n, 0.5)
            s = spread_of(adj, n)
            t0 = time_ns()
            h, c, m, bb = win_max_count(adj, n, s >> 1)
            tt += (time_ns() - t0) / 1e9; nodes += bb.nodes; push!(hs, h)
            t0 = time_ns(); Fmax(adj, n); tF += (time_ns() - t0) / 1e9
        end
        println("n=$n G(n,1/2): h medio $(sum(hs)/10)  tiempo h+nopt $(round(tt/10*1000, digits=2)) ms  nodos $(nodes÷10)  tiempo F $(round(tF/10*1000, digits=2)) ms")
    end
end
length(ARGS) == 0 && main()

# tiempos sobre hosts de h bajo (lineas con g=... de un log del recocido):  julia D2_valida.jl <log>
function tiempos_log(path)
    for ln in eachline(path)
        (startswith(ln, "FIN") || startswith(ln, "FONLY")) || continue
        adj = parse_hexrows(split(ln, " g=")[2]); n = length(adj)
        t0 = time_ns(); s, D, h, c, m = halving(adj, n); t1 = (time_ns() - t0) / 1e6
        t0 = time_ns(); F = Fmax(adj, n); t2 = (time_ns() - t0) / 1e6
        t0 = time_ns(); e = win_exists(adj, n, D, h + 1)[1]; t3 = (time_ns() - t0) / 1e6
        println("n=$n spread=$s h=$h nopt=$c F=$F  t(h+nopt)=$(round(t1, digits=1)) ms  t(F)=$(round(t2, digits=1)) ms  t(UNSAT h+1)=$(round(t3, digits=1)) ms  $e")
    end
end
length(ARGS) >= 1 && tiempos_log(ARGS[1])
