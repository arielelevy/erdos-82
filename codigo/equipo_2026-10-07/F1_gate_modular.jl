# F1 (Claude Fable 5.1) — instrumento PROPIO para el gate de la cota de ancho modular
#   n <= (alpha*omega)^{log2 s},  s = max orden de cociente primo (s>=2)
# Descomposicion modular ingenua (recursiva, por enumeracion de subconjuntos), alpha/omega/F exactos
# por todos los subconjuntos. No importa nada de C1_*.
# Uso: julia F1_gate_modular.jl <modo> [args]
#   modos: exh <nmax> | muestreo <n> <N> <seed> | adv <n> <reinicios> <pasos> <seed> <obj> | fam
using Random
using Printf

const Mask = UInt32

struct Graph
    n::Int
    adj::Vector{Mask}
end

function from_edges(n, edges)
    adj = zeros(Mask, n)
    for (u,v) in edges
        adj[u] |= Mask(1) << (v-1); adj[v] |= Mask(1) << (u-1)
    end
    Graph(n, adj)
end

# grafo etiquetado desde mascara de aristas (orden lexicografico de pares i<j)
function from_mask(n, m::UInt64)
    adj = zeros(Mask, n); b = 0
    for i in 1:n-1, j in i+1:n
        if (m >> b) & 1 == 1
            adj[i] |= Mask(1) << (j-1); adj[j] |= Mask(1) << (i-1)
        end
        b += 1
    end
    Graph(n, adj)
end

# alpha, omega, F por todos los subconjuntos
function alpha_omega_F(g::Graph)
    n = g.n; a = 1; w = 1; F = 1
    full = (Mask(1) << n) - Mask(1)
    S = Mask(1)
    while S <= full
        k = count_ones(S)
        if k > 1
            d0 = -1; reg = true; clique = true; indep = true
            T = S
            while T != 0
                v = trailing_zeros(T) + 1
                d = count_ones(g.adj[v] & S)
                if d0 < 0; d0 = d; elseif d != d0; reg = false; end
                if d != k-1; clique = false; end
                if d != 0; indep = false; end
                T &= T - Mask(1)
            end
            if reg && k > F; F = k; end
            if clique && k > w; w = k; end
            if indep && k > a; a = k; end
        end
        S += 1
    end
    (a, w, F)
end

function induced(g::Graph, S::Mask)
    verts = Int[]
    T = S
    while T != 0; push!(verts, trailing_zeros(T)+1); T &= T-1; end
    k = length(verts)
    adj = zeros(Mask, k)
    for (i,u) in enumerate(verts), (j,v) in enumerate(verts)
        if (g.adj[u] >> (v-1)) & 1 == 1; adj[i] |= Mask(1) << (j-1); end
    end
    Graph(k, adj), verts
end

# componentes conexas de G[S] (bitmasks); comp=true usa el complemento
function components(g::Graph, S::Mask, comp::Bool)
    comps = Mask[]
    rest = S
    while rest != 0
        v = trailing_zeros(rest) + 1
        C = Mask(1) << (v-1); frontier = C
        while frontier != 0
            u = trailing_zeros(frontier) + 1; frontier &= frontier - Mask(1)
            nb = comp ? ((~g.adj[u]) & S & ~(Mask(1) << (u-1))) : (g.adj[u] & S)
            new = nb & ~C
            C |= new; frontier |= new
        end
        push!(comps, C); rest &= ~C
    end
    comps
end

# M es modulo de G[S]: todo v en S\M ve a M entero o a nada
function is_module(g::Graph, S::Mask, M::Mask)
    out = S & ~M
    while out != 0
        v = trailing_zeros(out) + 1; out &= out - Mask(1)
        x = g.adj[v] & M
        if x != 0 && x != M; return false; end
    end
    true
end

# modulos propios maximales de G[S] (enumeracion de submascaras de S)
function maximal_proper_modules(g::Graph, S::Mask)
    mods = Mask[]
    sub = (S - Mask(1)) & S
    while sub != 0
        if is_module(g, S, sub); push!(mods, sub); end
        sub = (sub - Mask(1)) & S
    end
    maxm = Mask[]
    for M in mods
        ok = true
        for M2 in mods
            if M2 != M && (M & M2) == M; ok = false; break; end
        end
        ok && push!(maxm, M)
    end
    maxm
end

mutable struct DecompStats
    s::Int                 # max orden de cociente primo
    nprime::Int
    quotients::Vector{Graph}
    errs::Vector{String}
    p2::Float64            # exponente alternativo: max_Q log|Q|/log(alpha(Q) omega(Q))
end

function decompose!(g::Graph, S::Mask, st::DecompStats)
    k = count_ones(S)
    k == 1 && return
    comps = components(g, S, false)
    if length(comps) > 1
        for C in comps; decompose!(g, C, st); end
        return
    end
    cocomps = components(g, S, true)
    if length(cocomps) > 1
        for C in cocomps; decompose!(g, C, st); end
        return
    end
    # nodo primo: hijos = modulos propios maximales (Gallai: particionan S)
    mods = maximal_proper_modules(g, S)
    U = Mask(0); disj = true
    for M in mods
        if U & M != 0; disj = false; end
        U |= M
    end
    if !disj || U != S
        push!(st.errs, "nodo primo: modulos maximales no particionan S=$(S)")
    end
    reps = Mask(0)
    for M in mods; reps |= Mask(1) << trailing_zeros(M); end
    Q, _ = induced(g, reps)
    # autochequeo: Q primo (solo modulos triviales) y |Q|>=4
    qmods = maximal_proper_modules(Q, (Mask(1) << Q.n) - Mask(1))
    if Q.n < 4 || any(M -> count_ones(M) > 1, qmods)
        push!(st.errs, "cociente no primo de orden $(Q.n)")
    end
    st.nprime += 1
    st.s = max(st.s, Q.n)
    push!(st.quotients, Q)
    aq, wq, _ = alpha_omega_F(Q)
    st.p2 = max(st.p2, log(Q.n) / log(aq * wq))
    for M in mods; decompose!(g, M, st); end
end

function decompose(g::Graph)
    st = DecompStats(2, 0, Graph[], String[], 1.0)
    decompose!(g, (Mask(1) << g.n) - Mask(1), st)
    st
end

struct Eval
    n::Int; a::Int; w::Int; F::Int; s::Int; nprime::Int
    r::Float64        # log n / (log(aw) * log2 s): cota C1 afirma r <= 1
    r2::Float64       # idem con p2 = max log|Q|/log(alpha_Q omega_Q) (>=1): cota candidata mejorada
    FQmax::Int        # F del cociente primo de orden maximo (0 si no hay)
    FQmin::Int        # min F sobre cocientes primos (0 si no hay)
    intok::Bool       # n <= (aw)^ceil(log2 s) exacto en enteros
    errs::Vector{String}
end

function evaluate(g::Graph; withF::Bool=true)
    g.n <= 30 || error("n > 30 no soportado por Mask=UInt32")
    a, w, F = alpha_omega_F(g)
    st = decompose(g)
    n = g.n
    p = max(1.0, log2(st.s))
    r = n >= 2 ? log(n) / (log(a*w) * p) : 0.0
    r2 = n >= 2 ? log(n) / (log(a*w) * st.p2) : 0.0
    FQmax = 0; FQmin = 0
    if withF && !isempty(st.quotients)
        qmax = st.quotients[argmax([q.n for q in st.quotients])]
        FQmax = alpha_omega_F(qmax)[3]
        FQmin = minimum(alpha_omega_F(q)[3] for q in st.quotients)
    end
    pc = max(1, ceil(Int, log2(st.s)))
    intok = BigInt(n) <= BigInt(a*w)^pc
    Eval(n, a, w, F, st.s, st.nprime, r, r2, FQmax, FQmin, intok, st.errs)
end

function g6(g::Graph)  # graph6 para reportar testigos
    n = g.n
    bits = Int[]
    for j in 2:n, i in 1:j-1
        push!(bits, Int((g.adj[i] >> (j-1)) & 1))
    end
    while length(bits) % 6 != 0; push!(bits, 0); end
    out = string(Char(63 + n))
    for k in 1:6:length(bits)
        v = 0
        for t in 0:5; v = 2v + bits[k+t]; end
        out *= Char(63 + v)
    end
    out
end

function report(tag, g::Graph, e::Eval)
    @printf("%s n=%d a=%d w=%d F=%d s=%d nprime=%d r=%.6f r2=%.6f FQmax=%d FQmin=%d intok=%s g6=%s %s\n",
        tag, e.n, e.a, e.w, e.F, e.s, e.nprime, e.r, e.r2, e.FQmax, e.FQmin, e.intok, g6(g),
        isempty(e.errs) ? "" : join(e.errs, ";"))
    flush(stdout)
end

mutable struct Worst
    r::Float64; g::Union{Nothing,Graph}; e::Union{Nothing,Eval}
    r2::Float64; g2::Union{Nothing,Graph}; e2::Union{Nothing,Eval}
    ratio::Float64; g3::Union{Nothing,Graph}; e3::Union{Nothing,Eval}   # max F(G)/F(Qmax)
    cnt::Int; viol::Int; viol2::Int; intviol::Int; errs::Int; withprime::Int
    rp::Float64; gp::Union{Nothing,Graph}; ep::Union{Nothing,Eval}   # peor r entre grafos con nodo primo
end
Worst() = Worst(-1.0, nothing, nothing, -1.0, nothing, nothing, -1.0, nothing, nothing, 0, 0, 0, 0, 0, 0, -1.0, nothing, nothing)

function absorb!(W::Worst, g::Graph, e::Eval)
    W.cnt += 1
    if e.r > W.r; W.r = e.r; W.g = g; W.e = e; end
    if e.r2 > W.r2; W.r2 = e.r2; W.g2 = g; W.e2 = e; end
    if e.r > 1 + 1e-9; W.viol += 1; end
    if e.r2 > 1 + 1e-9; W.viol2 += 1; end
    if !e.intok; W.intviol += 1; end
    if !isempty(e.errs); W.errs += 1; end
    if e.FQmax > 0
        W.withprime += 1
        q = e.F / e.FQmax
        if q > W.ratio; W.ratio = q; W.g3 = g; W.e3 = e; end
        if e.r > W.rp; W.rp = e.r; W.gp = g; W.ep = e; end
    end
end

function summary(W::Worst, tag)
    println("== $tag: grafos=$(W.cnt) conPrimo=$(W.withprime) violaciones_r=$(W.viol) violaciones_r2=$(W.viol2) violaciones_entero=$(W.intviol) errores_decomp=$(W.errs)")
    W.g !== nothing && report("  peor_r   ", W.g, W.e)
    W.g2 !== nothing && report("  peor_r2  ", W.g2, W.e2)
    W.g3 !== nothing && report("  peor_F/FQ", W.g3, W.e3)
    W.gp !== nothing && report("  peor_r|primo", W.gp, W.ep)
    flush(stdout)
end

function exhaustive(nmax)
    for n in 2:nmax
        W = Worst()
        E = n*(n-1) ÷ 2
        t0 = time()
        for m in UInt64(0):(UInt64(1) << E) - 1
            g = from_mask(n, m)
            absorb!(W, g, evaluate(g))
        end
        summary(W, "exhaustivo n=$n ($(round(time()-t0, digits=1)) s)")
    end
end

function randgraph(rng, n, p)
    adj = zeros(Mask, n)
    for i in 1:n-1, j in i+1:n
        if rand(rng) < p
            adj[i] |= Mask(1) << (j-1); adj[j] |= Mask(1) << (i-1)
        end
    end
    Graph(n, adj)
end

function sampling(n, N, seed)
    rng = MersenneTwister(seed)
    W = Worst()
    ps = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    t0 = time()
    for i in 1:N
        p = ps[1 + (i-1) % length(ps)]
        g = randgraph(rng, n, p)
        absorb!(W, g, evaluate(g))
        if i % 2000 == 0; println("  ... $i grafos, $(round(time()-t0,digits=1)) s"); flush(stdout); end
    end
    summary(W, "muestreo n=$n N=$N seed=$seed")
end

# adversario: recocido con reinicios maximizando r (obj 1), r2 (obj 2) o F/F(Qmax) (obj 3)
function adversary(n, restarts, steps, seed, objective)
    rng = MersenneTwister(seed)
    W = Worst()
    score(e) = objective == 1 ? e.r : (objective == 2 ? e.r2 : (e.FQmax > 0 ? e.F / e.FQmax : 0.0))
    for rr in 1:restarts
        g = randgraph(rng, n, rand(rng, [0.3, 0.5, 0.7]))
        e = evaluate(g); best = score(e); absorb!(W, g, e)
        T = 0.02
        for t in 1:steps
            i = rand(rng, 1:n); j = rand(rng, 1:n); i == j && continue
            adj = copy(g.adj)
            adj[i] = xor(adj[i], Mask(1) << (j-1)); adj[j] = xor(adj[j], Mask(1) << (i-1))
            g2 = Graph(n, adj)
            e2 = evaluate(g2); sc = score(e2)
            absorb!(W, g2, e2)
            if sc >= best || rand(rng) < exp((sc - best) / T)
                g = g2; best = sc
            end
            T *= 0.999
        end
        println("  reinicio $rr: mejor=$(round(best,digits=6))"); flush(stdout)
    end
    summary(W, "adversario n=$n obj=$objective reinicios=$restarts pasos=$steps seed=$seed")
end

# familias estructuradas: Paley, sustituciones homogeneas Q[H], C5[C5], etc.
function paley(q)
    sq = Set((x*x) % q for x in 1:q-1)
    edges = [(i+1, j+1) for i in 0:q-1 for j in i+1:q-1 if ((j - i + q) % q) in sq]
    from_edges(q, edges)
end
function substitute(Q::Graph, Hs::Vector{Graph})
    offs = cumsum([0; [H.n for H in Hs]])
    n = offs[end]
    edges = Tuple{Int,Int}[]
    for (i,H) in enumerate(Hs), u in 1:H.n, v in u+1:H.n
        if (H.adj[u] >> (v-1)) & 1 == 1; push!(edges, (offs[i]+u, offs[i]+v)); end
    end
    for i in 1:Q.n, j in i+1:Q.n
        if (Q.adj[i] >> (j-1)) & 1 == 1
            for u in 1:Hs[i].n, v in 1:Hs[j].n; push!(edges, (offs[i]+u, offs[j]+v)); end
        end
    end
    from_edges(n, edges)
end
cycle(k) = from_edges(k, [(i, i % k + 1) for i in 1:k])
path(k) = from_edges(k, [(i, i+1) for i in 1:k-1])
clique(k) = from_edges(k, [(i,j) for i in 1:k for j in i+1:k])
empty(k) = from_edges(k, Tuple{Int,Int}[])

function families()
    W = Worst()
    fams = Pair{String,Graph}[]
    push!(fams, "P4" => path(4)); push!(fams, "C5" => cycle(5)); push!(fams, "C6" => cycle(6)); push!(fams, "C7" => cycle(7))
    push!(fams, "Paley9" => paley(9)); push!(fams, "Paley13" => paley(13)); push!(fams, "Paley17" => paley(17))
    push!(fams, "C5[C5]" => substitute(cycle(5), [cycle(5) for _ in 1:5]))
    push!(fams, "P4[C5]" => substitute(path(4), [cycle(5) for _ in 1:4]))
    push!(fams, "C5[P4]" => substitute(cycle(5), [path(4) for _ in 1:5]))
    push!(fams, "C5[K2,I2,K2,I2,K1]" => substitute(cycle(5), [clique(2), empty(2), clique(2), empty(2), clique(1)]))
    push!(fams, "C5[K3,I3,K3,I3,K1]" => substitute(cycle(5), [clique(3), empty(3), clique(3), empty(3), clique(1)]))
    push!(fams, "C5[K4,I4,K4,I4,K1]" => substitute(cycle(5), [clique(4), empty(4), clique(4), empty(4), clique(1)]))
    push!(fams, "C5[K1,K1,K1,K1,P4]" => substitute(cycle(5), [clique(1), clique(1), clique(1), clique(1), path(4)]))
    push!(fams, "Paley9[K2]" => substitute(paley(9), [clique(2) for _ in 1:9]))
    push!(fams, "Paley13[K2]" => substitute(paley(13), [clique(2) for _ in 1:13]))
    push!(fams, "C7[K3]" => substitute(cycle(7), [clique(3) for _ in 1:7]))
    push!(fams, "P4[P4]" => substitute(path(4), [path(4) for _ in 1:4]))
    for (name, g) in fams
        e = evaluate(g; withF = g.n <= 22)
        absorb!(W, g, e)
        report(rpad(name, 22), g, e)
    end
    summary(W, "familias")
end

function main()
    mode = ARGS[1]
    if mode == "exh"; exhaustive(parse(Int, ARGS[2]))
    elseif mode == "muestreo"; sampling(parse(Int, ARGS[2]), parse(Int, ARGS[3]), parse(Int, ARGS[4]))
    elseif mode == "adv"; adversary(parse(Int, ARGS[2]), parse(Int, ARGS[3]), parse(Int, ARGS[4]), parse(Int, ARGS[5]), parse(Int, ARGS[6]))
    elseif mode == "fam"; families()
    end
end
main()
