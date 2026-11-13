# Frente G (ola 4, factory 2026-11-13) -- familias de spread chico, NO sustituciones, con F sublineal.
# Julia sin paquetes; biblioteca exacta D2_lib.jl (copia de factory_2026-11-11/T).
#
#   julia -t <hilos> G_familias.jl <salida.log> <instancias.txt> <familia> <m1,m2,...> <muestras> [nodecap]
#
# Familias (definidas sin ambiguedad; ver G/INFORME.md §1):
#   ds1   : grafo aleatorio con secuencia de grados en {d, d+1}, d = floor(m/2)-1, mitad y mitad (spread 1).
#           Realizacion: Havel-Hakimi y mezcla por 50*m^2 2-swaps (cadena que preserva grados).
#   rm1   : d-regular aleatorio (d = m/2), menos un matching perfecto sobre una mitad al azar (spread 1).
#   pal1  : Paley(q), q primo = 1 mod 4, menos el matching {2k, 2k+1}, k = 0..(q-1)/4 - 1 ... (spread 1,
#           deterministico; los vertices 0..(q-1)/2 quedan emparejados, el resto no).
#   ds2   : secuencia de grados en {d, d+2}, mitad y mitad (spread 2; la forma de los minimizadores de T).
#   gnp   : G(m, 1/2) (referencia, spread libre).
# Por instancia: spread, F exacto por B&B (D = 0), h1 (D = 1) si spread = 2, primalidad, mindist, omega, alpha.
# Un B&B abortado por nodecap se DESCARTA (no es un valor). Las instancias se escriben para CP-SAT
# (T_certifica.py, modo decision) en <instancias.txt>.
include(joinpath(@__DIR__, "D2_lib.jl"))

const LK = ReentrantLock()
function nth_bit(m::M, k::Int)
    for _ in 1:k-1
        m &= m - M(1)
    end
    return trailing_zeros(m) + 1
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
function realize(degs::Vector{Int}, x::XS)
    n = length(degs); adj = zeros(M, n); rem = copy(degs)
    while true
        v = argmax(rem); k = rem[v]; k == 0 && break
        rem[v] = 0
        cand = [u for u in 1:n if u != v && rem[u] > 0]
        # desempate al azar entre iguales
        perm = sort(cand, by=u -> (-rem[u], randf!(x)))
        length(perm) < k && error("secuencia no grafica")
        for u in perm[1:k]
            flip!(adj, v, u); rem[u] -= 1
        end
    end
    for _ in 1:(50*n*n)
        swap2!(adj, n, x)
    end
    @assert [count_ones(a) for a in adj] == degs
    return adj
end
function randperm!(x, n)
    p = collect(1:n)
    for i in n:-1:2
        j = randint!(x, i); p[i], p[j] = p[j], p[i]
    end
    return p
end
function fam_ds(m, x, gap)
    d = m ÷ 2 - 1
    p = randperm!(x, m)
    degs = zeros(Int, m)
    for (k, v) in enumerate(p)
        degs[v] = k <= m ÷ 2 ? d : d + gap
    end
    isodd(sum(degs)) && (degs[p[1]] += 1)   # paridad (solo si hiciera falta)
    return realize(degs, x)
end
function fam_rm1(m, x)
    adj = realize(fill(m ÷ 2, m), x)
    p = randperm!(x, m)
    for k in 1:2:(m÷2 - (isodd(m ÷ 2) ? 1 : 0))
        u, v = p[k], p[k+1]
        if (adj[u] >> (v - 1)) & 1 == 1
            flip!(adj, u, v)
        end
    end
    return adj
end
function fam_pal1(q)
    adj = paley(q); n = q
    for k in 0:((q-1)÷4-1)
        u, v = 2k + 1, 2k + 2   # vertices 2k, 2k+1 (1-indexados); diferencia 1 es cuadrado: arista
        @assert (adj[u] >> (v - 1)) & 1 == 1
        flip!(adj, u, v)
    end
    return adj, n
end

function main()
    out = ARGS[1]; inst = ARGS[2]; fam = ARGS[3]; ms = parse.(Int, split(ARGS[4], ",")); ns = parse(Int, ARGS[5])
    nodecap = length(ARGS) >= 6 ? parse(Int, ARGS[6]) : typemax(Int)
    io = open(out, "a"); fi = open(inst, "a")
    println(io, "INICIO pid=$(getpid()) hilos=$(Threads.nthreads()) fam=$fam m=$ms muestras=$ns nodecap=$nodecap"); flush(io)
    jobs = [(m, s) for m in ms for s in 1:(fam == "pal1" ? 1 : ns)]
    Threads.@threads for (m, s) in jobs
        x = XS(100003 * m + 17 * s + hash(fam) % 1000)
        if fam == "ds1"
            adj = fam_ds(m, x, 1); n = m
        elseif fam == "ds2"
            adj = fam_ds(m, x, 2); n = m
        elseif fam == "rm1"
            adj = fam_rm1(m, x); n = m
        elseif fam == "pal1"
            adj, n = fam_pal1(m)
        else
            adj = random_graph(x, m, 0.5); n = m
        end
        t0 = time()
        lo, hi, sp = degs_spread(adj, n)
        F, _, bb = win_max(adj, n, 0; nodecap=nodecap)
        Fs = bb.aborted ? "DESCARTADO" : string(F)
        h1s = "-"
        if sp == 2
            h1, _, bb1 = win_max(adj, n, 1; nodecap=nodecap)
            h1s = bb1.aborted ? "DESCARTADO" : string(h1)
        end
        pr, _ = is_prime(adj, n)
        om, al = hom_numbers(adj, n)
        id = "$(fam)_m$(n)_s$(s)"
        lock(LK) do
            println(io, "INST id=$id m=$n spread=$sp grados=$lo..$hi F=$Fs h1=$h1s primo=$pr mindist=$(mindist_of(adj, n)) omega=$om alpha=$al nodos=$(bb.nodes) seg=$(round(time() - t0, digits=1)) g=$(hexrows(adj))"); flush(io)
            hj = h1s == "-" || h1s == "DESCARTADO" ? -1 : parse(Int, h1s)
            Fj = Fs == "DESCARTADO" ? -1 : F
            println(fi, "$id $n $hj $Fj $(hexrows(adj))"); flush(fi)
        end
    end
    println(io, "TERMINADO"); close(io); close(fi)
end
main()
