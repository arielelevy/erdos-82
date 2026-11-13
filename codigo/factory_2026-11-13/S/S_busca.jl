# Frente S (ola 4, factory 2026-11-13) -- buscador con movimientos que preservan grados y siembra estructurada.
# Julia sin paquetes. Biblioteca exacta: D2_lib.jl (copia de factory_2026-11-11/T, B&B validado por D2).
#
#   julia -t <hilos> S_busca.jl <salida.log> <modo> <n> <pasos_por_arista> <semillas> [familias] [semilla_base]
#
# modo:
#   h     : minimizar h(H) = max|S| con spr(H[S]) <= floor(spr(H)/2), entre hosts con spr >= 2 (control Q_t)
#   h1s2  : minimizar h1 = max|S| con spr(H[S]) <= 1, entre hosts de spread EXACTAMENTE 2
#   Fs2   : minimizar F (inducido regular maximo), spread exactamente 2
#   Fs1   : minimizar F, spread <= 1
# familias (siembra; lista fijada ANTES de medir; ninguna es Q_t ni la contiene por construccion):
#   gnp  : G(n,1/2)
#   sbm  : dos bloques de n/2 con densidades pA, pB, pc ~ U[0,1]
#   circ : bicirculante con conjuntos de simbolos al azar (incluye circulantes)
#   rc   : d-regular al azar (d ~ n/2) mas (spread 2) un 2-factor sobre la mitad / (spread <= 1) menos matching
#   Las semillas se reparten en ronda entre las familias pedidas (por defecto "gnp,sbm,circ,rc").
# Movimientos: 2-swap que preserva grados (prob. 0,7) y volteo de un par (0,3); en los modos con spread
#   restringido el volteo se rechaza si viola la restriccion (restriccion dura).
# Energia: valor + 0,95*min(1, log2(nopt)/12) (nopt = numero de S optimos, tope 4096), como D2/T.
# Temperatura geometrica 0,6 -> 0,03. Presupuesto normalizado: pasos = pasos_por_arista * C(n,2).
# Evaluacion: exacta (B&B). Para acelerar el rechazo se corta la busqueda en cur+3 (un candidato con
#   valor >= cur+3 se rechaza sin conocer su valor exacto; a T <= 0,6 su probabilidad seria < e^-5).
# Salida incremental: lineas MEJORA / FIN con el grafo en filas hexadecimales.
include(joinpath(@__DIR__, "D2_lib.jl"))

const OUTLOCK = ReentrantLock()
logln(io, s) = lock(OUTLOCK) do
    println(io, s); flush(io)
end

function nth_bit(m::M, k::Int)
    for _ in 1:k-1
        m &= m - M(1)
    end
    return trailing_zeros(m) + 1
end

# --- restricciones de spread ---
spread_ok(mode, s) = mode == "h" ? s >= 2 : mode == "Fs1" ? s <= 1 : s == 2
function penal(adj, n, mode)
    lo, hi, s = degs_spread(adj, n)
    spread_ok(mode, s) && return 0
    if mode == "h"
        return 2 - s
    end
    W = mode == "Fs1" ? 1 : 2
    s < W && mode != "Fs1" && return W - s
    best = typemax(Int)
    for c in lo:max(lo, hi - W)
        t = 0
        for v in 1:n
            d = count_ones(adj[v])
            t += d < c ? c - d : (d > c + W ? d - c - W : 0)
        end
        best = min(best, t)
    end
    return best
end
function reparar!(adj, n, mode, x::XS)
    p0 = penal(adj, n, mode)
    it = 0
    while p0 > 0 && it < 400 * n * n
        it += 1
        i = randint!(x, n); j = randint!(x, n); i == j && continue
        flip!(adj, i, j)
        p1 = penal(adj, n, mode)
        if p1 <= p0
            p0 = p1
        else
            flip!(adj, i, j)
        end
    end
    return p0 == 0
end

# --- familias de siembra ---
function seed_gnp(n, x)
    return random_graph(x, n, 0.5)
end
function seed_sbm(n, x)
    pA = randf!(x); pB = randf!(x); pc = randf!(x); a = n ÷ 2
    adj = zeros(M, n)
    for i in 1:n, j in i+1:n
        p = (i <= a && j <= a) ? pA : (i > a && j > a) ? pB : pc
        randf!(x) < p && flip!(adj, i, j)
    end
    return adj
end
# sbm3: dos bloques de n/2 con densidades pA, pB, pc tomadas de {0, 1/2, 1} (27 combinaciones, al azar).
# Familia de bloques extremos (cografos, umbral, bipartitos, ...); agregada DESPUES del primer control.
function seed_sbm3(n, x)
    vals = (0.0, 0.5, 1.0)
    pA = vals[randint!(x, 3)]; pB = vals[randint!(x, 3)]; pc = vals[randint!(x, 3)]; a = n ÷ 2
    adj = zeros(M, n)
    for i in 1:n, j in i+1:n
        p = (i <= a && j <= a) ? pA : (i > a && j > a) ? pB : pc
        randf!(x) < p && flip!(adj, i, j)
    end
    return adj
end
function seed_circ(n, x)
    t = n ÷ 2; adj = zeros(M, n)
    for s in 1:(t÷2), side in 0:1
        randf!(x) < 0.5 || continue
        for i in 0:t-1
            u = side * t + i + 1; v = side * t + mod(i + s, t) + 1
            adj[u] |= bit(v); adj[v] |= bit(u)
        end
    end
    for j in 0:t-1
        randf!(x) < 0.5 || continue
        for i in 0:t-1
            u = i + 1; v = t + mod(i + j, t) + 1
            adj[u] |= bit(v); adj[v] |= bit(u)
        end
    end
    if isodd(n)   # vertice extra al azar
        for v in 1:n-1
            randf!(x) < 0.5 && flip!(adj, n, v)
        end
    end
    return adj
end
function swap2!(adj, n, x::XS)
    a = randint!(x, n); adj[a] == 0 && return false
    c = randint!(x, n); (c == a || adj[c] == 0) && return false
    b = nth_bit(adj[a], randint!(x, count_ones(adj[a])))
    d = nth_bit(adj[c], randint!(x, count_ones(adj[c])))
    (b == c || d == a || b == d) && return false
    ((adj[a] >> (c - 1)) & 1 == 1 || (adj[b] >> (d - 1)) & 1 == 1) && return false
    flip!(adj, a, b); flip!(adj, c, d); flip!(adj, a, c); flip!(adj, b, d)
    return true
end
function random_regular(n, d, x)
    # configuracion por Havel-Hakimi y mezcla por 2-swaps
    degs = fill(d, n); isodd(n * d) && (degs[n] -= 1)
    adj = zeros(M, n); rem = copy(degs)
    for _ in 1:n
        v = argmax(rem); k = rem[v]; k == 0 && break
        rem[v] = 0
        cand = sort([u for u in 1:n if u != v && rem[u] > 0 && (adj[v] >> (u - 1)) & 1 == 0], by=u -> -rem[u])
        length(cand) < k && break
        for u in cand[1:k]
            flip!(adj, v, u); rem[u] -= 1
        end
    end
    for _ in 1:(20*n*n)
        swap2!(adj, n, x)
    end
    return adj
end
function seed_rc(n, x, mode)
    d = n ÷ 2 - 1 + randint!(x, 3) - 2
    d = clamp(d, 2, n - 4)
    adj = random_regular(n, d, x)
    half = n ÷ 2
    perm = collect(1:n)
    for i in n:-1:2
        j = randint!(x, i); perm[i], perm[j] = perm[j], perm[i]
    end
    B = perm[1:half]
    if mode == "Fs1"   # quitar un matching en la mitad
        for k in 1:2:half-1
            u, v = B[k], B[k+1]
            (adj[u] >> (v - 1)) & 1 == 1 && flip!(adj, u, v)
        end
    else               # agregar un 2-factor (ciclo) en la mitad, aristas nuevas donde se pueda
        for k in 1:half
            u, v = B[k], B[mod(k, half)+1]
            (adj[u] >> (v - 1)) & 1 == 0 && flip!(adj, u, v)
        end
    end
    return adj
end
function make_seed(fam, n, x, mode)
    fam == "gnp" && return seed_gnp(n, x)
    fam == "sbm" && return seed_sbm(n, x)
    fam == "sbm3" && return seed_sbm3(n, x)
    fam == "circ" && return seed_circ(n, x)
    fam == "rc" && return seed_rc(n, x, mode)
    error("familia desconocida $fam")
end

# --- objetivo ---
function objective(adj, n, mode; abortat=typemax(Int))
    if mode == "h"
        s = spread_of(adj, n); D = s >> 1
    elseif mode == "h1s2"
        D = 1
    else
        D = 0
    end
    v, c, m, bb = win_max_count(adj, n, D; countcap=4096, abortat=abortat)
    return v, c, bb.stop && v >= abortat
end
energy(v, c) = v + 0.95 * min(1.0, log2(max(c, 1)) / 12)

const PBLOQUE = Ref(0.0)   # prob. del movimiento de bloque (variable de entorno S_BLOQUE; 0 = desactivado)
function propose!(adj, n, x, mode, undo::Vector{Tuple{Int,Int}})
    empty!(undo)
    if PBLOQUE[] > 0 && randf!(x) < PBLOQUE[]
        # bloque: un subconjunto al azar de 3..n/2 vertices pasa a clique o a independiente
        u = 2 + randint!(x, max(1, n ÷ 2 - 2)); val = randf!(x) < 0.5
        vs = Int[]
        while length(vs) < u
            v = randint!(x, n); v in vs || push!(vs, v)
        end
        for i in 1:u, j in i+1:u
            a, b = vs[i], vs[j]
            if (((adj[a] >> (b - 1)) & 1) == 1) != val
                flip!(adj, a, b); push!(undo, (a, b))
            end
        end
        isempty(undo) && return false
        if !spread_ok(mode, spread_of(adj, n))
            for k in length(undo):-1:1
                flip!(adj, undo[k]...)
            end
            empty!(undo); return false
        end
        return true
    end
    if randf!(x) < 0.7
        a = randint!(x, n); adj[a] == 0 && return false
        c = randint!(x, n); (c == a || adj[c] == 0) && return false
        b = nth_bit(adj[a], randint!(x, count_ones(adj[a])))
        d = nth_bit(adj[c], randint!(x, count_ones(adj[c])))
        (b == c || d == a || b == d) && return false
        ((adj[a] >> (c - 1)) & 1 == 1 || (adj[b] >> (d - 1)) & 1 == 1) && return false
        for (p, q) in ((a, b), (c, d), (a, c), (b, d))
            flip!(adj, p, q); push!(undo, (p, q))
        end
        return true
    else
        i = randint!(x, n); j = randint!(x, n); i == j && return false
        flip!(adj, i, j)
        if !spread_ok(mode, spread_of(adj, n))
            flip!(adj, i, j); return false
        end
        push!(undo, (i, j))
        return true
    end
end

function run_one(io, mode, n, spe, fam, seed)
    x = XS(seed)
    adj = make_seed(fam, n, x, mode)
    ok = reparar!(adj, n, mode, x)
    if !ok
        logln(io, "SINSEMILLA modo=$mode n=$n fam=$fam seed=$seed")
        return nothing
    end
    v, c, _ = objective(adj, n, mode)
    cur = energy(v, c); curv = v
    best = (v, c, copy(adj)); v0 = v
    steps = spe * (n * (n - 1) ÷ 2)
    T0 = 0.6; T1 = 0.03
    undo = Tuple{Int,Int}[]
    t0 = time(); acc = 0; firsthit = 0
    for st in 1:steps
        T = T0 * (T1 / T0)^(st / steps)
        propose!(adj, n, x, mode, undo) || continue
        v2, c2, cut = objective(adj, n, mode; abortat=curv + 3)
        e2 = cut ? Inf : energy(v2, c2)
        if e2 <= cur || randf!(x) < exp((cur - e2) / T)
            cur = e2; curv = v2; acc += 1
            if (v2, c2) < (best[1], best[2])
                v2 < best[1] && (firsthit = st)
                best = (v2, c2, copy(adj))
            end
        else
            for k in length(undo):-1:1
                flip!(adj, undo[k]...)
            end
        end
    end
    b = best[3]
    lo, hi, s = degs_spread(b, n)
    F = Fmax(b, n); F1 = F1max(b, n)
    pr, _ = is_prime(b, n)
    logln(io, "FIN modo=$mode n=$n fam=$fam seed=$seed val=$(best[1]) nopt=$(best[2]) val0=$v0 spread=$s grados=$lo..$hi F=$F F1=$F1 primo=$pr mindist=$(mindist_of(b, n)) pasos=$steps primer_paso_del_mejor=$firsthit acept=$acc seg=$(round(time() - t0, digits=1)) g=$(hexrows(b))")
    return best[1]
end

function main()
    out = ARGS[1]; mode = ARGS[2]; n = parse(Int, ARGS[3]); spe = parse(Int, ARGS[4]); ns = parse(Int, ARGS[5])
    fams = length(ARGS) >= 6 ? split(ARGS[6], ",") : ["gnp", "sbm", "circ", "rc"]
    base = length(ARGS) >= 7 ? parse(Int, ARGS[7]) : 1000
    PBLOQUE[] = parse(Float64, get(ENV, "S_BLOQUE", "0"))
    io = open(out, "a")
    logln(io, "INICIO bloque=$(PBLOQUE[]) pid=$(getpid()) hilos=$(Threads.nthreads()) modo=$mode n=$n pasos_por_arista=$spe semillas=$ns familias=$(join(fams, ",")) base=$base")
    Threads.@threads for k in 1:ns
        fam = fams[mod(k - 1, length(fams))+1]
        run_one(io, mode, n, spe, String(fam), base + 7919 * k + n)
    end
    logln(io, "TERMINADO")
    close(io)
end
main()
