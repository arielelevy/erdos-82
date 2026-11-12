# G4 — instrumento propio para el Lema G1-B (no importa nada de G1/C2/A).
# Grafos: Vector{UInt64} de mascaras de adyacencia, vertices 1..M (bit v-1).

@inline bit(v) = UInt64(1) << (v - 1)
fullmask(M) = (UInt64(1) << M) - UInt64(1)

# (min, max) de grados del inducido por mask; (99,-1) si vacio
@inline function degrange(adj::Vector{UInt64}, mask::UInt64)
    mn = 99; mx = -1; m = mask
    while m != 0
        v = trailing_zeros(m) + 1
        m &= m - 1
        c = count_ones(adj[v] & mask)
        mn = c < mn ? c : mn
        mx = c > mx ? c : mx
    end
    return mn, mx
end
@inline function spread(adj, mask)
    mn, mx = degrange(adj, mask)
    return mx - mn
end

complement(adj::Vector{UInt64}, M) = [(~adj[v]) & fullmask(M) & ~bit(v) for v in 1:M]

# F = mayor inducido regular; h2 = mayor inducido de spread EXACTAMENTE 2 (0 si no hay). Fuerza bruta.
function F_h2(adj::Vector{UInt64}, M)
    F = 0; h2 = 0
    for mask in UInt64(1):fullmask(M)
        sz = count_ones(mask)
        (sz <= F && sz <= h2) && continue
        s = spread(adj, mask)
        if s == 0
            sz > F && (F = sz)
        elseif s == 2
            sz > h2 && (h2 = sz)
        end
    end
    return F, h2
end

function allperms(n)
    n == 0 && return [Int[]]
    out = Vector{Int}[]
    for p in allperms(n - 1), pos in 1:n
        q = copy(p); insert!(q, pos, n); push!(out, q)
    end
    return out
end
const PERMS = [allperms(n) for n in 0:5]

# Procedimiento de la prueba sobre el grafo B (ya T o su complemento), con u y un orden de N(u).
# Devuelve (rama, k, orden_host, mask, saltomax, ok_final)
#   rama = 2: primer T_k con spread >= 2 ; rama = 1: nunca (queda Delta<=1)
function procedimiento(B::Vector{UInt64}, M, u, ord::Vector{Int})
    mask = fullmask(M)
    sprev = spread(B, mask)
    saltomax = 0
    for (k, w) in enumerate(ord)
        mask &= ~bit(w)
        s = spread(B, mask)
        s - sprev > saltomax && (saltomax = s - sprev)
        if s >= 2
            return 2, k, M - k, mask, saltomax, s == 2
        end
        sprev = s
    end
    # nunca llego a 2
    mn, mx = degrange(B, mask)
    okfin = (count_ones(B[u] & mask) == 0) && mx <= 1 && (mx - mn) <= 1
    return 1, length(ord), M - length(ord), mask, saltomax, okfin
end

# de un grafo (B restringido a mask) con Delta<=1: (aislados, aristas, mascara de un independiente maximo
# = aislados + un extremo por arista, mascara de los vertices de grado 1)
function matching_data(B, mask)
    a = 0; e2 = 0; ind = UInt64(0); deg1 = UInt64(0); m = mask
    while m != 0
        v = trailing_zeros(m) + 1; m &= m - 1
        nb = B[v] & mask
        if nb == 0
            a += 1; ind |= bit(v)
        else
            e2 += 1; deg1 |= bit(v)
            w = trailing_zeros(nb) + 1
            v < w && (ind |= bit(v))
        end
    end
    return a, e2 ÷ 2, ind, deg1
end
