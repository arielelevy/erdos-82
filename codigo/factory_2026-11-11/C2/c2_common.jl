# Frente C2 (factory 2026-11-11) -- utilidades comunes. Julia sin paquetes.
# Instrumento propio: no importa nada de A/, C/ ni E/.
#
# Grafos como vectores de mascaras de bits (fila i = vecinos de i, bit j-1 = vertice j).

# ---- construccion literal de H_r(G) = P4[rG, K_r[G], K_r[G], rG] ----
# variante :p4 (la del enunciado), :c4 (control: agrega A--D completo),
# :sinBC (control: quita el join B--C).
function build_H(G::Vector{UInt64}, n::Int, r::Int; variante::Symbol = :p4)
    N = r * n
    M = 4N
    @assert M <= 62
    adj = zeros(UInt64, M)
    idx(p, i, v) = p * N + i * n + v + 1          # p=0..3, i=0..r-1, v=0..n-1
    for p in 0:3, i in 0:r-1, v in 0:n-1
        x = idx(p, i, v)
        for q in 0:3, j in 0:r-1, w in 0:n-1
            y = idx(q, j, w)
            x == y && continue
            e = false
            if p == q
                gedge = (G[v+1] >> w) & 1 == 1
                if p == 0 || p == 3
                    e = (i == j) && gedge             # puntas: r copias disjuntas
                else
                    e = (i != j) || gedge             # centros: join entre copias
                end
            elseif abs(p - q) == 1
                e = true
                if variante == :sinBC && ((p == 1 && q == 2) || (p == 2 && q == 1))
                    e = false
                end
            elseif variante == :c4 && ((p == 0 && q == 3) || (p == 3 && q == 0))
                e = true
            end
            if e
                adj[x] |= (UInt64(1) << (y - 1))
            end
        end
    end
    for x in 1:M, y in 1:M                            # chequeo de simetria
        @assert ((adj[x] >> (y - 1)) & 1) == ((adj[y] >> (x - 1)) & 1)
    end
    return adj
end

# ---- curva exacta: best[D+1] = max |S| con spr(H[S]) == D exacto (0 si no hay) ----
# Recorre TODOS los subconjuntos no vacios por codigo de Gray. Literal: no usa formulas.
function curva_exacta(adj::Vector{UInt64}, M::Int)
    best = zeros(Int, M + 1)
    deg = zeros(Int, M)
    S = UInt64(0)
    sz = 0
    total = (UInt64(1) << M) - 1
    k = UInt64(1)
    while k <= total
        v = trailing_zeros(k) + 1
        bit = UInt64(1) << (v - 1)
        nb = adj[v]
        if S & bit == 0
            S |= bit; sz += 1
            while nb != 0
                u = trailing_zeros(nb) + 1; deg[u] += 1; nb &= nb - 1
            end
        else
            S &= ~bit; sz -= 1
            while nb != 0
                u = trailing_zeros(nb) + 1; deg[u] -= 1; nb &= nb - 1
            end
        end
        mn = M; mx = -1
        t = S
        while t != 0
            u = trailing_zeros(t) + 1
            d = deg[u]
            if d < mn; mn = d; end
            if d > mx; mx = d; end
            t &= t - 1
        end
        sp = mx - mn
        if sz > best[sp+1]; best[sp+1] = sz; end
        k += 1
    end
    return best
end

# h_D = max |S| con spread <= D, para D = 0..M
function acumular(best::Vector{Int})
    h = copy(best)
    for i in 2:length(h)
        if h[i-1] > h[i]; h[i] = h[i-1]; end
    end
    return h
end

function spread_total(adj::Vector{UInt64}, M::Int)
    mn = M; mx = -1
    for x in 1:M
        d = count_ones(adj[x]); mn = min(mn, d); mx = max(mx, d)
    end
    return mx - mn
end

# grafo de n vertices desde un entero (bits = pares i<j en orden lexicografico)
function grafo_de_codigo(code::Integer, n::Int)
    G = zeros(UInt64, n)
    k = 0
    for i in 1:n-1, j in i+1:n
        if (code >> k) & 1 == 1
            G[i] |= UInt64(1) << (j - 1); G[j] |= UInt64(1) << (i - 1)
        end
        k += 1
    end
    return G
end

function permutaciones(n::Int)
    res = Vector{Vector{Int}}()
    function rec(p, usados)
        if length(p) == n; push!(res, copy(p)); return; end
        for x in 1:n
            if !usados[x]
                usados[x] = true; push!(p, x); rec(p, usados); pop!(p); usados[x] = false
            end
        end
    end
    rec(Int[], falses(n))
    return res
end

# representantes de clases de isomorfismo (codigo minimo sobre S_n), n <= 6
function clases_iso(n::Int)
    npairs = div(n * (n - 1), 2)
    perms = permutaciones(n)
    pos = zeros(Int, n, n); k = 0
    for i in 1:n-1, j in i+1:n
        pos[i, j] = k; pos[j, i] = k; k += 1
    end
    visto = falses(1 << npairs)
    reps = Int[]
    for code in 0:(1<<npairs)-1
        visto[code+1] && continue
        push!(reps, code)
        for p in perms
            c2 = 0
            for i in 1:n-1, j in i+1:n
                if (code >> pos[i, j]) & 1 == 1
                    c2 |= 1 << pos[p[i], p[j]]
                end
            end
            visto[c2+1] = true
        end
    end
    return reps
end

# max_T delta(G[T]) (degeneracion), fuerza bruta
function dgmax(G::Vector{UInt64}, n::Int)
    best = 0
    for T in UInt64(1):(UInt64(1)<<n)-1
        mn = n
        t = T
        while t != 0
            u = trailing_zeros(t) + 1
            mn = min(mn, count_ones(G[u] & T)); t &= t - 1
        end
        best = max(best, mn)
    end
    return best
end

function complemento(G::Vector{UInt64}, n::Int)
    full = (UInt64(1) << n) - 1
    return [(~G[i]) & full & ~(UInt64(1) << (i - 1)) for i in 1:n]
end

# exponente de pareja variable de un host: A(H) = max_{1<=D<s} 1 - ln(m/h_D)/ln(s/D)
# (spr+ = max(spr,1): un inducido regular cuenta como D = 1). Devuelve (A, D optimo).
function exponente_A(h::Vector{Int}, m::Int, s::Int)
    bestA = -Inf; bestD = 0
    for D in 1:s-1
        hD = h[D+1]
        hD == 0 && continue
        a = 1 - log(m / hD) / log(s / D)
        if a > bestA; bestA = a; bestD = D; end
    end
    return bestA, bestD
end
