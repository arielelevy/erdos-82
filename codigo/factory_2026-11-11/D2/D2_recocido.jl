# Frente D2 -- recocido sobre grafos de orden n minimizando h (halving optimo exacto) sujeto a F <= tope.
#
#   julia -t 5 D2_recocido.jl <salida.log> <pasos_por_arista> <semillas> <n1,n2,...> [clases] [tope_pasos_soloF]
#
# clases (por defecto todas): F = solo-F (sin estrato '-' = control de poder; y dentro de A, B, C); H = h con F <= tope; C = control sin restriccion de F.
# Presupuesto: pasos = pasos_por_arista * C(n,2) por corrida (normalizado por log2 del espacio, 2^C(n,2)).
# Estratos de spread: A = [2,3], B = [4,7], C = [8,n-1], Q = [ceil(n/4), n-1], Z = [2,n-1] (libre).
# Energia: h + 0.95*min(1, log2(nopt)/12) + penal(estrato) [ver penal]; F <= tope es restriccion dura
# (mantenida incrementalmente: tras voltear uv solo pueden aparecer regulares que contienen u y v).
# TOPES FIJADOS ANTES DE MEDIR (f(12)=f(16)=4, f(20)=5, f(24)<=6 Dyson-McKay segun el repo): 5, 5, 6, 7.
include(joinpath(@__DIR__, "D2_lib.jl"))

const TOPE = Dict(8 => 5, 10 => 5, 12 => 5, 16 => 5, 20 => 6, 24 => 7, 28 => 7)
const OUTLOCK = ReentrantLock()

function say(io, s)
    lock(OUTLOCK) do
        println(io, s); flush(io)
    end
end

nterm(c) = 0.95 * min(1.0, log2(max(c, 1)) / 12)
sdist(s, lo, hi) = s < lo ? lo - s : (s > hi ? s - hi : 0)
# penalizacion de estrato: si el spread sobra, exceso total de grados fuera de la mejor ventana
# [c, c+smax] (vale 0 sii spread <= smax; cada volteo en un vertice que sobra la baja en 1: hay gradiente);
# si falta, 2 por unidad.
function penal(adj::Vector{M}, n::Int, smin::Int, smax::Int)
    lo, hi, s = degs_spread(adj, n)
    s < smin && return s, 2.0 * (smin - s)
    s <= smax && return s, 0.0
    best = typemax(Int)
    for c in lo:(hi-smax)
        t = 0
        for v in 1:n
            d = count_ones(adj[v])
            t += d < c ? c - d : (d > c + smax ? d - c - smax : 0)
        end
        t < best && (best = t)
    end
    return s, 1.0 * best
end

# baja a cero el numero de inducidos regulares de tamano >= K. Devuelve (exito, pasos usados)
function fonly!(adj::Vector{M}, n::Int, K::Int, x::XS, maxsteps::Int; smin::Int=0, smax::Int=1000)
    c = win_count_all(adj, n, 0, K; countcap=200000)[1]
    c >= 200000 && return false, 0
    for st in 1:maxsteps
        c == 0 && return true, st - 1
        T = 0.6 * (0.1 / 0.6)^(st / maxsteps)
        i = randint!(x, n); j = randint!(x, n)
        i == j && continue
        f = bit(i) | bit(j)
        cb = win_count_all(adj, n, 0, K; forced=f)[1]
        flip!(adj, i, j)
        sp = spread_of(adj, n)
        if sp < smin || sp > smax        # el estrato es restriccion dura en la prefase
            flip!(adj, i, j)
            continue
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

estrato(estr::Char, n::Int) = estr == 'A' ? (2, 3) : estr == 'B' ? (4, 7) : estr == 'C' ? (8, n - 1) : estr == 'Q' ? (cld(n, 4), n - 1) : estr == 'Z' ? (2, n - 1) : (0, n - 1)

# descenso de la penalizacion hasta entrar al estrato; devuelve true si entro
function entrar!(adj::Vector{M}, n::Int, smin::Int, smax::Int, x::XS)
    p0 = penal(adj, n, smin, smax)[2]
    for _ in 1:(400*n*n)
        p0 == 0 && return true
        i = randint!(x, n); j = randint!(x, n)
        i == j && continue
        flip!(adj, i, j)
        p1 = penal(adj, n, smin, smax)[2]
        p1 <= p0 ? (p0 = p1) : flip!(adj, i, j)
    end
    return p0 == 0
end

# control de solo-F: desde G(n,1/2) (llevado al estrato si estr != '-'), bajar K mientras haya presupuesto.
# Devuelve el menor F alcanzado. estr = '-' : sin restriccion de spread (control de poder del encargo).
function job_fonly(io, n::Int, estr::Char, seed::Int, steps::Int)
    smin, smax = estrato(estr, n)
    x = XS(1000 * n + seed + 77 * Int(estr))
    adj = random_graph(x, n, 0.5)
    entrar!(adj, n, smin, smax, x)
    F = Fmax(adj, n)
    used = 0
    best = copy(adj); bestF = F
    while used < steps
        ok, u = fonly!(adj, n, bestF, x, steps - used; smin=smin, smax=smax)   # objetivo: F <= bestF - 1
        used += u
        ok || break
        bestF = Fmax(adj, n); best = copy(adj)
        say(io, "FPROG n=$n estr=$estr seed=$seed pasos=$used F=$bestF")
    end
    Fx = Fmax(best, n)
    say(io, "FONLY n=$n estr=$estr seed=$seed pasos=$used Fmin=$Fx spread=$(spread_of(best, n)) g=$(hexrows(best))")
    return
end

function job_h(io, clase::Char, n::Int, estr::Char, seed::Int, steps::Int)
    # D2_DTOPE = -1: medicion ADICIONAL con tope = mejor F minimo conocido (fuera del criterio prefijado)
    tope = clase == 'H' ? TOPE[n] + parse(Int, get(ENV, "D2_DTOPE", "0")) : n
    smin, smax = estrato(estr, n)
    x = XS(7919 * n + 104729 * seed + 31 * Int(estr) + (clase == 'H' ? 0 : 5000011))
    adj = random_graph(x, n, 0.5)
    # control de aguja plantada (solo clase C): arrancar de Q_{n/2} ciclico con k volteos al azar
    kplant = parse(Int, get(ENV, "D2_PLANT", "-1"))
    if kplant >= 0 && clase == 'C'
        adj = build_Qt(n ÷ 2)[1]
        done = Set{Tuple{Int,Int}}()
        while length(done) < kplant
            i = randint!(x, n); j = randint!(x, n)
            (i == j || minmax(i, j) in done) && continue
            push!(done, minmax(i, j)); flip!(adj, i, j)
        end
    end
    pre = 0
    # prefase: (1) entrar al estrato por descenso de la penalizacion; (2) si hay tope, bajar F a <= tope
    # sin salir del estrato. Hasta 3 arranques de 40 n^2 pasos; si ninguno llega, se declara SINARRANQUE (no es un valor).
    okstart = false
    for intento in 1:3
        intento > 1 && (adj = random_graph(x, n, 0.5))
        entrar!(adj, n, smin, smax, x) || continue
        if tope < n
            ok, u = fonly!(adj, n, tope + 1, x, 40 * n * n; smin=smin, smax=smax)
            pre += u
            ok || continue
        end
        okstart = true
        break
    end
    if !okstart
        say(io, "SINARRANQUE clase=$clase n=$n estr=$estr seed=$seed tope=$tope prepasos=$pre (3 arranques sin grafo en el estrato con F <= tope)")
        return
    end
    s, pen0 = penal(adj, n, smin, smax)
    h, c, hm, _ = win_max_count(adj, n, s >> 1)
    E = h + nterm(c) + pen0
    arch = Dict{Int,Tuple{Int,Int,Vector{M}}}()
    function archive!(s, h, c, a, st)
        (s >= 2) || return
        if !haskey(arch, s) || h < arch[s][1]
            arch[s] = (h, c, copy(a))
            say(io, "ARCH clase=$clase n=$n estr=$estr seed=$seed paso=$st spread=$s h=$h nopt=$c g=$(hexrows(a))")
        end
    end
    archive!(s, h, c, adj, 0)
    T0 = parse(Float64, get(ENV, "D2_T0", "0.4")); T1 = parse(Float64, get(ENV, "D2_T1", "0.03"))
    nrejF = 0; nacc = 0; neval = 0; ncut = 0
    t0 = time()
    for st in 1:steps
        T = T0 * (T1 / T0)^(st / steps)
        i = randint!(x, n); j = randint!(x, n)
        i == j && continue
        flip!(adj, i, j)
        if tope < n && win_exists(adj, n, 0, tope + 1; forced=bit(i) | bit(j))[1]
            flip!(adj, i, j); nrejF += 1
            continue
        end
        s2, pen = penal(adj, n, smin, smax)
        thr = E - T * log(max(randf!(x), 1e-300))
        kq = floor(Int, thr - pen) + 1      # si h2 >= kq entonces E2 > thr: rechazo sin terminar la cuenta
        if kq <= 1
            flip!(adj, i, j)
            continue
        end
        h2, c2, hm2, bb2 = win_max_count(adj, n, s2 >> 1; abortat=kq)
        if bb2.stop          # aparecio S de tamano >= kq: h2 >= kq (cota, no valor): no se archiva
            flip!(adj, i, j); ncut += 1
            continue
        end
        neval += 1
        E2 = h2 + nterm(c2) + pen
        archive!(s2, h2, c2, adj, st)
        if E2 <= thr
            s = s2; h = h2; c = c2; E = E2; nacc += 1
        else
            flip!(adj, i, j)
        end
        if st % (steps ÷ 10) == 0
            say(io, "PROG clase=$clase n=$n estr=$estr seed=$seed paso=$st T=$(round(T, digits=3)) spread=$s h=$h nopt=$c acept=$nacc rechF=$nrejF corte=$ncut eval=$neval seg=$(round(time() - t0, digits=1))")
        end
    end
    say(io, "FIN clase=$clase n=$n estr=$estr seed=$seed tope=$tope pasos=$steps prepasos=$pre spread=$s h=$h nopt=$c acept=$nacc rechF=$nrejF corte=$ncut eval=$neval seg=$(round(time() - t0, digits=1)) g=$(hexrows(adj))")
    return
end

function main()
    out = ARGS[1]; spe = parse(Int, ARGS[2]); nseeds = parse(Int, ARGS[3])
    ns = parse.(Int, split(ARGS[4], ","))
    clases = length(ARGS) >= 5 ? ARGS[5] : "FHC"
    capF = length(ARGS) >= 6 ? parse(Int, ARGS[6]) : typemax(Int)     # tope de pasos de las corridas de solo-F
    jobs = Tuple{Char,Int,Char,Int}[]
    for n in ns, seed in 1:nseeds
        if 'F' in clases
            for estr in ('-', 'A', 'B', 'C')
                push!(jobs, ('F', n, estr, seed))
            end
        end
        for estr in get(ENV, "D2_ESTR", "ABCQZ")
            'H' in clases && push!(jobs, ('H', n, estr, seed))
            'C' in clases && push!(jobs, ('C', n, estr, seed))
        end
    end
    io = open(out, "a")
    say(io, "INICIO pid=$(getpid()) hilos=$(Threads.nthreads()) pasos_por_arista=$spe semillas=$nseeds n=$ns clases=$clases capF=$capF T0=$(get(ENV, "D2_T0", "0.4")) T1=$(get(ENV, "D2_T1", "0.03")) estratos=$(get(ENV, "D2_ESTR", "ABCQZ")) trabajos=$(length(jobs))")
    nxt = Threads.Atomic{Int}(1)
    @sync for _ in 1:Threads.nthreads()
        Threads.@spawn begin
            while true
                k = Threads.atomic_add!(nxt, 1)
                k > length(jobs) && break
                (cl, n, estr, seed) = jobs[k]
                steps = spe * (n * (n - 1) ÷ 2)
                try
                    if cl == 'F'
                        job_fonly(io, n, estr, seed, min(steps, capF))
                    else
                        job_h(io, cl, n, estr, seed, steps)
                    end
                catch err
                    say(io, "ERROR trabajo=$((cl, n, estr, seed)) $(sprint(showerror, err))")
                end
            end
        end
    end
    say(io, "TERMINADO")
    close(io)
end
main()
