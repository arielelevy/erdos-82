# hr_gate.jl — FRENTE A, factory 2026-11-11. Gate con instrumento propio del lema de H_r.
# Autor: Claude (frente A). NO importa codigo/verif_halving_P4.py ni ningun script previo.
#
# Objeto: H_r(G) = P4[rG, K_r[G], K_r[G], rG]  (punta, centro, centro, punta), N = r n, |H| = 4N.
# Afirmaciones a verificar, para todo G de orden n:
#   (S)  spread(H) = 2N - n + s_G
#   (R)  toda S con spread(H[S]) <= D := floor(spread(H)/2) cumple |S| <= 2N + 4n - 4
#   (F)  F(H) <= 4 r F(G)
# Dos instrumentos:
#   I1 "literal": construye la matriz de adyacencia de H desde la definicion y recorre TODOS los
#       subconjuntos S de V(H) (fuerza bruta por mascara de bits). No usa ninguna formula de grados.
#   I2 "perfiles": DP exacto sobre perfiles (tamano, min, max) por parte; usa las formulas de grado
#       derivadas en el informe. Se valida contra I1 (igualdad exacta por patron de partes activas)
#       y despues se extiende a (r,n) mas grandes.
# Uso:  julia -t 4 hr_gate.jl <modo>      modos: cross | dp | heavy | dp8
# Salida incremental con flush.

const INF = 1 << 20

# ---------- grafos chicos ----------
pairidx(i, j) = (j - 1) * (j - 2) ÷ 2 + i - 1          # 1 <= i < j, 0-based bit; pares con j<=n-1 en bits bajos

function adj_from_mask(n::Int, mask::UInt64)
    adj = zeros(UInt64, n)
    for j in 2:n, i in 1:j-1
        if (mask >> pairidx(i, j)) & 1 == 1
            adj[i] |= UInt64(1) << (j - 1)
            adj[j] |= UInt64(1) << (i - 1)
        end
    end
    return adj
end

function all_perms(n::Int)
    res = Vector{Vector{Int}}()
    p = collect(1:n)
    function rec(k)
        if k > n
            push!(res, copy(p)); return
        end
        for i in k:n
            p[k], p[i] = p[i], p[k]
            rec(k + 1)
            p[k], p[i] = p[i], p[k]
        end
    end
    rec(1)
    return res
end

# tabla: para cada permutacion, destino de cada bit de par
function perm_tables(n::Int)
    perms = all_perms(n)
    m = n * (n - 1) ÷ 2
    tabs = Matrix{Int}(undef, m, length(perms))
    for (k, p) in enumerate(perms)
        for j in 2:n, i in 1:j-1
            a, b = p[i], p[j]
            if a > b
                a, b = b, a
            end
            tabs[pairidx(i, j)+1, k] = pairidx(a, b)
        end
    end
    return tabs
end

function canon(mask::UInt64, tabs::Matrix{Int})
    m, np = size(tabs)
    best = typemax(UInt64)
    @inbounds for k in 1:np
        x = UInt64(0)
        for e in 1:m
            if (mask >> (e - 1)) & 1 == 1
                x |= UInt64(1) << tabs[e, k]
            end
        end
        if x < best
            best = x
        end
    end
    return best
end

# representantes de clases de isomorfismo, por extension de un vertice + forma canonica (min sobre S_n)
function iso_reps(n::Int)
    n == 1 && return UInt64[0]
    prev = iso_reps(n - 1)
    tabs = perm_tables(n)
    cands = UInt64[]
    base = (n - 1) * (n - 2) ÷ 2
    for g in prev, nb in 0:(1<<(n-1))-1
        push!(cands, g | (UInt64(nb) << base))
    end
    out = Vector{UInt64}(undef, length(cands))
    Threads.@threads for i in eachindex(cands)
        out[i] = canon(cands[i], tabs)
    end
    return sort(unique(out))
end

all_labeled(n::Int) = UInt64.(0:(UInt64(1)<<(n*(n-1)÷2))-1)

# F(G), s_G literales
function F_and_spread(n::Int, adj::Vector{UInt64})
    bestF = 0
    for S in UInt64(1):(UInt64(1)<<n)-1
        k = count_ones(S)
        k <= bestF && continue
        T = S; d0 = -1; ok = true
        while T != 0
            v = trailing_zeros(T); T &= T - 1
            dg = count_ones(adj[v+1] & S)
            if d0 < 0
                d0 = dg
            elseif dg != d0
                ok = false; break
            end
        end
        ok && (bestF = k)
    end
    full = (UInt64(1) << n) - 1
    degs = [count_ones(adj[v] & full) for v in 1:n]
    return bestF, maximum(degs) - minimum(degs)
end

# ---------- I1: literal ----------
# variante: :P4 (el objeto), :noBC (control: se borra el join centro-centro), :C4 (control: se agrega punta-punta)
function buildH(n::Int, adjG::Vector{UInt64}, r::Int; variante::Symbol=:P4)
    N = r * n; M = 4N
    @assert M <= 62
    adj = zeros(UInt64, M)
    id(p, i, v) = p * N + i * n + v
    for p in 0:3, i in 0:r-1, v in 0:n-1
        u = id(p, i, v)
        for w in 0:n-1                      # copia de G
            if (adjG[v+1] >> w) & 1 == 1
                adj[u+1] |= UInt64(1) << id(p, i, w)
            end
        end
        if p == 1 || p == 2                 # centros: join de las r copias
            for i2 in 0:r-1, w in 0:n-1
                i2 == i && continue
                adj[u+1] |= UInt64(1) << id(p, i2, w)
            end
        end
        for q in 0:3                        # aristas del cociente
            edge = abs(p - q) == 1
            if variante == :noBC && ((p == 1 && q == 2) || (p == 2 && q == 1))
                edge = false
            end
            if variante == :C4 && ((p == 0 && q == 3) || (p == 3 && q == 0))
                edge = true
            end
            edge || continue
            for i2 in 0:r-1, w in 0:n-1
                adj[u+1] |= UInt64(1) << id(q, i2, w)
            end
        end
    end
    for u in 1:M, w in 1:M                  # simetria y sin lazos
        @assert ((adj[u] >> (w - 1)) & 1) == ((adj[w] >> (u - 1)) & 1)
    end
    for u in 1:M
        @assert (adj[u] >> (u - 1)) & 1 == 0
    end
    return adj
end

function spread_full(adj::Vector{UInt64})
    degs = [count_ones(a) for a in adj]
    return maximum(degs) - minimum(degs)
end

# un tramo de mascaras [lo,hi]; estado propio (sin variables compartidas entre hilos)
function brute_chunk(adj::Vector{UInt64}, pm::NTuple{4,UInt64}, lo::UInt64, hi::UInt64, D::Int)
    tA = zeros(Int, 15); tF = 0
    @inbounds for S in lo:hi
        S == 0 && continue
        k = count_ones(S)
        pat = ((S & pm[1]) != 0 ? 1 : 0) | ((S & pm[2]) != 0 ? 2 : 0) |
              ((S & pm[3]) != 0 ? 4 : 0) | ((S & pm[4]) != 0 ? 8 : 0)
        (k <= tA[pat] && k <= tF) && continue
        T = S; mn = 1000; mx = -1
        while T != 0
            v = trailing_zeros(T); T &= T - 1
            dg = count_ones(adj[v+1] & S)
            dg < mn && (mn = dg)
            dg > mx && (mx = dg)
            mx - mn > D && break
        end
        sp = mx - mn
        if sp <= D && k > tA[pat]
            tA[pat] = k
        end
        if sp == 0 && k > tF
            tF = k
        end
    end
    return tA, tF
end

# maximo |S| con spread(H[S]) <= D, por patron de partes activas (1..15), y F(H) = max |S| regular
function brute(adj::Vector{UInt64}, N::Int, D::Int)
    M = 4N
    pm = ntuple(p -> ((UInt64(1) << N) - 1) << ((p - 1) * N), 4)
    total = UInt64(1) << M
    nch = min(256, Int(total))
    chunk = total ÷ nch
    locA = [zeros(Int, 15) for _ in 1:nch]
    locF = zeros(Int, nch)
    Threads.@threads for c in 1:nch
        lo = UInt64(c - 1) * chunk
        hi = c == nch ? total - 1 : lo + chunk - 1
        locA[c], locF[c] = brute_chunk(adj, pm, lo, hi, D)
    end
    bA = zeros(Int, 15)
    for c in 1:nch, p in 1:15
        bA[p] = max(bA[p], locA[c][p])
    end
    return bA, maximum(locF)
end

# ---------- I2: perfiles ----------
# Formulas de grado en H[S] (derivadas en el informe, validadas contra I1):
#   v en punta A, copia i con T_i = S∩A_i:   deg = deg_{G[T_i]}(v) + b
#   v en centro B, copia i:                  deg = deg_{G[T_i]}(v) - |T_i| + b + a + c
#   C y D por simetria (C: b + c + d ; D: + c).
# Perfil de una parte: (tamano, lo, hi) con lo/hi = min/max de la cantidad "interna" sobre S∩parte:
#   punta:  deg_{G[T_i]}(v)               en [0, n-1]
#   centro: deg_{G[T_i]}(v) - |T_i| + n   en [0, n-1]   (corrimiento +n para indexar)
function part_tables(n::Int, adjG::Vector{UInt64}, r::Int)
    N = r * n
    optsA = Set{NTuple{3,Int}}(); optsB = Set{NTuple{3,Int}}()
    for T in UInt64(1):(UInt64(1)<<n)-1
        t = count_ones(T); mn = 1000; mx = -1; U = T
        while U != 0
            v = trailing_zeros(U); U &= U - 1
            dg = count_ones(adjG[v+1] & T)
            mn = min(mn, dg); mx = max(mx, dg)
        end
        push!(optsA, (t, mn, mx))
        push!(optsB, (t, mn - t + n, mx - t + n))
    end
    function build(opts)
        reach = falses(N + 1, n, n)             # selecciones NO vacias
        for _ in 1:r
            new = copy(reach)
            for (t, lo, hi) in opts
                new[t+1, lo+1, hi+1] = true
            end
            for s in 1:N, l in 0:n-1, h in l:n-1
                reach[s+1, l+1, h+1] || continue
                for (t, lo, hi) in opts
                    s + t <= N || continue
                    new[s+t+1, min(l, lo)+1, max(h, hi)+1] = true
                end
            end
            reach = new
        end
        mh = fill(INF, N + 1, n)                # mh[s+1, thr+1] = min hi con lo >= thr
        for s in 1:N, thr in 0:n-1
            best = INF
            for l in thr:n-1, h in l:n-1
                if reach[s+1, l+1, h+1] && h < best
                    best = h
                end
            end
            mh[s+1, thr+1] = best
        end
        return mh
    end
    return build(optsA), build(optsB)
end

@inline function getmh(mh::Matrix{Int}, s::Int, thr::Int, n::Int)
    thr <= 0 && return @inbounds mh[s+1, 1]
    thr > n - 1 && return INF
    return @inbounds mh[s+1, thr+1]
end

# spread minimo alcanzable con tamanos (a,b,c,d) por parte; INF si no alcanzable
function minspread(sz::NTuple{4,Int}, mhA, mhB, n::Int)
    a, b, c, d = sz
    off = (b, a + b + c - n, b + c + d - n, c)
    tabs = (mhA, mhB, mhB, mhA)
    for p in 1:4
        if sz[p] > 0 && getmh(tabs[p], sz[p], 0, n) >= INF
            return INF
        end
    end
    best = INF
    for p in 1:4
        sz[p] > 0 || continue
        for x in 0:n-1
            ell = x + off[p]
            top = -INF; ok = true
            for q in 1:4
                sz[q] > 0 || continue
                h = getmh(tabs[q], sz[q], ell - off[q], n)
                if h >= INF
                    ok = false; break
                end
                top = max(top, h + off[q])
            end
            ok || continue
            sp = top - ell
            sp < best && (best = sp)
        end
    end
    return best
end

function dp(n::Int, adjG::Vector{UInt64}, r::Int, D::Int)
    N = r * n
    mhA, mhB = part_tables(n, adjG, r)
    bA = zeros(Int, 15); bF = 0
    for a in 0:N, b in 0:N, c in 0:N, d in 0:N
        k = a + b + c + d
        k == 0 && continue
        pat = (a > 0 ? 1 : 0) | (b > 0 ? 2 : 0) | (c > 0 ? 4 : 0) | (d > 0 ? 8 : 0)
        (k <= bA[pat] && k <= bF) && continue
        sp = minspread((a, b, c, d), mhA, mhB, n)
        sp >= INF && continue
        if sp <= D && k > bA[pat]
            bA[pat] = k
        end
        if sp == 0 && k > bF
            bF = k
        end
    end
    return bA, bF
end

# ---------- cotas del informe ----------
cota_lema(N, n) = 2N + 4n - 4
function cota_patron(pat::Int, N::Int, n::Int, D::Int)     # cotas caso por caso (informe §2)
    np = count_ones(pat)
    np == 4 && return 2 * (D + 2n - 1)
    np == 3 && return N + D + 2n - 1
    return 2N
end

mutable struct Acum
    grafos::Int
    maxadm::Int          # max_G del maximo |S| admisible
    minadm::Int
    viol_lema::Int       # (R) violada
    viol_patron::Int     # cota caso por caso violada
    viol_F::Int          # F(H) > 4 r F(G)
    viol_Finf::Int       # F(H) < 2 r F(G)
    ctrl_2N::Int         # control negativo: |S| <= 2N  (debe fallar en algun G)
    ctrl_F::Int          # control negativo: F(H) <= 2rF(G) - 1 (debe fallar siempre)
    maxFratio::Float64   # max F(H) / (r F(G))
    Fge::Int             # casos con F(H) > 2 r F(G)
    argmax::UInt64
    viol_fina::Int       # cotas AFINADAS por patron (informe §2): 4 partes 2D+2n; 3 partes N+D+n; <=2 partes 2N
    viol_Ffina::Int      # F afinada: r>=2: F(H) == 2rF(G);  r=1: F(H) <= max(2F,4F-2)
    alcanza::Int         # grafos con maxAdm == 2N+2n-2 (control negativo de la cota afinada menos 1)
end
Acum() = Acum(0, 0, typemax(Int), 0, 0, 0, 0, 0, 0, 0.0, 0, 0, 0, 0, 0)

function registrar!(ac::Acum, mask, n, r, sG, FG, bA, bF)
    N = r * n; D = (2N - n + sG) ÷ 2
    m = maximum(bA)
    ac.grafos += 1
    if m > ac.maxadm
        ac.maxadm = m; ac.argmax = mask
    end
    ac.minadm = min(ac.minadm, m)
    m > cota_lema(N, n) && (ac.viol_lema += 1)
    for p in 1:15
        bA[p] > cota_patron(p, N, n, D) && (ac.viol_patron += 1)
    end
    for p in 1:15
        np = count_ones(p)
        fina = np == 4 ? 2D + 2n : (np == 3 ? N + D + n : 2N)
        bA[p] > fina && (ac.viol_fina += 1)
    end
    m == 2N + 2n - 2 && (ac.alcanza += 1)
    if r >= 2
        bF == 2r * FG || (ac.viol_Ffina += 1)
    else
        bF <= max(2FG, 4FG - 2) || (ac.viol_Ffina += 1)
    end
    bF > 4r * FG && (ac.viol_F += 1)
    bF < 2r * FG && (ac.viol_Finf += 1)
    m > 2N && (ac.ctrl_2N += 1)
    bF > 2r * FG - 1 && (ac.ctrl_F += 1)
    ac.maxFratio = max(ac.maxFratio, bF / (r * FG))
    bF > 2r * FG && (ac.Fge += 1)
end

function imprimir(io, tag, n, r, ac::Acum)
    N = r * n
    println(io, "$tag n=$n r=$r |H|=$(4N) grafos=$(ac.grafos) maxAdm=[$(ac.minadm),$(ac.maxadm)] cota=$(cota_lema(N,n)) ",
        "retMax=$(round(ac.maxadm/(4N),digits=4)) cotaRet=$(round(cota_lema(N,n)/(4N),digits=4)) ",
        "violLema=$(ac.viol_lema) violPatron=$(ac.viol_patron) violF=$(ac.viol_F) violFinf=$(ac.viol_Finf) ",
        "maxF/(rF(G))=$(round(ac.maxFratio,digits=3)) casosF>2rF=$(ac.Fge) ",
        "| CTRL |S|<=2N falla en $(ac.ctrl_2N)/$(ac.grafos); CTRL F<=2rF-1 falla en $(ac.ctrl_F)/$(ac.grafos) ",
        "argmax=0x$(string(ac.argmax,base=16)) || AFINADA: cota=$(2N+2n-2) violFina=$(ac.viol_fina) violFfina=$(ac.viol_Ffina) ",
        "CTRL |S|<=2N+2n-3 falla en $(ac.alcanza)/$(ac.grafos)")
    flush(io)
end

# ---------- modos ----------
# cross: I1 literal sobre TODOS los grafos etiquetados (o representantes, si se indica), comparado con I2
function modo_cross(io, casos)
    difs = 0; difS = 0; tot = 0
    for (n, r, usar_reps) in casos
        masks = usar_reps ? iso_reps(n) : all_labeled(n)
        ac = Acum(); N = r * n
        t0 = time()
        for mask in masks
            adjG = adj_from_mask(n, mask)
            FG, sG = F_and_spread(n, adjG)
            H = buildH(n, adjG, r)
            spH = spread_full(H)
            spH == 2N - n + sG || (difS += 1)
            D = spH ÷ 2                        # I1 usa el spread LITERAL de H
            bA1, bF1 = brute(H, N, D)
            bA2, bF2 = dp(n, adjG, r, (2N - n + sG) ÷ 2)
            if bA1 != bA2 || bF1 != bF2
                difs += 1
                println(io, "  DIFERENCIA I1/I2 n=$n r=$r mask=$mask I1=$bA1/$bF1 I2=$bA2/$bF2")
            end
            registrar!(ac, mask, n, r, sG, FG, bA1, bF1)
            tot += 1
        end
        imprimir(io, usar_reps ? "I1-reps" : "I1-etiq", n, r, ac)
        println(io, "   (t=$(round(time()-t0,digits=1))s; diferencias I1/I2 acumuladas=$difs; spread!=formula acumuladas=$difS)")
        flush(io)
    end
    println(io, "CROSS TOTAL: instancias (G,r)=$tot ; diferencias I1 vs I2 = $difs ; spread(H) != 2N-n+s_G en $difS")
    flush(io)
end

# controles estructurales con I1: el instrumento debe DETECTAR violacion cuando el objeto o el umbral cambian
function modo_controles(io)
    for (n, r) in ((1, 4), (2, 2), (2, 3), (3, 2))
        N = r * n
        for variante in (:noBC, :C4)
            v = 0; g = 0; mx = 0
            for mask in all_labeled(n)
                adjG = adj_from_mask(n, mask)
                H = buildH(n, adjG, r; variante=variante)
                D = spread_full(H) ÷ 2
                bA, _ = brute(H, N, D)
                m = maximum(bA); mx = max(mx, m); g += 1
                m > cota_lema(N, n) && (v += 1)
            end
            println(io, "CTRL-OBJETO variante=$variante n=$n r=$r: maxAdm=$mx cota=$(cota_lema(N,n)) violaciones=$v/$g")
        end
        # umbral alterado: D -> spread(H) (sin dividir): S = V(H) es admisible, |S| = 4N
        v = 0; g = 0; mx = 0
        for mask in all_labeled(n)
            adjG = adj_from_mask(n, mask)
            H = buildH(n, adjG, r)
            bA, _ = brute(H, N, spread_full(H))
            m = maximum(bA); mx = max(mx, m); g += 1
            m > cota_lema(N, n) && (v += 1)
        end
        println(io, "CTRL-UMBRAL D:=spread n=$n r=$r: maxAdm=$mx cota=$(cota_lema(N,n)) violaciones=$v/$g")
        # umbral D+1 con I1 (sensibilidad: no es parte del lema)
        v = 0; g = 0; mx = 0
        for mask in all_labeled(n)
            adjG = adj_from_mask(n, mask)
            H = buildH(n, adjG, r)
            bA, _ = brute(H, N, spread_full(H) ÷ 2 + 1)
            m = maximum(bA); mx = max(mx, m); g += 1
            m > cota_lema(N, n) && (v += 1)
        end
        println(io, "SENSIB D+1 n=$n r=$r: maxAdm=$mx cota=$(cota_lema(N,n)) violaciones=$v/$g")
        flush(io)
    end
end

function modo_dp(io, casos)
    tot = 0; vt = 0
    for (n, rs) in casos
        masks = iso_reps(n)
        info = [F_and_spread(n, adj_from_mask(n, m)) for m in masks]
        for r in rs
            t0 = time()
            res = Vector{Tuple{Vector{Int},Int}}(undef, length(masks))
            Threads.@threads for i in eachindex(masks)
                adjG = adj_from_mask(n, masks[i])
                FG, sG = info[i]
                res[i] = dp(n, adjG, r, (2r * n - n + sG) ÷ 2)
            end
            ac = Acum()
            for i in eachindex(masks)
                registrar!(ac, masks[i], n, r, info[i][2], info[i][1], res[i][1], res[i][2])
            end
            imprimir(io, "I2", n, r, ac)
            println(io, "   (t=$(round(time()-t0,digits=1))s)")
            flush(io)
            tot += ac.grafos
            vt += ac.viol_lema + ac.viol_patron + ac.viol_F + ac.viol_Finf + ac.viol_fina + ac.viol_Ffina
        end
    end
    println(io, "DP TOTAL: instancias (clase de G, r)=$tot ; violaciones totales (lema+patron+F+Finf+fina+Ffina)=$vt")
    flush(io)
end

function main()
    modo = length(ARGS) >= 1 ? ARGS[1] : "cross"
    io = stdout
    println(io, "hr_gate.jl modo=$modo hilos=$(Threads.nthreads())"); flush(io)
    for n in 1:6
        c = length(iso_reps(n))
        println(io, "control conteo de clases de isomorfismo n=$n: $c (esperado $((1,2,4,11,34,156)[n]))")
    end
    flush(io)
    if modo == "cross"
        casos = [(1, 1, false), (1, 2, false), (1, 3, false), (1, 4, false), (1, 5, false), (1, 6, false),
            (2, 1, false), (2, 2, false), (2, 3, false),
            (3, 1, false), (3, 2, false),
            (4, 1, false), (5, 1, false), (6, 1, true)]
        modo_cross(io, casos)
        modo_controles(io)
    elseif modo == "heavy"        # 28 bits: (n,r) = (1,7) y (7,1) no; 28 bits = (1,7); 32 bits = (2,4),(4,2),(1,8)
        modo_cross(io, [(1, 7, false), (1, 8, false), (2, 4, false), (4, 2, true)])
    elseif modo == "dp"
        modo_dp(io, [(1, 1:12), (2, 1:10), (3, 1:8), (4, 1:8), (5, 1:6), (6, 1:4), (7, 1:3)])
    elseif modo == "dp8"
        println(io, "clases n=7: $(length(iso_reps(7))) (esperado 1044)"); flush(io)
        c8 = length(iso_reps(8))
        println(io, "clases n=8: $c8 (esperado 12346)"); flush(io)
        modo_dp(io, [(8, 1:3)])
    elseif modo == "dpx"          # extension en r
        modo_dp(io, [(1, 13:20), (2, 11:16), (3, 9:12), (4, 9:10), (5, 7:8), (6, 5:6), (7, 4:4)])
    end
    println(io, "FIN modo=$modo"); flush(io)
end

main()
