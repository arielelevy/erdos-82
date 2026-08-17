# EL NUDO, ATACADO DIRECTO: ¿cuanto sesgo de capa puede tener un grafo C-Ramsey?
#
# La version EXACTA esta cerrada (Lemas 10 y 11): sesgo = 1 obliga a la familia XOR, que
# tiene hom >= m/2. Lo que la prueba necesita es la version CUANTITATIVA:
#
#     ¿existe G con hom = O(log m) y sesgo de capa >= delta,  con delta no chico?
#
#   NO  ⟹ la estabilidad vale y (P-3) queda cerrada de verdad
#   SI  ⟹ la estabilidad es FALSA y hay que rehacer la pieza
#
# Y es barato: el sesgo se estima por MC sobre y-conjuntos (no hay que contar conjuntos
# regulares), asi que el recocido sobre grafos corre a m grande.
#
# CONTROLES:
#   (V) verdad:  gnp debe quedarse en el piso (~1/sqrt(muestras))
#   (D) dientes: partiendo de 2cliques el objetivo debe dar 1,0 (el maximo posible)
#   (P) poder:   el recocido SIN restriccion debe llegar cerca de 1; si no, no tiene poder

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

function homg(adj, m)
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

function main32()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 40
    y = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 7          # capa IMPAR
    pasos = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 3000
    con = length(ARGS) >= 4 ? ARGS[4] == "cramsey" : true
    muestras = length(ARGS) >= 5 ? parse(Int, ARGS[5]) : 20000
    sem = length(ARGS) >= 6 ? parse(Int, ARGS[6]) : 1

    rng = MersenneTwister(5000 + sem)
    umbral = 2.5 * log2(m)
    piso = 1 / sqrt(muestras)

    println("EL NUDO: ¿cuanto sesgo de capa puede tener un grafo C-Ramsey?")
    println("  m=$m  capa y=$y  pasos=$pasos  modo=$(con ? "cramsey" : "libre")  sem=$sem")
    println("  umbral hom <= $(round(umbral, digits=1))   piso MC = $(round(piso, digits=5))")
    # (D) dientes
    println("  (D) dientes: sesgo(2cliques) = ",
            round(sesgo_mc(dos_cliques(m), m, y, muestras, rng), digits = 4),
            "  (debe ser 1,0)")
    flush(stdout)

    adj = host("gnp", m, UInt64(6000 + sem))
    S = sesgo_mc(adj, m, y, muestras, rng)
    h = homg(adj, m)
    E = S - (con ? 0.05 * max(0.0, h - umbral) : 0.0)
    mejorS = S; mejorH = h; mejorA = copy(adj); mejorE = E
    println("  (V) arranque gnp: sesgo = $(round(S, digits=4))  hom = $h")
    flush(stdout)

    T0, T1 = 0.05, 0.001
    for t in 1:pasos
        T = T0 * (T1/T0)^(t/pasos)
        i = rand(rng, 1:m); j = rand(rng, 1:m)
        i == j && continue
        bi = UInt64(1) << (j-1); bj = UInt64(1) << (i-1)
        adj[i] ⊻= bi; adj[j] ⊻= bj
        S2 = sesgo_mc(adj, m, y, muestras, rng)
        h2 = homg(adj, m)
        E2 = S2 - (con ? 0.05 * max(0.0, h2 - umbral) : 0.0)
        if E2 >= E || rand(rng) < exp((E2 - E)/T)
            E = E2; S = S2; h = h2
            if E > mejorE
                mejorE = E; mejorS = S2; mejorH = h2; mejorA = copy(adj)
            end
        else
            adj[i] ⊻= bi; adj[j] ⊻= bj
        end
        if t % 300 == 0
            @printf("  paso %d/%d T=%.4f  sesgo=%.4f (%.0fx piso)  hom=%d  mejor=%.4f\n",
                    t, pasos, T, S, S/piso, h, mejorS)
            flush(stdout)
        end
    end
    @printf("\nFIN  mejor sesgo = %.4f  (%.0fx el piso)   hom = %d   umbral = %.1f\n",
            mejorS, mejorS/piso, mejorH, umbral)
    println(mejorS > 0.5 ? "★★ SESGO GRANDE dentro de la clase — la estabilidad seria FALSA" :
            (mejorS > 10*piso ? "senal por encima del piso, pero lejos de 1" :
             "se quedo en el piso — la estabilidad se sostiene"))
    println("hex: ", a_hex(mejorA, m))
end

if abspath(PROGRAM_FILE) == @__FILE__
    main32()
end
