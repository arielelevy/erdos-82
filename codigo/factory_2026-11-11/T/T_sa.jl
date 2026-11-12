# Frente T (factory 2026-11-11) -- recocido sobre grafos de spread EXACTAMENTE 2.
#
#   julia -t K T_sa.jl <salida.log> <clase> <pasos_por_arista> <semillas a-b> <n1,n2,...> [topes c1,c2,..|auto] [p]
#
# clases:  R = muestra al azar (linea de base: G(n,p) llevado a spread 2, sin optimizar)
#          F = solo-F: minimizar F entre grafos de spread 2 (fija tope(n) = Fmin + 1)
#          C = minimizar h1 sin restriccion de F (control de poder)
#          H = minimizar h1 con F <= tope (restriccion dura, mantenida incrementalmente)
# h1 = max |S| con spread(H[S]) <= 1 ; F = max |S| con H[S] regular. Exactos por B&B (D2_lib.jl).
# Movimientos (todos conservan spread == 2 como restriccion dura): volteo de un par (cambia dos grados
# dentro de la ventana) y 2-swap ab,cd -> ac,bd (conserva grados). Mitad y mitad.
# Presupuesto: pasos = pasos_por_arista * C(n,2).  Semilla s: el RNG depende de (n, s, clase, tope), de
# modo que variantes se aparean por semilla.
# Energia: h1 + 0.95*min(1, log2(nopt)/12), nopt = numero de S optimos (tope 4096).
include(joinpath(@__DIR__, "D2_lib.jl"))
const OUTLOCK = ReentrantLock()
say(io, s) = lock(OUTLOCK) do
    println(io, s); flush(io)
end
nterm(c) = 0.95 * min(1.0, log2(max(c, 1)) / 12)

# distancia al estrato spread == 2 (exceso de grados fuera de la mejor ventana de ancho 2; +2 si spread < 2)
function penal2(adj::Vector{M}, n::Int)
    lo, hi, s = degs_spread(adj, n)
    s == 2 && return 0
    s < 2 && return 2 * (2 - s)
    best = typemax(Int)
    for c in lo:(hi-2)
        t = 0
        for v in 1:n
            d = count_ones(adj[v])
            t += d < c ? c - d : (d > c + 2 ? d - c - 2 : 0)
        end
        t < best && (best = t)
    end
    return best
end
function entrar!(adj::Vector{M}, n::Int, x::XS)
    p0 = penal2(adj, n)
    for _ in 1:(2000*n*n)
        p0 == 0 && return true
        i = randint!(x, n); j = randint!(x, n)
        i == j && continue
        flip!(adj, i, j)
        p1 = penal2(adj, n)
        p1 <= p0 ? (p0 = p1) : flip!(adj, i, j)
    end
    return p0 == 0
end

# propone un movimiento; devuelve (ok, lista de pares volteados). Si ok, el grafo ya esta modificado
# y tiene spread == 2.
function propose!(adj::Vector{M}, n::Int, x::XS, pairs::Vector{Tuple{Int,Int}})
    empty!(pairs)
    if randf!(x) < 0.5
        i = randint!(x, n); j = randint!(x, n)
        i == j && return false
        flip!(adj, i, j)
        if spread_of(adj, n) != 2
            flip!(adj, i, j); return false
        end
        push!(pairs, (i, j))
        return true
    else
        a = randint!(x, n); adj[a] == 0 && return false
        c = randint!(x, n); (c == a || adj[c] == 0) && return false
        # vecino al azar de a y de c
        b = nth_bit(adj[a], randint!(x, count_ones(adj[a])))
        d = nth_bit(adj[c], randint!(x, count_ones(adj[c])))
        (b == c || d == a || b == d) && return false
        ((adj[a] >> (c - 1)) & 1 == 1 || (adj[b] >> (d - 1)) & 1 == 1) && return false
        flip!(adj, a, b); flip!(adj, c, d); flip!(adj, a, c); flip!(adj, b, d)
        push!(pairs, (a, b)); push!(pairs, (c, d)); push!(pairs, (a, c)); push!(pairs, (b, d))
        return true
    end
end
function nth_bit(m::M, k::Int)
    for _ in 1:k-1
        m &= m - M(1)
    end
    return trailing_zeros(m) + 1
end
undo!(adj, pairs) = (for (i, j) in pairs; flip!(adj, i, j); end)

# numero de inducidos regulares de tamano >= K que contienen alguno de los pares (sin doble conteo fino:
# suma por par, alcanza como potencial) ; exists = decision
function reg_count_pairs(adj, n, K, pairs)
    t = 0
    for (i, j) in pairs
        t += win_count_all(adj, n, 0, K; forced=bit(i) | bit(j))[1]
    end
    return t
end
function reg_exists_pairs(adj, n, K, pairs)
    for (i, j) in pairs
        win_exists(adj, n, 0, K; forced=bit(i) | bit(j))[1] && return true
    end
    return false
end

# baja a cero el numero de inducidos regulares de tamano >= K sin salir de spread == 2 (solo volteos:
# el conteo forzado por un par es exacto para un volteo)
function fonly!(adj::Vector{M}, n::Int, K::Int, x::XS, maxsteps::Int)
    c = win_count_all(adj, n, 0, K; countcap=300000)[1]
    c >= 300000 && return false, 0
    pairs = Tuple{Int,Int}[]
    for st in 1:maxsteps
        c == 0 && return true, st - 1
        T = 0.6 * (0.1 / 0.6)^(st / maxsteps)
        i = randint!(x, n); j = randint!(x, n)
        i == j && continue
        f = bit(i) | bit(j)
        cb = win_count_all(adj, n, 0, K; forced=f)[1]
        flip!(adj, i, j)
        if spread_of(adj, n) != 2
            flip!(adj, i, j); continue
        end
        ca = win_count_all(adj, n, 0, K; forced=f)[1]
        d = ca - cb
        if d <= 0 || randf!(x) < exp(-d / T)
            c += d
        else
            flip!(adj, i, j)
        end
    end
    return c == 0, maxsteps
end

degstr(adj, n) = (lo = minimum(count_ones, adj); string(lo, ":", join((count(v -> count_ones(adj[v]) == lo + k, 1:n) for k in 0:2), "/")))

function start_graph(n::Int, p::Float64, x::XS)
    for _ in 1:20
        adj = random_graph(x, n, p)
        entrar!(adj, n, x) && return adj
    end
    error("no se pudo entrar a spread 2")
end

function job_R(io, n, seed, p)
    x = XS(100003 * n + 7 * seed + round(Int, 1000 * p))
    adj = start_graph(n, p, x)
    # mezcla por movimientos validos
    pairs = Tuple{Int,Int}[]
    for _ in 1:(20*n*n)
        propose!(adj, n, x, pairs)
    end
    t0 = time()
    h, c, _, _ = win_max_count(adj, n, 1)
    F = Fmax(adj, n)
    say(io, "RAND n=$n seed=$seed p=$p h1=$h nopt=$c F=$F grados=$(degstr(adj, n)) seg=$(round(time() - t0, digits=2)) g=$(hexrows(adj))")
end

# clase B: grafo al azar con DOS clases de grado, n/2 vertices de grado d y n/2 de grado d+2
# (Havel-Hakimi + 60 n^2 intentos de 2-swap). p se usa como d (entero); d = 0 => d = n/2 - 1.
function havel_hakimi(n::Int, degs::Vector{Int})
    adj = zeros(M, n); rem = copy(degs)
    while true
        ord = sortperm(rem, rev=true)
        v = ord[1]; k = rem[v]
        k == 0 && break
        rem[v] = 0
        for u in ord[2:k+1]
            rem[u] > 0 || error("secuencia no grafica")
            flip!(adj, v, u); rem[u] -= 1
        end
    end
    return adj
end
function swap_only!(adj::Vector{M}, n::Int, x::XS)
    a = randint!(x, n); adj[a] == 0 && return false
    c = randint!(x, n); (c == a || adj[c] == 0) && return false
    b = nth_bit(adj[a], randint!(x, count_ones(adj[a])))
    d = nth_bit(adj[c], randint!(x, count_ones(adj[c])))
    (b == c || d == a || b == d) && return false
    ((adj[a] >> (c - 1)) & 1 == 1 || (adj[b] >> (d - 1)) & 1 == 1) && return false
    flip!(adj, a, b); flip!(adj, c, d); flip!(adj, a, c); flip!(adj, b, d)
    return true
end
function job_B(io, n, seed, d0)
    d = d0 == 0 ? n ÷ 2 - 1 : d0
    x = XS(900007 * n + 13 * seed + d)
    adj = havel_hakimi(n, [v <= n ÷ 2 ? d : d + 2 for v in 1:n])
    for _ in 1:(60*n*n)
        swap_only!(adj, n, x)
    end
    t0 = time()
    nc = parse(Int, get(ENV, "T_NODECAP", "0"))
    if nc > 0
        h, c, _, bb = win_max_count(adj, n, 1; nodecap=nc)
        if bb.aborted
            say(io, "BIDEG n=$n seed=$seed d=$d DESCARTADO (tope de nodos $nc; cota inferior h1>=$h no es un valor) seg=$(round(time() - t0, digits=1))")
            return
        end
    else
        h, c, _, _ = win_max_count(adj, n, 1)
    end
    t1 = time() - t0
    F = Fmax(adj, n)
    say(io, "BIDEG n=$n seed=$seed d=$d h1=$h nopt=$c F=$F grados=$(degstr(adj, n)) seg_h1=$(round(t1, digits=2)) seg=$(round(time() - t0, digits=2)) g=$(hexrows(adj))")
end

function job_F(io, n, seed, steps, p)
    x = XS(1000 * n + seed + 77 + round(Int, 1000 * p))
    adj = start_graph(n, p, x)
    F = Fmax(adj, n); used = 0
    best = copy(adj); bestF = F
    while used < steps
        ok, u = fonly!(adj, n, bestF, x, steps - used)
        used += u
        ok || break
        bestF = Fmax(adj, n); best = copy(adj)
        say(io, "FPROG n=$n seed=$seed p=$p pasos=$used F=$bestF")
    end
    Fx = Fmax(best, n)
    h = F1max(best, n)
    say(io, "FONLY n=$n seed=$seed p=$p pasos=$used Fmin=$Fx h1=$h spread=$(spread_of(best, n)) grados=$(degstr(best, n)) g=$(hexrows(best))")
end

function job_H(io, clase::Char, n, seed, steps, tope, p)
    x = XS(7919 * n + 104729 * seed + round(Int, 1000 * p))     # misma semilla => mismo arranque para todo tope
    adj = start_graph(n, p, x)
    pre = 0
    # T_START=<archivo de hexrows>: arranque desde un grafo dado (los de F minimo de la busqueda solo-F),
    # el mismo para todos los topes de una semilla. Si no cumple el tope se cae a la prefase.
    sf = get(ENV, "T_START", "")
    if clase == 'H' && sf != ""
        ls = filter(l -> !isempty(strip(l)), readlines(sf))
        a0 = parse_hexrows(ls[(seed-1)%length(ls)+1])
        if length(a0) == n && spread_of(a0, n) == 2 && Fmax(a0, n) <= tope
            adj = a0; pre = -1
        end
    end
    if tope < n && pre == 0
        okstart = false
        for intento in 1:4
            intento > 1 && (adj = start_graph(n, p, x))
            ok, u = fonly!(adj, n, tope + 1, x, 60 * n * n)
            pre += u
            if ok
                okstart = true; break
            end
        end
        if !okstart
            say(io, "SINARRANQUE clase=$clase n=$n seed=$seed tope=$tope p=$p prepasos=$pre")
            return
        end
    end
    h, c, _, _ = win_max_count(adj, n, 1)
    E = h + nterm(c)
    besth = h; bestc = c; best = copy(adj)
    say(io, "ARCH clase=$clase n=$n seed=$seed tope=$tope p=$p paso=0 h1=$h nopt=$c grados=$(degstr(adj, n)) g=$(hexrows(adj))")
    T0 = 0.4; T1 = 0.03
    nrejF = 0; nacc = 0; neval = 0; ncut = 0; nprop = 0
    pairs = Tuple{Int,Int}[]
    t0 = time()
    for st in 1:steps
        T = T0 * (T1 / T0)^(st / steps)
        if st % max(1, steps ÷ 10) == 0
            say(io, "PROG clase=$clase n=$n seed=$seed tope=$tope p=$p paso=$st T=$(round(T, digits=3)) h1=$h nopt=$c mejor=$besth prop=$nprop acept=$nacc rechF=$nrejF corte=$ncut eval=$neval seg=$(round(time() - t0, digits=1))")
        end
        propose!(adj, n, x, pairs) || continue
        nprop += 1
        if tope < n && reg_exists_pairs(adj, n, tope + 1, pairs)
            undo!(adj, pairs); nrejF += 1
            continue
        end
        thr = E - T * log(max(randf!(x), 1e-300))
        kq = floor(Int, thr) + 1          # h2 >= kq  =>  E2 > thr
        h2, c2, _, bb2 = win_max_count(adj, n, 1; abortat=kq)
        if bb2.stop
            undo!(adj, pairs); ncut += 1
            continue
        end
        neval += 1
        E2 = h2 + nterm(c2)
        if E2 <= thr
            h = h2; c = c2; E = E2; nacc += 1
            if h < besth || (h == besth && c < bestc)
                h < besth && say(io, "ARCH clase=$clase n=$n seed=$seed tope=$tope p=$p paso=$st h1=$h nopt=$c grados=$(degstr(adj, n)) g=$(hexrows(adj))")
                besth = h; bestc = c; best = copy(adj)
            end
        else
            undo!(adj, pairs)
        end
    end
    Fb = Fmax(best, n)
    say(io, "FIN clase=$clase n=$n seed=$seed tope=$tope p=$p pasos=$steps prepasos=$pre h1=$besth nopt=$bestc F=$Fb spread=$(spread_of(best, n)) grados=$(degstr(best, n)) prop=$nprop acept=$nacc rechF=$nrejF corte=$ncut eval=$neval seg=$(round(time() - t0, digits=1)) g=$(hexrows(best))")
end

function main()
    out = ARGS[1]; clase = ARGS[2][1]; spe = parse(Float64, ARGS[3])
    sr = parse.(Int, split(ARGS[4], "-")); seeds = sr[1]:sr[end]
    ns = parse.(Int, split(ARGS[5], ","))
    topes = length(ARGS) >= 6 ? parse.(Int, split(ARGS[6], ",")) : [0]
    p = length(ARGS) >= 7 ? parse(Float64, ARGS[7]) : 0.5
    jobs = Tuple{Int,Int,Int}[]
    for n in ns, seed in seeds, tp in topes
        push!(jobs, (n, seed, tp))
    end
    io = open(out, "a")
    say(io, "INICIO pid=$(getpid()) hilos=$(Threads.nthreads()) clase=$clase pasos_por_arista=$spe semillas=$seeds n=$ns topes=$topes p=$p trabajos=$(length(jobs))")
    nxt = Threads.Atomic{Int}(1)
    @sync for _ in 1:Threads.nthreads()
        Threads.@spawn begin
            while true
                k = Threads.atomic_add!(nxt, 1)
                k > length(jobs) && break
                (n, seed, tp) = jobs[k]
                steps = round(Int, spe * (n * (n - 1) ÷ 2))
                try
                    if clase == 'R'
                        job_R(io, n, seed, p)
                    elseif clase == 'B'
                        job_B(io, n, seed, round(Int, p))
                    elseif clase == 'F'
                        job_F(io, n, seed, steps, p)
                    elseif clase == 'C'
                        job_H(io, 'C', n, seed, steps, n, p)
                    else
                        job_H(io, 'H', n, seed, steps, tp, p)
                    end
                catch err
                    say(io, "ERROR trabajo=$((clase, n, seed, tp)) $(sprint(showerror, err))")
                end
            end
        end
    end
    say(io, "TERMINADO pid=$(getpid())")
    close(io)
end
main()
