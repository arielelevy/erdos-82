# R1 — evaluar un host dado por hex con el instrumento COMPLETO.
#
# Uso: julia R1_evaluar.jl <archivo_hex> <m>
#
# Para cada host del archivo reporta, contra el gnp de referencia del mismo m:
#   F exacto (= max y con N_y > 0)          <- la HOLGURA: sin ella no se lee nada
#   N_y para y = 3..F                       exacto
#   varrho(y) = [N/Npred](host)/[N/Npred](gnp)   con la prediccion consciente del perfil
#   pendiente de log varrho en y, sobre la franja CON HOLGURA (y <= F-3)

include("R1_llt.jl")

function desde_hex(hx::String, m::Int)
    cod = parse(BigInt, hx, base = 16)
    adj = zeros(UInt64, m)
    k = 0
    for i in 1:m, j in (i+1):m
        if (cod >> k) & 1 == 1
            adj[i] |= UInt64(1) << (j-1)
            adj[j] |= UInt64(1) << (i-1)
        end
        k += 1
    end
    adj
end

function perfil_conteos(adj, m, ymax)
    [contar_regulares(adj, m, y) for y in 1:ymax]
end

function razon(adj, m, y)
    N = contar_regulares(adj, m, y)
    (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
    P = pred_perfil(m, y, muv, s2v, rho, UInt64(12345 + y); muestras = 6000) * binom(m, y)
    (N, N / P, s2, rho)
end

function main5()
    archivo = ARGS[1]
    m = parse(Int, ARGS[2])
    ymax = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 12
    hosts = Tuple{String,Vector{UInt64}}[]
    for ln in eachline(archivo)
        isempty(strip(ln)) && continue
        p = split(strip(ln))
        nb = String(p[1]); hx = String(p[2])
        push!(hosts, (nb, desde_hex(hx, m)))
    end
    # referencia: el gnp del mismo m que uso el instrumento principal
    gref = host("gnp", m, UInt64(hash(("gnp", m, 1)) | 1))

    println("R1 — evaluacion completa.  archivo=$archivo  m=$m")
    println("\n--- F exacto y perfil de conteos (la HOLGURA manda) ---")
    println(rpad("host", 16), join([rpad("y=$y", 9) for y in 3:ymax]), " F")
    Fs = Dict{String,Int}()
    for (nb, adj) in vcat(hosts, [("gnpREF", gref)])
        cs = perfil_conteos(adj, m, ymax)
        F = maximum([y for y in 1:ymax if cs[y] > 0])
        Fs[nb] = F
        println(rpad(nb, 16), join([rpad(cs[y], 9) for y in 3:ymax]), " ", F,
                F >= ymax ? " (>= tope)" : "")
        flush(stdout)
    end

    println("\n--- varrho contra gnp, y pendiente sobre la franja CON holgura ---")
    println(rpad("host", 16), join([rpad("y=$y", 9) for y in 4:9]), "  pend(holgura)  pend(todo)")
    for (nb, adj) in hosts
        vs = Float64[]
        for y in 4:9
            (_, rh, _, _) = razon(adj, m, y)
            (_, rg, _, _) = razon(gref, m, y)
            push!(vs, rh / rg)
        end
        F = Fs[nb]
        idxh = [i for (i, y) in enumerate(4:9) if y <= F - 3 && vs[i] > 0]
        idxt = [i for i in 1:6 if vs[i] > 0]
        function pend(idx)
            length(idx) < 3 && return NaN
            xs = [(4:9)[i] for i in idx]; ls = [log(vs[i]) for i in idx]
            mx = sum(xs) / length(xs); my = sum(ls) / length(ls)
            sum((x - mx) * (l - my) for (x, l) in zip(xs, ls)) / sum((x - mx)^2 for x in xs)
        end
        println(rpad(nb, 16), join([rpad(round(v, digits = 3), 9) for v in vs]),
                "  ", rpad(round(pend(idxh), digits = 3), 14), round(pend(idxt), digits = 3),
                "   [F=$F, holgura hasta y=$(F-3)]")
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main5()
end
