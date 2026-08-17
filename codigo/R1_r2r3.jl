# R2 y R3 — las dos rutas del brainstorm que NUNCA se testearon. Las dos son baratas.
#
# R2 (amplificacion). Si F fuera super-multiplicativa bajo la reduccion de normalizacion
#     —F(G) >= alpha F(G') con |G'| >= c|G| y alpha > 1— entonces f(n) >= n^{log alpha /
#     log(1/c)}, o sea POLINOMIAL desde una ganancia constante. F(G) >= F(G') es trivial
#     (G' es inducido); lo que hay que medir es si la razon esta ACOTADA LEJOS DE 1, y con
#     que sub-grafo: al azar, o el mas "casi-regular" (que es el que AKS entrega).
#
# R3 (Motzkin-Straus REGULARIZADO). max x'Ax - c||x||^2 sobre el simplex. La condicion KKT
#     en el soporte es  (Ax)_v - c x_v = mu, y si x es uniforme sobre S eso es
#     deg_S(v) = const = REGULARIDAD. El parametro c empuja del maximo tipo clique (c=0,
#     Motzkin-Straus clasico) hacia soporte grande y uniforme. La existencia es GRATIS: el
#     maximo se alcanza. Es la unica rama que evade el Teorema 5.1 del repo.
#     ⚠ Control de verdad: el soporte devuelto tiene que verificarse REGULAR a mano; y en
#     c = 0 el metodo tiene que reproducir un clique (si no, la dinamica esta mal).

using Printf, Random, LinearAlgebra

include("R1_llt.jl")

F_exacto(adj, m; tope = 14) = maximum([y for y in 1:min(tope, m)
                                       if contar_regulares(adj, m, y) > 0])

"""subgrafo inducido de tamano k: 'azar' o 'regular' (los k de menor desvio de grado)."""
function sub(adj, m, k, modo, rng)
    if modo == :azar
        S = randperm(rng, m)[1:k]
    else
        d = [count_ones(adj[v]) for v in 1:m]
        md = sum(d) / m
        S = sortperm([abs(d[v] - md) for v in 1:m])[1:k]
    end
    a2 = zeros(UInt64, k)
    for i in 1:k, j in 1:k
        i == j && continue
        ((adj[S[i]] >> (S[j] - 1)) & 1) == 1 && (a2[i] |= UInt64(1) << (j - 1))
    end
    a2
end

function r2(rng)
    println("=== R2: ¿es F super-multiplicativa bajo la reduccion? ===")
    println("F(G) >= F(G') es trivial; lo que importa es si la razon se aparta de 1\n")
    @printf(" %-10s %4s %6s %8s %8s %8s %8s\n", "host", "m", "F(G)", "F(mitad", "azar)",
            "F(mitad", "reg)")
    for nb in ("gnp", "aks", "logi", "spike")
        for m in (24, 32, 40)
            adj = host(nb, m, UInt64(hash((nb, m, 1)) | 1))
            F = F_exacto(adj, m)
            k = m ÷ 2
            Fa = maximum(F_exacto(sub(adj, m, k, :azar, rng), k) for _ in 1:3)
            Fr = F_exacto(sub(adj, m, k, :regular, rng), k)
            @printf(" %-10s %4d %6d %8d %8.3f %8d %8.3f\n", nb, m, F, Fa, F / max(Fa, 1),
                    Fr, F / max(Fr, 1))
            flush(stdout)
        end
    end
    println("\nLECTURA: razon 2^{2/3} = 1,587 seria consistente con F ~ m^{2/3}.")
    println("Razon ~ 1 significaria que la reduccion NO pierde nada y no hay amplificacion.\n")
end

"""replicador proyectado para max x'Ax - c||x||^2 sobre el simplex."""
function ms_regularizado(adj, m, c; iters = 4000, rng = MersenneTwister(1))
    A = [((adj[i] >> (j-1)) & 1) == 1 ? 1.0 : 0.0 for i in 1:m, j in 1:m]
    x = fill(1.0 / m, m) .+ 0.001 .* rand(rng, m)
    x ./= sum(x)
    for _ in 1:iters
        g = A * x .- c .* x                       # gradiente / 2
        g .-= minimum(g) - 1e-9                   # positivo, para el replicador
        x .= x .* g
        s = sum(x)
        s <= 0 && break
        x ./= s
    end
    x
end

function r3()
    println("=== R3: Motzkin-Straus REGULARIZADO ===")
    println("KKT en el soporte: (Ax)_v - c x_v = mu; con x uniforme eso ES regularidad\n")
    @printf(" %-8s %4s %7s %8s %10s %9s  %s\n", "host", "m", "c", "|soporte|",
            "max/min x", "F exacto", "¿el soporte es regular?")
    for nb in ("gnp", "aks")
        for m in (24, 32)
            adj = host(nb, m, UInt64(hash((nb, m, 1)) | 1))
            F = F_exacto(adj, m)
            for c in (0.0, 2.0, 5.0, 10.0, 20.0)
                x = ms_regularizado(adj, m, c)
                sop = [v for v in 1:m if x[v] > 1e-4]
                isempty(sop) && continue
                mm = maximum(x[sop]) / max(minimum(x[sop]), 1e-12)
                # ¿el soporte induce un subgrafo regular?
                dg = [count(u -> u != v && ((adj[v] >> (u-1)) & 1) == 1, sop) for v in sop]
                reg = length(unique(dg)) == 1
                @printf(" %-8s %4d %7.1f %8d %10.2f %9d  %s\n", nb, m, c, length(sop), mm, F,
                        reg ? "SI (grado $(dg[1]))" : "no (grados $(minimum(dg))-$(maximum(dg)))")
                flush(stdout)
            end
            println()
        end
    end
    println("LECTURA: en c=0 el soporte deberia ser un CLIQUE (control de verdad de la")
    println("dinamica). Al subir c, el soporte deberia crecer; si ademas resulta REGULAR,")
    println("R3 entrega conjuntos regulares por via variacional, sin conteo.")
end

function main25()
    rng = MersenneTwister(2026)
    r2(rng)
    r3()
end

if abspath(PROGRAM_FILE) == @__FILE__
    main25()
end
