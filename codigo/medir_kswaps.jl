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

"""
Barrido fino sobre UN host cualquiera. Devuelve (nombre, m, Dict k -> c*_k) y cuenta
celdas salteadas por el cap. Extraido para poder correr el mismo barrido sobre hosts
importados (minimizadores certificados, contraejemplo) y no solo sobre G(m,1/2), que era
la debilidad registrada en la seccion 7ter.3 punto 3 de la nota.
"""
function barrido_host(nombre::String, adj::Vector{Mask}, m::Int, ks::Vector{Int},
                      ensayos::Int, cap::Float64; guard::Int = 2)
    L = log2(m)
    println("### $nombre   m=$m   log2(m) = ", round(L, digits = 3),
            "   guard: m-y >= ", guard, "k")
    println(rpad("y", 4), lpad("c", 7), lpad("k", 3), lpad("c_k", 7),
            lpad("movs/paso", 14), lpad("exito", 8), lpad("locmin", 8),
            lpad("pasos_med", 10))
    curva = Dict{Int,Vector{Tuple{Int,Float64,Float64}}}()
    for k in ks
        curva[k] = Tuple{Int,Float64,Float64}[]
    end
    salt = 0
    ymax = floor(Int, 0.60 * m)
    for y in 2:ymax
        for k in ks
            y - k - 1 < 0 && continue
            m - y < guard * k && continue
            movs = binom(y, k) * binom(m - y, k)
            if movs > cap
                println(rpad(y, 4), lpad(round(y / L, digits = 3), 7), lpad(k, 3),
                        lpad(round(c_umbral(k), digits = 3), 7),
                        lpad(round(Int, movs), 14), lpad("SALTEADA", 8),
                        lpad("-", 8), lpad("-", 10))
                salt += 1
                continue
            end
            res = Vector{Tuple{Bool,Int,Int,Bool}}(undef, ensayos)
            Threads.@threads for t in 1:ensayos
                res[t] = greedy_k_exhaustivo(adj, m, y, k,
                                             Xoshiro(hash((nombre, m, y, k, t)) % 10^9))
            end
            ok = count(r -> r[1], res)
            ex = 100 * ok / ensayos
            pasos = sort([r[2] for r in res if r[1]])
            med = isempty(pasos) ? -1 : pasos[div(length(pasos), 2)+1]
            push!(curva[k], (y, ex, movs))
            println(rpad(y, 4), lpad(round(y / L, digits = 3), 7), lpad(k, 3),
                    lpad(round(c_umbral(k), digits = 3), 7),
                    lpad(round(Int, movs), 14),
                    lpad(string(round(ex, digits = 1), "%"), 8),
                    lpad(count(r -> r[4], res), 8), lpad(med, 10))
            flush(stdout)
        end
    end

    println("\n  --- cruce c*_k = y*/log2($m) al 50 % — $nombre ---")
    println("  ", rpad("k", 3), lpad("c_k", 8), lpad("y*", 8), lpad("c*_k", 8),
            lpad("c*_k/c_k", 10), lpad("incremento", 12), lpad("movs_cruce", 13),
            "  ventana")
    estrellas = Dict{Int,Float64}()
    prev = NaN
    for k in sort(collect(keys(curva)))
        pts = curva[k]
        length(pts) < 2 && continue
        # marca si el extremo alto de la ventana lo fija el guard y no 0.60m
        tope_guard = (m - guard * k) < ymax
        vent = string(tope_guard ? "†guard y<=" : " 0.60m y<=",
                      min(m - guard * k, ymax))
        ystar = NaN
        movs_cruce = NaN
        for i in 2:length(pts)
            y0, e0, v0 = pts[i-1]
            y1, e1, v1 = pts[i]
            if e0 >= 50 && e1 < 50
                ystar = y0 + (y1 - y0) * (e0 - 50) / (e0 - e1)
                movs_cruce = max(v0, v1)
                break
            end
        end
        if isnan(ystar)
            todas = all(e >= 50 for (_, e, _) in pts)
            println("  ", rpad(k, 3), lpad(round(c_umbral(k), digits = 3), 8),
                    lpad(todas ? ">rango" : "<rango", 8), lpad("-", 8),
                    lpad("-", 10), lpad("-", 12), lpad("-", 13), "  ", vent)
            continue
        end
        cs = ystar / L
        estrellas[k] = cs
        inc = isnan(prev) ? NaN : cs - prev
        println("  ", rpad(k, 3), lpad(round(c_umbral(k), digits = 3), 8),
                lpad(round(ystar, digits = 2), 8), lpad(round(cs, digits = 3), 8),
                lpad(round(cs / c_umbral(k), digits = 3), 10),
                lpad(isnan(inc) ? "-" : string(round(inc, digits = 3)), 12),
                lpad(round(Int, movs_cruce), 13), "  ", vent)
        prev = cs
    end
    println()
    (nombre, m, estrellas, salt)
end

"""
Barrido de SEMILLAS a m fijo con el guard relajado (seccion 7sexies de la nota).

Motivo: la dispersion host-a-host medida en c*_8 fue 0.349 contra incrementos de 0.076
(4.6x), asi que una sola semilla no resuelve la cola. Aca se corren S semillas y se
reporta media +- rango, y el CRITERIO PREFIJADO lo evalua el codigo:

  disp = media sobre k=8..14 del rango (max-min) entre semillas
  DIVERGENCIA  si mu_14 - mu_8 >  disp      Y los incrementos medios k=12,13,14 son > 0
  SATURACION   si mu_14 - mu_8 <  0.5*disp  O algun incremento medio en k=12..14 es < 0
  INDECISO     en cualquier otro caso

El guard va relajado a m-y >= k (el necesario: greedy_k_exhaustivo genera
combs(y,k) x combs(m-y,k)). A m=32 el guard solo fija la ventana en k=14, asi que
k<=13 corre con la ventana identica a la de 7quater y el cambio no interviene en el
rango que decide. El control del espacio ralo va en la columna movs_cruce.
"""
function modo_k3sem(m::Int, ks::Vector{Int}, ensayos::Int, cap::Float64,
                    semillas::Int, guard::Int)
    println("== Barrido de SEMILLAS a m=$m — guard m-y >= ", guard, "k, exhaustivo ==")
    println("ensayos=$ensayos, cap=", round(cap / 1e6, digits = 1),
            "M movs/paso, S=$semillas semillas de G($m,1/2) + certificado si existe")
    println("criterio PREFIJADO (7sexies): DIVERGENCIA si mu_max-mu_8 > disp y los 3 ",
            "incrementos finales > 0;")
    println("                              SATURACION si < 0.5*disp o algun incremento ",
            "final < 0; INDECISO si no.\n")
    todos = []
    salt = 0
    for s in 1:semillas
        r = barrido_host("G($m,1/2)sem$s", gnp_jl(m, Xoshiro(50_000 + 97s + m)), m, ks,
                         ensayos, cap; guard = guard)
        push!(todos, r); salt += r[4]
    end
    # el certificado del mismo m, como host duro de referencia (no entra en la media)
    cert = nothing
    try
        hosts, _ = leer_inputs("resultados_funsearch/kswaps_inputs.txt")
        for h in hosts
            if startswith(h.nombre, "cert") && h.m == m
                cert = barrido_host(h.nombre, h.adj, h.m, ks, ensayos, cap; guard = guard)
                salt += cert[4]
                break
            end
        end
    catch e
        println("(sin certificado para m=$m: $e)")
    end

    kk = sort(ks)
    println("="^96)
    println("AGREGADO sobre $semillas semillas de G($m,1/2)  —  media +- rango")
    println("="^96)
    println(rpad("k", 4), lpad("c_k", 8), lpad("n_sem", 7), lpad("media", 9),
            lpad("min", 9), lpad("max", 9), lpad("rango", 8), lpad("inc_medio", 11),
            lpad("cert", 9))
    mu = Dict{Int,Float64}()
    rango = Dict{Int,Float64}()
    prev = NaN
    for k in kk
        vals = [t[3][k] for t in todos if haskey(t[3], k)]
        isempty(vals) && continue
        mu[k] = sum(vals) / length(vals)
        rango[k] = maximum(vals) - minimum(vals)
        inc = isnan(prev) ? NaN : mu[k] - prev
        cv = (cert !== nothing && haskey(cert[3], k)) ? string(round(cert[3][k], digits = 3)) : "-"
        println(rpad(k, 4), lpad(round(c_umbral(k), digits = 3), 8), lpad(length(vals), 7),
                lpad(round(mu[k], digits = 3), 9), lpad(round(minimum(vals), digits = 3), 9),
                lpad(round(maximum(vals), digits = 3), 9),
                lpad(round(rango[k], digits = 3), 8),
                lpad(isnan(inc) ? "-" : string(round(inc, digits = 3)), 11), lpad(cv, 9))
        prev = mu[k]
    end

    # veredicto mecanico
    println("\n", "="^96)
    kd = sort([k for k in kk if haskey(mu, k) && k >= 8])
    if length(kd) < 3
        println("VEREDICTO: INDECISO — menos de 3 puntos con k>=8 (", length(kd),
                "). No hay cola para leer.")
    else
        disp = sum(rango[k] for k in kd) / length(kd)
        k8, kmax = first(kd), last(kd)
        salto = mu[kmax] - mu[k8]
        ult = [mu[kd[i]] - mu[kd[i-1]] for i in max(2, length(kd)-2):length(kd)]
        todos_pos = all(x -> x > 0, ult)
        alguno_neg = any(x -> x < 0, ult)
        println("disp (media del rango en k=$k8..$kmax) = ", round(disp, digits = 3))
        println("mu_$kmax - mu_$k8 = ", round(salto, digits = 3),
                "   incrementos finales: ", join([string(round(x, digits = 3)) for x in ult], ", "))
        ver = if salto > disp && todos_pos
            "DIVERGENCIA"
        elseif salto < 0.5 * disp || alguno_neg
            "SATURACION"
        else
            "INDECISO"
        end
        println("VEREDICTO (criterio prefijado 7sexies): ", ver)
        if ver == "INDECISO"
            println("  => la lectura publicable sigue siendo 7quinquies.3, nada mas.")
        end
    end
    println("\nceldas SALTEADAS por el cap: $salt (declaradas arriba, no truncadas)")
end

"Barrido fino sobre hosts IMPORTADOS (certificados) mas varias semillas de G(m,1/2)."
function modo_k3hosts(ks::Vector{Int}, ensayos::Int, cap::Float64, semillas::Int)
    hosts, _ = leer_inputs("resultados_funsearch/kswaps_inputs.txt")
    println("== Barrido FINO sobre HOSTS DUROS vs G(m,1/2) — exhaustivo ==")
    println("ensayos=$ensayos, cap=", round(cap / 1e6, digits = 1),
            "M movs/paso, $semillas semillas de G por m\n")
    todos = []
    salt = 0
    for h in hosts
        startswith(h.nombre, "cert") || continue
        h.m > 40 && continue
        r = barrido_host(h.nombre, h.adj, h.m, ks, ensayos, cap)
        push!(todos, r); salt += r[4]
    end
    for m in (32, 40), s in 1:semillas
        r = barrido_host("G($m,1/2)#$s", gnp_jl(m, Xoshiro(1000s + m)), m, ks,
                         ensayos, cap)
        push!(todos, r); salt += r[4]
    end

    println("="^80)
    println("COMPARATIVA c*_k: hosts certificados vs G(m,1/2)")
    println("="^80)
    kk = sort(ks)
    print(rpad("host", 18), lpad("m", 4))
    for k in kk; print(lpad("k=$k", 8)); end
    println()
    for (nombre, m, est, _) in todos
        print(rpad(nombre, 18), lpad(m, 4))
        for k in kk
            print(lpad(haskey(est, k) ? string(round(est[k], digits = 3)) : "-", 8))
        end
        println()
    end
    println("\nceldas SALTEADAS por el cap: $salt (declaradas arriba, no truncadas)")
end

"""
Barrido FINO para decidir saturacion vs divergencia (seccion 7ter.2 de la nota).

DISENO. A k=5,6 el espacio de movimientos explota (m=64,y=16,k=6 son ~1e11 por paso), y
muestrear reintroduciria justo el sesgo que el bloque exhaustivo elimino. La salida es que
c* resulto ESTABLE en m (k=2 dio 1.920/1.930/1.933 en m=32/48/64), asi que la comparacion
valida es a m FIJO a traves de k — y a m chico k=5,6 vuelve a ser exhaustivo.

Grilla de y de paso 1 (la de paso 2 daba incertidumbre ~0.3 en c*). Tope explicito de
movimientos por paso: las celdas que lo superan se SALTEAN y se IMPRIMEN como salteadas,
nunca se truncan en silencio. Cruce c*_k por interpolacion lineal al 50 %, calculado aca.
"""
function modo_k3fine(ms::Vector{Int}, ks::Vector{Int}, ensayos::Int, cap::Float64)
    println("== Barrido FINO: saturacion vs divergencia — exhaustivo, grilla de y paso 1 ==")
    println("ensayos=$ensayos, tope_pasos=40, cap=", round(cap / 1e6, digits = 1),
            "M movs/paso, hosts G(m,1/2) semilla 82+m")
    println("c_k = k/log2(1/p_k). Celdas sobre el cap se declaran SALTEADAS.\n")
    salteadas = 0
    for m in ms
        adj = gnp_jl(m, Xoshiro(82 + m))
        L = log2(m)
        println("### G($m,1/2)   log2(m) = ", round(L, digits = 3))
        println(rpad("y", 4), lpad("c", 7), lpad("k", 3), lpad("c_k", 7),
                lpad("movs/paso", 14), lpad("exito", 8), lpad("locmin", 8),
                lpad("pasos_med", 10))
        curva = Dict{Int,Vector{Tuple{Int,Float64}}}()   # k -> [(y, exito%)]
        for k in ks
            curva[k] = Tuple{Int,Float64}[]
        end
        ymax = floor(Int, 0.60 * m)
        for y in 2:ymax
            for k in ks
                y - k - 1 < 0 && continue
                m - y < 2k && continue          # el espacio de movimientos debe tener sentido
                movs = binom(y, k) * binom(m - y, k)
                if movs > cap
                    println(rpad(y, 4), lpad(round(y / L, digits = 3), 7), lpad(k, 3),
                            lpad(round(c_umbral(k), digits = 3), 7),
                            lpad(round(Int, movs), 14), lpad("SALTEADA", 8),
                            lpad("-", 8), lpad("-", 10))
                    salteadas += 1
                    continue
                end
                res = Vector{Tuple{Bool,Int,Int,Bool}}(undef, ensayos)
                Threads.@threads for t in 1:ensayos
                    res[t] = greedy_k_exhaustivo(adj, m, y, k,
                                                 Xoshiro(7_000_000 + 100_000 * m +
                                                         1_000 * y + 10 * k + t))
                end
                ok = count(r -> r[1], res)
                ex = 100 * ok / ensayos
                pasos = sort([r[2] for r in res if r[1]])
                med = isempty(pasos) ? -1 : pasos[div(length(pasos), 2)+1]
                push!(curva[k], (y, ex))
                println(rpad(y, 4), lpad(round(y / L, digits = 3), 7), lpad(k, 3),
                        lpad(round(c_umbral(k), digits = 3), 7),
                        lpad(round(Int, movs), 14),
                        lpad(string(round(ex, digits = 1), "%"), 8),
                        lpad(count(r -> r[4], res), 8), lpad(med, 10))
                flush(stdout)
            end
        end

        # cruce al 50 % por interpolacion lineal, y los incrementos que deciden
        println("\n  --- cruce c*_k = y*/log2($m) al 50 % de exito ---")
        println("  ", rpad("k", 3), lpad("c_k", 8), lpad("y*", 8), lpad("c*_k", 8),
                lpad("c*_k/c_k", 10), lpad("incremento", 12))
        prev = NaN
        for k in sort(collect(keys(curva)))
            pts = curva[k]
            length(pts) < 2 && continue
            ystar = NaN
            for i in 2:length(pts)
                y0, e0 = pts[i-1]
                y1, e1 = pts[i]
                if e0 >= 50 && e1 < 50
                    ystar = y0 + (y1 - y0) * (e0 - 50) / (e0 - e1)
                    break
                end
            end
            if isnan(ystar)
                todas = all(e >= 50 for (_, e) in pts)
                println("  ", rpad(k, 3), lpad(round(c_umbral(k), digits = 3), 8),
                        lpad(todas ? ">rango" : "<rango", 8), lpad("-", 8),
                        lpad("-", 10), lpad("-", 12))
                continue
            end
            cs = ystar / L
            inc = isnan(prev) ? NaN : cs - prev
            println("  ", rpad(k, 3), lpad(round(c_umbral(k), digits = 3), 8),
                    lpad(round(ystar, digits = 2), 8), lpad(round(cs, digits = 3), 8),
                    lpad(round(cs / c_umbral(k), digits = 3), 10),
                    lpad(isnan(inc) ? "-" : string(round(inc, digits = 3)), 12))
            prev = cs
        end
        println()
    end
    println("celdas SALTEADAS por el cap: $salteadas (declaradas arriba, no truncadas)")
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
    pl = s -> [parse(Int, x) for x in split(s, ",")]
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
        ms = length(ARGS) >= 2 ? pl(ARGS[2]) : [48, 64]
        ys = length(ARGS) >= 3 ? pl(ARGS[3]) : [6, 8, 10, 12, 14]
        ks = length(ARGS) >= 4 ? pl(ARGS[4]) : [1, 2, 3, 4]
        e = length(ARGS) >= 5 ? parse(Int, ARGS[5]) : 40
        modo_k3sweep(ms, ys, ks, e)
    elseif modo == "k3fine"
        ms = length(ARGS) >= 2 ? pl(ARGS[2]) : [24, 32]
        ks = length(ARGS) >= 3 ? pl(ARGS[3]) : [1, 2, 3, 4, 5, 6]
        e = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 40
        cap = length(ARGS) >= 5 ? parse(Float64, ARGS[5]) : 2.0e8
        modo_k3fine(ms, ks, e, cap)
    elseif modo == "exportar_sem"
        # vuelca los hosts de k3sem al formato de kswaps_inputs.txt para que Python
        # pueda correrles certified_F exacto. MISMAS semillas que modo_k3sem.
        m = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 32
        S = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 6
        ruta = length(ARGS) >= 4 ? ARGS[4] : "resultados_funsearch/hosts_k3sem.txt"
        open(ruta, "w") do io
            println(io, "HOSTS $S")
            for s in 1:S
                adj = gnp_jl(m, Xoshiro(50_000 + 97s + m))
                println(io, "H G($m,1/2)sem$s $m ", join(string.(adj), " "))
            end
        end
        println("escritos $S hosts de m=$m en $ruta")
    elseif modo == "k3sem"
        m = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 32
        ks = length(ARGS) >= 3 ? pl(ARGS[3]) : collect(1:14)
        e = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 24
        cap = length(ARGS) >= 5 ? parse(Float64, ARGS[5]) : 2.0e8
        S = length(ARGS) >= 6 ? parse(Int, ARGS[6]) : 6
        g = length(ARGS) >= 7 ? parse(Int, ARGS[7]) : 1
        modo_k3sem(m, ks, e, cap, S, g)
    elseif modo == "k3hosts"
        ks = length(ARGS) >= 2 ? pl(ARGS[2]) : [1, 2, 3, 4, 5, 6]
        e = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 24
        cap = length(ARGS) >= 4 ? parse(Float64, ARGS[4]) : 2.0e8
        sem = length(ARGS) >= 5 ? parse(Int, ARGS[5]) : 2
        modo_k3hosts(ks, e, cap, sem)
    else
        println("modos: validar | k1 [R] | k3 [ensayos]")
    end
end

main()
