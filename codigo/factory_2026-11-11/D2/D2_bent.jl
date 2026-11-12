# Frente D2 -- Q_t con cruce bent (el de E: B_uv = f(u xor v), f(z) = bent(z>>1) xor (z&1), t = 2^(2r+1)).
#   julia D2_bent.jl <r> <salida.log> [nodecap_por_decision]
# Decision por B&B: «existe S, |S| >= k, spread(H[S]) <= floor(spread/2)?» para k = m/2+1, m/2+2, ...
# hasta el primer NO (UNSAT) o hasta agotar nodecap (entonces: SIN DECIDIR, no es un valor).
# Tambien escribe la instancia en formato D2_certifica (<salida>.inst).
include(joinpath(@__DIR__, "D2_lib.jl"))
function bentf(x, r)
    v = 0
    for i in 0:r-1
        v ⊻= ((x >> (2i)) & 1) & ((x >> (2i + 1)) & 1)
    end
    return v
end
function build_bent(r)
    t = 2^(2r + 1)
    f(z) = bentf(z >> 1, r) ⊻ (z & 1)
    e = Tuple{Int,Int}[]
    for u in 0:t-1, v in u+1:t-1
        push!(e, (u + 1, v + 1))
    end
    for u in 0:t-1, v in 0:t-1
        f(u ⊻ v) == 1 && push!(e, (u + 1, t + v + 1))
    end
    return graph_from_edges(2t, e), 2t
end
function main()
    r = parse(Int, ARGS[1]); out = ARGS[2]
    cap = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 2_000_000_000
    adj, n = build_bent(r)
    lo, hi, s = degs_spread(adj, n); D = s >> 1
    io = open(out, "a")
    msg(x) = (println(io, x); flush(io))
    msg("Q_t bent r=$r t=$(n÷2) m=$n grados [$lo,$hi] spread=$s D=$D primo=$(is_prime(adj, n)[1]) mindist=$(mindist_of(adj, n)) pid=$(getpid())")
    open(out * ".inst", "w") do f
        println(f, "Qbent_t$(n÷2) $n -1 -1 $(hexrows(adj))")
    end
    k = n ÷ 2
    while true
        t0 = time()
        ok, mask, bb = win_exists(adj, n, D, k; nodecap=cap)
        if bb.aborted
            msg("k=$k: SIN DECIDIR (nodecap $cap, $(round(time() - t0, digits=1)) s)"); break
        elseif ok
            a = count_ones(mask & fullmask(n ÷ 2)); b = count_ones(mask) - a
            msg("k=$k: SI  (testigo |S|=$(count_ones(mask)): $a altos + $b bajos; nodos $(bb.nodes), $(round(time() - t0, digits=1)) s) mask=$(string(mask, base=16))")
            k = count_ones(mask) + 1
        else
            msg("k=$k: NO  (UNSAT por B&B; nodos $(bb.nodes), $(round(time() - t0, digits=1)) s)  =>  h = $(k-1), retencion $(round((k-1)/n, digits=4))"); break
        end
    end
    close(io)
end
main()
