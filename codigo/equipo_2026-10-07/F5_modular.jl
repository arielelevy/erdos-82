# F5_modular.jl — descomposición modular EXACTA con bitsets (n <= 64) + F(Q_max) exacto (O2_F.jl).
# F5 (Claude Fable 5.1), tanda 2, 2026-10-07. SIN GATE. Instrumento PROPIO (no importa el `cores` de C1,
# que enumera 2^n subconjuntos): se valida contra C1_filtro_modular.cores en todos los grafos n <= 6
# (F5_modular_validar.py) y por aserciones internas (el cociente de cada nodo primo es primo, hijos particionan).
#
# Algoritmo (Gallai): si G no es conexo -> nodo paralelo (hijos = componentes); si el complemento no es
# conexo -> nodo serie (hijos = co-componentes); si no -> nodo PRIMO: u ~ v sii el módulo mínimo M(u,v)
# (clausura: agregar todo w que distinga a S) es propio; las clases son los módulos maximales propios,
# el cociente se toma sobre el representante de menor índice de cada clase (misma convención que C1).
# Salida por grafo: raiz, s = orden máximo de cociente primo (2 si cografo), lista de órdenes de cocientes
# primos, primo (raíz prima de orden n), F(G), F(Q_max), alpha, omega.
include("O2_F.jl")
using Random

@inline adjb(g, i, j) = (g.adj[i] >> (j - 1)) & 1 == 1

function inducido(g::Grafo, verts::Vector{Int})
    m = length(verts); h = Grafo(m, zeros(W, m))
    for a in 1:m, b in a+1:m
        adjb(g, verts[a], verts[b]) && flip!(h, a, b)
    end
    h
end

# componentes conexas de un grafo dado por bitsets (adj[v] ⊂ todos)
function componentes(adj::Vector{W}, todos::W)
    comps = W[]; resto = todos
    while resto != 0
        s = bit(trailing_zeros(resto) + 1); frontera = s
        while frontera != 0
            v = trailing_zeros(frontera) + 1; frontera &= frontera - 1
            nuevos = adj[v] & resto & ~s
            s |= nuevos; frontera |= nuevos
        end
        push!(comps, s); resto &= ~s
    end
    comps
end

# módulo mínimo que contiene a S (clausura por vértices que distinguen)
function clausura(adj::Vector{W}, S::W, todos::W)
    while true
        cambio = false
        x = todos & ~S
        while x != 0
            w = trailing_zeros(x) + 1; x &= x - 1
            nb = adj[w] & S
            if nb != 0 && nb != S
                S |= bit(w); cambio = true
            end
        end
        cambio || return S
    end
end

esmodulo(adj, S::W, todos::W) = all(((adj[w] & S) == 0 || (adj[w] & S) == S) for w in 1:64 if (todos & ~S) >> (w - 1) & 1 == 1)

struct Nodo
    tipo::Symbol               # :hoja, :paralelo, :serie, :primo
    verts::Vector{Int}         # vértices de g original
    hijos::Vector{Nodo}
    cociente::Union{Nothing,Grafo}
end

function descomponer(g::Grafo, verts::Vector{Int})
    m = length(verts)
    m == 1 && return Nodo(:hoja, verts, Nodo[], nothing)
    h = inducido(g, verts); todos = (W(1) << m) - 1
    comps = componentes(h.adj, todos)
    if length(comps) > 1
        return Nodo(:paralelo, verts, [descomponer(g, verts[[v for v in 1:m if c >> (v - 1) & 1 == 1]]) for c in comps], nothing)
    end
    cadj = [todos & ~h.adj[v] & ~bit(v) for v in 1:m]
    cocomps = componentes(cadj, todos)
    if length(cocomps) > 1
        return Nodo(:serie, verts, [descomponer(g, verts[[v for v in 1:m if c >> (v - 1) & 1 == 1]]) for c in cocomps], nothing)
    end
    # primo: clases por módulo mínimo propio
    clase = collect(1:m)
    raiz(x) = (while clase[x] != x; clase[x] = clase[clase[x]]; x = clase[x]; end; x)
    for u in 1:m, v in u+1:m
        raiz(u) == raiz(v) && continue
        S = clausura(h.adj, bit(u) | bit(v), todos)
        if S != todos
            @assert esmodulo(h.adj, S, todos)
            r = raiz(u); x = S
            while x != 0
                w = trailing_zeros(x) + 1; x &= x - 1
                clase[raiz(w)] = r
            end
        end
    end
    reps = Int[]; grupos = Dict{Int,Vector{Int}}()
    for v in 1:m
        r = raiz(v); push!(get!(grupos, r, Int[]), v)
    end
    for v in 1:m
        raiz(v) == v && push!(reps, v)       # representante = menor índice de la clase (es su propia raíz)
    end
    for (r, gr) in grupos
        @assert esmodulo(h.adj, sum(bit(v) for v in gr), todos)
    end
    q = inducido(h, reps); k = length(reps)
    @assert k >= 4 "cociente primo de orden $k"
    tq = (W(1) << k) - 1
    for a in 1:k, b in a+1:k
        @assert clausura(q.adj, bit(a) | bit(b), tq) == tq "cociente no primo"
    end
    @assert sum(length(gr) for gr in values(grupos)) == m
    hijos = [descomponer(g, verts[sort(grupos[r])]) for r in reps]
    Nodo(:primo, verts, hijos, q)
end

function cocientes_primos(nodo::Nodo, out::Vector{Grafo} = Grafo[])
    nodo.tipo == :primo && push!(out, nodo.cociente)
    for h in nodo.hijos; cocientes_primos(h, out); end
    out
end
function contar_nodos(nodo::Nodo, c = Dict{Symbol,Int}())
    c[nodo.tipo] = get(c, nodo.tipo, 0) + 1
    for h in nodo.hijos; contar_nodos(h, c); end
    c
end

# alpha y omega exactos por B&B simple con bitsets
function maxclique(adj::Vector{W}, cand::W, tam::Int, best::Ref{Int})
    if cand == 0
        tam > best[] && (best[] = tam); return
    end
    tam + pc(cand) <= best[] && return
    while cand != 0
        tam + pc(cand) <= best[] && return
        v = trailing_zeros(cand) + 1; cand &= ~bit(v)
        maxclique(adj, cand & adj[v], tam + 1, best)
    end
end
function alfa_omega(g::Grafo)
    n = g.n; todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    bw = Ref(0); maxclique(g.adj, todos, 0, bw)
    cadj = [todos & ~g.adj[v] & ~bit(v) for v in 1:n]
    ba = Ref(0); maxclique(cadj, todos, 0, ba)
    ba[], bw[]
end

function analizar(g::Grafo; F::Int = -1)
    n = g.n
    raiz = descomponer(g, collect(1:n))
    qs = cocientes_primos(raiz)
    ordenes = sort([q.n for q in qs], rev = true)
    s = isempty(ordenes) ? 2 : ordenes[1]
    Fg = F < 0 ? Fexacto(g)[1] : F
    FQ = isempty(qs) ? -1 : Fexacto(qs[argmax([q.n for q in qs])])[1]
    a, w = alfa_omega(g)
    cnt = contar_nodos(raiz)
    (n = n, raiz = raiz.tipo, primo = (raiz.tipo == :primo && s == n), s = s, ordenes = ordenes,
     F = Fg, FQ = FQ, alpha = a, omega = w, nodos = cnt, Qmax = isempty(qs) ? nothing : qs[argmax([q.n for q in qs])])
end

# modelo aditivo del prompt: p_ij = 1/4 + (i+j+1)/(4n) con i,j en 0..n-1  (en 1-indexado: 1/4 + (i+j-1)/(4n))
function aditivo(n, rng)
    g = Grafo(n, zeros(W, n))
    for i in 1:n, j in i+1:n
        rand(rng) < 0.25 + (i + j - 1) / (4n) && flip!(g, i, j)
    end
    g
end

jsonlist(v) = "[" * join(string.(v), ",") * "]"
function linea(etq, r; extra = "")
    nod = join(["\"$(k)\":$(v)" for (k, v) in r.nodos], ",")
    "{\"grafo\":\"$etq\",\"n\":$(r.n),\"raiz\":\"$(r.raiz)\",\"primo\":$(r.primo),\"s\":$(r.s),\"ordenes_primos\":$(jsonlist(r.ordenes))," *
    "\"F\":$(r.F),\"F_Qmax\":$(r.FQ),\"alpha\":$(r.alpha),\"omega\":$(r.omega),\"nodos\":{$nod}$extra}"
end
