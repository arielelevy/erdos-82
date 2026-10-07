# O2_Finc.jl — decision INCREMENTAL exacta de «F(G') <= cap» tras cambiar pares de G con F(G) <= cap.
# O2 (Claude Opus 5.5), sin gate. COORD 22:30.
#
# Lema (Probado, una linea): si G' difiere de G solo en los pares P y U no contiene ambos extremos de ningun
# par de P, entonces G'[U] = G[U]. Por lo tanto, si F(G) <= cap, todo U regular de G' con |U| >= cap+1 contiene
# {i,j} para algun (i,j) en P. Basta un B&B por par, con S = {i,j} fijado de entrada (propagacion fuerte).
include("O2_F.jl")

# existe U ⊇ {i,j}, G[U] d-regular para algun d, |U| >= kmin?
function hay_regular_par(g::Grafo, i::Int, j::Int, kmin::Int)
    n = g.n; todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    S = bit(i) | bit(j); C = todos & ~S
    e = (g.adj[i] >> (j - 1)) & 1          # la arista ij fija la paridad minima del grado
    for d in Int(e):n-1
        d + 1 > n && break
        busca_par(g.adj, S, C, d, kmin) && return true
    end
    false
end
function busca_par(adj, S::W, C::W, d::Int, kmin::Int)
    ok, S, C = propagar(adj, S, C, d, kmin, 64)
    ok || return false
    if C == 0
        return pc(S) >= kmin
    end
    c = elegir(adj, S, C, d)
    busca_par(adj, S | bit(c), C & ~bit(c), d, kmin) && return true
    busca_par(adj, S, C & ~bit(c), d, kmin)
end

"""F(G') <= cap, sabiendo F(G) <= cap y que G' = G con los pares `pares` cambiados (g ya es G')."""
F_le_cap(g::Grafo, pares, cap::Int) = !any(hay_regular_par(g, i, j, cap + 1) for (i, j) in pares)
