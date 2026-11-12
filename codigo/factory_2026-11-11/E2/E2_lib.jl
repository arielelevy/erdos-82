# E2_lib.jl — DP de perfiles sobre cotrees (frente E2, factory 2026-11-11)
#
# Tabla de un grafo G de orden n:  T[k+1, a+1], k = 0..n, a = 0..n-1
#   T[k+1,a+1] = min{ Δ(G[S]) : |S| = k, δ(G[S]) ≥ a }   (INF si no hay tal S; NEG si k = 0)
# Los predicados "δ ≥ a" y "Δ ≤ b" son monótonos, así que la tabla determina
#   Φ_G(a,b) = max{|S| : grados de G[S] en [a,b]}  y  h_D(G) = max{k : ∃a, T[k,a] − a ≤ D}.
const INF = Int8(100)
const NEG = Int8(-100)

k1table() = reshape(Int8[NEG, 0], 2, 1)        # K_1

function tunion(T1::Matrix{Int8}, T2::Matrix{Int8})
    n1 = size(T1, 2); n2 = size(T2, 2); n = n1 + n2
    T = fill(INF, n + 1, n)
    @inbounds for a in 0:n-1
        T[1, a+1] = NEG
        for k in 1:n
            best = INF
            for k1 in max(0, k - n2):min(k, n1)
                k2 = k - k1
                v1 = k1 == 0 ? NEG : (a < n1 ? T1[k1+1, a+1] : INF)
                v2 = k2 == 0 ? NEG : (a < n2 ? T2[k2+1, a+1] : INF)
                v = max(v1, v2)
                if v < best; best = v; end
            end
            T[k+1, a+1] = best
        end
    end
    T
end

function tjoin(T1::Matrix{Int8}, T2::Matrix{Int8})
    n1 = size(T1, 2); n2 = size(T2, 2); n = n1 + n2
    T = fill(INF, n + 1, n)
    @inbounds for a in 0:n-1
        T[1, a+1] = NEG
        for k in 1:n
            best = INF
            for k1 in max(0, k - n2):min(k, n1)
                k2 = k - k1
                v1 = NEG
                if k1 > 0
                    a1 = max(a - k2, 0)
                    v1 = a1 < n1 ? T1[k1+1, a1+1] : INF
                    if v1 != INF; v1 += Int8(k2); end
                end
                v2 = NEG
                if k2 > 0
                    a2 = max(a - k1, 0)
                    v2 = a2 < n2 ? T2[k2+1, a2+1] : INF
                    if v2 != INF; v2 += Int8(k1); end
                end
                v = max(v1, v2)
                if v < best; best = v; end
            end
            T[k+1, a+1] = best
        end
    end
    T
end

# tabla del complemento: grados d ↦ k−1−d dentro de cada S
function tcompl(T::Matrix{Int8})
    n = size(T, 2)
    C = fill(INF, n + 1, n)
    @inbounds for a in 0:n-1
        C[1, a+1] = NEG
        for k in 1:n
            a > k - 1 && continue
            lim = k - 1 - a
            # mayor x en 0..lim con T[k,x] ≤ lim  (T no decreciente en x)
            xbest = -1
            for x in 0:lim
                if T[k+1, x+1] <= lim; xbest = x; else; break; end
            end
            if xbest >= 0; C[k+1, a+1] = Int8(k - 1 - xbest); end
        end
    end
    C
end

# (δ, Δ) del grafo entero
function degrange(T::Matrix{Int8})
    n = size(T, 2)
    d = 0
    for a in 0:n-1
        if T[n+1, a+1] != INF; d = a; else; break; end
    end
    (d, Int(T[n+1, d+1]))
end

# h_D para D = 0..n-1 (vector de largo n)
function hvec(T::Matrix{Int8})
    n = size(T, 2)
    h = zeros(Int, n)
    # mejor k para cada spread exacto mínimo
    @inbounds for k in 1:n, a in 0:n-1
        v = T[k+1, a+1]
        v == INF && continue
        sp = max(Int(v) - a, 0)
        if k > h[sp+1]; h[sp+1] = k; end
    end
    for D in 1:n-1
        if h[D+1] < h[D]; h[D+1] = h[D]; end
    end
    h
end

# Φ(a,b) = max{k : T[k,a] ≤ b}
function phi(T::Matrix{Int8}, a::Int, b::Int)
    n = size(T, 2)
    aa = max(a, 0)
    aa > n - 1 && return 0
    b < aa && return 0
    for k in n:-1:1
        if T[k+1, aa+1] <= b; return k; end
    end
    0
end

# ---------- cotrees explícitos: (:leaf,), (:u, hijos), (:j, hijos) ----------
struct CT
    op::Symbol            # :leaf, :u, :j
    ch::Vector{CT}
end
leaf() = CT(:leaf, CT[])
ctorder(t::CT) = t.op == :leaf ? 1 : sum(ctorder(c) for c in t.ch)
function cttable(t::CT)
    t.op == :leaf && return k1table()
    T = cttable(t.ch[1])
    for i in 2:length(t.ch)
        T = t.op == :u ? tunion(T, cttable(t.ch[i])) : tjoin(T, cttable(t.ch[i]))
    end
    T
end
# adyacencia (máscaras UInt64)
function ctadj(t::CT)
    if t.op == :leaf; return UInt64[0]; end
    adj = UInt64[];
    for c in t.ch
        g = ctadj(c); off = length(adj)
        if t.op == :j
            newmask = ((UInt64(1) << length(g)) - 1) << off
            oldmask = (UInt64(1) << off) - 1
            for i in 1:off; adj[i] |= newmask; end
            for x in g; push!(adj, (x << off) | oldmask); end
        else
            for x in g; push!(adj, x << off); end
        end
    end
    adj
end
function ctstr(t::CT)
    t.op == :leaf && return "1"
    # comprime hojas repetidas
    nl = count(c -> c.op == :leaf, t.ch)
    parts = String[]
    if nl > 0; push!(parts, t.op == :u ? "I$nl" : "K$nl"); end
    for c in t.ch
        c.op == :leaf && continue
        push!(parts, ctstr(c))
    end
    (t.op == :u ? "U(" : "J(") * join(parts, ",") * ")"
end

# tabla por fuerza bruta desde adyacencia
function brutetable(adj::Vector{UInt64})
    n = length(adj)
    T = fill(INF, n + 1, n)
    T[1, :] .= NEG
    for S in UInt64(1):(UInt64(1) << n) - 1
        k = count_ones(S); mn = 1000; mx = -1
        for i in 1:n
            if (S >> (i-1)) & 1 == 1
                d = count_ones(adj[i] & S)
                mn = min(mn, d); mx = max(mx, d)
            end
        end
        for a in 0:mn
            if mx < T[k+1, a+1]; T[k+1, a+1] = Int8(mx); end
        end
    end
    T
end
