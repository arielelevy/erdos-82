# O2_tabu.jl — busqueda tabu (estilo Exoo, grafos de Ramsey) para F(G) <= t. O2, sin gate.
# Energia E = sum_{s>t} 2^(s-t-1) N_s  (N_s = #U regulares de tamano EXACTO s), TODOS los tamanos.
# Delta de un flip (i,j) exacto: solo cambian los U que contienen a i y a j.
# Al llegar a E = 0 se verifica F <= t con Fexacto (busqueda completa en todos los tamanos).
# uso: julia O2_tabu.jl n t seed pasos init(gnp|aks|file:<ruta>) [tenure]
include("O2_F.jl")
using Random

const PESOS = (1, 3, 9)

function cnt_par(g::Grafo, i, j, k)
    k > g.n && return 0
    n = g.n
    todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    S = bit(i) | bit(j); C = todos & ~S
    t = 0
    for d in 0:k-1
        isodd(d * k) && continue
        t += cntrec(g.adj, S, C, d, k)
    end
    t
end

function E_par(g, i, j, t)
    n = g.n; todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    S = bit(i) | bit(j); C = todos & ~S
    sum(cntall(g.adj, S, C, d, t + 1) for d in 0:n-1)
end
function E_tot(g, t)
    n = g.n; todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    sum(cntall(g.adj, W(0), todos, d, t + 1) for d in 0:n-1)
end

function aks(n, rng)
    g = Grafo(n, zeros(W, n))
    p = [0.25 + i / (2n) for i in 1:n]
    for i in 1:n, j in i+1:n
        rand(rng) < p[i] * p[j] && flip!(g, i, j)
    end
    g
end

function inicial(init, n, rng)
    init == "gnp" && return gnp(n, 0.5, rng)
    init == "aks" && return aks(n, rng)
    if startswith(init, "file:")
        g = leer_edgelist(init[6:end])
        g.n == n && return g
        h = Grafo(n, zeros(W, n))
        m = min(n, g.n)
        for i in 1:m; h.adj[i] = g.adj[i] & ((W(1) << m) - 1); end
        for i in m+1:n, j in 1:i-1
            rand(rng) < 0.5 && flip!(h, i, j)
        end
        return h
    end
    error("init")
end

function tabu(n, t, seed, pasos, init, tenure, outdir)
    rng = MersenneTwister(seed)
    g = inicial(init, n, rng)
    E = E_tot(g, t)
    tabu_hasta = zeros(Int, n, n)
    bestE = E; bestg = deepcopy(g)
    lbl = init in ("gnp", "aks") ? init : "file"
    tag = "tabu_n$(n)_t$(t)_s$(seed)_$(lbl)"
    log = open(joinpath(outdir, "log_$(tag).txt"), "w")
    println(log, "inicio E=$E  init=$init"); flush(log)
    t0 = time(); exito = false
    pares = [(i, j) for i in 1:n for j in i+1:n]
    for paso in 1:pasos
        mejorD = typemax(Int); cands = Tuple{Int,Int}[]
        for (i, j) in pares
            a = E_par(g, i, j, t)
            flip!(g, i, j); b = E_par(g, i, j, t); flip!(g, i, j)
            D = b - a
            permitido = tabu_hasta[i, j] < paso || E + D < bestE
            permitido || continue
            if D < mejorD
                mejorD = D; empty!(cands); push!(cands, (i, j))
            elseif D == mejorD
                push!(cands, (i, j))
            end
        end
        isempty(cands) && continue
        i, j = cands[rand(rng, 1:length(cands))]
        flip!(g, i, j); E += mejorD
        tabu_hasta[i, j] = paso + tenure + rand(rng, 0:tenure÷2)
        if E < bestE
            bestE = E; bestg = deepcopy(g)
            println(log, "paso=$paso E=$E ($(round(time()-t0,digits=1)) s)"); flush(log)
        end
        if E == 0
            F, S, d = Fexacto(g)
            println(log, "E=0 en paso $paso: Fexacto=$F (d=$d)"); flush(log)
            if F <= t
                exito = true; bestg = deepcopy(g); break
            else
                # regular grande fuera de la ventana de energia: romperlo con un flip interno
                vs = [v for v in 1:n if (S >> (v - 1)) & 1 == 1]
                a, b = vs[randperm(rng, length(vs))[1:2]]
                flip!(g, a, b); E = E_tot(g, t)
            end
        end
        if paso % 500 == 0
            @assert E == E_tot(g, t) "delta incremental desincronizado"
            println(log, "  paso=$paso E=$E best=$bestE $(round(time()-t0,digits=1)) s"); flush(log)
        end
    end
    F, S, d = Fexacto(bestg)
    estado = F <= t ? "EXITO" : "fallo"
    path = joinpath(outdir, "G_$(tag)_F$(F).edgelist")
    escribir_edgelist(path, bestg; cabecera = "O2 tabu $tag F=$F bestE=$bestE $estado")
    println(log, "FIN $estado F=$F bestE=$bestE -> $path ($(round(time()-t0,digits=1)) s)"); close(log)
    println("$tag $estado F=$F bestE=$bestE -> $path")
end

if abspath(PROGRAM_FILE) == (@__FILE__) && length(ARGS) >= 5
    n = parse(Int, ARGS[1]); t = parse(Int, ARGS[2]); seed = parse(Int, ARGS[3])
    pasos = parse(Int, ARGS[4]); init = ARGS[5]
    tenure = length(ARGS) >= 6 ? parse(Int, ARGS[6]) : max(10, n)
    tabu(n, t, seed, pasos, init, tenure, joinpath(@__DIR__, "O2_extremales"))
end
