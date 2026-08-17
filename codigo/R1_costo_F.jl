# ¿QUE LE CUESTA A UN GRAFO TENER F CHICO?
#
# Toda la noche medimos el CONTEO (N_y contra su prediccion). Pero el adversario que
# hundia el conteo tenia F = 14 igual: bajar el conteo y bajar F son cosas DISTINTAS, y
# nunca logramos bajar F. La pregunta original de #82 es sobre F, asi que vamos derecho:
#
#   recocido que MINIMIZA F(G) exacto, registrando que le pasa a todo lo demas.
#
# Lo que se registra en cada mejora de F: hom (greedy), lambda de la re-centrada, spread
# de grados, tau (mayor clase de gemelos exactos) y la densidad. La pregunta es cual de
# esos PAGA el precio de bajar F.
#
# Control de verdad: F >= hom SIEMPRE (cliques e independientes son regulares), asi que el
# recocido no puede bajar F por debajo de hom. Si lo hace, hay un bug.

using Printf, Random

include("R1_llt.jl")

"""F exacto, buscando hacia abajo desde un tope (barato si F no cambia mucho)."""
function F_desde(adj, m, tope)
    for y in min(tope, m-1):-1:1
        contar_regulares(adj, m, y) > 0 && return y
    end
    0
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

function lam(adj, m)
    p = sum(count_ones(adj[v]) for v in 1:m) / (m * (m - 1))
    M = [i == j ? 0.0 : Float64((adj[i] >> (j-1)) & 1) - p for i in 1:m, j in 1:m]
    x = ones(Float64, m); l = 0.0
    for _ in 1:2000
        y = M * x; n = sqrt(sum(y .^ 2)); n < 1e-300 && break
        x = y / n; l = n
    end
    l
end

function tau_gem(adj, m)
    mejor = 1
    for u in 1:m
        c = 1
        for v in (u+1):m
            du = adj[u] & ~(UInt64(1)<<(u-1)) & ~(UInt64(1)<<(v-1))
            dv = adj[v] & ~(UInt64(1)<<(u-1)) & ~(UInt64(1)<<(v-1))
            du == dv && (c += 1)
        end
        c > mejor && (mejor = c)
    end
    mejor
end

function perfil(adj, m)
    d = [count_ones(adj[v]) for v in 1:m]
    (homg(adj, m), lam(adj, m) / (2*sqrt(m*0.25)), maximum(d) - minimum(d), tau_gem(adj, m),
     sum(d) / (m * (m-1)))
end

function main26()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 24
    pasos = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 4000
    semilla = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 1
    rng = MersenneTwister(700 + semilla)
    adj = host("gnp", m, UInt64(900 + semilla))
    tope = m - 2
    F = F_desde(adj, m, tope)
    (h, l, sp, t, dn) = perfil(adj, m)
    println("¿QUE CUESTA BAJAR F?   m=$m  pasos=$pasos  semilla=$semilla")
    println("control: F >= hom SIEMPRE (cliques e independientes son regulares)\n")
    @printf(" %8s %5s %6s %7s %8s %6s %7s\n", "paso", "F", "hom", "lam/ref", "spread", "tau", "dens")
    @printf(" %8s %5d %6d %7.3f %8d %6d %7.3f   (arranque gnp)\n", "0", F, h, l, sp, t, dn)
    mejorF = F; mejorA = copy(adj)
    T0, T1 = 1.2, 0.02
    hist = Tuple{Int,Int,Int,Float64,Int,Int}[]
    for s in 1:pasos
        T = T0 * (T1/T0)^(s/pasos)
        i = rand(rng, 1:m); j = rand(rng, 1:m)
        i == j && continue
        bi = UInt64(1) << (j-1); bj = UInt64(1) << (i-1)
        adj[i] ⊻= bi; adj[j] ⊻= bj
        F2 = F_desde(adj, m, min(F + 1, tope))
        if F2 <= F || rand(rng) < exp(-(F2 - F) / T)
            F = F2
            if F < mejorF
                mejorF = F; mejorA = copy(adj)
                (h, l, sp, t, dn) = perfil(adj, m)
                push!(hist, (s, F, h, l, sp, t))
                @printf(" %8d %5d %6d %7.3f %8d %6d %7.3f\n", s, F, h, l, sp, t, dn)
                flush(stdout)
            end
        else
            adj[i] ⊻= bi; adj[j] ⊻= bj
        end
    end
    (h, l, sp, t, dn) = perfil(mejorA, m)
    println()
    @printf("FIN  F minimo = %d   hom = %d   lam/ref = %.3f   spread = %d   tau = %d   dens = %.3f\n",
            mejorF, h, l, sp, t, dn)
    println(mejorF >= h ? "control F >= hom: OK" : "⚠ BUG: F < hom")
    println("\nhex del minimizador: ", a_hex(mejorA, m))
end

if abspath(PROGRAM_FILE) == @__FILE__
    main26()
end
