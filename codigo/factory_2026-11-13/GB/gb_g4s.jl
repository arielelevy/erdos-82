# Gate GB del Lema G4-S (G4 §2). Predicado reescrito desde el enunciado:
#   T de orden M con spr(T) <= 1 cumple exactamente una de
#   (a) regular; (b) Δ(T)<=1 o Δ(T̄)<=1, con F(T) >= ceil(2M/3); (c) T = P4; (d) ∃v: spr(T-v) = 2.
# Parte 1: todos los grafos etiquetados M = 2..8 (h_2 y F exactos por subconjuntos).
# Parte 2: muestreo M = 9..40 (Havel–Hakimi + 2-switches), sólo (a)-(d) y exclusividad.
using Printf, Random
include(joinpath(@__DIR__, "gb_common.jl"))

function sprmask64(adj::Vector{UInt64}, mask::UInt64)
    mask == 0 && return 0
    lo = typemax(Int); hi = -1; m = mask
    while m != 0
        v = trailing_zeros(m) + 1
        k = count_ones(adj[v] & mask)
        lo = min(lo, k); hi = max(hi, k); m &= m - 1
    end
    hi - lo
end

function isP4(adj, M)
    M == 4 || return false
    ds = sort([count_ones(adj[v]) for v in 1:4])
    ds == [1,1,2,2] || return false
    # P4: las dos hojas no adyacentes entre sí y los dos de grado 2 adyacentes
    hojas = [v for v in 1:4 if count_ones(adj[v]) == 1]
    cent = [v for v in 1:4 if count_ones(adj[v]) == 2]
    ((adj[cent[1]] >> (cent[2]-1)) & 1 == 1) && ((adj[hojas[1]] >> (hojas[2]-1)) & 1 == 0)
end

"clasifica un T de spread <= 1 (adj de tipo UInt32 o UInt64). Devuelve (clase, nd) con nd = #v que cumplen (d)"
function classify(adj, M)
    T = eltype(adj)
    full = M == 8*sizeof(T) ? typemax(T) : (one(T) << M) - one(T)
    ds = [count_ones(adj[v]) for v in 1:M]
    lo, hi = extrema(ds)
    nd = 0
    for v in 1:M
        mk = full & ~(one(T) << (v-1))
        sp = T == UInt64 ? sprmask64(adj, UInt64(mk)) : sprmask(adj, UInt32(mk))
        sp == 2 && (nd += 1)
    end
    isa = lo == hi
    isb = (!isa) && (hi <= 1 || (M - 1 - lo) <= 1)
    isc = isP4(adj, M)
    isd = nd > 0
    (isa, isb, isc, isd, nd, lo)
end

function exhaustive(M)
    E = M*(M-1) ÷ 2
    NT = Threads.maxthreadid()
    cnt_s1 = zeros(Int, NT); cnt_nonreg = zeros(Int, NT)
    viol = zeros(Int, NT); viol_excl = zeros(Int, NT); viol_F = zeros(Int, NT); viol_bh2 = zeros(Int, NT)
    h2hist = [Dict{Tuple{Symbol,Int},Int}() for _ in 1:NT]
    idx = edge_index(M)
    chunks = collect(Iterators.partition(UInt64(0):(UInt64(1) << E) - 1, max(1, (1 << E) ÷ (64*NT))))
    Threads.@threads :dynamic for ch in chunks
        tid = Threads.threadid()
        adj = zeros(UInt32, M); deg = zeros(Int, M)
        for e in ch
            fill!(adj, 0); fill!(deg, 0)
            k = 0
            for i in 1:M, j in i+1:M
                if (e >> k) & 1 == 1
                    adj[i] |= UInt32(1) << (j-1); adj[j] |= UInt32(1) << (i-1)
                    deg[i] += 1; deg[j] += 1
                end
                k += 1
            end
            lo, hi = extrema(deg)
            hi - lo <= 1 || continue
            cnt_s1[tid] += 1
            lo == hi && continue
            cnt_nonreg[tid] += 1
            isa, isb, isc, isd, nd, _ = classify(adj, M)
            nclass = isb + isc + isd
            nclass == 1 || (viol_excl[tid] += 1)
            nclass == 0 && (viol[tid] += 1)
            # F y h_2 exactos
            F = 0; h2 = 0
            for mask in UInt32(1):fullmask(M)
                sp = sprmask(adj, mask); c = count_ones(mask)
                sp == 0 && c > F && (F = c)
                sp == 2 && c > h2 && (h2 = c)
            end
            if isb
                F >= cld(2M, 3) || (viol_F[tid] += 1)
                h2 == 0 || (viol_bh2[tid] += 1)
            end
            key = (isb ? :b : isc ? :c : isd ? :d : :none, h2)
            h2hist[tid][key] = get(h2hist[tid], key, 0) + 1
        end
    end
    H = Dict{Tuple{Symbol,Int},Int}()
    for d in h2hist, (k, v) in d; H[k] = get(H, k, 0) + v; end
    @printf("M=%d etiquetados: spread<=1: %d, no regulares: %d | sin clase: %d | no exclusivos: %d | (b) con F<ceil(2M/3): %d | (b) con h2>0: %d\n",
        M, sum(cnt_s1), sum(cnt_nonreg), sum(viol), sum(viol_excl), sum(viol_F), sum(viol_bh2))
    @printf("   histograma (clase, h_2): %s\n", string(sort(collect(H))))
    flush(stdout)
end

"grafo aleatorio con grados d (M-j vértices) y d+1 (j vértices): Havel–Hakimi + 2-switches"
function random_s1(rng, M)
    while true
        d = rand(rng, 1:M-3)
        j = rand(rng, 1:M-1)
        iseven(M*d + j) || continue
        target = [i <= j ? d+1 : d for i in 1:M]
        shuffle!(rng, target)
        adj = zeros(UInt64, M); rem = copy(target); ok = true
        while true
            order = sortperm(rem, rev=true)
            v = order[1]; r = rem[v]
            r == 0 && break
            cands = [u for u in order[2:end] if rem[u] > 0]
            if length(cands) < r; ok = false; break; end
            for u in cands[1:r]
                adj[v] |= UInt64(1) << (u-1); adj[u] |= UInt64(1) << (v-1); rem[u] -= 1
            end
            rem[v] = 0
        end
        ok || continue
        # 2-switches
        for _ in 1:20*M*(d+1)
            a, b, c, e = rand(rng, 1:M, 4)
            length(unique((a,b,c,e))) == 4 || continue
            # aristas a-b y c-e, no aristas a-c, b-e  ->  a-c, b-e
            ((adj[a]>>(b-1))&1 == 1 && (adj[c]>>(e-1))&1 == 1 && (adj[a]>>(c-1))&1 == 0 && (adj[b]>>(e-1))&1 == 0) || continue
            adj[a] ⊻= (UInt64(1)<<(b-1)) | (UInt64(1)<<(c-1)); adj[b] ⊻= (UInt64(1)<<(a-1)) | (UInt64(1)<<(e-1))
            adj[c] ⊻= (UInt64(1)<<(e-1)) | (UInt64(1)<<(a-1)); adj[e] ⊻= (UInt64(1)<<(c-1)) | (UInt64(1)<<(b-1))
        end
        return adj
    end
end

function sampled(Ms, reps, seed)
    for M in Ms
        res = zeros(Int, 4)  # muestras, sin clase, no exclusivas, mínimo nd
        mins = typemax(Int)
        lock_ = ReentrantLock()
        Threads.@threads for t in 1:reps
            rng = MersenneTwister(seed + 1000*M + t)
            adj = random_s1(rng, M)
            ds = [count_ones(adj[v]) for v in 1:M]
            @assert maximum(ds) - minimum(ds) == 1
            isa, isb, isc, isd, nd, _ = classify(adj, M)
            lock(lock_) do
                res[1] += 1
                (isb + isc + isd) == 0 && (res[2] += 1)
                (isb + isc + isd) > 1 && (res[3] += 1)
                isd && (mins = min(mins, nd))
            end
        end
        @printf("M=%d muestreo: %d grafos spread 1 exacto, sin clase: %d, no exclusivos: %d, min #v buenos: %d\n", M, res[1], res[2], res[3], mins)
        flush(stdout)
    end
end

mode = length(ARGS) > 0 ? ARGS[1] : "exh"
if mode == "exh"
    for M in 2:parse(Int, ARGS[2]); @time exhaustive(M); end
else
    @time sampled(9:40, 2000, 20261113)
end
