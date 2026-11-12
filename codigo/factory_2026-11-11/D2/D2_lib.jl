# Frente D2 (factory 2026-11-11) -- biblioteca exacta por branch-and-bound. Julia sin paquetes.
# Grafos de orden n <= 64: vector de mascaras UInt64 (vertice v = bit v-1).
#
# Definiciones (las del encargo):
#   spread(H) = Delta - delta
#   F(H)      = max |U| con H[U] regular (inducido)            = ventana con D = 0
#   h(H)      = max |S| con spread(H[S]) <= floor(spread(H)/2)  = ventana con D = floor(spread/2)
#   F^{<=1}(H)= max |S| con spread(H[S]) <= 1                   = ventana con D = 1
#
# Rutina unica: busqueda de S (S0 ⊆ S ⊆ S0 ∪ U0) con spread(H[S]) <= D.
#   Poda exacta: para v en S, lo(v) = grado en S, up(v) = grado en S∪U. El grado final de v cae en
#   [lo(v), up(v)], asi que hace falta max lo - min up <= D. Un u de U se descarta si incluirlo viola
#   eso. Si H[S∪U] ya tiene spread <= D, S∪U es el maximo del subarbol.
const M = UInt64
bit(v::Int) = M(1) << (v - 1)
fullmask(n::Int) = n == 64 ? typemax(M) : (M(1) << n) - M(1)

mutable struct BB
    adj::Vector{M}
    D::Int
    mode::Int        # 1 = maximo; 2 = maximo + numero de optimos; 3 = enumerar todos los de tamano >= K
    K::Int
    best::Int
    bestmask::M
    count::Int
    countcap::Int
    stopfirst::Bool
    stop::Bool
    nodes::Int
    nodecap::Int
    aborted::Bool
    abortat::Int     # modos 1 y 2: cortar apenas aparece un S de tamano >= abortat
    hist::Vector{Int}
end
BB(adj, D, mode; K=0, best=0, countcap=typemax(Int), stopfirst=false, nodecap=typemax(Int), abortat=typemax(Int)) =
    BB(adj, D, mode, K, best, M(0), 0, countcap, stopfirst, false, 0, nodecap, false, abortat, zeros(Int, 66))

@inline function record!(bb::BB, T::M)
    sz = count_ones(T)
    if sz >= bb.abortat
        bb.best = max(bb.best, sz); bb.bestmask = T; bb.stop = true
        return
    end
    if bb.mode == 1
        if sz > bb.best
            bb.best = sz; bb.bestmask = T
            bb.stopfirst && (bb.stop = true)
        end
    elseif bb.mode == 2
        if sz > bb.best
            bb.best = sz; bb.bestmask = T; bb.count = 1
        elseif sz == bb.best
            bb.count += 1
            if bb.count >= bb.countcap
                bb.mode = 1          # saturado: de aca en mas solo interesa mejorar
            end
        end
    else
        if sz >= bb.K
            bb.count += 1; bb.bestmask = T
            sz > bb.best && (bb.best = sz)
            bb.count >= bb.countcap && (bb.stop = true)
        end
    end
    return
end

function rec!(bb::BB, S::M, U::M)
    bb.stop && return
    bb.nodes += 1
    if bb.nodes > bb.nodecap
        bb.aborted = true; bb.stop = true
        return
    end
    adj = bb.adj; D = bb.D
    T = S | U
    @inbounds while true
        T = S | U
        need = bb.mode == 1 ? bb.best + 1 : (bb.mode == 2 ? max(bb.best, 1) : bb.K)
        count_ones(T) < need && return
        maxlo = -1; minup = 1000
        a = S
        while a != 0
            v = trailing_zeros(a) + 1; a &= a - M(1)
            lo = count_ones(adj[v] & S); up = count_ones(adj[v] & T)
            lo > maxlo && (maxlo = lo)
            up < minup && (minup = up)
        end
        maxlo - minup > D && return
        removed = false
        a = U
        while a != 0
            u = trailing_zeros(a) + 1; a &= a - M(1)
            lo = count_ones(adj[u] & S); up = count_ones(adj[u] & T)
            if lo - minup > D || maxlo - up > D
                U &= ~bit(u); removed = true
            end
        end
        removed || break
    end
    if U == 0
        record!(bb, S)
        return
    end
    # Cota por ventana de grados en T: si se conservan >= need vertices de T se quitan a lo sumo
    # r = |T| - need, y cada conservado termina con grado en [degT - r, degT]. Entonces los grados en T
    # de los conservados caben en una ventana de ancho D + r (que contiene a todos los de S).
    minT = 1000; maxT = -1
    hist = bb.hist
    @inbounds while true
        T = S | U
        need = bb.mode == 1 ? bb.best + 1 : max(bb.best, 1)
        nT = count_ones(T)
        nT < need && return
        W = D + nT - need
        fill!(hist, 0)
        minT = 1000; maxT = -1; sLo = 1000; sHi = -1
        a = T
        while a != 0
            v = trailing_zeros(a) + 1; a &= a - M(1)
            d = count_ones(adj[v] & T)
            hist[d+1] += 1
            d < minT && (minT = d)
            d > maxT && (maxT = d)
            if (S >> (v - 1)) & 1 == 1
                d < sLo && (sLo = d)
                d > sHi && (sHi = d)
            end
        end
        maxT - minT <= W && break
        if sHi >= 0
            sHi - sLo > W && return
            alo = max(sHi - W, 0); ahi = sLo
        else
            alo = minT; ahi = maxT - W
        end
        # mejor ventana [a, a+W], a en [alo, ahi]
        bestw = 0
        cur = 0
        for d in alo:min(alo + W, maxT)
            cur += hist[d+1]
        end
        bestw = cur
        for a0 in alo+1:ahi
            cur -= hist[a0]
            a0 + W <= maxT && (cur += hist[a0+W+1])
            cur > bestw && (bestw = cur)
        end
        bestw < need && return
        removed = false
        if sHi >= 0
            a = U
            while a != 0
                u = trailing_zeros(a) + 1; a &= a - M(1)
                d = count_ones(adj[u] & T)
                if d < sHi - W || d > sLo + W
                    U &= ~bit(u); removed = true
                end
            end
        end
        removed || break
    end
    if U == 0
        rec!(bb, S, U)     # re-evaluar con la poda exacta
        return
    end
    # rama: el u de U con grado en T mas lejos del centro
    mid2 = minT + maxT
    bu = 0; bdev = -1
    a = U
    @inbounds while a != 0
        u = trailing_zeros(a) + 1; a &= a - M(1)
        dev = abs(2 * count_ones(adj[u] & T) - mid2)
        if dev > bdev
            bdev = dev; bu = u
        end
    end
    U2 = U & ~bit(bu)
    if bb.mode == 3 && maxT - minT <= D
        # T ya contado; el resto del subarbol son subconjuntos propios: excluir bu, o incluirlo con U2 != T\S
        rec3_proper!(bb, S, U, bu)
        return
    end
    rec!(bb, S, U2)                 # excluir
    rec!(bb, S | bit(bu), U2)       # incluir
    return
end

# modo 3 cuando T = S ∪ U ya fue contado: enumerar los subconjuntos propios sin recontar T.
# Se hace por la via simple: enumeracion plana sin atajo.
function rec3_proper!(bb::BB, S::M, U::M, bu::Int)
    rec3_flat!(bb, S, U, true)
    return
end
# enumeracion sin atajo; si skipfull, no cuenta la hoja S ∪ U completa (ya contada)
function rec3_flat!(bb::BB, S::M, U::M, skipfull::Bool)
    bb.stop && return
    bb.nodes += 1
    adj = bb.adj; D = bb.D
    T = S | U
    count_ones(T) < bb.K && return
    maxlo = -1; minup = 1000
    a = S
    @inbounds while a != 0
        v = trailing_zeros(a) + 1; a &= a - M(1)
        lo = count_ones(adj[v] & S); up = count_ones(adj[v] & T)
        lo > maxlo && (maxlo = lo)
        up < minup && (minup = up)
    end
    maxlo - minup > D && return
    if U == 0
        skipfull || record!(bb, S)
        return
    end
    u = trailing_zeros(U) + 1
    U2 = U & ~bit(u)
    rec3_flat!(bb, S, U2, false)
    rec3_flat!(bb, S | bit(u), U2, skipfull)
    return
end

# ---------------------------------------------------------------- interfaz
function degs_spread(adj::Vector{M}, n::Int)
    lo = 1000; hi = -1
    @inbounds for v in 1:n
        d = count_ones(adj[v]); lo = min(lo, d); hi = max(hi, d)
    end
    return lo, hi, hi - lo
end
spread_of(adj, n) = degs_spread(adj, n)[3]

# maximo |S| con spread(H[S]) <= D, y numero de S optimos (tope countcap)
function win_max_count(adj::Vector{M}, n::Int, D::Int; init::Int=0, countcap::Int=4096, forced::M=M(0), nodecap::Int=typemax(Int), abortat::Int=typemax(Int))
    bb = BB(adj, D, 2; best=init, countcap=countcap, nodecap=nodecap, abortat=abortat)
    rec!(bb, forced, fullmask(n) & ~forced)
    return bb.best, bb.count, bb.bestmask, bb
end
function win_max(adj::Vector{M}, n::Int, D::Int; init::Int=0, forced::M=M(0), nodecap::Int=typemax(Int))
    bb = BB(adj, D, 1; best=init, nodecap=nodecap)
    rec!(bb, forced, fullmask(n) & ~forced)
    return bb.best, bb.bestmask, bb
end
# decision: existe S ⊇ forced, |S| >= k, spread <= D ?
function win_exists(adj::Vector{M}, n::Int, D::Int, k::Int; forced::M=M(0), nodecap::Int=typemax(Int))
    bb = BB(adj, D, 1; best=k - 1, stopfirst=true, nodecap=nodecap)
    rec!(bb, forced, fullmask(n) & ~forced)
    return bb.best >= k, bb.bestmask, bb
end
# numero de S ⊇ forced, |S| >= K, con spread <= D (enumeracion completa)
function win_count_all(adj::Vector{M}, n::Int, D::Int, K::Int; forced::M=M(0), countcap::Int=typemax(Int))
    bb = BB(adj, D, 3; K=K, countcap=countcap)
    rec3_flat!(bb, forced, fullmask(n) & ~forced, false)
    return bb.count, bb.bestmask, bb.best
end

Fmax(adj, n; init=0) = win_max(adj, n, 0; init=init)[1]
F1max(adj, n; init=0) = win_max(adj, n, 1; init=init)[1]
function halving(adj, n)
    s = spread_of(adj, n)
    D = s >> 1
    h, c, m, _ = win_max_count(adj, n, D)
    return s, D, h, c, m
end

# fuerza bruta de referencia (n <= 22) para validar el B&B: (max, numero de optimos) con spread <= D
function brute_max_count(adj::Vector{M}, n::Int, D::Int)
    best = 0; cnt = 0
    for mask in M(1):fullmask(n)
        sz = count_ones(mask)
        sz < best && continue
        lo = 1000; hi = -1
        a = mask
        @inbounds while a != 0
            v = trailing_zeros(a) + 1; a &= a - M(1)
            d = count_ones(adj[v] & mask)
            d < lo && (lo = d); d > hi && (hi = d)
            hi - lo > D && break
        end
        if hi - lo <= D
            if sz > best
                best = sz; cnt = 1
            else
                cnt += 1
            end
        end
    end
    return best, cnt
end
function brute_count_all(adj::Vector{M}, n::Int, D::Int, K::Int, forced::M)
    cnt = 0
    for mask in M(1):fullmask(n)
        (mask & forced) == forced || continue
        count_ones(mask) >= K || continue
        lo = 1000; hi = -1
        a = mask
        @inbounds while a != 0
            v = trailing_zeros(a) + 1; a &= a - M(1)
            d = count_ones(adj[v] & mask)
            d < lo && (lo = d); d > hi && (hi = d)
        end
        hi - lo <= D && (cnt += 1)
    end
    return cnt
end

# ---------------------------------------------------------------- estructura
# primalidad por clausura de pares: (primo, tamano de la menor clausura propia [0 si primo])
function is_prime(adj::Vector{M}, n::Int)
    full = fullmask(n); minc = 0
    for u in 1:n, v in u+1:n
        Mk = bit(u) | bit(v)
        while Mk != full
            dif = M(0)
            r0 = adj[trailing_zeros(Mk)+1]
            a = Mk
            while a != 0
                w = trailing_zeros(a) + 1; a &= a - M(1)
                dif |= adj[w] ⊻ r0
            end
            dif &= full & ~Mk
            dif == 0 && break
            Mk |= dif
        end
        if Mk != full
            c = count_ones(Mk)
            (minc == 0 || c < minc) && (minc = c)
        end
    end
    return minc == 0, minc
end
function mindist_of(adj::Vector{M}, n::Int)
    md = 1000
    for u in 1:n, v in u+1:n
        d = count_ones((adj[u] ⊻ adj[v]) & ~(bit(u) | bit(v)))
        md = min(md, d)
    end
    return md
end
function hom_numbers(adj::Vector{M}, n::Int)   # (omega, alpha) por B&B simple
    function clq(ad)
        best = 0
        function go(R::Int, P::M)
            if P == 0
                R > best && (best = R); return
            end
            R + count_ones(P) <= best && return
            a = P
            while a != 0
                v = trailing_zeros(a) + 1; a &= a - M(1)
                R + count_ones(P) <= best && return
                go(R + 1, P & ad[v])
                P &= ~bit(v)
            end
        end
        go(0, fullmask(n))
        return best
    end
    full = fullmask(n)
    comp = M[(~adj[v]) & full & ~bit(v) for v in 1:n]
    return clq(adj), clq(comp)
end

# ---------------------------------------------------------------- E/S y constructores
flip!(adj::Vector{M}, i::Int, j::Int) = (adj[i] ⊻= bit(j); adj[j] ⊻= bit(i); adj)
hexrows(adj) = join((string(a, base=16) for a in adj), ".")
parse_hexrows(s) = M[parse(M, t, base=16) for t in split(strip(s), ".")]
function graph_from_edges(n::Int, edges)
    adj = zeros(M, n)
    for (i, j) in edges
        adj[i] |= bit(j); adj[j] |= bit(i)
    end
    return adj
end
function nedges(adj)
    return sum(count_ones, adj) ÷ 2
end
# sustitucion lexicografica R[G]: cada vertice de R se reemplaza por una copia de G
function lexprod(R::Vector{M}, r::Int, G::Vector{M}, g::Int)
    n = r * g
    n <= 64 || error("orden > 64")
    adj = zeros(M, n)
    gm = fullmask(g)
    for i in 1:r
        blk = M(0)
        for j in 1:r
            (R[i] >> (j - 1)) & 1 == 1 && (blk |= gm << ((j - 1) * g))
        end
        for a in 1:g
            adj[(i-1)*g+a] = (G[a] << ((i - 1) * g)) | blk
        end
    end
    return adj, n
end
function build_Qt(t::Int)       # K_t altos, I_t bajos, cruce ciclico t/2-regular
    edges = Tuple{Int,Int}[]
    for i in 1:t, j in i+1:t
        push!(edges, (i, j))
    end
    for i in 1:t, k in 0:(t÷2-1)
        push!(edges, (i, t + 1 + mod(i - 1 + k, t)))
    end
    return graph_from_edges(2t, edges), 2t
end
function parse_g6(s::AbstractString)
    b = [Int(c) - 63 for c in s]
    n = b[1]
    adj = zeros(M, n)
    k = 0
    for j in 2:n, i in 1:j-1
        byte = b[2+k÷6]; bitv = (byte >> (5 - k % 6)) & 1
        bitv == 1 && flip!(adj, i, j)
        k += 1
    end
    return adj, n
end
function paley(q::Int)
    sq = Set(mod(x * x, q) for x in 1:q-1)
    return graph_from_edges(q, [(i, j) for i in 1:q for j in i+1:q if mod(j - i, q) in sq])
end
cycle(n) = graph_from_edges(n, [(i, mod(i, n) + 1) for i in 1:n])
function petersen()
    e = Tuple{Int,Int}[]
    for i in 0:4
        push!(e, (i + 1, mod(i + 1, 5) + 1)); push!(e, (i + 1, i + 6)); push!(e, (i + 6, mod(i + 2, 5) + 6))
    end
    return graph_from_edges(10, e)
end
k33() = graph_from_edges(6, [(i, j) for i in 1:3 for j in 4:6])
function paley9()   # GF(9) = F3[i]: vertices (a,b); adyacentes si la diferencia es cuadrado no nulo
    els = [(a, b) for a in 0:2 for b in 0:2]
    mul(x, y) = (mod(x[1] * y[1] - x[2] * y[2], 3), mod(x[1] * y[2] + x[2] * y[1], 3))
    sq = Set(mul(x, x) for x in els if x != (0, 0))
    e = [(i, j) for i in 1:9 for j in i+1:9 if (mod(els[j][1] - els[i][1], 3), mod(els[j][2] - els[i][2], 3)) in sq]
    return graph_from_edges(9, e)
end

# RNG propio reproducible (xorshift64*), independiente de la version de Julia
mutable struct XS
    s::UInt64
end
XS(seed::Integer) = (x = XS(UInt64(seed) * 0x9E3779B97F4A7C15 + 0x1234567); for _ in 1:8; nxt!(x); end; x)
function nxt!(x::XS)
    s = x.s
    s ⊻= s >> 12; s ⊻= s << 25; s ⊻= s >> 27
    x.s = s
    return s * 0x2545F4914F6CDD1D
end
randint!(x::XS, n::Int) = Int(nxt!(x) % UInt64(n)) + 1
randf!(x::XS) = (nxt!(x) >> 11) * (1.0 / 9007199254740992.0)
function random_graph(x::XS, n::Int, p::Float64)
    adj = zeros(M, n)
    for i in 1:n, j in i+1:n
        randf!(x) < p && flip!(adj, i, j)
    end
    return adj
end
