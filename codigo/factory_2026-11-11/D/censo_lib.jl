# Frente D (factory 2026-11-11) -- biblioteca del censo exacto.
# Julia sin paquetes. Grafos de orden n <= 16 como vector de mascaras de adyacencia
# (vertice v = bit v-1). Todo es exhaustivo sobre los 2^n subconjuntos.
#
# Definiciones (las del encargo):
#   spread(H) = Delta - delta
#   F(H)      = max |U| con H[U] regular (inducido)
#   h(H)      = max |S| con spread(H[S]) <= floor(spread(H)/2)   (solo si spread(H) > 1)
#   retencion = h(H)/|H|

# ---------------------------------------------------------------- canonizacion
mutable struct CanonWS
    col::Vector{Int}
    sig::Vector{UInt64}
    tmp::Vector{UInt64}
    poscol::Vector{Int}
    perm::Vector{Int}
    best::UInt64
end
CanonWS() = CanonWS(zeros(Int, 16), zeros(UInt64, 16), zeros(UInt64, 16), zeros(Int, 16), zeros(Int, 16), typemax(UInt64))

# reemplaza sig por rangos (0..c-1) en col; devuelve c
function rank_colors!(ws::CanonWS, n::Int)
    @inbounds for v in 1:n
        ws.tmp[v] = ws.sig[v]
    end
    sort!(view(ws.tmp, 1:n))
    c = 0
    @inbounds for i in 1:n
        if i == 1 || ws.tmp[i] != ws.tmp[i-1]
            c += 1
            ws.tmp[c] = ws.tmp[i]
        end
    end
    @inbounds for v in 1:n
        s = ws.sig[v]
        r = 0
        for i in 1:c
            if ws.tmp[i] == s
                r = i - 1
                break
            end
        end
        ws.col[v] = r
    end
    return c
end

function canon_dfs!(ws::CanonWS, adj::Vector{UInt32}, n::Int, T::Int, j::Int, used::UInt32, key::UInt64)
    if j > n
        if key < ws.best
            ws.best = key
        end
        return
    end
    pc = ws.poscol[j]
    nb = (j * (j - 1)) >> 1
    lim = ws.best >> (T - nb)
    @inbounds for v in 1:n
        if (used >> (v - 1)) & 1 == 0 && ws.col[v] == pc
            bits = UInt64(0)
            for i in 1:j-1
                bits = (bits << 1) | UInt64((adj[ws.perm[i]] >> (v - 1)) & 1)
            end
            k2 = (key << (j - 1)) | bits
            if k2 > lim
                continue
            end
            ws.perm[j] = v
            canon_dfs!(ws, adj, n, T, j + 1, used | (UInt32(1) << (v - 1)), k2)
            lim = ws.best >> (T - nb)
        end
    end
    return
end

# clave canonica: minimo, sobre las permutaciones compatibles con la particion
# ordenada de refinamiento de colores (1-WL, invariante por isomorfismo), de los
# bits del triangulo superior en orden graph6 (columna por columna).
function canon(adj::Vector{UInt32}, n::Int, ws::CanonWS)::UInt64
    @inbounds for v in 1:n
        ws.sig[v] = UInt64(count_ones(adj[v]))
    end
    nc = rank_colors!(ws, n)
    while true
        @inbounds for v in 1:n
            s = UInt64(ws.col[v]) << 44
            a = adj[v]
            while a != 0
                u = trailing_zeros(a) + 1
                s += UInt64(1) << (4 * ws.col[u])
                a &= a - UInt32(1)
            end
            ws.sig[v] = s
        end
        nc2 = rank_colors!(ws, n)
        if nc2 == nc
            break
        end
        nc = nc2
    end
    @inbounds for v in 1:n
        ws.poscol[v] = ws.col[v]
    end
    sort!(view(ws.poscol, 1:n))
    ws.best = typemax(UInt64)
    T = (n * (n - 1)) >> 1
    canon_dfs!(ws, adj, n, T, 1, UInt32(0), UInt64(0))
    return ws.best
end

function key_to_adj!(adj::Vector{UInt32}, key::UInt64, n::Int)
    T = (n * (n - 1)) >> 1
    @inbounds for v in 1:n
        adj[v] = 0
    end
    pos = T
    @inbounds for j in 2:n
        for i in 1:j-1
            pos -= 1
            if (key >> pos) & 1 == 1
                adj[i] |= UInt32(1) << (j - 1)
                adj[j] |= UInt32(1) << (i - 1)
            end
        end
    end
    return adj
end

function adj_to_g6(adj::Vector{UInt32}, n::Int)
    io = IOBuffer()
    write(io, Char(63 + n))
    acc = 0
    nb = 0
    for j in 2:n, i in 1:j-1
        acc = (acc << 1) | Int((adj[i] >> (j - 1)) & 1)
        nb += 1
        if nb == 6
            write(io, Char(63 + acc))
            acc = 0
            nb = 0
        end
    end
    if nb > 0
        acc <<= (6 - nb)
        write(io, Char(63 + acc))
    end
    return String(take!(io))
end

function g6_to_adj(s::AbstractString)
    n = Int(s[1]) - 63
    adj = zeros(UInt32, n)
    bits = Int[]
    for c in s[2:end]
        x = Int(c) - 63
        for b in 5:-1:0
            push!(bits, (x >> b) & 1)
        end
    end
    p = 0
    for j in 2:n, i in 1:j-1
        p += 1
        if bits[p] == 1
            adj[i] |= UInt32(1) << (j - 1)
            adj[j] |= UInt32(1) << (i - 1)
        end
    end
    return adj, n
end

function edges_str(adj::Vector{UInt32}, n::Int)
    parts = String[]
    for i in 1:n, j in i+1:n
        if (adj[i] >> (j - 1)) & 1 == 1
            push!(parts, "$(i)-$(j)")
        end
    end
    return join(parts, " ")
end

# ---------------------------------------------------------------- generacion
# Aumento por un vertice de grado MAXIMO: todo grafo H de orden n tiene un vertice v
# de grado maximo y H-v es un grafo de orden n-1, asi que basta extender cada grafo
# de orden n-1 por vecindades N con |N| >= deg(u)+[u en N] para todo u.
function extend_level(keys_prev::Vector{UInt64}, n::Int, nchunks::Int)
    np = length(keys_prev)
    sets = [Set{UInt64}() for _ in 1:nchunks]
    Threads.@threads for c in 1:nchunks
        ws = CanonWS()
        adjp = zeros(UInt32, 16)
        adj = zeros(UInt32, 16)
        loc = sets[c]
        for idx in c:nchunks:np
            key_to_adj!(adjp, keys_prev[idx], n - 1)
            for N in UInt32(0):UInt32((1 << (n - 1)) - 1)
                k = count_ones(N)
                ok = true
                for u in 1:n-1
                    if count_ones(adjp[u]) + Int((N >> (u - 1)) & 1) > k
                        ok = false
                        break
                    end
                end
                ok || continue
                for u in 1:n-1
                    adj[u] = adjp[u] | (((N >> (u - 1)) & 1) << (n - 1))
                end
                adj[n] = N
                push!(loc, canon(adj, n, ws))
            end
        end
    end
    all = Set{UInt64}()
    for s in sets
        union!(all, s)
    end
    v = collect(all)
    sort!(v)
    return v
end

# ---------------------------------------------------------------- estadisticas exactas
struct GStats
    m::Int        # aristas
    dmin::Int
    dmax::Int
    spread::Int
    F::Int
    D::Int        # floor(spread/2)
    h::Int        # halving optimo (-1 si spread <= 1)
    hmask::UInt32 # un S optimo
    nopt::Int     # numero de S optimos
    prime::Bool   # sin modulo no trivial (2 <= |M| <= n-1)
    maxmod::Int   # mayor modulo propio no trivial (0 si primo)
    nmod::Int     # numero de modulos no triviales
    tcls::Int     # clases de gemelos verdaderos (tamano >= 2)
    fcls::Int     # clases de gemelos falsos (tamano >= 2)
    tverts::Int   # vertices en alguna clase de gemelos
    mindist::Int  # min Hamming entre filas de vecindad, excluyendo el par
    npairs1::Int  # pares con distancia <= 1
    dhalf::Int    # min F(G) sobre inducidos |G| >= n/2
    dquart::Int   # min F(G) sobre inducidos |G| >= n/4
end

# buf: Vector{UInt8} de largo >= 2^n (F de cada inducido); sp: spread de cada inducido
function gstats(adj::Vector{UInt32}, n::Int, Fsub::Vector{UInt8}, sp::Vector{UInt8})
    full = UInt32((1 << n) - 1)
    m = 0
    dmin = n
    dmax = 0
    for v in 1:n
        d = count_ones(adj[v])
        m += d
        dmin = min(dmin, d)
        dmax = max(dmax, d)
    end
    m >>= 1
    spread = dmax - dmin
    D = spread >> 1
    Fsub[1] = 0
    sp[1] = 0
    h = 0
    hmask = UInt32(0)
    nopt = 0
    @inbounds for mask in UInt32(1):full
        lo = 99
        hi = 0
        best = 0
        a = mask
        while a != 0
            v = trailing_zeros(a) + 1
            a &= a - UInt32(1)
            d = count_ones(adj[v] & mask)
            lo = min(lo, d)
            hi = max(hi, d)
            f = Int(Fsub[(mask⊻(UInt32(1)<<(v-1)))+1])
            best = max(best, f)
        end
        s = hi - lo
        sz = count_ones(mask)
        sp[mask+1] = UInt8(s)
        Fsub[mask+1] = UInt8(s == 0 ? sz : best)
        if s <= D
            if sz > h
                h = sz
                hmask = mask
                nopt = 1
            elseif sz == h
                nopt += 1
            end
        end
    end
    F = Int(Fsub[full+1])
    # descenso
    kh = (n + 1) >> 1           # ceil(n/2)
    kq = (n + 3) >> 2           # ceil(n/4)
    dhalf = 99
    dquart = 99
    @inbounds for mask in UInt32(1):full
        sz = count_ones(mask)
        if sz == kh
            dhalf = min(dhalf, Int(Fsub[mask+1]))
        end
        if sz == kq
            dquart = min(dquart, Int(Fsub[mask+1]))
        end
    end
    # modulos
    maxmod = 0
    nmod = 0
    @inbounds for mask in UInt32(3):full
        sz = count_ones(mask)
        (sz < 2 || sz > n - 1) && continue
        ok = true
        a = full & ~mask
        while a != 0
            v = trailing_zeros(a) + 1
            a &= a - UInt32(1)
            x = adj[v] & mask
            if x != 0 && x != mask
                ok = false
                break
            end
        end
        if ok
            nmod += 1
            maxmod = max(maxmod, sz)
        end
    end
    # gemelos y casi-gemelos
    mindist = 99
    npairs1 = 0
    tw_true = UInt32(0)   # vertices con algun gemelo verdadero
    tw_false = UInt32(0)
    tcls = 0
    fcls = 0
    for u in 1:n
        bu = UInt32(1) << (u - 1)
        firstT = true
        firstF = true
        for v in 1:n
            v == u && continue
            bv = UInt32(1) << (v - 1)
            d = count_ones((adj[u] ⊻ adj[v]) & ~(bu | bv))
            if v > u
                mindist = min(mindist, d)
                if d <= 1
                    npairs1 += 1
                end
            end
            if d == 0
                if adj[u] & bv != 0
                    tw_true |= bu
                    if v < u
                        firstT = false
                    end
                else
                    tw_false |= bu
                    if v < u
                        firstF = false
                    end
                end
            end
        end
        if (tw_true & bu) != 0 && firstT
            tcls += 1
        end
        if (tw_false & bu) != 0 && firstF
            fcls += 1
        end
    end
    tverts = count_ones(tw_true | tw_false)
    return GStats(m, dmin, dmax, spread, F, D, spread > 1 ? h : -1, spread > 1 ? hmask : UInt32(0),
        spread > 1 ? nopt : 0, nmod == 0, maxmod, nmod, tcls, fcls, tverts, mindist, npairs1, dhalf, dquart)
end

const CSV_HEADER = "g6,n,m,dmin,dmax,spread,F,D,h,hmask,nopt,prime,maxmod,nmod,tcls,fcls,tverts,mindist,npairs1,dhalf,dquart"
function csv_row(g6::String, n::Int, s::GStats)
    return string(g6, ",", n, ",", s.m, ",", s.dmin, ",", s.dmax, ",", s.spread, ",", s.F, ",", s.D, ",", s.h, ",",
        s.hmask, ",", s.nopt, ",", s.prime ? 1 : 0, ",", s.maxmod, ",", s.nmod, ",", s.tcls, ",", s.fcls, ",",
        s.tverts, ",", s.mindist, ",", s.npairs1, ",", s.dhalf, ",", s.dquart)
end
