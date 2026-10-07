# O2_escalera.jl — escalera (n, t): para cada n, intenta F(G) <= t con tabu (O2_tabu.jl), bajando t
# mientras haya exito; arranca de la mejor solucion de n-1 mas un vertice al azar. O2, sin gate.
# Salida: una linea JSON por intento en O2_extremales/escalera_<tag>.jsonl (flush).
# uso: julia O2_escalera.jl n0 n1 t_inicial seed segundos_por_intento tag
include("O2_tabu.jl")
using Random

function tabu_tiempo(g0, t, seed, segs, tenure)
    rng = MersenneTwister(seed)
    g = deepcopy(g0); n = g.n
    E = E_tot(g, t); tabu_hasta = zeros(Int, n, n)
    bestE = E; pares = [(i, j) for i in 1:n for j in i+1:n]
    t0 = time(); paso = 0
    while time() - t0 < segs
        paso += 1
        mejorD = typemax(Int); cands = Tuple{Int,Int}[]
        for (i, j) in pares
            a = E_par(g, i, j, t); flip!(g, i, j); b = E_par(g, i, j, t); flip!(g, i, j)
            D = b - a
            (tabu_hasta[i, j] < paso || E + D < bestE) || continue
            if D < mejorD; mejorD = D; empty!(cands); push!(cands, (i, j))
            elseif D == mejorD; push!(cands, (i, j)); end
        end
        isempty(cands) && continue
        i, j = cands[rand(rng, 1:length(cands))]
        flip!(g, i, j); E += mejorD
        tabu_hasta[i, j] = paso + tenure + rand(rng, 0:tenure÷2)
        bestE = min(bestE, E)
        if E == 0
            F, _, _ = Fexacto(g)
            F <= t && return (true, g, paso, time() - t0, 0)
            # E=0 con F>t no puede pasar (E cuenta todos los tamanos > t); si pasa, es bug
            error("E=0 pero F=$F > t=$t")
        end
    end
    (false, g, paso, time() - t0, bestE)
end

function agregar_vertice(g, rng)
    n = g.n + 1; h = Grafo(n, zeros(W, n))
    for i in 1:g.n; h.adj[i] = g.adj[i]; end
    for j in 1:g.n; rand(rng) < 0.5 && flip!(h, n, j); end
    h
end

function main(n0, n1, tini, seed, segs, tag, inicio = "")
    dir = "D:/Apps/Teorema/codigo/equipo_2026-10-07/O2_extremales"   # absoluta: se corre desde snap/
    out = open(joinpath(dir, "escalera_$(tag).jsonl"), "a")
    rng = MersenneTwister(seed)
    gprev = isempty(inicio) ? gnp(n0 - 1, 0.5, rng) : leer_edgelist(inicio); t = tini
    for n in n0:n1
        mejor = nothing; tt = t
        while true
            g0 = mejor === nothing ? agregar_vertice(gprev, rng) : mejor
            ok, g, pasos, dt, bE = tabu_tiempo(g0, tt, seed * 1000 + n * 10 + tt, segs, max(10, n))
            Fv = ok ? Fexacto(g)[1] : -1
            println(out, "{\"n\":$n,\"t\":$tt,\"seed\":$seed,\"ok\":$ok,\"F\":$Fv,\"pasos\":$pasos,\"seg\":$(round(dt,digits=1)),\"bestE\":$bE}"); flush(out)
            if ok
                p = joinpath(dir, "G_esc_$(tag)_n$(n)_F$(Fv).edgelist")
                escribir_edgelist(p, g; cabecera = "O2 escalera tabu tag=$tag n=$n F=$Fv (exacto, B&B O2_F.jl) seed=$seed")
                mejor = g; tt -= 1
            elseif mejor === nothing && tt < t + 2
                tt += 1     # f es monotona: si no sale t, probar t+1
            else
                break
            end
        end
        mejor === nothing && (println(out, "{\"n\":$n,\"fin\":\"sin exito en t=$tt\"}"); flush(out); break)
        gprev = mejor; t = tt + 1    # para n+1 se reintenta el mejor t logrado
    end
    close(out)
end
main(parse.(Int, ARGS[1:5])..., ARGS[6], length(ARGS) >= 7 ? ARGS[7] : "")
