# ★★★ ¿LA HIPOTESIS ES GRATIS?  El conteo de CASI-GEMELOS en grafos C-Ramsey.
#
# La cota exacta es   E[g~^2] * m  =  (1/m) sum_{u,u'} Kraw_t(d(u,u')) .
# Partiendo la suma por nivel de correlacion rho = 1 - 2d/m:
#
#   |rho| <= 1-eps  (banda central) ⟹ aporta  <= m * M_t(eps,m)  <= 1   si t >~ log m / eps
#                                      [medido: t = 6,8,8,10,10 para m = 64..1024, eps=0,5]
#   |rho| >  1-eps  (casi-gemelos y casi-anti-gemelos) ⟹ aporta  <= N_eps / m
#
# ⟹  E[g~^2]*m  <=  2 + N_eps/m,  con  N_eps = #{pares con |rho| > 1-eps}.
#
# ★ Y ACA ESTA EL PUNTO: NO hace falta "no hay casi-gemelos". Hace falta N_eps = O(m), o
#   sea O(1) casi-gemelos por vertice EN PROMEDIO. Un apareamiento entero de gemelos
#   EXACTOS aporta N = m y pasa. Lo que rompe es una CLASE grande.
#
# Y una clase de gemelos EXACTOS es un clique o un independiente ⟹ hom la acota.
# La pregunta medible: ¿en un grafo C-Ramsey, cuanto vale N_eps de verdad?
#
# CONTROLES:
#   (V) verdad:   gnp debe dar N_eps = 0 para eps moderado (distancias ~ m/2)
#   (D) dientes:  un grafo con una clase de gemelos de tamano s debe dar N ~ s^2
#   (A) adverso:  recocido que MAXIMIZA N_eps sujeto a hom <= 2,5 log2 m

using Printf, Random
include("R1_codigo.jl")

"""N_eps = #pares ordenados u != u' con |1 - 2 d(u,u')/m| > 1-eps, y el peor rho."""
function conteo_casigemelos(A, m, eps)
    N = 0; peor = 0.0; sgemelos = 0
    for u in 1:m
        ru = A[u, :]
        for v in 1:m
            u == v && continue
            d = count(ru .⊻ A[v, :])
            r = 1 - 2d/m
            abs(r) > 1 - eps && (N += 1)
            abs(r) > peor && (peor = abs(r))
            d <= 2 && (sgemelos += 1)     # gemelos exactos (salvo las 2 posiciones u,v)
        end
    end
    (N, peor, sgemelos)
end

"""hom por greedy (cota inferior), suficiente para el control adversarial."""
function homB(A, m)
    d = [count(A[v, :]) for v in 1:m]
    ind = Int[]
    for v in sortperm(d)
        all(!A[v, u] for u in ind) && push!(ind, v)
    end
    cl = Int[]
    for v in sortperm(-d)
        all(A[v, u] for u in cl) && push!(cl, v)
    end
    max(length(ind), length(cl))
end

"""(D) dientes: gnp con una clase de s gemelos EXACTOS pegada."""
function con_clase_gemelos(m, s, semilla)
    A = hostB("gnp", m, semilla)
    # los vertices 1..s copian la fila del 1 (clase independiente de gemelos)
    for i in 2:s
        A[i, :] .= A[1, :]
        A[:, i] .= A[1, :]
    end
    for i in 1:s, j in 1:s
        A[i, j] = false
    end
    A
end

function main40()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [64, 128, 256, 512]
    println("★ N_eps = #pares casi-gemelos.  El teorema pide N_eps = O(m), no N_eps = 0.\n")
    @printf(" %-16s %6s %6s %10s %10s %10s %8s %10s\n", "host", "m", "eps", "N_eps",
            "N_eps/m", "peor|rho|", "hom", "veredicto")
    for eps in (0.5, 0.25)
        for nb in ("gnp", "aks", "umbral", "2cliques")
            for m in ms
                A = hostB(nb, m, 99)
                (N, peor, _) = conteo_casigemelos(A, m, eps)
                h = homB(A, m)
                @printf(" %-16s %6d %6.2f %10d %10.2f %10.4f %8d %10s\n", nb, m, eps, N,
                        N/m, peor, h, N <= 3m ? "O(m) ✓" : "GRANDE")
                flush(stdout)
            end
        end
        # (D) dientes: clases de gemelos de tamano creciente
        for s in (2, 4, 8, 16)
            m = 256
            A = con_clase_gemelos(m, s, 99)
            (N, peor, _) = conteo_casigemelos(A, m, eps)
            h = homB(A, m)
            @printf(" %-16s %6d %6.2f %10d %10.2f %10.4f %8d %10s\n",
                    "gnp+clase($s)", m, eps, N, N/m, peor, h, N <= 3m ? "O(m) ✓" : "GRANDE")
            flush(stdout)
        end
        println()
    end
    println("LECTURA esperada: gnp/aks dan N=0 (control de verdad). gnp+clase(s) debe dar")
    println("N ~ s(s-1) Y hom >= s: si las dos suben juntas, la hipotesis N_eps = O(m) esta")
    println("IMPLICADA por C-Ramsey y el teorema de estabilidad queda INCONDICIONAL.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main40()
end
