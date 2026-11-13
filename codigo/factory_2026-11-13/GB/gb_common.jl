# Frente GB (ola 5) — utilidades propias. No importa nada de codigo/factory_2026-11-11.
# Grafo = Vector{UInt32}: fila de adyacencia por vértice (bit j = vecino j), orden <= 32.

popc(x) = count_ones(x)

function degs(adj::Vector{UInt32}, mask::UInt32)
    n = length(adj); d = zeros(Int, n)
    for v in 1:n
        if (mask >> (v-1)) & 1 == 1
            d[v] = popc(adj[v] & mask)
        end
    end
    d
end

"spread de H[mask] (0 para vacío)"
function sprmask(adj::Vector{UInt32}, mask::UInt32)
    mask == 0 && return 0
    lo = typemax(Int); hi = -1
    m = mask
    while m != 0
        v = trailing_zeros(m) + 1
        k = popc(adj[v] & mask)
        lo = min(lo, k); hi = max(hi, k)
        m &= m - 1
    end
    hi - lo
end

fullmask(n) = n == 32 ? typemax(UInt32) : (UInt32(1) << n) - UInt32(1)
spr(adj) = sprmask(adj, fullmask(length(adj)))

"best[sp+1] = mayor |S| con spr(H[S]) == sp (fuerza bruta sobre todos los subconjuntos)"
function spread_profile(adj::Vector{UInt32})
    n = length(adj)
    best = fill(0, n + 1)   # spr <= n-1
    for mask in UInt32(1):fullmask(n)
        sp = sprmask(adj, mask)
        c = popc(mask)
        if c > best[sp+1]; best[sp+1] = c; end
    end
    best
end

"h_D para D = 0..n-1 a partir del perfil"
function hD_from_profile(best)
    h = similar(best); acc = 0
    for i in eachindex(best)
        acc = max(acc, best[i]); h[i] = acc
    end
    h   # h[D+1] = h_D
end

"Exponente de pareja variable A(H) (C2 §1). NaN si spr < 2."
function Aexp(h, m, s)
    s < 2 && return NaN
    best = -Inf
    for D in 1:s-1
        val = 1 - log(m / h[D+1]) / log(s / D)
        best = max(best, val)
    end
    best
end

function edges_to_adj(n, emask::UInt64)
    adj = zeros(UInt32, n); k = 0
    for i in 1:n, j in i+1:n
        if (emask >> k) & 1 == 1
            adj[i] |= UInt32(1) << (j-1); adj[j] |= UInt32(1) << (i-1)
        end
        k += 1
    end
    adj
end

function edge_index(n)
    idx = zeros(Int, n, n); kk = 0
    for i in 1:n, j in i+1:n
        idx[i,j] = kk; idx[j,i] = kk; kk += 1
    end
    idx
end

function permute_emask(n, emask::UInt64, p, idx)
    out = UInt64(0); k = 0
    for i in 1:n, j in i+1:n
        if (emask >> k) & 1 == 1
            out |= UInt64(1) << idx[p[i], p[j]]
        end
        k += 1
    end
    out
end

function perms(n)
    n == 0 && return [Int[]]
    out = Vector{Vector{Int}}()
    for p in perms(n-1), pos in 0:n-1
        q = copy(p); insert!(q, pos+1, n); push!(out, q)
    end
    out
end

"Representantes no etiquetados de grafos de orden n (n <= 6) por forma canónica mínima"
function unlabeled(n)
    n <= 1 && return [zeros(UInt32, n)]
    E = n*(n-1) ÷ 2
    P = perms(n); idx = edge_index(n)
    seen = Set{UInt64}(); reps = Vector{Vector{UInt32}}()
    for e in UInt64(0):(UInt64(1) << E) - 1
        c = minimum(permute_emask(n, e, p, idx) for p in P)
        if !(c in seen)
            push!(seen, c); push!(reps, edges_to_adj(n, c))
        end
    end
    reps
end

"Sustitución Q[G]: vértice (x,v) -> (x-1)*n + v"
function substitute(Q::Vector{UInt32}, G::Vector{UInt32})
    q = length(Q); n = length(G); H = zeros(UInt32, q*n)
    for x in 1:q, v in 1:n
        i = (x-1)*n + v
        for y in 1:q, w in 1:n
            j = (y-1)*n + w
            i == j && continue
            adjq = (Q[x] >> (y-1)) & 1 == 1
            adjg = (G[v] >> (w-1)) & 1 == 1
            if (x == y && adjg) || (x != y && adjq)
                H[i] |= UInt32(1) << (j-1)
            end
        end
    end
    H
end
