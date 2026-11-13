# Gate GB de L0 (E §2): identidad de banda y conteo de grafos sin banda admisible >= m/2.
# Banda B = {v : x <= d(v) <= y}; admisible si spr(H[B]) <= floor(s/2).
using Printf
include(joinpath(@__DIR__, "gb_common.jl"))

function band_stats(adj, n)
    deg = [count_ones(adj[v]) for v in 1:n]
    lo, hi = extrema(deg); s = hi - lo
    full = fullmask(n)
    best = 0; l0fail = 0
    for x in lo:hi, y in x:hi
        B = UInt32(0)
        for v in 1:n
            (x <= deg[v] <= y) && (B |= UInt32(1) << (v-1))
        end
        B == 0 && continue
        sB = sprmask(adj, B)
        # L0: rango de e_out sobre B, w = y - x
        eo = [count_ones(adj[v] & full & ~B) for v in 1:n if (B >> (v-1)) & 1 == 1]
        r = maximum(eo) - minimum(eo); w = y - x
        (r - w <= sB <= r + w) || (l0fail += 1)
        if sB <= s ÷ 2
            best = max(best, count_ones(B))
        end
    end
    s, best, l0fail
end

function hhalf(adj, n, s)
    h = 0
    for mask in UInt32(1):fullmask(n)
        c = count_ones(mask)
        c <= h && continue
        sprmask(adj, mask) <= s ÷ 2 && (h = c)
    end
    h
end

function census(n)
    E = n*(n-1) ÷ 2
    NT = Threads.maxthreadid()
    tot = zeros(Int, NT); bad = zeros(Int, NT); l0 = zeros(Int, NT); minratio = fill(2.0, NT)
    chunks = collect(Iterators.partition(UInt64(0):(UInt64(1) << E) - 1, max(1, (1 << E) ÷ (64*NT))))
    Threads.@threads :dynamic for ch in chunks
        tid = Threads.threadid()
        for e in ch
            adj = edges_to_adj(n, e)
            s, best, f = band_stats(adj, n)
            s >= 2 || continue
            tot[tid] += 1; l0[tid] += f
            2best < n && (bad[tid] += 1)
            minratio[tid] = min(minratio[tid], best / n)
        end
    end
    @printf("n=%d etiquetados con s>=2: %d | banda*<n/2: %d | min banda*/n=%.4f | fallas L0: %d\n",
        n, sum(tot), sum(bad), minimum(minratio), sum(l0))
    flush(stdout)
end

# testigos citados por E §2
for rows in ([98, 57, 56, 22, 14, 7, 1], [1988,1988,1987,2000,1992,1984,191,127,575,319,63])
    adj = UInt32.(rows); n = length(adj)
    sym = all(((adj[i] >> (j-1)) & 1) == ((adj[j] >> (i-1)) & 1) for i in 1:n, j in 1:n)
    s, best, f = band_stats(adj, n)
    @printf("testigo %s: simétrico=%s s=%d mejor banda admisible=%d h=%d fallas L0=%d\n",
        string(rows), sym, s, best, hhalf(adj, n, s), f)
end
for n in 4:7; @time census(n); end
