# ★ LA LEY DE INTERCAMBIO, TESTEADA A ESCALA — lo que el conteo exhaustivo no permitia.
#
# A m <= 40 la ley es indecidible: C = hom/log2m ~ 2,9 significa hom = m/2, y a ese tamano
# Theta(log m) y m^eps son indistinguibles (regla del repo). El observable S(G) —maximo
# off-diagonal de |Phi|/Phi(0)— se estima por MONTE CARLO, sin contar conjuntos regulares,
# asi que corre a m grande y permite el test de verdad:
#
#   BUSCAR un grafo que MAXIMICE la degeneracion S(G) manteniendo hom chico.
#     si lo logra con hom = O(log m)  ⟹ la ley de intercambio es FALSA
#     si S se queda en el piso salvo que hom crezca ⟹ la ley se sostiene A ESCALA
#
# Objetivo del recocido sobre GRAFOS: max sobre un conjunto FIJO de thetas candidatos de
# |Phi(theta)| (barato: un phi_mc por candidato). Al ganador se le corre despues la
# busqueda completa en theta, que es cara pero se hace una sola vez.
#
# CONTROLES: (V) partir de gnp, que debe quedarse en el piso si el recocido no encuentra
# nada; (D) el mismo recocido SIN penalizacion de hom debe llegar a S ~ 0,25 (como
# 2cliques), o si no la busqueda no tiene poder y no se lee.

using Printf, Random

include("R1_p2_offdiag.jl")

"""omega y alpha por greedy multi-arranque (cotas INFERIORES: si son grandes, hom es grande)."""
function hom_greedy_bit(A, m, rng; arranques = 30)
    mejor = 0
    for _ in 1:arranques, comp in (false, true)
        v0 = rand(rng, 1:m)
        S = [v0]
        for v in randperm(rng, m)
            v == v0 && continue
            ok = true
            for u in S
                (A[v, u] != !comp) && (ok = false; break)
            end
            ok && push!(S, v)
        end
        length(S) > mejor && (mejor = length(S))
    end
    mejor
end

function objetivo_S(A, m, y, thetas, muestras, rng)
    mx = 0.0
    for th in thetas
        v = phi_mc(A, m, y, th, muestras, rng)
        v > mx && (mx = v)
    end
    mx
end

function main23()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 128
    pasos = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 2000
    con_restriccion = length(ARGS) >= 3 ? ARGS[3] == "cramsey" : true
    muestras = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 8000
    semilla = length(ARGS) >= 5 ? parse(Int, ARGS[5]) : 1

    y = max(6, round(Int, 2 * log2(m)))
    rng = MersenneTwister(9000 + semilla)
    umbral_hom = 2.5 * log2(m)
    piso = 1 / sqrt(muestras)

    # conjunto FIJO de thetas candidatos: los que hicieron degenerar a 2cliques + azar
    thetas = Vector{Vector{Float64}}()
    push!(thetas, fill(0.25, y))
    push!(thetas, fill(0.125, y))
    push!(thetas, [isodd(i) ? 0.25 : 0.75 for i in 1:y])
    push!(thetas, [i <= y ÷ 2 ? 0.2 : 0.7 for i in 1:y])
    for _ in 1:6
        th = [rand(rng) for _ in 1:y]
        lejos_de_duales(th) && push!(thetas, th)
    end

    A = host_g("gnp", m, 5000 + semilla)
    S = objetivo_S(A, m, y, thetas, muestras, rng)
    h = hom_greedy_bit(A, m, rng)
    E = S - (con_restriccion ? 0.05 * max(0.0, h - umbral_hom) : 0.0)
    mejorE = E; mejorS = S; mejorH = h; mejorA = copy(A)

    println("LEY A ESCALA  m=$m y=$y pasos=$pasos modo=$(con_restriccion ? "cramsey" : "libre") semilla=$semilla")
    println("  umbral hom = $(round(umbral_hom, digits=1))   piso MC = $(round(piso, digits=5))")
    println("  arranque: S=$(round(S, digits=4))  hom_greedy=$h")
    flush(stdout)

    T0, T1 = 0.02, 0.0005
    for t in 1:pasos
        T = T0 * (T1 / T0)^(t / pasos)
        i = rand(rng, 1:m); j = rand(rng, 1:m)
        i == j && continue
        A[i, j] = !A[i, j]; A[j, i] = A[i, j]
        S2 = objetivo_S(A, m, y, thetas, muestras, rng)
        h2 = hom_greedy_bit(A, m, rng)
        E2 = S2 - (con_restriccion ? 0.05 * max(0.0, h2 - umbral_hom) : 0.0)
        if E2 >= E || rand(rng) < exp((E2 - E) / T)
            E = E2; S = S2; h = h2
            if E > mejorE
                mejorE = E; mejorS = S2; mejorH = h2; mejorA = copy(A)
            end
        else
            A[i, j] = !A[i, j]; A[j, i] = A[i, j]
        end
        if t % 200 == 0
            @printf("  paso %d/%d T=%.4f  S=%.4f (%.1fx piso)  hom=%d  mejorS=%.4f\n",
                    t, pasos, T, S, S / piso, h, mejorS)
            flush(stdout)
        end
    end
    @printf("\nFIN  mejorS = %.4f  (%.1fx el piso)   hom_greedy = %d   umbral = %.1f\n",
            mejorS, mejorS / piso, mejorH, umbral_hom)
    println(mejorS > 0.25 ? "★ DEGENERACION LOGRADA" :
            (mejorS > 8 * piso ? "senal por encima del piso" : "se quedo en el piso"))
    println(mejorH <= umbral_hom ? "  y el ganador esta DENTRO de la clase (hom_greedy)" :
            "  pero el ganador tiene hom grande")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main23()
end
