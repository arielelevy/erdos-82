# F1 (Claude Fable 5.1) — exponente exacto del paso primo via politopos.
# Para un primo Q de orden k: a_i = alpha_i/alpha cumple sum_{i in I} a_i <= 1 para todo estable I de Q;
# b_i = omega_i/omega cumple sum_{i in C} b_i <= 1 para toda clique C de Q. El paso primo de la induccion
# cierra con exponente p sii  M_p(Q) := max_{a,b} sum_i (a_i b_i)^p <= 1.
# C1 usa solo x_i + x_j <= 1 (relajacion por pares), que da p = log2 k. Aca se estima M_p(Q) por
# busqueda local con reinicios (cota INFERIOR del maximo), para p = log4 k y p = log2 k, y p*(Q) por biseccion.
# Primos: todos los etiquetados k<=7, deduplicados por un invariante (NO es canonico exacto; se reporta el conteo).
include("F1_common.jl")
using Random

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

function signature(g::Graph)
    n = g.n
    degs = [count_ones(g.adj[v]) for v in 1:n]
    rows = Any[]
    for v in 1:n
        nd = sort([degs[u] for u in 1:n if (g.adj[v] >> (u-1)) & 1 == 1])
        cn = sort([count_ones(g.adj[v] & g.adj[u]) for u in 1:n if u != v])
        tri = count_ones(g.adj[v]) == 0 ? 0 : sum(count_ones(g.adj[v] & g.adj[u]) for u in 1:n if (g.adj[v] >> (u-1)) & 1 == 1)
        push!(rows, (degs[v], nd, cn, tri))
    end
    sort(rows)
end

# conjuntos maximales: cliques y estables (bitmasks)
function maximal_sets(g::Graph, clique::Bool)
    n = g.n; full = (Mask(1) << n) - Mask(1)
    sets = Mask[]
    for S in Mask(1):full
        ok = true
        T = S
        while T != 0
            v = trailing_zeros(T) + 1; T &= T - Mask(1)
            d = count_ones(g.adj[v] & S)
            if clique ? (d != count_ones(S) - 1) : (d != 0); ok = false; break; end
        end
        ok && push!(sets, S)
    end
    [S for S in sets if !any(T -> T != S && (S & T) == S, sets)]
end

function scale!(x::Vector{Float64}, sets::Vector{Mask})
    m = 0.0
    for S in sets
        s = 0.0; T = S
        while T != 0; v = trailing_zeros(T) + 1; T &= T - Mask(1); s += x[v]; end
        m = max(m, s)
    end
    m > 0 && (x ./= m)
    x
end

objective(a, b, p) = sum((a[i]*b[i])^p for i in eachindex(a))

function maximize(g::Graph, p::Float64, rng; restarts=120, iters=1500)
    k = g.n
    cl = maximal_sets(g, true); st = maximal_sets(g, false)
    best = 0.0; besta = zeros(k); bestb = zeros(k)
    for r in 1:restarts
        a = r == 1 ? ones(k) : (r == 2 ? [Float64(rand(rng, Bool)) for _ in 1:k] : rand(rng, k))
        b = r == 1 ? ones(k) : (r == 2 ? [Float64(rand(rng, Bool)) for _ in 1:k] : rand(rng, k))
        scale!(a, st); scale!(b, cl)
        f = objective(a, b, p)
        sigma = 0.5
        for it in 1:iters
            a2 = copy(a); b2 = copy(b)
            i = rand(rng, 1:k)
            if rand(rng, Bool)
                a2[i] = rand(rng) < 0.1 ? rand(rng) : max(0.0, a2[i] * exp(sigma * randn(rng)))
            else
                b2[i] = rand(rng) < 0.1 ? rand(rng) : max(0.0, b2[i] * exp(sigma * randn(rng)))
            end
            scale!(a2, st); scale!(b2, cl)
            f2 = objective(a2, b2, p)
            if f2 >= f; a, b, f = a2, b2, f2; end
            sigma = max(0.02, sigma * 0.998)
        end
        if f > best; best = f; besta = copy(a); bestb = copy(b); end
    end
    best, besta, bestb
end

function pstar(g::Graph, rng)
    lo = 1.0; hi = log2(g.n) + 0.01
    for _ in 1:14
        mid = (lo + hi) / 2
        m, _, _ = maximize(g, mid, rng; restarts=40, iters=800)
        if m > 1 + 1e-9; lo = mid; else; hi = mid; end
    end
    hi
end

function main_poly(kmax)
    rng = MersenneTwister(82400)
    for k in 4:kmax
        E = k*(k-1) ÷ 2
        seen = Dict{Any,Graph}()
        for mk in UInt64(0):(UInt64(1) << E) - 1
            g = from_mask(k, mk)
            is_prime(g) || continue
            sg = signature(g)
            haskey(seen, sg) || (seen[sg] = g)
        end
        reps = collect(values(seen))
        println("== k=$k: primos (clases por invariante) = $(length(reps));  log4 k = $(round(log(k)/log(4),digits=4)),  log2 k = $(round(log2(k),digits=4))")
        worst4 = 0.0; worstg = nothing; worstp = 1.0; worstpg = nothing
        for g in reps
            a, w, _ = alpha_omega_F(g)
            m4, a4, b4 = maximize(g, log(k)/log(4), rng)
            m2, _, _ = maximize(g, log2(k), rng)
            ps = pstar(g, rng)
            unif = k / (a*w)^(log(k)/log(4))
            if m4 > worst4; worst4 = m4; worstg = (g, a4, b4); end
            if ps > worstp; worstp = ps; worstpg = g; end
            @printf("  g6=%-10s alpha=%d omega=%d  M_{log4 k}=%.5f (uniforme %.5f)  M_{log2 k}=%.5f  p*~=%.4f  log|Q|/log(aw)=%.4f\n",
                g6(g), a, w, m4, unif, m2, ps, log(k)/log(a*w))
        end
        println("  PEOR a p=log4 k: M=$(round(worst4,digits=5)) en $(g6(worstg[1]))  a=$(round.(worstg[2],digits=3)) b=$(round.(worstg[3],digits=3))")
        println("  PEOR p*~ = $(round(worstp,digits=4)) en $(g6(worstpg)) (cota C1: log2 k = $(round(log2(k),digits=4)))")
        flush(stdout)
    end
end

main_poly(parse(Int, ARGS[1]))
