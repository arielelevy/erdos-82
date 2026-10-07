# O1 — GATE del paso de bandas de C2 (C2_banda_pesos.md, 07/10) con instrumento PROPIO.
# No importa nada de C2. Reconstruye desde las definiciones:
#   B_h = (h+1)α + hω;  Lema 1: |{v : |r_v ⊕ b| ≤ h}| ≤ B_h  (para centros b);
#   Lema 2 (MATCH): matching en N(x) de tipo b con |e| ≤ h ⟹ selección sin conflictos es REGULAR
#                   de grado p'−1+b, y 2p ≤ (2h+1)F;
#   (BAND+): 3·C33(h) ≤ n(2h+1)F·B_h  y  C32(h) ≤ n(2h+1)F·B_h.
# Además compara con el Lema B de O1 (restricción aleatoria): C33(h) ≤ (2/3)h²·n·α·F (h ≥ 2).
# Criterio fijado ANTES: cualquier violación de Lema 1 / regularidad / MATCH / BAND+ = BLOQUEANTE.
using Random

const W = UInt32
pc(x) = count_ones(x)

# F, α, ω exactos por enumeración (n ≤ 18)
function Faw(adj::Vector{W}, n)
    F = 0; a = 0; w = 0
    @inbounds for S in W(1):W((1 << n) - 1)
        s = S; d0 = -1; ok = true
        while s != 0
            v = trailing_zeros(s); s &= s - 1
            d = pc(adj[v+1] & S)
            if d0 < 0; d0 = d; elseif d != d0; ok = false; break; end
        end
        if ok
            c = pc(S); c > F && (F = c)
            d0 == 0 && c > a && (a = c)
            d0 == c - 1 && c > w && (w = c)
        end
    end
    F, a, w
end

# conteos C3j(h) para h = 0..n, por tipo j = #aristas internas
function c3j(adj, n)
    C = zeros(Int, 4, n + 1)   # C[j+1, w+1] = # ternas con peso exacto w
    for x in 0:n-1, y in x+1:n-1, z in y+1:n-1
        e = adj[x+1] ⊻ adj[y+1] ⊻ adj[z+1]
        j = (adj[x+1] >> y & 1) + (adj[x+1] >> z & 1) + (adj[y+1] >> z & 1)
        C[j+1, pc(e)+1] += 1
    end
    cumsum(C, dims = 2)        # C[j+1, h+1] = # ternas con peso ≤ h
end

ball(adj, n, b, h) = count(v -> pc(adj[v+1] ⊻ b) <= h, 0:n-1)

# Lema 2 constructivo: devuelve (p, p', ok_regular)
function match_check(adj, n, x, b, h)
    Nx = [v for v in 0:n-1 if adj[x+1] >> v & 1 == 1]
    used = falses(n); pairs = Tuple{Int,Int,W}[]
    for y in Nx, z in Nx
        (y < z && !used[y+1] && !used[z+1]) || continue
        (adj[y+1] >> z & 1) == b || continue
        e = adj[x+1] ⊻ adj[y+1] ⊻ adj[z+1]
        pc(e) <= h || continue
        used[y+1] = used[z+1] = true; push!(pairs, (y, z, e))
    end
    p = length(pairs); p == 0 && return (0, 0, true)
    # grafo de conflictos
    nb = [Int[] for _ in 1:p]
    for i in 1:p, j in 1:p
        i == j && continue
        yj, zj, _ = pairs[j]; ei = pairs[i][3]
        if (ei >> yj & 1 == 1) || (ei >> zj & 1 == 1)
            push!(nb[i], j); push!(nb[j], i)
        end
    end
    nb = [unique(v) for v in nb]
    # coloreo por degeneración (orden de borrado de grado mínimo)
    alive = trues(p); deg = length.(nb); order = Int[]
    for _ in 1:p
        i = argmin([alive[k] ? deg[k] : typemax(Int) for k in 1:p])
        push!(order, i); alive[i] = false
        for j in nb[i]; alive[j] && (deg[j] -= 1); end
    end
    col = zeros(Int, p)
    for i in reverse(order)
        usedc = Set(col[j] for j in nb[i] if col[j] > 0)
        c = 1; while c in usedc; c += 1; end; col[i] = c
    end
    maximum(col) <= 2h + 1 || return (p, -1, false)
    best = argmax([count(==(c), col) for c in 1:maximum(col)])
    sel = [pairs[i] for i in 1:p if col[i] == best]
    U = W(0); for (y, z, _) in sel; U |= W(1) << y | W(1) << z; end
    pp = length(sel); target = pp - 1 + b
    ok = all(pc(adj[v+1] & U) == target for v in 0:n-1 if U >> v & 1 == 1)
    (p, pp, ok)
end

function gnp(n, p, rng)
    adj = zeros(W, n)
    for i in 0:n-1, j in i+1:n-1
        rand(rng) < p && (adj[i+1] |= W(1) << j; adj[j+1] |= W(1) << i)
    end
    adj
end
complemento(adj, n) = [(~adj[v+1]) & W((1 << n) - 1) & ~(W(1) << (v)) for v in 0:n-1]
function paley(q)
    sq = Set(mod(i * i, q) for i in 1:q-1)
    adj = zeros(W, q)
    for i in 0:q-1, j in 0:q-1
        i != j && (mod(i - j, q) in sq) && (adj[i+1] |= W(1) << j)
    end
    adj
end
function union_disj(a1, n1, a2, n2)
    vcat(a1, [x << n1 for x in a2]), n1 + n2
end

struct Stats
    worst_band3::Float64; worst_band2::Float64; worst_ball::Float64
    worst_match::Float64; worst_lemB::Float64; fails::Int
end

function chequear(adj, n, rng; tag = "")
    F, a, w = Faw(adj, n)
    C = c3j(adj, n)
    fails = 0; wb3 = 0.0; wb2 = 0.0; wball = 0.0; wm = 0.0; wB = 0.0
    for h in 0:n
        Bh = (h + 1) * a + h * w
        rhs = n * (2h + 1) * F * Bh
        r3 = 3 * C[4, h+1] / max(rhs, 1); r2 = C[3, h+1] / max(rhs, 1)
        wb3 = max(wb3, r3); wb2 = max(wb2, r2)
        (r3 > 1 || r2 > 1) && (fails += 1; println("  ✘ BAND+ $tag h=$h  3C33=$(3C[4,h+1]) C32=$(C[3,h+1]) rhs=$rhs"))
        if h >= 2
            lb = (2 / 3) * h^2 * n * a * F
            wB = max(wB, C[4, h+1] / lb)
            C[4, h+1] > lb && (fails += 1; println("  ✘ LemaB $tag h=$h"))
        end
        # Lema 1: centros = filas, XOR de pares de filas, y 64 aleatorios
        if h <= 4
            cent = W[]
            for x in 0:n-1, y in x:n-1; push!(cent, adj[x+1] ⊻ (x == y ? W(0) : adj[y+1])); end
            for _ in 1:64; push!(cent, rand(rng, W) & W((1 << n) - 1)); end
            for b in cent
                s = ball(adj, n, b, h)
                wball = max(wball, s / max(Bh, 1))
                s > Bh && (fails += 1; println("  ✘ Lema1 $tag h=$h b=$b |V|=$s B=$Bh"))
            end
            for x in 0:n-1, bb in 0:1
                p, pp, ok = match_check(adj, n, x, bb, h)
                if !ok
                    fails += 1; println("  ✘ regular $tag x=$x b=$bb h=$h")
                end
                2p > (2h + 1) * F && (fails += 1; println("  ✘ MATCH $tag x=$x b=$bb h=$h p=$p F=$F"))
                p > 0 && (wm = max(wm, 2p / ((2h + 1) * F)))
            end
        end
    end
    Stats(wb3, wb2, wball, wm, wB, fails), (F, a, w)
end

# recocido adversarial: maximiza la razón de BAND+ triángulos en h fijo
function adversario(n, h, pasos, rng)
    adj = gnp(n, 0.5, rng)
    function score(ad)
        F, a, w = Faw(ad, n); C = c3j(ad, n)
        Bh = (h + 1) * a + h * w
        3 * C[4, h+1] / (n * (2h + 1) * F * Bh)
    end
    s = score(adj); best = s; bestadj = copy(adj)
    for t in 1:pasos
        T = 0.05 * (1 - t / pasos) + 1e-4
        i = rand(rng, 0:n-1); j = rand(rng, 0:n-1); i == j && continue
        adj[i+1] ⊻= W(1) << j; adj[j+1] ⊻= W(1) << i
        s2 = score(adj)
        if s2 >= s || rand(rng) < exp((s2 - s) / T)
            s = s2; s > best && (best = s; bestadj = copy(adj))
        else
            adj[i+1] ⊻= W(1) << j; adj[j+1] ⊻= W(1) << i
        end
    end
    best, bestadj
end

function main()
    rng = MersenneTwister(2110)
    tot = 0; nf = 0
    W3 = 0.0; W2 = 0.0; WB = 0.0; WL = 0.0; WM = 0.0
    function acum(st)
        tot += 1; nf += st.fails
        W3 = max(W3, st.worst_band3); W2 = max(W2, st.worst_band2); WL = max(WL, st.worst_ball)
        WM = max(WM, st.worst_match); WB = max(WB, st.worst_lemB)
    end
    for n in (8, 10, 12, 14), p in (0.3, 0.5, 0.7), s in 1:8
        st, _ = chequear(gnp(n, p, rng), n, rng; tag = "gnp n=$n p=$p s=$s"); acum(st)
    end
    println("gnp: grafos=$tot fallas=$nf  max razones: 3C33/rhs=$(round(W3,digits=3)) C32/rhs=$(round(W2,digits=3)) bola/B=$(round(WL,digits=3)) 2p/((2h+1)F)=$(round(WM,digits=3)) C33/LemaB=$(round(WB,digits=3))"); flush(stdout)
    # estructurados
    for q in (5, 13)
        st, fa = chequear(paley(q), q, rng; tag = "Paley$q"); acum(st); println("Paley$q F,α,ω=$fa  $(st)")
    end
    for (k, m) in ((3, 4), (4, 3), (5, 3), (3, 5))
        # unión disjunta de m cliques K_k y su complemento
        adj = W[]; nn = 0
        for _ in 1:m
            blk = [W((1 << k) - 1) & ~(W(1) << v) for v in 0:k-1]
            adj, nn = union_disj(adj, nn, blk, k)
        end
        st, fa = chequear(adj, nn, rng; tag = "$(m)K$k"); acum(st); println("$(m)K$k F,α,ω=$fa  $(st)")
        st, fa = chequear(complemento(adj, nn), nn, rng; tag = "co-$(m)K$k"); acum(st); println("co-$(m)K$k F,α,ω=$fa  $(st)")
    end
    for n in (10, 12, 14)
        g = gnp(n ÷ 2, 0.5, rng); adj, nn = union_disj(g, n ÷ 2, complemento(g, n ÷ 2), n ÷ 2)
        st, fa = chequear(adj, nn, rng; tag = "G+coG n=$nn"); acum(st)
    end
    println("tras estructurados: grafos=$tot fallas=$nf"); flush(stdout)
    # adversario
    for n in (10, 12), h in (1, 2, 3), s in 1:2
        best, ad = adversario(n, h, 1500, rng)
        st, fa = chequear(ad, n, rng; tag = "adv n=$n h=$h s=$s"); acum(st)
        println("adv n=$n h=$h s=$s: max 3C33/rhs(h)=$(round(best,digits=4))  F,α,ω=$fa  fallas=$(st.fails)"); flush(stdout)
    end
    println("TOTAL grafos=$tot fallas=$nf  max razones: 3C33/rhs=$(round(W3,digits=3)) C32/rhs=$(round(W2,digits=3)) bola/B=$(round(WL,digits=3)) 2p/((2h+1)F)=$(round(WM,digits=3)) C33/LemaB=$(round(WB,digits=3))")
end
main()
