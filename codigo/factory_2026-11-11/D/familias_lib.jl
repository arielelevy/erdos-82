# Frente D -- instrumento para familias dirigidas (orden <= 24), fuerza bruta sobre 2^n subconjuntos.
include(joinpath(@__DIR__, "censo_lib.jl"))

function spread_of(adj::Vector{UInt32}, n::Int)
    lo = 99; hi = 0
    for v in 1:n
        d = count_ones(adj[v]); lo = min(lo, d); hi = max(hi, d)
    end
    return hi - lo
end

# barre las mascaras [lo_mask, hi_mask]; devuelve (h, hmask, F)
function scan_range(adj::Vector{UInt32}, n::Int, D::Int, lo_mask::UInt32, hi_mask::UInt32)
    h = 0; hm = UInt32(0); F = 0
    @inbounds for mask in lo_mask:hi_mask
        sz = count_ones(mask)
        sz <= F && continue          # h >= F siempre: nada que ganar
        lo = 99; hi = 0
        a = mask
        while a != 0
            v = trailing_zeros(a) + 1
            a &= a - UInt32(1)
            d = count_ones(adj[v] & mask)
            lo = min(lo, d); hi = max(hi, d)
            hi - lo > D && break
        end
        s = hi - lo
        if s <= D && sz > h
            h = sz; hm = mask
        end
        if s == 0 && sz > F     # (si D = 0 el corte anticipado no afecta: s == 0 exige recorrido completo)
            F = sz
        end
    end
    return h, hm, F
end

# OJO: con D >= 1 el corte anticipado ocurre solo cuando hi-lo > D >= 1, asi que s == 0 nunca se
# pierde. Con D = 0 el corte ocurre con hi-lo >= 1, tampoco se pierde.
function halving_F_brute(adj::Vector{UInt32}, n::Int)
    D = spread_of(adj, n) >> 1
    h, hm, F = scan_range(adj, n, D, UInt32(1), UInt32((1 << n) - 1))
    return h, F, hm
end

function halving_F_brute_par(adj::Vector{UInt32}, n::Int)
    D = spread_of(adj, n) >> 1
    nch = 64
    total = UInt64(1) << n
    res = Vector{Tuple{Int,UInt32,Int}}(undef, nch)
    Threads.@threads for c in 1:nch
        lo = UInt32(max(1, (total * (c - 1)) ÷ nch))
        hi = UInt32((total * c) ÷ nch - 1)
        res[c] = scan_range(adj, n, D, lo, hi)
    end
    h = 0; hm = UInt32(0); F = 0
    for (a, b, c) in res
        if a > h
            h = a; hm = b
        end
        F = max(F, c)
    end
    return h, F, hm
end

# modulos por clausura de pares: primo <=> toda clausura de par es V. Devuelve
# (primo, tamano de la menor clausura propia de un par [0 si primo], numero de pares con clausura propia)
function modules_pairs(adj::Vector{UInt32}, n::Int)
    full = UInt32((1 << n) - 1)
    minc = 99; np = 0
    for u in 1:n, v in u+1:n
        M = (UInt32(1) << (u - 1)) | (UInt32(1) << (v - 1))
        changed = true
        while changed && M != full
            changed = false
            a = full & ~M
            while a != 0
                w = trailing_zeros(a) + 1
                a &= a - UInt32(1)
                x = adj[w] & M
                if x != 0 && x != M
                    M |= UInt32(1) << (w - 1)
                    changed = true
                end
            end
        end
        if M != full
            np += 1
            minc = min(minc, count_ones(M))
        end
    end
    return np == 0, (np == 0 ? 0 : minc), np
end

function mindist_of(adj::Vector{UInt32}, n::Int)
    md = 99; ntw = 0
    for u in 1:n, v in u+1:n
        d = count_ones((adj[u] ⊻ adj[v]) & ~((UInt32(1) << (u - 1)) | (UInt32(1) << (v - 1))))
        md = min(md, d)
        d == 0 && (ntw += 1)
    end
    return md, ntw
end

# ---------------------------------------------------------------- constructores
# sustitucion: cociente Q (q vertices), parts[i] = (adj, n_i) reemplaza al vertice i
function substitute(Q::Vector{UInt32}, q::Int, parts::Vector{Tuple{Vector{UInt32},Int}})
    off = zeros(Int, q + 1)
    for i in 1:q
        off[i+1] = off[i] + parts[i][2]
    end
    nt = off[q+1]
    nt <= 32 || error("orden > 32")
    adj = zeros(UInt32, nt)
    for i in 1:q
        (P, ni) = parts[i]
        blockmask = UInt32(0)
        for j in 1:q
            if (Q[i] >> (j - 1)) & 1 == 1
                blockmask |= (UInt32((UInt64(1) << parts[j][2]) - 1)) << off[j]
            end
        end
        for a in 1:ni
            adj[off[i]+a] = (P[a] << off[i]) | blockmask
        end
    end
    return adj, nt
end

function graph_from_edges(n::Int, edges)
    adj = zeros(UInt32, n)
    for (i, j) in edges
        adj[i] |= UInt32(1) << (j - 1)
        adj[j] |= UInt32(1) << (i - 1)
    end
    return adj
end

empty_graph(r) = zeros(UInt32, r)
complete_graph(r) = UInt32[(UInt32((1 << r) - 1)) & ~(UInt32(1) << (i - 1)) for i in 1:r]
const P4 = graph_from_edges(4, [(1, 2), (2, 3), (3, 4)])

# rG = I_r[G] (r copias disjuntas);  K_r[G] = r copias unidas por join
rcopies(G, n, r) = substitute(empty_graph(r), r, [(G, n) for _ in 1:r])
rjoin(G, n, r) = substitute(complete_graph(r), r, [(G, n) for _ in 1:r])

# H_r(G) = P4[rG, K_r[G], K_r[G], rG]  (punta, centro, centro, punta)
function build_Hr(G::Vector{UInt32}, n::Int, r::Int)
    tip = rcopies(G, n, r)
    cen = rjoin(G, n, r)
    return substitute(P4, 4, [tip, cen, cen, tip])
end

# Q_t: altos K_t (vertices 1..t), bajos I_t (t+1..2t), cruce t/2-regular.
#  cruce "ciclo": alto i ~ bajo i, i+1, ..., i+t/2-1 (mod t)   (t=2: P4; t=4: cruce C8)
#  cruce "bloques": dos bloques K_{t/2,t/2}                     (t=2r da el cociente de H_r)
function build_Qt(t::Int, cruce::Symbol)
    edges = Tuple{Int,Int}[]
    for i in 1:t, j in i+1:t
        push!(edges, (i, j))
    end
    for i in 1:t
        if cruce == :ciclo
            for k in 0:(t ÷ 2 - 1)
                push!(edges, (i, t + 1 + mod(i - 1 + k, t)))
            end
        else
            half = t ÷ 2
            blk = (i - 1) ÷ half
            for j in 1:half
                push!(edges, (i, t + blk * half + j))
            end
        end
    end
    return graph_from_edges(2t, edges), 2t
end

function Qt_of_G(t::Int, cruce::Symbol, G::Vector{UInt32}, n::Int)
    Q, q = build_Qt(t, cruce)
    return substitute(Q, q, [(G, n) for _ in 1:q])
end

function flip!(adj::Vector{UInt32}, i::Int, j::Int)
    adj[i] ⊻= UInt32(1) << (j - 1)
    adj[j] ⊻= UInt32(1) << (i - 1)
    return adj
end
