# Repesca de los 4 puntos m=48 sin certificar, por CHUFFED via FlatZinc (2026-08-13).
#
# POR QUE NO ES "PORTAR LA REPESCA A JULIA": el tiempo de la repesca NO esta en Python,
# esta adentro de CP-SAT, que ya es C++. Julia no acelera eso. Lo que Julia habilita es
# OTRO SOLVER: fzn-chuffed.exe atacado por FlatZinc directo (MiniZinc.jl no encuentra
# libminizinc en esta maquina). Y el benchmark del 11 dice que Chuffed pierde 3.16x en
# SAT pero GANA 1.47x en UNSAT — y certificar F es UNSAT puro (infactibilidad de k=F+1
# en TODO d). Es la unica direccion donde Chuffed es el solver correcto.
#
# Entrada : resultados_funsearch/repesca_chuffed_in.txt   (lineas "I idx m F adj...")
# Salida  : resultados_funsearch/repesca_chuffed_<idx>.json
# Uso     : julia repesca_chuffed.jl [--idx=N] [--tlim=600]

include(joinpath(@__DIR__, "bench_solver_cp.jl"))

function certified_F_chuffed(adj::Vector{Mask}, n::Int, tlim::Float64, lb0::Int)
    dmax = maximum(count_ones(adj[v]) for v in 1:n)
    lb = max(1, lb0); dbest = 0
    while true
        k = lb + 1
        mejora = false; indeciso = false
        orden = sort(collect(0:dmax), by = d -> abs(d - dmax / 3), alg = MergeSort)
        for d in orden
            # PARIDAD (exacta, gratis): un grafo d-regular con d IMPAR tiene una cantidad
            # PAR de vertices. Con k impar, "tamano >= k" para d impar equivale a >= k+1.
            kk = (isodd(d) && isodd(k)) ? k + 1 : k
            r, S, dt = at_least_chuffed(adj, n, d, kk; time_limit = tlim)
            if dt > 1.0
                println("      d=$d k=$kk -> $r  $(round(dt,digits=1))s"); flush(stdout)
            end
            if r == "testigo"
                lb = length(S); dbest = d; mejora = true
                println("    TESTIGO k=$k d=$d |S|=$(length(S))"); flush(stdout)
                break
            end
            r == "indeciso" && (indeciso = true)
        end
        mejora && continue
        return lb, !indeciso, dbest
    end
end

function main_repesca()
    idx_sel = nothing; tlim = 600.0
    for a in ARGS
        startswith(a, "--idx=") && (idx_sel = parse(Int, split(a, "=")[2]))
        startswith(a, "--tlim=") && (tlim = parse(Float64, split(a, "=")[2]))
    end
    isfile(CHUFFED) || error("no esta fzn-chuffed.exe en $CHUFFED")
    ruta = joinpath(@__DIR__, "resultados_funsearch", "repesca_chuffed_in.txt")
    for ln in eachline(ruta)
        t = split(ln); (isempty(t) || t[1] != "I") && continue
        idx = parse(Int, t[2]); m = parse(Int, t[3]); Fprev = parse(Int, t[4])
        idx_sel !== nothing && idx != idx_sel && continue
        adj = [parse(Mask, t[4 + j]) for j in 1:m]
        println("idx=$idx m=$m F_previo=$Fprev tlim=$(tlim)s por consulta"); flush(stdout)
        t0 = time()
        F, cert, dg = certified_F_chuffed(adj, m, tlim, Fprev)
        seg = round(time() - t0, digits = 1)
        dst = joinpath(@__DIR__, "resultados_funsearch", "repesca_chuffed_$idx.json")
        open(dst, "w") do fh
            write(fh, "{\"idx\":$idx,\"m\":$m,\"F\":$F,\"certificado\":$(cert),"*
                      "\"grado_testigo\":$dg,\"segundos\":$seg,\"F_previo\":$Fprev,"*
                      "\"solver\":\"chuffed\"}")
        end
        println("idx=$idx: F=$F $(cert ? "CERTIFICADO" : "sin certificar") ($(seg)s) -> $dst")
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main_repesca()
end
