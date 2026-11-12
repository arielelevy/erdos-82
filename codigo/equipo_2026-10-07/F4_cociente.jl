# F4_cociente.jl — instrumento propio de F4 (Claude Fable 5.1, tanda 2, 2026-10-07). SIN GATE.
#
# 1. Descomposición modular LITERAL (componentes / co-componentes / partición prima por clausura de pares).
# 2. Estadísticos sobre cada cociente primo Q: (q, s, λ, R, Σ, Σ^sym, ρ_band, ρ_band pesada, tamaños de hijos).
# 3. Invariancia EXACTA (racionales) bajo k copias, complemento, G⊔Ḡ, G⊔(G∨G): TODOS los grafos etiquetados n ≤ 7.
# 4. Extensión prima por un vértice: ¿es F-segura? (n ≤ 6, todos los grafos, todos los patrones).
# 5. Injerto con aristas B→core (G primo, |B| ≤ 2, todos los patrones): el cociente primo grande de G+B
#    contiene a G como inducido (hijos restringidos a V(G) son singletons).
# Uso: julia F4_cociente.jl [nmax_invariancia=7] [carpeta_extremales]

const R = Rational{Int128}
const ONE = UInt64(1)

bit(u) = ONE << u

function components(rows::Vector{UInt64}, mask::UInt64)
    comps = UInt64[]
    rem = mask
    while rem != 0
        start = trailing_zeros(rem)
        found = bit(start)
        frontier = found
        while frontier != 0
            u = trailing_zeros(frontier); frontier &= frontier - ONE
            nb = rows[u+1] & mask & ~found
            found |= nb; frontier |= nb
        end
        push!(comps, found); rem &= ~found
    end
    comps
end

function complement_rows(rows::Vector{UInt64}, n::Int)
    mask = (ONE << n) - ONE
    [ (mask & ~rows[u+1]) & ~bit(u) for u in 0:n-1 ]
end

function cocomponents(rows::Vector{UInt64}, n::Int, mask::UInt64)
    crows = complement_rows(rows, n)
    components(crows, mask)
end

# menor módulo (dentro de `mask`) que contiene m0
function closure(rows::Vector{UInt64}, mask::UInt64, m0::UInt64)
    m = m0
    while true
        new = m
        rem = mask & ~m
        while rem != 0
            x = trailing_zeros(rem); rem &= rem - ONE
            a = rows[x+1] & m
            if a != 0 && a != m
                new |= bit(x)
            end
        end
        new == m && return m
        m = new
    end
end

function isprime_literal(rows::Vector{UInt64}, n::Int)
    n < 4 && return false
    mask = (ONE << n) - ONE
    for u in 0:n-2, v in u+1:n-1
        closure(rows, mask, bit(u) | bit(v)) != mask && return false
    end
    true
end

# hijos (módulos fuertes maximales) de un nodo conexo y co-conexo
function prime_children(rows::Vector{UInt64}, mask::UInt64)
    verts = Int[]
    rem = mask
    while rem != 0
        push!(verts, trailing_zeros(rem)); rem &= rem - ONE
    end
    parent = Dict(v => v for v in verts)
    find(v) = (while parent[v] != v; parent[v] = parent[parent[v]]; v = parent[v]; end; v)
    for i in 1:length(verts)-1, j in i+1:length(verts)
        u, v = verts[i], verts[j]
        find(u) == find(v) && continue
        c = closure(rows, mask, bit(u) | bit(v))
        c == mask && continue
        # todo c va a la misma clase (c es módulo propio => dentro de un maximal)
        root = find(u)
        cc = c
        while cc != 0
            x = trailing_zeros(cc); cc &= cc - ONE
            rx = find(x)
            if rx != root; parent[rx] = root; end
        end
    end
    groups = Dict{Int,UInt64}()
    for v in verts
        r = find(v)
        groups[r] = get(groups, r, UInt64(0)) | bit(v)
    end
    children = sort(collect(values(groups)), by = c -> trailing_zeros(c))
    length(children) >= 4 || error("nodo primo con < 4 hijos")
    children
end

struct Quot
    rows::Vector{UInt64}
    q::Int
    w::Vector{Int}          # tamaños de hijos
    children::Vector{UInt64}
end

function decompose!(out::Vector{Quot}, rows::Vector{UInt64}, n::Int, mask::UInt64)
    count_ones(mask) <= 1 && return
    comps = components(rows, mask)
    if length(comps) > 1
        for c in comps; decompose!(out, rows, n, c); end
        return
    end
    cocs = cocomponents(rows, n, mask)
    if length(cocs) > 1
        for c in cocs; decompose!(out, rows, n, c); end
        return
    end
    children = prime_children(rows, mask)
    q = length(children)
    reps = [trailing_zeros(c) for c in children]
    qrows = zeros(UInt64, q)
    for i in 1:q, j in 1:q
        i == j && continue
        adj = rows[reps[i]+1] & bit(reps[j]) != 0
        # control literal: uniformidad entre hijos
        ci, cj = children[i], children[j]
        cc = ci
        while cc != 0
            x = trailing_zeros(cc); cc &= cc - ONE
            a = rows[x+1] & cj
            (a == (adj ? cj : UInt64(0))) || error("hijos no uniformes")
        end
        adj && (qrows[i] |= bit(j-1))
    end
    push!(out, Quot(qrows, q, [count_ones(c) for c in children], children))
    for c in children; decompose!(out, rows, n, c); end
end

decompose(rows, n) = (out = Quot[]; decompose!(out, rows, n, (ONE << n) - ONE); out)

# ---------- estadísticos sobre un cociente ----------
const SENT = R(-999)   # centinela para regular

function rho_band(rows::Vector{UInt64}, q::Int, d::Vector{Int}, w::Vector{Int}, weighted::Bool)
    # grados (pesados o no), ventana [a,b] en el grado, spread inducido ≤ s/2 (2*spread_S ≤ s)
    dd = weighted ? [sum(w[v] for v in 1:q if rows[u] & bit(v-1) != 0; init=0) for u in 1:q] : d
    s = maximum(dd) - minimum(dd)
    total = weighted ? sum(w) : q
    s == 0 && return (R(1), R(0))
    vals = sort(unique(dd))
    best = R(0); bestw = R(0)
    for ia in 1:length(vals), ib in ia:length(vals)
        a, b = vals[ia], vals[ib]
        S = UInt64(0)
        for u in 1:q
            a <= dd[u] <= b && (S |= bit(u-1))
        end
        lo, hi = typemax(Int), typemin(Int)
        mass = 0
        for u in 1:q
            S & bit(u-1) == 0 && continue
            ds = weighted ? sum(w[v] for v in 1:q if (rows[u] & S) & bit(v-1) != 0; init=0) : count_ones(rows[u] & S)
            lo = min(lo, ds); hi = max(hi, ds)
            mass += weighted ? w[u] : 1
        end
        if 2*(hi - lo) <= s
            rr = R(mass, total)
            if rr > best; best = rr; bestw = R(b - a, s); end
        end
    end
    (best, bestw)
end

function stats(Q::Quot)
    rows, q, w = Q.rows, Q.q, Q.w
    d = [count_ones(r) for r in rows]
    s = maximum(d) - minimum(d)
    band, bandw = rho_band(rows, q, d, w, false)
    bandp, _ = rho_band(rows, q, d, w, true)
    if s == 0
        return (q=q, s=0, lam=SENT, Rr=SENT, Sig=SENT, Sigsym=SENT, band=band, bandw=bandw, bandp=bandp, w=sort(w))
    end
    sumd = sum(d)
    f = [R(q*d[u] - sumd, q) for u in 1:q]
    V = sum(x -> x*x, f)
    qv = [sum(f[v] for v in 1:q if rows[u] & bit(v-1) != 0; init=R(0)) for u in 1:q]
    lam = sum(f .* qv) / V
    r = [qv[u] - V/q - lam*f[u] for u in 1:q]
    sum(r) == 0 || error("r no ortogonal a 1")
    sum(r .* f) == 0 || error("r no ortogonal a f")
    Rr = maximum(r) - minimum(r)
    t = abs(lam) / s
    tsym = max(abs(lam), abs(lam + 1)) / s
    Sig = (t - Rr / R(s)^2) / max(R(1), t)
    Sigsym = (tsym - Rr / R(s)^2) / max(R(1), tsym)
    (q=q, s=s, lam=lam, Rr=Rr, Sig=Sig, Sigsym=Sigsym, band=band, bandw=bandw, bandp=bandp, w=sort(w))
end

# clave simétrica por complemento (G⊔Ḡ agrega el cociente complementado) y como CONJUNTO (k copias repiten)
function keysym(Q::Quot)
    a = stats(Q)
    b = stats(Quot(complement_rows(Q.rows, Q.q), Q.q, Q.w, Q.children))
    # simetría por complemento PROBADA para s, R, Σ^sym, ρ_band; la banda pesada NO lo es (término w_i), va en el par
    a.s == b.s && a.Rr == b.Rr && a.band == b.band && a.Sigsym == b.Sigsym || error("estadístico no simétrico")
    sort([a, b], by = x -> (x.q, x.s, x.lam, x.Rr, x.band, x.bandp, x.w))
end
key(rows, n) = unique(sort([keysym(Q) for Q in decompose(rows, n)], by = x -> (x[1].q, x[1].s, x[1].lam, x[1].Rr, x[1].band, x[1].bandp, x[1].w)))

# ---------- operaciones ----------
function union_(A::Vector{UInt64}, nA::Int, B::Vector{UInt64}, nB::Int)
    (vcat(A, [r << nA for r in B]), nA + nB)
end
function join_(A::Vector{UInt64}, nA::Int, B::Vector{UInt64}, nB::Int)
    mA = (ONE << nA) - ONE; mB = ((ONE << nB) - ONE) << nA
    (vcat([r | mB for r in A], [(r << nA) | mA for r in B]), nA + nB)
end
complement_(A, nA) = (complement_rows(A, nA), nA)

# ---------- F exacto por fuerza bruta ----------
function Fexact(rows::Vector{UInt64}, n::Int)
    best = 1
    for sub in ONE:((ONE << n) - ONE)
        k = count_ones(sub)
        k <= best && continue
        dd = -1; ok = true
        ss = sub
        while ss != 0
            u = trailing_zeros(ss); ss &= ss - ONE
            c = count_ones(rows[u+1] & sub)
            if dd < 0; dd = c; elseif c != dd; ok = false; break; end
        end
        ok && (best = k)
    end
    best
end

function build(n::Int, edges, mask::Int)
    rows = zeros(UInt64, n)
    for (i, (u, v)) in enumerate(edges)
        if mask & (1 << (i-1)) != 0
            rows[u+1] |= bit(v); rows[v+1] |= bit(u)
        end
    end
    rows
end

# ---------- 3. invariancia exhaustiva ----------
function invariancia(nmax::Int)
    for n in 1:nmax
        edges = [(u, v) for u in 0:n-2 for v in u+1:n-1]
        total = 1 << length(edges)
        bad = 0; primes = 0; withprime = 0
        # datos finitos: por F, min ρ_band del host entero (spread>1) y conteo
        minband = Dict{Int,R}(); cnt = Dict{Int,Int}()
        t0 = time()
        for mask in 0:total-1
            rows = build(n, edges, mask)
            k0 = key(rows, n)
            g1 = union_(rows, n, rows, n)
            g2 = complement_(rows, n)
            g3 = union_(rows, n, g2[1], n)
            jj = join_(rows, n, rows, n)
            g4 = union_(rows, n, jj[1], jj[2])
            for g in (g1, g2, g3, g4)
                if key(g[1], g[2]) != k0
                    bad += 1
                    bad <= 5 && println("  MISMATCH n=$n mask=$mask  op=$(g[2])")
                    break
                end
            end
            isprime_literal(rows, n) && (primes += 1)
            isempty(k0) || (withprime += 1)
            d = [count_ones(r) for r in rows]
            if maximum(d) - minimum(d) > 1
                Fv = Fexact(rows, n)
                b, _ = rho_band(rows, n, d, ones(Int, n), false)
                minband[Fv] = min(get(minband, Fv, R(2)), b)
                cnt[Fv] = get(cnt, Fv, 0) + 1
            end
        end
        println("n=$n grafos=$total mismatches=$bad primos=$primes con_cociente_primo=$withprime  [$(round(time()-t0, digits=1)) s]")
        for Fv in sort(collect(keys(minband)))
            println("   spread>1, F=$Fv: hosts=$(cnt[Fv]) min rho_band=$(minband[Fv]) ≈ $(round(Float64(minband[Fv]), digits=4))")
        end
        flush(stdout)
    end
end

# ---------- 4. extensión prima por un vértice ----------
function extension_prima(nmax::Int)
    for n in 2:nmax
        edges = [(u, v) for u in 0:n-2 for v in u+1:n-1]
        total = 1 << length(edges)
        noext = 0; excess = Dict{Int,Int}(); nonprime = 0
        worst = (0, 0, 0)
        for mask in 0:total-1
            rows = build(n, edges, mask)
            isprime_literal(rows, n) && continue
            nonprime += 1
            F0 = Fexact(rows, n)
            bestF = typemax(Int)
            for pat in 0:(1 << n)-1
                r2 = vcat(copy(rows), [UInt64(pat)])
                for u in 0:n-1
                    pat & (1 << u) != 0 && (r2[u+1] |= bit(n))
                end
                isprime_literal(r2, n+1) || continue
                bestF = min(bestF, Fexact(r2, n+1))
            end
            if bestF == typemax(Int)
                noext += 1
            else
                e = bestF - F0
                excess[e] = get(excess, e, 0) + 1
                e > worst[1] && (worst = (e, mask, F0))
            end
        end
        println("ext1 n=$n no_primos=$nonprime sin_extension_prima_1v=$noext  exceso_minimo(F(G')-F(G)) -> conteo: $(sort(collect(excess)))  peor=$worst")
        flush(stdout)
    end
end

# ---------- 5. injerto con aristas sobre un primo ----------
function injerto(nmax::Int, maxprimes::Int)
    for n in 4:nmax
        edges = [(u, v) for u in 0:n-2 for v in u+1:n-1]
        total = 1 << length(edges)
        primes = Int[]
        for mask in 0:total-1
            isprime_literal(build(n, edges, mask), n) && push!(primes, mask)
        end
        sel = length(primes) <= maxprimes ? primes : primes[1:maxprimes]
        VG = (ONE << n) - ONE
        fails = 0; tests = 0; extra_max = 0
        for mask in sel
            rows = build(n, edges, mask)
            for t in 1:2, inner in 0:(t == 2 ? 1 : 0), pat in 0:(1 << (n*t))-1
                r2 = vcat(copy(rows), zeros(UInt64, t))
                for b in 0:t-1, u in 0:n-1
                    if pat & (1 << (b*n + u)) != 0
                        r2[u+1] |= bit(n+b); r2[n+b+1] |= bit(u)
                    end
                end
                if t == 2 && inner == 1
                    r2[n+1] |= bit(n+1); r2[n+2] |= bit(n)
                end
                qs = decompose(r2, n+t)
                ok = false
                for Q in qs
                    cover = reduce(|, Q.children)
                    if cover & VG == VG && all(count_ones(c & VG) <= 1 for c in Q.children)
                        ok = true; extra_max = max(extra_max, Q.q - n)
                    end
                end
                tests += 1
                ok || (fails += 1; fails <= 3 && println("  FALLA injerto n=$n mask=$mask t=$t pat=$pat"))
            end
        end
        println("injerto n=$n primos_usados=$(length(sel))/$(length(primes)) tests=$tests fallas=$fails  max_extra=$extra_max")
        flush(stdout)
    end
end

# ---------- extremales ----------
function read_edgelist(path::String, n::Int)
    rows = zeros(UInt64, n)
    for line in eachline(path)
        s = strip(line)
        (isempty(s) || startswith(s, "#")) && continue
        u, v = parse.(Int, split(s))
        rows[u+1] |= bit(v); rows[v+1] |= bit(u)
    end
    rows
end

function extremales(folder::String)
    inv = joinpath(folder, "certificados.jsonl")
    for line in eachline(inv)
        isempty(strip(line)) && continue
        m = match(r"\"archivo\": \"([^\"]+)\", \"n\": (\d+), \"F_decl\": (\d+)", line)
        m === nothing && continue
        file, n, Fd = m.captures[1], parse(Int, m.captures[2]), parse(Int, m.captures[3])
        rows = read_edgelist(joinpath(folder, file), n)
        qs = decompose(rows, n)
        orders = sort([Q.q for Q in qs], rev=true)
        pr = isprime_literal(rows, n)
        big = qs[argmax([Q.q for Q in qs])]
        st = stats(big)
        println("$file n=$n F_decl=$Fd primo=$pr cocientes_primos=$orders  Qmax: s=$(st.s) lam=$(round(Float64(st.lam),digits=4)) R=$(round(Float64(st.Rr),digits=4)) Sig=$(round(Float64(st.Sig),digits=4)) Sigsym=$(round(Float64(st.Sigsym),digits=4)) rho_band=$(st.band) ($(round(Float64(st.band),digits=3)))")
        flush(stdout)
    end
end

function main()
    nmax = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 7
    folder = length(ARGS) >= 2 ? ARGS[2] : ""
    println("== testigos n=6 (X=K4⊔K2, Y) ==")
    X = UInt64[14,13,11,7,32,16]; Y = UInt64[28,44,11,7,1,2]
    for (nm, g) in (("X", X), ("Y", Y))
        qs = decompose(g, 6)
        println("$nm: cocientes primos = $([ (Q.q, Q.w) for Q in qs ])  stats=$([stats(Q) for Q in qs])")
    end
    if folder != ""
        println("== extremales O2 =="); extremales(folder)
    end
    println("== invariancia exhaustiva (4 operaciones) =="); invariancia(nmax)
    println("== extensión prima por 1 vértice =="); extension_prima(min(nmax, 6))
    println("== injerto con aristas sobre primos =="); injerto(min(nmax, 6), 60)
    println("FIN")
end

main()
