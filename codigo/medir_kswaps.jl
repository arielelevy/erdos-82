#=
medir_kswaps.jl — port del nucleo de medir_kswaps.py (bucles de bitmask) a Julia.

MOTIVO. El conteo K1 ya era exhaustivo en Python en 42 de 45 puntos, asi que ahi
el port no compra nada matematico: compra la VALIDACION (numero contra numero) y
velocidad. Donde si compra matematica es K3': la dinamica greedy de Python muestrea
`muestras=4000` movimientos de un total de C(y,k)*C(m-y,k), o sea

    m=40, y=10, k=3 -> 120 * 4060   = 487.200   => cobertura 0.82 %
    m=40, y=10, k=4 -> 210 * 27.405 = 5.755.050 => cobertura 0.07 %

que es exactamente el 0.8 % / 0.06 % por el que K3' quedo PARCIAL: a esa cobertura
"atascado" mide BUSCABILIDAD, no DISPONIBILIDAD. Aca la enumeracion es EXHAUSTIVA,
asi que:
  - el descenso es steepest descent real, no best-of-sample;
  - "atascado" pasa a ser un minimo local CERTIFICADO (ningun k-movimiento baja phi),
    que es el enunciado que K3' necesitaba y no podia hacer.

Vertices 1-indexados; bit (v-1) de la mascara <-> vertice v. Vale para m <= 64.

Modos:
  julia medir_kswaps.jl validar        # compara contra kswaps_inputs.txt (exacto)
  julia medir_kswaps.jl k1 [R]         # K1/K2 exhaustivo, R muestras de S
  julia medir_kswaps.jl k3 [ensayos]   # K3' con enumeracion EXHAUSTIVA
=#

using Random

const Mask = UInt64

@inline bitof(v::Int) = Mask(1) << (v - 1)

function maskof(vs)
    mm = zero(Mask)
    for v in vs
        mm |= bitof(v)
    end
    mm
end

# ---------- combinaciones (sin paquetes externos) ----------

"Todos los k-subconjuntos de 1:n, en orden lexicografico (igual que itertools)."
function combs(n::Int, k::Int)
    out = Vector{Vector{Int}}()
    (k < 0 || k > n) && return out
    idx = collect(1:k)
    while true
        push!(out, copy(idx))
        i = k
        while i >= 1 && idx[i] == n - k + i
            i -= 1
        end
        i == 0 && break
        idx[i] += 1
        for j in (i + 1):k
            idx[j] = idx[j - 1] + 1
        end
    end
    out
end

"Mascaras de todos los k-subconjuntos de la lista de vertices `vs`."
function submasks(vs::Vector{Int}, k::Int)
    cs = combs(length(vs), k)
    out = Vector{Mask}(undef, length(cs))
    @inbounds for (i, c) in enumerate(cs)
        mm = zero(Mask)
        for j in c
            mm |= bitof(vs[j])
        end
        out[i] = mm
    end
    out
end

# ---------- prediccion ----------

function binom(n::Int, k::Int)
    (k < 0 || k > n) && return 0.0
    r = 1.0
    for i in 1:k
        r = r * (n - k + i) / i
    end
    r
end

p_k(k::Int) = binom(2k, k) / 4.0^k
q_k(k::Int) = k >= 1 ? 2.0 * binom(2k, k - 1) / 4.0^k : 0.0
c_umbral(k::Int) = k / log2(1.0 / p_k(k))

function pred_kswaps(m::Int, y::Int, k::Int)
    p, q = p_k(k), q_k(k)
    binom(y, k) * binom(m - y, k) * (p^(y - k) + (y - k) * q * p^(y - k - 1))
end

# ---------- phi ----------

"phi directo, calco literal de Python (referencia para validar)."
function phi_directo(degs::Vector{Int})
    y = length(degs)
    best = typemax(Int)
    step = iseven(y) ? 1 : 2
    r = 0
    while r <= y - 1
        s = 0
        @inbounds for d in degs
            t = d - r
            s += t * t
        end
        s < best && (best = s)
        r += step
    end
    best
end

"phi por sumas: sum((d-r)^2) = sumd2 - 2r*sumd + y*r^2. Identidad exacta."
@inline function phi_sumas(sumd::Int, sumd2::Int, y::Int)
    best = typemax(Int)
    step = iseven(y) ? 1 : 2
    r = 0
    while r <= y - 1
        s = sumd2 - 2 * r * sumd + y * r * r
        s < best && (best = s)
        r += step
    end
    best
end

# ---------- conteo exhaustivo de k-swaps de granularidad <= 1 ----------

function contar_kswaps_exacto(adj::Vector{Mask}, m::Int, S::Vector{Int}, k::Int)
    y = length(S)
    Sm = maskof(S)
    fuera = [v for v in 1:m if (Sm >> (v - 1)) & one(Mask) == 0]
    ins = submasks(fuera, k)
    outs = combs(y, k)
    nr = y - k
    resto = Vector{Int}(undef, nr)
    cout = Vector{Int}(undef, nr)
    enT = falses(y)
    total = 0
    @inbounds for oc in outs
        fill!(enT, false)
        for j in oc
            enT[j] = true
        end
        mo = zero(Mask)
        for j in oc
            mo |= bitof(S[j])
        end
        t = 0
        for j in 1:y
            if !enT[j]
                t += 1
                resto[t] = S[j]
                cout[t] = count_ones(adj[S[j]] & mo)
            end
        end
        for mi in ins
            dif = 0
            ok = true
            for i in 1:nr
                a = cout[i]
                b = count_ones(adj[resto[i]] & mi)
                dif += ifelse(a > b, a - b, b - a)
                if dif > 1
                    ok = false
                    break
                end
            end
            ok && (total += 1)
        end
    end
    total
end

# ---------- muestreo ----------

function sample_k(rng, n::Int, k::Int)
    p = collect(1:n)
    @inbounds for i in 1:k
        j = rand(rng, i:n)
        p[i], p[j] = p[j], p[i]
    end
    p[1:k]
end

# ---------- greedy EXHAUSTIVO con k-movimientos ----------

"""
Steepest descent sobre TODOS los C(y,k)*C(m-y,k) k-movimientos por paso.
Devuelve (exito, pasos, candidatos_evaluados, atascado_certificado).
`atascado_certificado = true` <=> se enumeraron todos los k-movimientos y ninguno
baja phi (minimo local certificado, no artefacto de muestreo).
"""
function greedy_k_exhaustivo(adj::Vector{Mask}, m::Int, y::Int, k::Int, rng;
                             tope_pasos::Int = 40)
    S = sort!(sample_k(rng, m, y))
    mask = maskof(S)
    degs = Vector{Int}(undef, y)
    @inbounds for i in 1:y
        degs[i] = count_ones(adj[S[i]] & mask)
    end
    cur = phi_directo(degs)
    cur == 0 && return (true, 0, 0, false)

    outs = combs(y, k)
    nr = y - k
    resto = Vector{Int}(undef, nr)
    crest = Vector{Int}(undef, nr)
    enT = falses(y)
    evaluados = 0

    for paso in 1:tope_pasos
        fuera = [v for v in 1:m if (mask >> (v - 1)) & one(Mask) == 0]
        nf = length(fuera)
        insidx = combs(nf, k)
        ins = submasks(fuera, k)
        crin = Vector{Int}(undef, nf)

        mejorphi = cur
        mejor_oc = 0
        mejor_ii = 0

        @inbounds for (oi, oc) in enumerate(outs)
            fill!(enT, false)
            for j in oc
                enT[j] = true
            end
            mo = zero(Mask)
            for j in oc
                mo |= bitof(S[j])
            end
            mrest = mask & ~mo
            t = 0
            for j in 1:y
                if !enT[j]
                    t += 1
                    resto[t] = S[j]
                    crest[t] = count_ones(adj[S[j]] & mrest)
                end
            end
            for j in 1:nf
                crin[j] = count_ones(adj[fuera[j]] & mrest)
            end
            for ii in 1:length(ins)
                mi = ins[ii]
                evaluados += 1
                s1 = 0
                s2 = 0
                for i in 1:nr
                    d = crest[i] + count_ones(adj[resto[i]] & mi)
                    s1 += d
                    s2 += d * d
                end
                for j in insidx[ii]
                    d = crin[j] + count_ones(adj[fuera[j]] & mi)
                    s1 += d
                    s2 += d * d
                end
                p = phi_sumas(s1, s2, y)
                if p < mejorphi
                    mejorphi = p
                    mejor_oc = oi
                    mejor_ii = ii
                    p == 0 && break
                end
            end
            mejorphi == 0 && break
        end

        # ningun k-movimiento baja phi => minimo local CERTIFICADO
        mejor_oc == 0 && return (false, paso, evaluados, true)

        oc = outs[mejor_oc]
        fill!(enT, false)
        for j in oc
            enT[j] = true
        end
        nS = Int[]
        for j in 1:y
            enT[j] || push!(nS, S[j])
        end
        for j in insidx[mejor_ii]
            push!(nS, fuera[j])
        end
        S = sort!(nS)
        mask = maskof(S)
        @inbounds for i in 1:y
            degs[i] = count_ones(adj[S[i]] & mask)
        end
        cur = phi_directo(degs)
        cur == 0 && return (true, paso, evaluados, false)
    end
    (false, tope_pasos, evaluados, false)
end

# ---------- lectura del volcado plano ----------

struct Host
    nombre::String
    m::Int
    adj::Vector{Mask}
end

struct Punto
    host_i::Int
    m::Int
    y::Int
    k::Int
    pred::Float64
    ins_all::Int
    sub::Bool
    S::Vector{Int}
    obs_py::Float64
end

function leer_inputs(ruta::String)
    hosts = Host[]
    puntos = Punto[]
    for ln in eachline(ruta)
        t = split(ln)
        isempty(t) && continue
        if t[1] == "H"
            nombre = replace(t[2], "_" => " ")
            m = parse(Int, t[3])
            adj = [parse(Mask, t[3 + i]) for i in 1:m]
            push!(hosts, Host(nombre, m, adj))
        elseif t[1] == "P"
            # host_i m y k pred ins_all sub S obs
            S = [parse(Int, s) + 1 for s in split(t[9], ",")]   # 0-idx -> 1-idx
            push!(puntos, Punto(parse(Int, t[2]) + 1, parse(Int, t[3]),
                                parse(Int, t[4]), parse(Int, t[5]),
                                parse(Float64, t[6]), parse(Int, t[7]),
                                t[8] == "1", S, parse(Float64, t[10])))
        end
    end
    hosts, puntos
end

# ---------- modos ----------

function modo_validar()
    ruta = "resultados_funsearch/kswaps_inputs.txt"
    hosts, puntos = leer_inputs(ruta)
    println("validacion del port: $(length(hosts)) hosts, $(length(puntos)) filas")

    # (0) phi_sumas == phi_directo sobre vectores de grados aleatorios
    rng0 = Xoshiro(82)
    malas_phi = 0
    for _ in 1:200_000
        y = rand(rng0, 4:12)
        degs = [rand(rng0, 0:(y - 1)) for _ in 1:y]
        sd = sum(degs)
        sd2 = sum(d * d for d in degs)
        phi_sumas(sd, sd2, y) == phi_directo(degs) || (malas_phi += 1)
    end
    println("  phi_sumas vs phi_directo (200k casos): $malas_phi fallas")

    # (1) conteo: exacto contra exacto en los puntos sin submuestreo
    nex = 0
    malas = 0
    peor_mc = 0.0
    nmc = 0
    for p in puntos
        h = hosts[p.host_i]
        obs = contar_kswaps_exacto(h.adj, h.m, p.S, p.k)
        if p.sub
            nmc += 1
            # Python estimo por Monte Carlo: solo se puede comparar en orden
            rel = p.obs_py > 0 ? abs(obs - p.obs_py) / p.obs_py : 0.0
            peor_mc = max(peor_mc, rel)
        else
            nex += 1
            if obs != round(Int, p.obs_py)
                malas += 1
                malas <= 5 && println("    MISMATCH $(h.nombre) y=$(p.y) k=$(p.k) ",
                                      "S=$(p.S) julia=$obs python=$(p.obs_py)")
            end
        end
    end
    println("  conteo exhaustivo, filas exactas: $nex, MISMATCH: $malas")
    println("  filas donde Python submuestreo: $nmc, peor desvio relativo: ",
            round(100 * peor_mc, digits = 1), " %  (Julia es exacto ahi)")

    ok = (malas == 0 && malas_phi == 0)
    println(ok ? "\n  ==> PORT VALIDADO: 0 mismatch en $nex filas exactas." :
                 "\n  ==> PORT RECHAZADO.")
    ok
end

function modo_k1(R::Int)
    hosts, puntos = leer_inputs("resultados_funsearch/kswaps_inputs.txt")
    println("umbral predicho c_k = k/log2(1/p_k):")
    println("  " * join(["k=$k:$(round(c_umbral(k), digits=3))" for k in 1:8], "  "))
    println("\n== K1/K2 exhaustivo, R=$R muestras de S por punto ==")
    println(rpad("host", 14), lpad("y", 4), lpad("c", 6), lpad("k", 3),
            lpad("c_k", 6), lpad("pred", 13), lpad("obs", 13), lpad("o/p", 7),
            lpad("crit", 6))
    rng = Xoshiro(82)
    cumple = 0
    total = 0
    for (hi, h) in enumerate(hosts)
        for y in (6, 8, 10)
            y >= div(h.m, 2) && continue
            c = y / log2(h.m)
            for k in (1, 2, 3)
                y - k - 1 < 0 && continue
                pred = pred_kswaps(h.m, y, k)
                obs = 0.0
                for _ in 1:R
                    S = sort!(sample_k(rng, h.m, y))
                    obs += contar_kswaps_exacto(h.adj, h.m, S, k)
                end
                obs /= R
                ratio = pred > 0 ? obs / pred : NaN
                bien = pred >= 1 && 0.4 <= ratio <= 2.5
                if pred >= 1
                    total += 1
                    bien && (cumple += 1)
                end
                println(rpad(h.nombre, 14), lpad(y, 4),
                        lpad(round(c, digits = 2), 6), lpad(k, 3),
                        lpad(round(c_umbral(k), digits = 2), 6),
                        lpad(round(pred, digits = 1), 13),
                        lpad(round(obs, digits = 1), 13),
                        lpad(round(ratio, digits = 2), 7),
                        lpad(bien ? "ok" : "FALLA", 6))
                flush(stdout)
            end
        end
    end
    println("\nK1 (obs/pred en [0.4,2.5], pred>=1): $cumple/$total")
    cumple == total
end

function modo_k3(ensayos::Int)
    hosts, _ = leer_inputs("resultados_funsearch/kswaps_inputs.txt")
    println("== K3' con enumeracion EXHAUSTIVA de k-movimientos ($ensayos ensayos) ==")
    println("cobertura = 100 % por construccion; Python muestreaba 4000 movimientos.")
    println(rpad("host", 14), lpad("y", 4), lpad("c", 6), lpad("k", 3),
            lpad("c_k", 6), lpad("movs/paso", 12), lpad("cob_py", 8),
            lpad("exito", 8), lpad("pasos_med", 10), lpad("locmin", 8))
    for h in hosts
        h.m > 40 && continue
        for y in (10,)
            c = y / log2(h.m)
            for k in (1, 2, 3, 4)
                movs = round(Int, binom(y, k) * binom(h.m - y, k))
                res = Vector{Tuple{Bool,Int,Int,Bool}}(undef, ensayos)
                Threads.@threads for t in 1:ensayos
                    res[t] = greedy_k_exhaustivo(h.adj, h.m, y, k,
                                                 Xoshiro(82_000 + 1000 * k + t))
                end
                ok = count(r -> r[1], res)
                pasos = sort([r[2] for r in res if r[1]])
                med = isempty(pasos) ? -1 : pasos[div(length(pasos), 2)+1]
                loc = count(r -> r[4], res)
                println(rpad(h.nombre, 14), lpad(y, 4),
                        lpad(round(c, digits = 2), 6), lpad(k, 3),
                        lpad(round(c_umbral(k), digits = 2), 6),
                        lpad(movs, 12),
                        lpad(string(round(100 * 4000 / movs, digits = 2), "%"), 8),
                        lpad(string(round(100 * ok / ensayos, digits = 1), "%"), 8),
                        lpad(med, 10), lpad(loc, 8))
                flush(stdout)
            end
        end
    end
end

"G(m,1/2) generado en Julia con semilla fija (reproducible por semilla, no por host importado)."
function gnp_jl(m::Int, rng)
    adj = zeros(Mask, m)
    for i in 1:m, j in (i + 1):m
        if rand(rng) < 0.5
            adj[i] |= bitof(j)
            adj[j] |= bitof(i)
        end
    end
    adj
end

"""
Barrido de y a m fijo para LOCALIZAR el cruce (seccion 5.3.2 de la nota del 2026-08-11).

A y fijo, subir m BAJA c = y/log2(m), asi que m=48/64 con y=10 es MAS FACIL que m=40.
Lo que resuelve la ubicacion del umbral es barrer y a cada m y ver donde cada k pasa de
exito ~100 % a ~0 %. Eso da c*_k = y*/log2(m) medido, contra dos predicciones:
    c_k        = k/log2(1/p_k)        (umbral de disponibilidad, conjetura medida)
    0.63 * c_k                        (c*_k, la conjetura del constructivo)
"""
function modo_k3sweep(ms::Vector{Int}, ys::Vector{Int}, ks::Vector{Int}, ensayos::Int)
    println("== Barrido de y para localizar el cruce — enumeracion EXHAUSTIVA ==")
    println("ensayos=$ensayos por celda, tope_pasos=40, hosts G(m,1/2) semilla 82+m")
    println("c_k = k/log2(1/p_k); c*_k conjeturado = 0.63*c_k\n")
    for m in ms
        adj = gnp_jl(m, Xoshiro(82 + m))
        println("### G($m,1/2)   log2(m) = ", round(log2(m), digits = 3))
        println(rpad("y", 4), lpad("c", 7), lpad("k", 3), lpad("c_k", 7),
                lpad("0.63c_k", 9), lpad("movs/paso", 13), lpad("exito", 8),
                lpad("locmin", 8), lpad("pasos_med", 10), lpad("pred", 7))
        for y in ys
            y >= div(m, 2) && continue
            c = y / log2(m)
            for k in ks
                y - k - 1 < 0 && continue
                movs = binom(y, k) * binom(m - y, k)
                res = Vector{Tuple{Bool,Int,Int,Bool}}(undef, ensayos)
                Threads.@threads for t in 1:ensayos
                    res[t] = greedy_k_exhaustivo(adj, m, y, k,
                                                 Xoshiro(9_000_000 + 100_000 * m +
                                                         1_000 * y + 10 * k + t))
                end
                ok = count(r -> r[1], res)
                pasos = sort([r[2] for r in res if r[1]])
                med = isempty(pasos) ? -1 : pasos[div(length(pasos), 2)+1]
                loc = count(r -> r[4], res)
                # prediccion: disponible si c < c_k
                pred = c < c_umbral(k) ? "vive" : "muere"
                println(rpad(y, 4), lpad(round(c, digits = 3), 7), lpad(k, 3),
                        lpad(round(c_umbral(k), digits = 3), 7),
                        lpad(round(0.63 * c_umbral(k), digits = 3), 9),
                        lpad(round(Int, movs), 13),
                        lpad(string(round(100 * ok / ensayos, digits = 1), "%"), 8),
                        lpad(loc, 8), lpad(med, 10), lpad(pred, 7))
                flush(stdout)
            end
        end
        # cruce medido por k: el mayor y con exito >= 50 %
        println()
    end
end

function modo_bench()
    hosts, puntos = leer_inputs("resultados_funsearch/kswaps_inputs.txt")

    # tiempos de Python (volcado plano de bench_kswaps_py.py)
    py_c = Dict{Tuple{Int,Int,Int},Tuple{Int,Int,Float64,Vector{Int}}}()
    py_g = Dict{Tuple{Int,Int,Int},Tuple{Int,Float64}}()
    rpy = "resultados_funsearch/bench_kswaps_py.txt"
    if isfile(rpy)
        for ln in eachline(rpy)
            t = split(ln)
            isempty(t) && continue
            if t[1] == "B"
                key = (parse(Int, t[2]) + 1, parse(Int, t[3]), parse(Int, t[4]))
                S = [parse(Int, s) + 1 for s in split(t[8], ",")]
                py_c[key] = (parse(Int, t[5]), parse(Int, t[6]),
                             parse(Float64, t[7]), S)
            elseif t[1] == "G"
                py_g[(parse(Int, t[2]) + 1, parse(Int, t[3]), parse(Int, t[4]))] =
                    (parse(Int, t[5]), parse(Float64, t[6]))
            end
        end
    end
    isempty(py_c) && error("falta $rpy: correr primero bench_kswaps_py.py")

    println("julia $VERSION, threads=$(Threads.nthreads())")

    # warmup (JIT) sobre un caso chico, fuera de la medicion
    let h = hosts[1]
        contar_kswaps_exacto(h.adj, h.m, sort!(sample_k(Xoshiro(1), h.m, 6)), 2)
        greedy_k_exhaustivo(h.adj, h.m, 6, 1, Xoshiro(1); tope_pasos = 2)
    end

    println("\n== Bench A: conteo exhaustivo de k-swaps (mismo host, mismo S) ==")
    println(rpad("host", 14), lpad("y", 4), lpad("k", 3), lpad("pares", 12),
            lpad("obs", 9), lpad("py_s", 9), lpad("jl_s", 9),
            lpad("jl_pares/s", 13), lpad("speedup", 9), lpad("igual", 7))
    tp = 0
    tsj = 0.0
    tsp = 0.0
    for key in sort(collect(keys(py_c)))
        hi, y, k = key
        pares, obs_py, seg_py, S = py_c[key]
        h = hosts[hi]
        t0 = time_ns()
        obs = contar_kswaps_exacto(h.adj, h.m, S, k)
        dt = (time_ns() - t0) / 1e9
        tp += pares
        tsj += dt
        tsp += seg_py
        println(rpad(h.nombre, 14), lpad(y, 4), lpad(k, 3), lpad(pares, 12),
                lpad(obs, 9), lpad(round(seg_py, digits = 3), 9),
                lpad(round(dt, digits = 3), 9),
                lpad(round(Int, pares / dt), 13),
                lpad(round(seg_py / dt, digits = 1), 9),
                lpad(obs == obs_py ? "si" : "NO", 7))
        flush(stdout)
    end
    println("\nTOTAL conteo: $tp pares  python $(round(tsp,digits=3)) s  ",
            "julia $(round(tsj,digits=3)) s  => speedup ",
            round(tsp / tsj, digits = 1), "x  (",
            round(Int, tp / tsj), " pares/s)")

    println("\n== Bench B: throughput de la dinamica (candidatos phi / segundo) ==")
    println("python: 4000 movimientos muestreados por paso. julia: EXHAUSTIVO.")
    println(rpad("host", 14), lpad("y", 4), lpad("k", 3), lpad("movs/paso", 11),
            lpad("py_ev/s", 11), lpad("jl_ev/s", 11), lpad("speedup", 9),
            lpad("jl_exh_s", 10))
    for key in sort(collect(keys(py_g)))
        hi, y, k = key
        ev_py, seg_py = py_g[key]
        h = hosts[hi]
        movs = round(Int, binom(y, k) * binom(h.m - y, k))
        ev = 0
        t0 = time_ns()
        for t in 1:3
            r = greedy_k_exhaustivo(h.adj, h.m, y, k, Xoshiro(82_000 + t))
            ev += r[3]
        end
        dt = (time_ns() - t0) / 1e9
        println(rpad(h.nombre, 14), lpad(y, 4), lpad(k, 3), lpad(movs, 11),
                lpad(round(Int, ev_py / seg_py), 11),
                lpad(round(Int, ev / dt), 11),
                lpad(round((ev / dt) / (ev_py / seg_py), digits = 1), 9),
                lpad(round(dt / 3, digits = 2), 10))
        flush(stdout)
    end
end

function main()
    modo = length(ARGS) >= 1 ? ARGS[1] : "validar"
    if modo == "validar"
        exit(modo_validar() ? 0 : 1)
    elseif modo == "k1"
        R = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 5
        modo_k1(R)
    elseif modo == "k3"
        e = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 20
        modo_k3(e)
    elseif modo == "bench"
        modo_bench()
    elseif modo == "k3sweep"
        pl(s) = [parse(Int, x) for x in split(s, ",")]
        ms = length(ARGS) >= 2 ? pl(ARGS[2]) : [48, 64]
        ys = length(ARGS) >= 3 ? pl(ARGS[3]) : [6, 8, 10, 12, 14]
        ks = length(ARGS) >= 4 ? pl(ARGS[4]) : [1, 2, 3, 4]
        e = length(ARGS) >= 5 ? parse(Int, ARGS[5]) : 40
        modo_k3sweep(ms, ys, ks, e)
    else
        println("modos: validar | k1 [R] | k3 [ensayos]")
    end
end

main()
