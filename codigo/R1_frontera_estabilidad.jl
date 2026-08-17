# LA CURVA DE ESTABILIDAD, trazada desde el extremo degenerado.
#
# El diseno anterior (arrancar de gnp y buscar sesgo) NO tiene poder: llegar a la familia
# XOR desde gnp pide cambiar ~m^2/4 aristas y el recocido local no llega. "No encontro" no
# dice nada.
#
# Este arranca DONDE el sesgo vale 1 —2cliques, con hom = m/2— y empuja hom hacia abajo,
# midiendo cuanto sesgo SOBREVIVE. Eso traza la frontera directamente:
#
#     sesgo maximo alcanzable  como funcion de  hom
#
# Si el sesgo se derrumba apenas hom baja de m/2, la estabilidad es FUERTE. Si sobrevive
# sesgo grande con hom = O(log m), la estabilidad es FALSA y (P-3) cuantitativo se cae.
#
# Objetivo: sesgo - lambda * max(0, hom - objetivo_hom), con objetivo_hom bajando por
# etapas. En cada etapa se registra (hom alcanzado, sesgo conservado).

using Printf, Random

include("R1_llt.jl")

function sesgo_mc(adj, m, y, muestras, rng)
    acc = 0
    idx = zeros(Int, y)
    for _ in 1:muestras
        for i in 1:y
            while true
                v = rand(rng, 1:m)
                rep = false
                for j in 1:(i-1)
                    if idx[j] == v
                        rep = true
                        break
                    end
                end
                if !rep
                    idx[i] = v
                    break
                end
            end
        end
        e = 0
        @inbounds for a in 1:y, b in (a+1):y
            ((adj[idx[a]] >> (idx[b]-1)) & 1) == 1 && (e += 1)
        end
        acc += iseven(e) ? 1 : -1
    end
    abs(acc / muestras)
end

function homg(adj, m; arranques = 12)
    d = [count_ones(adj[v]) for v in 1:m]
    ind = Int[]
    for v in sortperm(d)
        all(((adj[v] >> (u-1)) & 1) == 0 for u in ind) && push!(ind, v)
    end
    cl = Int[]
    for v in sortperm(-d)
        all(((adj[v] >> (u-1)) & 1) == 1 for u in cl) && push!(cl, v)
    end
    max(length(ind), length(cl))
end

function dos_cliques(m)
    adj = zeros(UInt64, m)
    for i in 1:m, j in (i+1):m
        if (i <= m÷2) == (j <= m÷2)
            adj[i] |= UInt64(1) << (j-1); adj[j] |= UInt64(1) << (i-1)
        end
    end
    adj
end

function main33()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 40
    y = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 7
    por_etapa = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 1500
    muestras = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 20000
    sem = length(ARGS) >= 5 ? parse(Int, ARGS[5]) : 1
    @assert m <= 64 "la representacion UInt64 no sirve arriba de m = 64"

    rng = MersenneTwister(8000 + sem)
    piso = 1 / sqrt(muestras)
    adj = dos_cliques(m)
    println("FRONTERA DE ESTABILIDAD   m=$m  capa y=$y  (arranca en 2cliques)")
    println("  piso MC = $(round(piso, digits=5))   log2 m = $(round(log2(m), digits=2))")
    @printf("  arranque: sesgo = %.4f   hom = %d\n\n", sesgo_mc(adj, m, y, muestras, rng), homg(adj, m))
    @printf(" %10s %10s %10s %8s\n", "hom objet.", "hom logr.", "sesgo", "x piso")
    flush(stdout)

    for objetivo in [m÷2, m÷2-1, m÷2-2, m÷3, m÷4, m÷6, max(3, round(Int, 2.5*log2(m)))]
        S = sesgo_mc(adj, m, y, muestras, rng)
        h = homg(adj, m)
        E = S - 0.20 * abs(h - objetivo)   # penalizacion de DOS LADOS: mantiene hom EN el objetivo
        T0, T1 = 0.03, 0.0005
        for t in 1:por_etapa
            T = T0 * (T1/T0)^(t/por_etapa)
            i = rand(rng, 1:m); j = rand(rng, 1:m)
            i == j && continue
            bi = UInt64(1) << (j-1); bj = UInt64(1) << (i-1)
            adj[i] ⊻= bi; adj[j] ⊻= bj
            S2 = sesgo_mc(adj, m, y, muestras, rng)
            h2 = homg(adj, m)
            E2 = S2 - 0.20 * abs(h2 - objetivo)
            if E2 >= E || rand(rng) < exp((E2 - E)/T)
                E = E2; S = S2; h = h2
            else
                adj[i] ⊻= bi; adj[j] ⊻= bj
            end
        end
        S = sesgo_mc(adj, m, y, muestras, rng); h = homg(adj, m)
        @printf(" %10d %10d %10.4f %8.0f\n", objetivo, h, S, S/piso)
        flush(stdout)
    end
    println("\nLECTURA: si el sesgo se derrumba al piso apenas hom baja de m/2, la")
    println("estabilidad es FUERTE. Si sobrevive sesgo alto con hom ~ 2,5 log2 m, es FALSA.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main33()
end
