# O2_sa.jl — recocido con fitness EXACTO: energia lexicografica (F(G), #U regulares de tamano F).
# O2 equipo 2026-10-07, sin gate.
# uso: julia O2_sa.jl n seed pasos init(gnp|aks|file:<ruta>) [modo(sa|azar)]
#   modo azar = CONTROL DE PODER: mismo numero de evaluaciones exactas, muestreo puro del init.
include("O2_F.jl")
using Random

function aks(n, rng)
    # Bollobas/AKS: p_ij = p_i p_j, p_i = 1/4 + i/(2n)  (forma estandar del techo sqrt(n))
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
    startswith(init, "file:") && return leer_edgelist(init[6:end])
    error("init desconocido")
end

const LAMBDA = 40.0
energia(F, N) = LAMBDA * F + log1p(N)

function evaluar(g)
    F, _, _ = Fexacto(g)
    _, sets = participacion(g, F)
    F, sets
end

function correr(n, seed, pasos, init, modo, outdir)
    rng = MersenneTwister(seed)
    g = inicial(init, n, rng)
    if init != "gnp" && init != "aks"   # archivo de otro n: agregar/quitar vertices
        if g.n < n
            h = Grafo(n, zeros(W, n))
            for i in 1:g.n; h.adj[i] = g.adj[i]; end
            for i in g.n+1:n, j in 1:i-1
                rand(rng) < 0.5 && flip!(h, i, j)
            end
            g = h
        end
    end
    F, sets = evaluar(g)
    E = energia(F, length(sets))
    bestF, bestN = F, length(sets); bestg = deepcopy(g)
    tag = "n$(n)_s$(seed)_$(modo)_$(replace(init, r"[:/\\.]" => "_"))"
    log = open(joinpath(outdir, "log_$(tag).txt"), "w")
    println(log, "inicio F=$F N=$(length(sets))"); flush(log)
    T0, Tf = 2.0, 0.05
    t0 = time(); ultimo = 0
    for t in 1:pasos
        if modo == "azar"
            h = inicial(init == "aks" ? "aks" : "gnp", n, rng)
            Fh, setsh = evaluar(h)
            if (Fh, length(setsh)) < (bestF, bestN)
                bestF, bestN, bestg = Fh, length(setsh), deepcopy(h)
                println(log, "t=$t  F=$bestF N=$bestN  ($(round(time()-t0,digits=1)) s)"); flush(log)
            end
            continue
        end
        T = T0 * (Tf / T0)^(mod(t - 1, pasos ÷ 3 + 1) / (pasos ÷ 3 + 1))  # 3 ciclos de recocido
        if !isempty(sets) && rand(rng) < 0.7
            S = sets[rand(rng, 1:length(sets))]
            vs = [v for v in 1:n if (S >> (v - 1)) & 1 == 1]
            i, j = vs[randperm(rng, length(vs))[1:2]]
        else
            i = rand(rng, 1:n); j = rand(rng, 1:n)
            while j == i; j = rand(rng, 1:n); end
        end
        flip!(g, i, j)
        F2, sets2 = evaluar(g)
        E2 = energia(F2, length(sets2))
        if E2 <= E || rand(rng) < exp(-(E2 - E) / T)
            F, sets, E = F2, sets2, E2
            if (F, length(sets)) < (bestF, bestN)
                bestF, bestN, bestg = F, length(sets), deepcopy(g)
                println(log, "t=$t  F=$bestF N=$bestN  T=$(round(T,digits=3)) ($(round(time()-t0,digits=1)) s)"); flush(log)
            end
        else
            flip!(g, i, j)
        end
        if t % 2000 == 0
            println(log, "  t=$t F=$F N=$(length(sets)) best=($bestF,$bestN) $(round(time()-t0,digits=1)) s"); flush(log)
        end
    end
    path = joinpath(outdir, "G_$(tag)_F$(bestF).edgelist")
    escribir_edgelist(path, bestg; cabecera = "O2 SA $tag  F=$bestF  N_F=$bestN  pasos=$pasos")
    Fv, Sv, dv = Fexacto(bestg)
    println(log, "FIN best F=$bestF N=$bestN  recomputado F=$Fv (d=$dv)  -> $path"); flush(log)
    close(log)
    println("$tag  F=$bestF  N=$bestN  -> $path")
end

if length(ARGS) >= 4
    n = parse(Int, ARGS[1]); seed = parse(Int, ARGS[2]); pasos = parse(Int, ARGS[3])
    init = ARGS[4]; modo = length(ARGS) >= 5 ? ARGS[5] : "sa"
    correr(n, seed, pasos, init, modo, "D:/Apps/Teorema/codigo/equipo_2026-10-07/O2_extremales/tanda2")
end
