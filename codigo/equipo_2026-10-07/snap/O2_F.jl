# O2_F.jl — F(G) exacto por branch & bound con bitsets (n <= 64), O2 equipo 2026-10-07.
# Autor: O2 (Claude Opus 5.5), sin gate. Validado contra fuerza bruta y CP-SAT (ver O2_validar.jl).
#
# F(G) = max |U| con G[U] regular (inducido). Para cada grado d se busca un U d-regular de
# tamano >= k con propagacion:
#   v in S con deg_S(v) == d          => sus vecinos candidatos salen
#   v in S con deg_S(v)+|N(v)∩C| == d => sus vecinos candidatos entran
#   candidato c con deg_S(c) > d      => c sale
# Modo conteo: numero EXACTO de U regulares de tamano exactamente k (cualquier d).

const W = UInt64
@inline bit(i) = W(1) << (i - 1)
@inline pc(x::W) = count_ones(x)

struct Grafo
    n::Int
    adj::Vector{W}
end

Grafo(A::AbstractMatrix) = begin
    n = size(A, 1)
    adj = zeros(W, n)
    for i in 1:n, j in 1:n
        if i != j && A[i, j] != 0
            adj[i] |= bit(j)
        end
    end
    Grafo(n, adj)
end

function matriz(g::Grafo)
    A = zeros(Int8, g.n, g.n)
    for i in 1:g.n, j in 1:g.n
        if (g.adj[i] >> (j - 1)) & 1 == 1
            A[i, j] = 1
        end
    end
    A
end

flip!(g::Grafo, i, j) = (g.adj[i] ⊻= bit(j); g.adj[j] ⊻= bit(i); g)

# propaga; devuelve (ok, S, C)
@inline function propagar(adj, S::W, C::W, d::Int, k::Int, kmax::Int)
    while true
        cambio = false
        x = C
        while x != 0
            c = trailing_zeros(x) + 1; x &= x - 1
            if pc(adj[c] & S) > d
                C &= ~bit(c); cambio = true
            end
        end
        x = S
        while x != 0
            v = trailing_zeros(x) + 1; x &= x - 1
            ds = pc(adj[v] & S)
            ds > d && return (false, S, C)
            av = adj[v] & C
            na = pc(av)
            ds + na < d && return (false, S, C)
            if na > 0
                if ds == d
                    C &= ~av; cambio = true
                elseif ds + na == d
                    S |= av; C &= ~av; cambio = true
                end
            end
        end
        pc(S) + pc(C) < k && return (false, S, C)
        pc(S) > kmax && return (false, S, C)
        cambio || return (true, S, C)
    end
end

# elige vertice para ramificar: vecino candidato de un v en S con menor holgura; si S vacio, el menor de C
@inline function elegir(adj, S::W, C::W, d::Int)
    mejor = 0; hol = typemax(Int)
    x = S
    while x != 0
        v = trailing_zeros(x) + 1; x &= x - 1
        av = adj[v] & C
        if av != 0
            h = pc(av) - (d - pc(adj[v] & S))
            if h < hol
                hol = h; mejor = trailing_zeros(av) + 1
            end
        end
    end
    mejor == 0 && (mejor = trailing_zeros(C) + 1)
    mejor
end

# busqueda de maximo para grado d: actualiza best[] (tamano y conjunto)
function maxrec!(adj, S::W, C::W, d::Int, best::Vector{Int}, bestS::Vector{W}, nodos::Vector{Int})
    nodos[1] += 1
    ok, S, C = propagar(adj, S, C, d, best[1] + 1, 64)
    ok || return
    if C == 0
        s = pc(S)
        if s > best[1] && s >= d + 1
            best[1] = s; bestS[1] = S
        end
        return
    end
    c = elegir(adj, S, C, d)
    maxrec!(adj, S | bit(c), C & ~bit(c), d, best, bestS, nodos)
    maxrec!(adj, S, C & ~bit(c), d, best, bestS, nodos)
end

"""F exacto. Devuelve (F, U testigo como bitmask, d)."""
function Fexacto(g::Grafo; lo::Int = 1)
    n = g.n
    todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    best = [max(lo - 1, 1)]; bestS = [W(1)]; bestd = 0
    # F >= 2 siempre (n>=2): una arista o una no-arista
    best[1] = min(n, 2) ; bestS[1] = n >= 2 ? (bit(1) | bit(2)) : W(1)
    nodos = [0]
    for d in 0:n-1
        d + 1 > n && break
        b0 = best[1]
        maxrec!(g.adj, W(0), todos, d, best, bestS, nodos)
        best[1] > b0 && (bestd = d)
    end
    if bestd == 0 && best[1] == 2
        bestd = (g.adj[1] >> 1) & 1 == 1 ? 1 : 0
    end
    best[1], bestS[1], bestd
end

# conteo de U regulares de tamano EXACTO k, grado d
function cntrec(adj, S::W, C::W, d::Int, k::Int)
    ok, S, C = propagar(adj, S, C, d, k, k)
    ok || return 0
    if pc(S) == k
        # C debe quedar fuera: verificar que todos tengan grado d en S
        x = S
        while x != 0
            v = trailing_zeros(x) + 1; x &= x - 1
            pc(adj[v] & S) == d || return 0
        end
        return 1
    end
    C == 0 && return 0
    c = elegir(adj, S, C, d)
    cntrec(adj, S | bit(c), C & ~bit(c), d, k) + cntrec(adj, S, C & ~bit(c), d, k)
end

function contar(g::Grafo, k::Int)
    n = g.n
    todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    t = 0
    for d in 0:k-1
        isodd(d * k) && continue
        t += cntrec(g.adj, W(0), todos, d, k)
    end
    t
end

# participacion por vertice en U regulares de tamano k (para dirigir flips)
function participacion(g::Grafo, k::Int)
    n = g.n
    todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    part = zeros(Int, n); sets = W[]
    for d in 0:k-1
        isodd(d * k) && continue
        listrec!(g.adj, W(0), todos, d, k, sets)
    end
    for S in sets, v in 1:n
        (S >> (v - 1)) & 1 == 1 && (part[v] += 1)
    end
    part, sets
end

function listrec!(adj, S::W, C::W, d::Int, k::Int, out::Vector{W})
    length(out) > 2000 && return
    ok, S, C = propagar(adj, S, C, d, k, k)
    ok || return
    if pc(S) == k
        x = S
        while x != 0
            v = trailing_zeros(x) + 1; x &= x - 1
            pc(adj[v] & S) == d || return
        end
        push!(out, S); return
    end
    C == 0 && return
    c = elegir(adj, S, C, d)
    listrec!(adj, S | bit(c), C & ~bit(c), d, k, out)
    listrec!(adj, S, C & ~bit(c), d, k, out)
end

esregular(g::Grafo, S::W) = begin
    ds = Int[]
    x = S
    while x != 0
        v = trailing_zeros(x) + 1; x &= x - 1
        push!(ds, pc(g.adj[v] & S))
    end
    length(unique(ds)) <= 1
end

function gnp(n, p, rng)
    g = Grafo(n, zeros(W, n))
    for i in 1:n, j in i+1:n
        rand(rng) < p && flip!(g, i, j)
    end
    g
end

function escribir_edgelist(path, g::Grafo; cabecera = "")
    open(path, "w") do io
        isempty(cabecera) || println(io, "# ", cabecera)
        println(io, "# n=", g.n, "  (vertices 0..n-1)")
        for i in 1:g.n, j in i+1:g.n
            (g.adj[i] >> (j - 1)) & 1 == 1 && println(io, i - 1, " ", j - 1)
        end
    end
end

function leer_edgelist(path)
    n = 0; ed = Tuple{Int,Int}[]
    for l in eachline(path)
        if startswith(l, "# n=")
            n = parse(Int, split(split(l, "=")[2])[1])
        elseif !startswith(l, "#") && !isempty(strip(l))
            a, b = parse.(Int, split(l)); push!(ed, (a + 1, b + 1))
        end
    end
    g = Grafo(n, zeros(W, n))
    for (a, b) in ed
        flip!(g, a, b)
    end
    g
end

# conteo PONDERADO de U regulares con |U| >= kmin, peso 2^(|U|-kmin), grado d (S puede venir no vacio)
function cntall(adj, S::W, C::W, d::Int, kmin::Int)
    ok, S, C = propagar(adj, S, C, d, kmin, 64)
    ok || return 0
    if C == 0
        s = pc(S)
        return (s >= kmin && s >= d + 1) ? (1 << (s - kmin)) : 0
    end
    c = elegir(adj, S, C, d)
    cntall(adj, S | bit(c), C & ~bit(c), d, kmin) + cntall(adj, S, C & ~bit(c), d, kmin)
end
