# F1 (Claude Fable 5.1) — verificacion con instrumento propio del antecedente de F3:
# Boussairi–Ille (arXiv:1301.1157): prime bound p(G) = min #vertices a agregar para que G sea inducido de un primo.
#   alpha_M, omega_M = mayor modulo que es estable / clique.
#   (1) max(alpha_M,omega_M) >= 2 y log2 no entero  => p = ceil(log2 max)
#   (2) max = 2^k, k>=1                             => p in {k, k+1}; p = k+1 sii G o su complemento tiene 2^k aislados
#   (3) G no primo, |G|>=4, alpha_M = omega_M = 1   => p = 1
# Exhaustivo n<=6 (etiquetados), busqueda de extensiones por k=1,2 vertices; si falla k<=2 se registra p>=3.
include("F1_common.jl")

function is_prime(g::Graph)
    g.n >= 4 || return false
    full = (Mask(1) << g.n) - Mask(1)
    sub = (full - Mask(1)) & full
    while sub != 0
        if count_ones(sub) >= 2 && is_module(g, full, sub); return false; end
        sub = (sub - Mask(1)) & full
    end
    true
end

function modular_alpha_omega(g::Graph)
    full = (Mask(1) << g.n) - Mask(1)
    aM = 1; wM = 1
    sub = full   # V(G) es modulo (trivial) y cuenta para alpha_M / omega_M (Boussairi-Ille)
    while sub != 0
        k = count_ones(sub)
        if k >= 2 && (k > aM || k > wM) && is_module(g, full, sub)
            clique = true; indep = true
            T = sub
            while T != 0
                v = trailing_zeros(T) + 1; T &= T - Mask(1)
                d = count_ones(g.adj[v] & sub)
                d == k-1 || (clique = false); d == 0 || (indep = false)
            end
            clique && k > wM && (wM = k)
            indep && k > aM && (aM = k)
        end
        sub = (sub - Mask(1)) & full
    end
    aM, wM
end

function isolated(g::Graph)
    c = 0
    for v in 1:g.n; g.adj[v] == 0 && (c += 1); end
    c
end
function complement(g::Graph)
    full = (Mask(1) << g.n) - Mask(1)
    Graph(g.n, [(~g.adj[v]) & full & ~(Mask(1) << (v-1)) for v in 1:g.n])
end

# extension por k vertices nuevos: vecindades N_1..N_k en V(G) (2^n cada una) y aristas entre nuevos (2^C(k,2))
function has_prime_extension(g::Graph, k::Int)
    n = g.n; m = n + k
    for nbs in 0:(1 << (n*k)) - 1, inner in 0:(1 << (k*(k-1) ÷ 2)) - 1
        adj = zeros(Mask, m)
        for v in 1:n; adj[v] = g.adj[v]; end
        for t in 1:k
            Nt = Mask((nbs >> (n*(t-1))) & ((1 << n) - 1))
            adj[n+t] |= Nt
            T = Nt
            while T != 0; v = trailing_zeros(T) + 1; T &= T - Mask(1); adj[v] |= Mask(1) << (n+t-1); end
        end
        b = 0
        for s in 1:k, t in s+1:k
            if (inner >> b) & 1 == 1
                adj[n+s] |= Mask(1) << (n+t-1); adj[n+t] |= Mask(1) << (n+s-1)
            end
            b += 1
        end
        is_prime(Graph(m, adj)) && return true
    end
    false
end

function predicted(g::Graph)
    aM, wM = modular_alpha_omega(g)
    M = max(aM, wM)
    if M == 1
        return (1, 1, aM, wM)   # caso (3): p = 1 (requiere no primo y |G|>=4)
    end
    l = log2(M)
    if isinteger(l)
        k = Int(l)
        extra = (isolated(g) == M || isolated(complement(g)) == M) ? 1 : 0
        return (k + extra, k + extra, aM, wM)
    else
        c = ceil(Int, l)
        return (c, c, aM, wM)
    end
end

function main_pb(nmax)
    for n in 4:nmax
        E = n*(n-1) ÷ 2
        tot = 0; nonprime = 0; ok = 0; bad = 0; ge3 = 0; p1 = 0; p2 = 0
        hist = Dict{Tuple{Int,Int},Int}()
        t0 = time()
        for mk in UInt64(0):(UInt64(1) << E) - 1
            g = from_mask(n, mk); tot += 1
            is_prime(g) && continue
            nonprime += 1
            (plo, phi, aM, wM) = predicted(g)
            # p real por busqueda k=1,2
            preal = has_prime_extension(g, 1) ? 1 : (has_prime_extension(g, 2) ? 2 : 3)  # 3 significa ">=3"
            preal == 1 && (p1 += 1); preal == 2 && (p2 += 1); preal == 3 && (ge3 += 1)
            hist[(preal, plo)] = get(hist, (preal, plo), 0) + 1
            consistent = preal == 3 ? (plo >= 3) : (preal == plo)
            if consistent; ok += 1
            else
                bad += 1
                bad <= 10 && println("  DISCREPANCIA n=$n g6=$(g6(g)) aM=$aM wM=$wM predicho=$plo real=$(preal==3 ? ">=3" : preal)")
            end
        end
        println("== prime bound n=$n: grafos=$tot noprimos=$nonprime consistentes=$ok discrepancias=$bad  (p=1: $p1, p=2: $p2, p>=3: $ge3)  $(round(time()-t0,digits=1)) s")
        for k in sort(collect(keys(hist))); println("    (real,predicho)=$k : $(hist[k])"); end
        flush(stdout)
    end
end

main_pb(parse(Int, ARGS[1]))
