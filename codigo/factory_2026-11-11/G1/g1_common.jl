# Frente G1 (gate). Instrumento propio: no importa nada de A/ ni de C2/.
# Construccion literal de H_r(G) = P4[rG, K_r[G], K_r[G], rG] y curva exacta
# best[s+1] = max |S| con spr(H[S]) == s, recorriendo TODOS los subconjuntos.

function build_H(g::Vector{UInt64}, n::Int, r::Int)
    N = r * n
    M = 4N
    adj = zeros(UInt64, M)
    for p in 0:3, c in 0:r-1, v in 0:n-1
        i = p * N + c * n + v
        for q in 0:3, e in 0:r-1, w in 0:n-1
            j = q * N + e * n + w
            i == j && continue
            con = false
            if p == q
                if c == e
                    con = ((g[v+1] >> w) & 1) == 1          # dentro de la copia: G
                else
                    con = (p == 1 || p == 2)                 # centros: join entre copias
                end
            else
                con = abs(p - q) == 1                        # P4: A-B, B-C, C-D
            end
            if con
                adj[i+1] |= UInt64(1) << j
            end
        end
    end
    for i in 0:M-1, j in 0:M-1
        @assert ((adj[i+1] >> j) & 1) == ((adj[j+1] >> i) & 1)
    end
    return adj
end

function chunk!(best::Vector{Int}, adj::Vector{UInt64}, ch::Int, lowbits::Int)
    hi = UInt64(ch) << lowbits
    top = (UInt64(1) << lowbits) - UInt64(1)
    lo = UInt64(0)
    while true
        S = hi | lo
        if S != 0
            mn = 64
            mx = -1
            T = S
            while T != 0
                v = trailing_zeros(T)
                T &= T - UInt64(1)
                d = count_ones(adj[v+1] & S)
                if d < mn
                    mn = d
                end
                if d > mx
                    mx = d
                end
            end
            sp = mx - mn
            sz = count_ones(S)
            if sz > best[sp+1]
                best[sp+1] = sz
            end
        end
        lo == top && break
        lo += UInt64(1)
    end
    return nothing
end

function curve(adj::Vector{UInt64}, M::Int)
    if M >= 12
        nch = 256
        lowbits = M - 8
        res = [zeros(Int, M + 1) for _ in 1:nch]
        Threads.@threads for ch in 0:nch-1
            chunk!(res[ch+1], adj, ch, lowbits)
        end
        best = zeros(Int, M + 1)
        for b in res, k in 1:M+1
            if b[k] > best[k]
                best[k] = b[k]
            end
        end
        return best
    else
        best = zeros(Int, M + 1)
        chunk!(best, adj, 0, M)
        return best
    end
end

# h_D para todo D (prefijo)
function hcurve(best::Vector{Int})
    h = copy(best)
    for k in 2:length(h)
        if h[k-1] > h[k]
            h[k] = h[k-1]
        end
    end
    return h      # h[D+1] = h_D
end

function spread_full(adj::Vector{UInt64})
    ds = [count_ones(a) for a in adj]
    return maximum(ds) - minimum(ds)
end

# grafo de n vertices desde mascara de aristas (pares i<j en orden lexicografico)
function graph_from_mask(n::Int, em::Int)
    g = zeros(UInt64, n)
    k = 0
    for i in 0:n-1, j in i+1:n-1
        if (em >> k) & 1 == 1
            g[i+1] |= UInt64(1) << j
            g[j+1] |= UInt64(1) << i
        end
        k += 1
    end
    return g
end

# degeneracion por definicion: max sobre T no vacio del grado minimo de G[T]
function degeneracy(g::Vector{UInt64}, n::Int)
    best = 0
    for S in UInt64(1):(UInt64(1)<<n)-UInt64(1)
        mn = 64
        T = S
        while T != 0
            v = trailing_zeros(T)
            T &= T - UInt64(1)
            d = count_ones(g[v+1] & S)
            if d < mn
                mn = d
            end
        end
        if mn > best
            best = mn
        end
    end
    return best
end

function complement_graph(g::Vector{UInt64}, n::Int)
    full = (UInt64(1) << n) - UInt64(1)
    return [(~g[v+1]) & full & ~(UInt64(1) << v) for v in 0:n-1]
end

function perms(n::Int)
    out = Vector{Vector{Int}}()
    p = collect(1:n)
    function rec(k)
        if k > n
            push!(out, copy(p))
            return
        end
        for i in k:n
            p[k], p[i] = p[i], p[k]
            rec(k + 1)
            p[k], p[i] = p[i], p[k]
        end
    end
    rec(1)
    return out
end

# representantes de clases de isomorfismo (forma canonica = minimo sobre S_n)
function iso_classes(n::Int)
    ne = n * (n - 1) ÷ 2
    pr = Tuple{Int,Int}[]
    for i in 1:n, j in i+1:n
        push!(pr, (i, j))
    end
    pid = zeros(Int, n, n)
    for (k, (i, j)) in enumerate(pr)
        pid[i, j] = k
        pid[j, i] = k
    end
    P = perms(n)
    maps = [[pid[p[i], p[j]] for (i, j) in pr] for p in P]
    seen = Set{Int}()
    reps = Int[]
    for em in 0:(1<<ne)-1
        cm = em
        for mp in maps
            x = 0
            for k in 1:ne
                if (em >> (k - 1)) & 1 == 1
                    x |= 1 << (mp[k] - 1)
                end
            end
            if x < cm
                cm = x
            end
        end
        if !(cm in seen)
            push!(seen, cm)
            push!(reps, cm)
        end
    end
    return reps
end
