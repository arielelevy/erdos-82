# Frente T -- familia explicita BICIRCULANTE de spread exactamente 2:
#   BC(t; SA, SB, J): vertices a_i, b_i (i en Z_t);  a_i ~ a_{i+s} (s en ±SA),  b_i ~ b_{i+s} (s en ±SB),
#   a_i ~ b_{i+j} (j en J).  Grados: A = |±SA| + |J|, B = |±SB| + |J|;  se exige |±SB| = |±SA| + 2.
#   n = 2t, sin clase intermedia. G[A] es circulante (regular) => F >= t: es familia de control de poder.
#   julia -t 8 T_bicirc.jl <salida.log> <t1,t2,...> <evaluaciones por hilo> [nodecap]
# Busqueda: por hilo, arranques al azar + descenso por cambio de un elemento de SA/SB/J (acepta <=).
# h1 exacto por B&B (D2_lib.jl). Con nodecap, una evaluacion abortada se DESCARTA (no es un valor).
include(joinpath(@__DIR__, "D2_lib.jl"))

# representacion: SA, SB = mascaras sobre s en 1..t÷2 ; J = mascara sobre 0..t-1
function symdeg(S::UInt64, t::Int)
    d = 0
    for s in 1:(t÷2)
        (S >> (s - 1)) & 1 == 1 && (d += (2s == t) ? 1 : 2)
    end
    return d
end
function build(t::Int, SA::UInt64, SB::UInt64, J::UInt64)
    n = 2t; adj = zeros(M, n)
    for i in 0:t-1
        for s in 1:(t÷2)
            if (SA >> (s - 1)) & 1 == 1
                u = i + 1; v = mod(i + s, t) + 1
                adj[u] |= bit(v); adj[v] |= bit(u)
            end
            if (SB >> (s - 1)) & 1 == 1
                u = t + i + 1; v = t + mod(i + s, t) + 1
                adj[u] |= bit(v); adj[v] |= bit(u)
            end
        end
        for j in 0:t-1
            if (J >> j) & 1 == 1
                u = i + 1; v = t + mod(i + j, t) + 1
                adj[u] |= bit(v); adj[v] |= bit(u)
            end
        end
    end
    return adj, n
end
valid(t, SA, SB) = symdeg(SB, t) == symdeg(SA, t) + 2
function rand_params(t::Int, x::XS)
    while true
        SA = nxt!(x) & ((UInt64(1) << (t ÷ 2)) - 1)
        SB = nxt!(x) & ((UInt64(1) << (t ÷ 2)) - 1)
        J = nxt!(x) & ((UInt64(1) << t) - 1)
        valid(t, SA, SB) && return SA, SB, J
    end
end
function h1_of(t, SA, SB, J, nodecap)
    adj, n = build(t, SA, SB, J)
    h, c, _, bb = win_max_count(adj, n, 1; nodecap=nodecap, countcap=4096)
    bb.aborted && return 10^6, 0
    return h, c
end
setstr(S, lo, hi) = "{" * join((string(s) for s in lo:hi if (S >> (s - lo)) & 1 == 1), ",") * "}"

function main()
    out = ARGS[1]; ts = parse.(Int, split(ARGS[2], ",")); nev = parse(Int, ARGS[3])
    nodecap = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : typemax(Int)
    io = open(out, "a"); lk = ReentrantLock()
    println(io, "INICIO pid=$(getpid()) hilos=$(Threads.nthreads()) t=$ts eval_por_hilo=$nev nodecap=$nodecap"); flush(io)
    for t in ts
        res = Vector{Any}(undef, Threads.nthreads())
        Threads.@threads for th in 1:Threads.nthreads()
            x = XS(5000 * t + th)
            best = (10^6, 10^6, UInt64(0), UInt64(0), UInt64(0)); ev = 0; disc = 0
            while ev < nev
                SA, SB, J = rand_params(t, x)
                h, c = h1_of(t, SA, SB, J, nodecap); ev += 1
                h == 10^6 && (disc += 1)
                stall = 0
                while stall < 60 && ev < nev
                    SA2, SB2, J2 = SA, SB, J
                    r = randint!(x, 4)
                    if r <= 2
                        J2 ⊻= UInt64(1) << (randint!(x, t) - 1)
                        randf!(x) < 0.5 && (J2 ⊻= UInt64(1) << (randint!(x, t) - 1))
                    else
                        k1 = randint!(x, t ÷ 2) - 1; k2 = randint!(x, t ÷ 2) - 1
                        SA2 ⊻= UInt64(1) << k1; SB2 ⊻= UInt64(1) << k2
                    end
                    valid(t, SA2, SB2) || continue
                    h2, c2 = h1_of(t, SA2, SB2, J2, nodecap); ev += 1
                    h2 == 10^6 && (disc += 1)
                    if (h2, c2) <= (h, c)
                        (h2, c2) < (h, c) ? (stall = 0) : (stall += 1)
                        SA, SB, J, h, c = SA2, SB2, J2, h2, c2
                    else
                        stall += 1
                    end
                end
                (h, c) < (best[1], best[2]) && (best = (h, c, SA, SB, J))
            end
            res[th] = (best, disc)
            lock(lk) do
                println(io, "HILO t=$t hilo=$th h1=$(best[1]) nopt=$(best[2]) descartadas=$disc"); flush(io)
            end
        end
        b = minimum(r[1] for r in res)
        if b[1] < 10^6
            adj, n = build(t, b[3], b[4], b[5])
            F = Fmax(adj, n)
            pr, _ = is_prime(adj, n)
            println(io, "BICIRC t=$t n=$n h1=$(b[1]) nopt=$(b[2]) exceso=$(b[1] - t) h1/n=$(round(b[1] / n, digits=3)) F=$F primo=$pr mindist=$(mindist_of(adj, n)) dA=$(symdeg(b[3], t) + count_ones(b[5])) SA=$(setstr(b[3], 1, t ÷ 2)) SB=$(setstr(b[4], 1, t ÷ 2)) J=$(setstr(b[5], 0, t - 1)) descartadas=$(sum(r[2] for r in res)) g=$(hexrows(adj))")
        else
            println(io, "BICIRC t=$t SIN VALOR (todas las evaluaciones descartadas)")
        end
        flush(io)
    end
    println(io, "TERMINADO"); close(io)
end
main()
