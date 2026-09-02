#=
vara_adversario_host.jl -- EL TEST ADVERSARIAL DE LA DICOTOMIA (01/09/2026)

Lo que el repo nunca hizo: un recocido SOBRE HOSTS que maximice la alineacion de la vara
(el objeto (1r') de vara_1r_eta S2, medido con el eta REAL por el Lema eta+/-) bajo las
restricciones que dejan al host en la RAMA DE CONTEO de (RAM):
  (R1) en clase:        hom(G) <= hom_gnp + 1            (medido exacto por B&B; los
                        ganadores van despues a certificar_clase.py, CP-SAT)
  (R2) sesgos XOR raros: para cada orden j = 1..jmax, el cuantil 99 y el maximo de
                        |sum_u (-1)^{sum_{i in J} A_ui}| / m sobre TODOS los J de tamano j
                        quedan dentro de fac_q99 / fac_max veces el nivel gnp al mismo m.
                        j=1 es casi-regularidad; j=2 incluye casi-gemelos (mas estricto
                        que (H1), que es de un solo lado: el adversario tiene MENOS lugar,
                        no mas).
  (R3) cores gnp-like:  sum #F sobre el panel >= frac_nF * nivel gnp (un host sin cores
                        compatibles no viola la vara: falla M1/M2, otra rama).
  (R0) densidad         |p - 1/2| <= 0,044 (rango util del teorema: Lema COMP + TD_cierre
       [agregada v5]    S1.1). En v3 el adversario subio p a 0,6 y G(m,0.6) puro ya da
                        0,63-0,70: era la palanca coherente (1-2q)^{|J'|}, que la cadena ya
                        paga y el enunciado excluye. Con --dens 1 tambien en modo poder.
  HISTORIA DE INSTRUMENTO: v1 panel fijo 16 y v2 panel fijo 96 sobreajustaron el panel (0,99
  / 0,91) sin mover el OOS; v3 = remuestreo por paso (--resample 1) + caps 1,34/1,5; v5 = v3
  + (R0). Ver documentos/vara_adversario_dicotomia_2026-09-01.md.
Objetivo (el que consume la C-S, Lambda_w = sum den^2 s^2 / sum den^2, CORREGIDO POR PISO):
        lam = sum_{celda,tau} (T^2 - #F) / sum_{celda,tau} #F^2 ,  tasa_lam = lam^{1/(2(k-w))}
(bajo el nulo de signos E[T^2] = #F, asi que lam tiene media 0 en un host sin alineacion;
 la razon cruda ratio_agg = sum|T| / (4 sum #F) de vara_1r_host.py se reporta tambien).

CRITERIOS, FIJADOS ANTES DE CORRER
 (A-0) port validado contra vara_1r_host.py (mismo host, mismas celdas): T por tau y #F
       IDENTICOS, tolerancia 0, en >= 2 hosts x 8 celdas. Sin esto no se lee nada.
 (A-1) PODER: la corrida SIN restricciones (modo poder) tiene que subir tasa_lam
       out-of-sample >= 0,10 por encima de la mediana gnp al mismo m. Si no, el
       instrumento no tiene poder y nada se lee.
 (A-2) RESULTADO: tasa_lam del adversario RESTRINGIDO, medida OUT-OF-SAMPLE (panel fresco
       de celdas que el recocido nunca vio), contra la distribucion gnp al mismo m.
       gain(m) := tasa_adv_oos(m) - max_gnp(m).
       gain >= 0,05 en >= 2 de los m Y no decreciente en m  => "el adversario infla sin
       sesgos": la dicotomia tal como esta enunciada esta en problemas, y el host ganador
       es el objeto a estudiar.
       gain <= 0,03 en todos los m, o decreciente en m      => evidencia A FAVOR de la
       dicotomia (el recocido con poder no encuentra alineacion sin pagar sesgo).
       Zona intermedia: se declara asi.
 (A-3) ESTRATIFICAR por m (28, 32, 40, 48): nunca poolear (Simpson).
 (A-4) todo ganador: certificar_clase.py (CP-SAT, dos direcciones) + perfil de sesgos
       recomputado por el Python independiente ANTES de leer su numero.
 (A-5) tercera familia semilla: Cayley cuadratico sobre F2^5 (m=32) perturbado; se
       reporta contra gnp con las mismas restricciones.
 (A-6) trampa del panel: el objetivo del recocido usa un panel FIJO de celdas (puede
       sobreajustar); el numero citable es SIEMPRE el out-of-sample.

Uso:
  julia vara_adversario_host.jl baseline --m 32 --k 6 --w 2 --nb 20 --out base_m32
  julia vara_adversario_host.jl adv --m 32 --k 6 --w 2 --base base_m32.txt --seed 1 --pasos 8000 --out adv_m32_s1
  julia vara_adversario_host.jl poder --m 32 ... (igual, sin restricciones)
  julia vara_adversario_host.jl validar --host h.txt --celdas c.txt --k 6 --w 2
  julia vara_adversario_host.jl eval --host h.txt --k 6 --w 2 --base base_m32.txt
=#

const ALL64 = typemax(UInt64)

# ---------------------------------------------------------------- RNG propio (reproducible)
mutable struct Rng
    s::UInt64
end
function rnext!(r::Rng)
    # splitmix64
    r.s += 0x9E3779B97F4A7C15
    z = r.s
    z = (z ⊻ (z >> 30)) * 0xBF58476D1CE4E5B9
    z = (z ⊻ (z >> 27)) * 0x94D049BB133111EB
    return z ⊻ (z >> 31)
end
runif(r::Rng) = (rnext!(r) >> 11) * (1.0 / 9007199254740992.0)
rint(r::Rng, n::Int) = Int(rnext!(r) % UInt64(n)) + 1     # 1..n
function rsample(r::Rng, pool::Vector{Int}, s::Int)
    p = copy(pool)
    out = Int[]
    for _ in 1:s
        i = rint(r, length(p))
        push!(out, p[i])
        p[i] = p[end]
        pop!(p)
    end
    return out
end

# ---------------------------------------------------------------- hosts
function gnp(m::Int, seed::Int)
    r = Rng(UInt64(seed) * 0x1234567 + 77)
    adj = zeros(UInt64, m)
    for i in 1:m, j in i+1:m
        if runif(r) < 0.5
            adj[i] |= UInt64(1) << (j - 1)
            adj[j] |= UInt64(1) << (i - 1)
        end
    end
    return adj
end

# Cayley cuadratico sobre F2^5: A_uv = Q(u xor v), Q(x) = x1x2 + x3x4 + x5, perturbado
function cayley_q(m::Int, eps::Float64, seed::Int)
    @assert m == 32
    Q(x) = ((x & 1) & ((x >> 1) & 1)) ⊻ (((x >> 2) & 1) & ((x >> 3) & 1)) ⊻ ((x >> 4) & 1)
    r = Rng(UInt64(seed) * 0x777 + 3)
    adj = zeros(UInt64, m)
    for u in 0:m-1, v in u+1:m-1
        e = Q(u ⊻ v)
        if runif(r) < eps
            e = 1 - e
        end
        if e == 1
            adj[u+1] |= UInt64(1) << v
            adj[v+1] |= UInt64(1) << u
        end
    end
    return adj
end

function leer_host(path::String)
    ls = [strip(l) for l in readlines(path) if !isempty(strip(l))]
    m = parse(Int, ls[1])
    adj = zeros(UInt64, m)
    for i in 1:m
        ln = ls[1+i]
        for j in 1:m
            if ln[j] == '1' && i != j
                adj[i] |= UInt64(1) << (j - 1)
                adj[j] |= UInt64(1) << (i - 1)
            end
        end
    end
    return adj
end

function escribir_host(path::String, adj::Vector{UInt64})
    m = length(adj)
    open(path, "w") do io
        println(io, m)
        for i in 1:m
            println(io, join([((adj[i] >> (j - 1)) & 1) == 1 ? '1' : '0' for j in 1:m]))
        end
    end
end

# ---------------------------------------------------------------- celdas (a, b, J0)
struct Celda
    a::Int
    b::Int
    J0::Vector{Int}
end

function panel(m::Int, w::Int, ncel::Int, seed::Int)
    r = Rng(UInt64(seed) * 0xABCDEF + 11)
    cs = Celda[]
    for _ in 1:ncel
        ab = rsample(r, collect(1:m), 2)
        resto = [v for v in 1:m if v != ab[1] && v != ab[2]]
        J0 = rsample(r, resto, w)
        push!(cs, Celda(ab[1], ab[2], J0))
    end
    return cs
end

function leer_celdas(path::String)
    cs = Celda[]
    for l in readlines(path)
        t = split(strip(l))
        isempty(t) && continue
        v = [parse(Int, x) + 1 for x in t]        # el archivo viene 0-based (Python)
        push!(cs, Celda(v[1], v[2], v[3:end]))
    end
    return cs
end

# ---------------------------------------------------------------- el objeto: T por tau y #F en una celda
# Devuelve (T[1:4], nF). Replica EXACTAMENTE medir_host de vara_1r_host.py.
function medir_celda(adj::Vector{UInt64}, c::Celda, k::Int, w::Int, degs::Vector{Int},
                     Fv::Vector{Int}, idx::Vector{Int})
    m = length(adj)
    a, b = c.a, c.b
    J0 = c.J0
    J0mask = UInt64(0)
    for i in J0
        J0mask |= UInt64(1) << (i - 1)
    end
    libres = Int[]
    for v in 1:m
        if v != a && v != b && ((J0mask >> (v - 1)) & 1) == 0
            push!(libres, v)
        end
    end
    n = length(libres)
    r = k - w
    S = zeros(Int, 3, 2)          # [delta+2, pa+1]
    nF = 0
    adja, adjb = adj[a], adj[b]
    for i in 1:w
        Fv[i] = J0[i]
    end
    if r > n
        return (zeros(Int, 4), 0)
    end
    for i in 1:r
        idx[i] = i
    end
    while true
        Fmask = J0mask
        for i in 1:r
            v = libres[idx[i]]
            Fv[w+i] = v
            Fmask |= UInt64(1) << (v - 1)
        end
        alpha = count_ones(adja & Fmask)
        beta = count_ones(adjb & Fmask)
        delta = alpha - beta
        if -1 <= delta <= 1
            for i in 1:k
                u = Fv[i]
                degs[i] = count_ones(adj[u] & Fmask) + Int((adja >> (u - 1)) & 1) + Int((adjb >> (u - 1)) & 1)
            end
            hit_pa = -1
            # candidatos
            if delta == 1
                cands = ((0, 1),)
            elseif delta == -1
                cands = ((1, 0),)
            else
                cands = ((0, 0), (1, 1))
            end
            for (pa, pb) in cands
                q = alpha + pa
                s = 0
                ok = true
                for i in 1:k
                    ti = q + 1 - degs[i]
                    if ti != 0 && ti != 1
                        ok = false
                        break
                    end
                    s += ti
                end
                if ok && s + pa + pb == q + 1
                    hit_pa = pa
                    break
                end
            end
            if hit_pa >= 0
                sgs = 0
                for i in J0
                    sgs += count_ones(adj[i] & Fmask)
                end
                sg = (sgs & 1) == 1 ? -1 : 1
                S[delta+2, hit_pa+1] += sg
                nF += 1
            end
        end
        # siguiente combinacion
        i = r
        while i >= 1 && idx[i] == n - r + i
            i -= 1
        end
        i == 0 && break
        idx[i] += 1
        for j in i+1:r
            idx[j] = idx[j-1] + 1
        end
    end
    T = zeros(Int, 4)
    for tau in 0:3
        t1, t2 = tau & 1, (tau >> 1) & 1
        acc = 0
        for d in -1:1, pa in 0:1
            ssum = S[d+2, pa+1]
            ssum == 0 && continue
            pb = d == 1 ? 1 : (d == -1 ? 0 : pa)
            sig = (((w + t1) * pa + t2 * pb) & 1) == 1 ? -1 : 1
            acc += sig * ssum
        end
        T[tau+1] = acc
    end
    return (T, nF)
end

struct Medida
    lam::Float64        # sum (T^2 - nF) / sum nF^2   (den^2-ponderado, corregido por piso)
    tasa_lam::Float64
    ratio_agg::Float64  # sum |T| / (4 sum nF)   (lo de vara_1r_host.py)
    tasa_agg::Float64
    piso::Float64
    sum_nF::Int
    nF::Vector{Int}
end

function medir(adj::Vector{UInt64}, cs::Vector{Celda}, k::Int, w::Int)
    degs = zeros(Int, k)
    Fv = zeros(Int, k)
    idx = zeros(Int, k - w)
    num = 0.0
    den2 = 0.0
    sT = 0.0
    sN = 0
    spiso = 0.0
    nFs = Int[]
    for c in cs
        T, nF = medir_celda(adj, c, k, w, degs, Fv, idx)
        push!(nFs, nF)
        nF == 0 && continue
        for tau in 1:4
            num += Float64(T[tau])^2 - nF
            den2 += Float64(nF)^2
            sT += abs(T[tau])
        end
        sN += nF
        spiso += sqrt(nF)
    end
    if sN == 0
        return Medida(0.0, 0.0, 0.0, 0.0, 1.0, 0, nFs)
    end
    lam = num / den2
    ratio = sT / (4 * sN)
    e = 1.0 / (k - w)
    return Medida(lam, lam > 0 ? lam^(0.5 * e) : 0.0, ratio, ratio > 0 ? ratio^e : 0.0,
                  (spiso / sN)^e, sN, nFs)
end

# ---------------------------------------------------------------- hom exacto (B&B bitset)
function maxclique(adj::Vector{UInt64}, m::Int)
    best = Ref(0)
    function expand(P::UInt64, size::Int)
        if P == 0
            best[] = max(best[], size)
            return
        end
        size + count_ones(P) <= best[] && return
        while P != 0
            v = trailing_zeros(P)
            expand(P & adj[v+1], size + 1)
            P &= ~(UInt64(1) << v)
            size + count_ones(P) <= best[] && return
        end
    end
    all = m == 64 ? ALL64 : (UInt64(1) << m) - 1
    expand(all, 0)
    return best[]
end

function hom(adj::Vector{UInt64})
    m = length(adj)
    all = m == 64 ? ALL64 : (UInt64(1) << m) - 1
    cadj = [(~adj[u]) & all & ~(UInt64(1) << (u - 1)) for u in 1:m]
    return max(maxclique(adj, m), maxclique(cadj, m))
end

# ---------------------------------------------------------------- perfil de sesgos XOR
# hist[j][b+1] = #J de tamano j con |m - 2 popcount(xor rows)| = b
function perfil(adj::Vector{UInt64}, jmax::Int)
    m = length(adj)
    all = m == 64 ? ALL64 : (UInt64(1) << m) - 1
    hist = [zeros(Int, m + 1) for _ in 1:jmax]
    idx = zeros(Int, jmax)
    for j in 1:jmax
        for i in 1:j
            idx[i] = i
        end
        while true
            x = UInt64(0)
            for i in 1:j
                x ⊻= adj[idx[i]]
            end
            b = abs(m - 2 * count_ones(x & all))
            hist[j][b+1] += 1
            i = j
            while i >= 1 && idx[i] == m - j + i
                i -= 1
            end
            i == 0 && break
            idx[i] += 1
            for l in i+1:j
                idx[l] = idx[l-1] + 1
            end
        end
    end
    return hist
end

function q_hist(h::Vector{Int}, q::Float64)
    tot = sum(h)
    acc = 0
    for b in 0:length(h)-1
        acc += h[b+1]
        acc >= q * tot && return b
    end
    return length(h) - 1
end
function max_hist(h::Vector{Int})
    for b in length(h)-1:-1:0
        h[b+1] > 0 && return b
    end
    return 0
end

# resumen: (hom, q99[j], max[j]) con los sesgos como enteros b = |m - 2 pc|
struct Stats
    hom::Int
    q99::Vector{Int}
    mx::Vector{Int}
    dens::Float64      # densidad de aristas
    dmin::Int
    dmax::Int
end
function stats(adj::Vector{UInt64}, jmax::Int)
    h = perfil(adj, jmax)
    m = length(adj)
    dens = sum(count_ones, adj) / (m * (m - 1))
    ds = count_ones.(adj)
    return Stats(hom(adj), [q_hist(h[j], 0.99) for j in 1:jmax], [max_hist(h[j]) for j in 1:jmax], dens, minimum(ds), maximum(ds))
end

# (RD) ventana de grados del host preprocesado (P2 de DEF_host_preprocesado: (1+eps)-casi-regular,
# eps <= 0,2): todos los grados en [round(0,455(m-1)), round(0,545(m-1))] (razon max/min ~ 1,2).
# v7. Se activa con --degwin 1 (adv y poder) y en el baseline (hosts gnp REPARADOS a la ventana).
const DEGWIN = Ref((0, 10^9))
degwin_de(m::Int) = (round(Int, 0.455 * (m - 1)), round(Int, 0.545 * (m - 1)))
degwin_ok(st::Stats) = st.dmin >= DEGWIN[][1] && st.dmax <= DEGWIN[][2]

bitv(x::UInt64, v::Int) = ((x >> (v - 1)) & 1) == 1
function flip!(adj::Vector{UInt64}, u::Int, v::Int)
    adj[u] = xor(adj[u], UInt64(1) << (v - 1))
    adj[v] = xor(adj[v], UInt64(1) << (u - 1))
end

# repara un host a la ventana: quita aristas de vertices altos hacia sus vecinos mas altos,
# agrega aristas de vertices bajos hacia sus no-vecinos mas bajos
function reparar_grados!(adj::Vector{UInt64}, lo::Int, hi::Int, r::Rng)
    m = length(adj)
    for _ in 1:200000
        ds = count_ones.(adj)
        hv = [v for v in 1:m if ds[v] > hi]
        lv = [v for v in 1:m if ds[v] < lo]
        isempty(hv) && isempty(lv) && return true
        if !isempty(hv)
            u = hv[rint(r, length(hv))]
            cand = [v for v in 1:m if v != u && bitv(adj[u], v) && ds[v] > lo]
            isempty(cand) && (cand = [v for v in 1:m if v != u && bitv(adj[u], v)])
            dmx = maximum(ds[v] for v in cand)
            top = [v for v in cand if ds[v] == dmx]
            flip!(adj, u, top[rint(r, length(top))])
        else
            u = lv[rint(r, length(lv))]
            cand = [v for v in 1:m if v != u && !bitv(adj[u], v) && ds[v] < hi]
            isempty(cand) && (cand = [v for v in 1:m if v != u && !bitv(adj[u], v)])
            dmn = minimum(ds[v] for v in cand)
            bot = [v for v in cand if ds[v] == dmn]
            flip!(adj, u, bot[rint(r, length(bot))])
        end
    end
    return false
end

# (R0) densidad en el rango util del teorema: WLOG q >= 1/2 (Lema COMP) y q <= 0,544
# (TD_cierre S1.1); por simetria de complemento, |p - 1/2| <= 0,044. El adversario de v3 sin
# esto subio la densidad a 0,6 (deg mediano 17/27 a m=28), y G(m,0.6) puro ya da 0,63-0,70.
const DENS_TOL = 0.044
dens_ok(st::Stats) = abs(st.dens - 0.5) <= DENS_TOL

# ---------------------------------------------------------------- restricciones (baseline)
struct Restr
    hom_max::Int
    q99_max::Vector{Float64}
    mx_max::Vector{Float64}
    nF_min::Float64
end

function leer_base(path::String, fac_q99::Float64, fac_max::Float64, frac_nF::Float64)
    d = Dict{String,String}()
    for l in readlines(path)
        t = split(strip(l), "=")
        length(t) == 2 && (d[strip(t[1])] = strip(t[2]))
    end
    hom_med = parse(Float64, d["hom_med"])
    q99 = [parse(Float64, x) for x in split(d["q99_med"], ",")]
    mx = [parse(Float64, x) for x in split(d["max_med"], ",")]
    nF = parse(Float64, d["sum_nF_med"])
    return Restr(Int(floor(hom_med)) + 1, fac_q99 .* q99, fac_max .* mx, frac_nF * nF)
end

function cumple(st::Stats, sum_nF::Int, R::Restr)
    dens_ok(st) || return false, "dens"
    degwin_ok(st) || return false, "degwin"
    st.hom > R.hom_max && return false, "hom"
    for j in 1:length(st.q99)
        st.q99[j] > R.q99_max[j] && return false, "q99_$j"
        st.mx[j] > R.mx_max[j] && return false, "max_$j"
    end
    sum_nF < R.nF_min && return false, "nF"
    return true, ""
end

# ---------------------------------------------------------------- salida
fmt(x::Float64) = string(round(x, digits = 6))
function json_stats(st::Stats, m::Int)
    "{\"hom\":$(st.hom),\"dens\":$(fmt(st.dens)),\"deg\":[$(st.dmin),$(st.dmax)],\"q99\":[$(join(fmt.(st.q99 ./ m), ","))],\"max\":[$(join(fmt.(st.mx ./ m), ","))]}"
end
function json_medida(M::Medida)
    "{\"lam\":$(fmt(M.lam)),\"tasa_lam\":$(fmt(M.tasa_lam)),\"ratio_agg\":$(fmt(M.ratio_agg))," *
    "\"tasa_agg\":$(fmt(M.tasa_agg)),\"piso\":$(fmt(M.piso)),\"sum_nF\":$(M.sum_nF)," *
    "\"nF\":[$(join(string.(M.nF), ","))]}"
end

# ---------------------------------------------------------------- args
function getarg(args, name, default)
    i = findfirst(==(name), args)
    i === nothing && return default
    return args[i+1]
end
geti(args, n, d) = parse(Int, getarg(args, n, string(d)))
getf(args, n, d) = parse(Float64, getarg(args, n, string(d)))

# ---------------------------------------------------------------- modos
function modo_validar(args)
    adj = leer_host(getarg(args, "--host", ""))
    cs = leer_celdas(getarg(args, "--celdas", ""))
    k, w = geti(args, "--k", 6), geti(args, "--w", 2)
    degs = zeros(Int, k); Fv = zeros(Int, k); idx = zeros(Int, k - w)
    for c in cs
        T, nF = medir_celda(adj, c, k, w, degs, Fv, idx)
        println(join(string.(T), " "), " ", nF)
    end
end

function modo_baseline(args)
    m, k, w = geti(args, "--m", 32), geti(args, "--k", 6), geti(args, "--w", 2)
    nb, ncel, ncel_oos = geti(args, "--nb", 20), geti(args, "--ncel", 16), geti(args, "--ncel-oos", 48)
    jmax = geti(args, "--jmax", 5)
    pseed = geti(args, "--pseed", 5000)
    out = getarg(args, "--out", "base_m$(m)")
    degwin = geti(args, "--degwin", 0) == 1
    if degwin
        DEGWIN[] = degwin_de(m)
        println("ventana de grados: ", DEGWIN[])
    end
    cs = panel(m, w, ncel, pseed)
    cs_oos = panel(m, w, ncel_oos, pseed + 1000)
    homs = Int[]; q99s = Vector{Int}[]; mxs = Vector{Int}[]; nFs = Int[]
    tl = Float64[]; ta = Float64[]; tl_oos = Float64[]; ta_oos = Float64[]; pisos = Float64[]
    open(out * ".jsonl", "w") do io
        for s in 1:nb
            adj = gnp(m, 1000 + s)
            degwin && reparar_grados!(adj, DEGWIN[][1], DEGWIN[][2], Rng(UInt64(s) * 0x99 + 1))
            st = stats(adj, jmax)
            M = medir(adj, cs, k, w)
            Mo = medir(adj, cs_oos, k, w)
            push!(homs, st.hom); push!(q99s, st.q99); push!(mxs, st.mx); push!(nFs, M.sum_nF)
            push!(tl, M.tasa_lam); push!(ta, M.tasa_agg); push!(tl_oos, Mo.tasa_lam); push!(ta_oos, Mo.tasa_agg)
            push!(pisos, Mo.piso)
            println(io, "{\"seed\":$(1000+s),\"stats\":$(json_stats(st, m)),\"panel\":$(json_medida(M)),\"oos\":$(json_medida(Mo))}")
            println("gnp m=$m seed=$(1000+s) hom=$(st.hom) sum_nF=$(M.sum_nF) tasa_lam=$(fmt(M.tasa_lam)) tasa_agg=$(fmt(M.tasa_agg)) | oos tasa_lam=$(fmt(Mo.tasa_lam)) tasa_agg=$(fmt(Mo.tasa_agg)) piso=$(fmt(Mo.piso))")
            flush(stdout)
        end
    end
    med(v) = sort(v)[(length(v)+1)÷2]
    q99_med = [med([q[j] for q in q99s]) for j in 1:jmax]
    mx_med = [med([q[j] for q in mxs]) for j in 1:jmax]
    open(out * ".txt", "w") do io
        println(io, "m=$m"); println(io, "k=$k"); println(io, "w=$w"); println(io, "jmax=$jmax"); println(io, "degwin=$(degwin ? 1 : 0)")
        println(io, "hom_med=$(med(homs))")
        println(io, "q99_med=$(join(string.(q99_med), ","))")
        println(io, "max_med=$(join(string.(mx_med), ","))")
        println(io, "sum_nF_med=$(med(nFs))")
        println(io, "tasa_lam_panel=$(join(fmt.(sort(tl)), ","))")
        println(io, "tasa_agg_panel=$(join(fmt.(sort(ta)), ","))")
        println(io, "tasa_lam_oos=$(join(fmt.(sort(tl_oos)), ","))")
        println(io, "tasa_agg_oos=$(join(fmt.(sort(ta_oos)), ","))")
        println(io, "piso_oos_med=$(fmt(med(pisos)))")
    end
    println("\nBASE m=$m: hom_med=$(med(homs)) q99_med/m=$(join(fmt.(q99_med ./ m), ",")) max_med/m=$(join(fmt.(mx_med ./ m), ","))")
    println("tasa_lam oos: min=$(fmt(minimum(tl_oos))) med=$(fmt(med(tl_oos))) max=$(fmt(maximum(tl_oos)))   tasa_agg oos med=$(fmt(med(ta_oos)))")
    println("guardado: $(out).txt / .jsonl")
end

function modo_eval(args)
    adj = leer_host(getarg(args, "--host", ""))
    m = length(adj)
    k, w = geti(args, "--k", 6), geti(args, "--w", 2)
    jmax = geti(args, "--jmax", 5)
    pseed = geti(args, "--pseed", 5000)
    ncel_oos = geti(args, "--ncel-oos", 48)
    cs_oos = panel(m, w, ncel_oos, pseed + 1000)
    st = stats(adj, jmax)
    Mo = medir(adj, cs_oos, k, w)
    println("{\"stats\":$(json_stats(st, m)),\"oos\":$(json_medida(Mo))}")
    base = getarg(args, "--base", "")
    if base != ""
        R = leer_base(base, getf(args, "--fac-q99", 1.15), getf(args, "--fac-max", 1.25), getf(args, "--frac-nF", 0.5))
        cs = panel(m, w, geti(args, "--ncel", 16), pseed)
        M = medir(adj, cs, k, w)
        ok, why = cumple(st, M.sum_nF, R)
        println("restricciones: ", ok ? "CUMPLE" : "VIOLA ($why)")
    end
end

function modo_recocido(args, restringido::Bool)
    m, k, w = geti(args, "--m", 32), geti(args, "--k", 6), geti(args, "--w", 2)
    ncel, ncel_oos = geti(args, "--ncel", 16), geti(args, "--ncel-oos", 48)
    jmax = geti(args, "--jmax", 5)
    pseed = geti(args, "--pseed", 5000)
    seed = geti(args, "--seed", 1)
    pasos = geti(args, "--pasos", 8000)
    T0, T1 = getf(args, "--T0", 0.02), getf(args, "--T1", 0.0005)
    ckpt = geti(args, "--ckpt", 500)
    sem = getarg(args, "--sem", "gnp")
    eps = getf(args, "--eps", 0.1)
    out = getarg(args, "--out", "adv_m$(m)_s$(seed)")
    R = restringido ? leer_base(getarg(args, "--base", ""), getf(args, "--fac-q99", 1.15),
                                getf(args, "--fac-max", 1.25), getf(args, "--frac-nF", 0.5)) : nothing

    # --resample 1: panel FRESCO por paso, con numeros aleatorios comunes (actual y candidato
    # evaluados sobre las MISMAS celdas). Sin celdas fijas no hay nada que sobreajustar (la
    # v1/v2 con panel fijo saturaron el panel y no el OOS). El numero citable es el OOS del
    # estado FINAL (sin seleccion); el "best" por OOS se reporta con un tercer panel (oos2).
    resample = geti(args, "--resample", 0) == 1
    dens_flag = geti(args, "--dens", 0) == 1      # poder con (R0) densidad: mide potencia SIN la palanca de densidad
    degwin = geti(args, "--degwin", 0) == 1       # (RD) ventana de grados del host preprocesado (v7)
    if degwin
        DEGWIN[] = degwin_de(m)
        println("ventana de grados: ", DEGWIN[])
    end
    cs = panel(m, w, ncel, pseed)
    cs_oos = panel(m, w, ncel_oos, pseed + 1000)
    cs_oos2 = panel(m, w, ncel_oos, pseed + 2000)
    adj = sem == "cayley" ? cayley_q(m, eps, seed) : gnp(m, 1000 + seed)
    r = Rng(UInt64(seed) * 0x5151 + 9)
    degwin && reparar_grados!(adj, DEGWIN[][1], DEGWIN[][2], Rng(UInt64(seed) * 0x99 + 1))

    st = stats(adj, jmax)
    M = medir(adj, cs, k, w)
    if restringido
        ok, why = cumple(st, M.sum_nF, R)
        # semilla gnp: tomar la primera (seed, seed+100, ...) que CUMPLE, para no arrancar violando
        intentos = 0
        while !ok && sem == "gnp" && intentos < 30
            intentos += 1
            adj = gnp(m, 1000 + seed + 100 * intentos)
            degwin && reparar_grados!(adj, DEGWIN[][1], DEGWIN[][2], Rng(UInt64(seed + 100 * intentos) * 0x99 + 1))
            st = stats(adj, jmax)
            M = medir(adj, cs, k, w)
            ok, why = cumple(st, M.sum_nF, R)
        end
        println("semilla $sem (intentos=$intentos): restricciones ", ok ? "CUMPLE" : "VIOLA ($why) -- se arranca igual, el recocido solo acepta movimientos que cumplan")
        flush(stdout)
    elseif dens_flag && sem == "gnp"
        # poder con (R0): la semilla tiene que estar en el rango de densidad (un flip no lo arregla)
        intentos = 0
        while !(dens_ok(st) && (!degwin || degwin_ok(st))) && intentos < 30
            intentos += 1
            adj = gnp(m, 1000 + seed + 100 * intentos)
            degwin && reparar_grados!(adj, DEGWIN[][1], DEGWIN[][2], Rng(UInt64(seed + 100 * intentos) * 0x99 + 1))
            st = stats(adj, jmax)
        end
        M = medir(adj, cs, k, w)
        println("semilla $sem (intentos=$intentos): densidad $(fmt(st.dens)) ", dens_ok(st) ? "OK" : "FUERA DE RANGO")
        flush(stdout)
    end
    cur = M.lam
    best = cur; best_adj = copy(adj); best_M = M; best_st = st; best_oos = -1.0
    log = open(out * ".log", "w")
    println(log, "# modo=$(restringido ? "adv" : "poder") m=$m k=$k w=$w ncel=$ncel seed=$seed sem=$sem pasos=$pasos T0=$T0 T1=$T1 resample=$resample dens=$dens_flag")
    println(log, "# paso lam_cur lam_best tasa_lam_best tasa_agg_best hom acept rech_restr | oos del estado ACTUAL")
    acept = 0; rech = 0
    t_ini = time()
    for paso in 1:pasos
        T = T0 * (T1 / T0)^((paso - 1) / max(pasos - 1, 1))
        u = rint(r, m); v = rint(r, m)
        while v == u
            v = rint(r, m)
        end
        adj2 = copy(adj)
        if degwin && runif(r) < 0.5
            # mover una arista: u-v (vecino) -> u-w (no vecino); deg(u) se conserva
            nb = [x for x in 1:m if x != u && bitv(adj[u], x)]
            nn = [x for x in 1:m if x != u && !bitv(adj[u], x)]
            if !isempty(nb) && !isempty(nn)
                v = nb[rint(r, length(nb))]
                wv = nn[rint(r, length(nn))]
                flip!(adj2, u, v); flip!(adj2, u, wv)
            else
                flip!(adj2, u, v)
            end
        else
            flip!(adj2, u, v)
        end
        st2 = stats(adj2, jmax)
        if resample
            cs = panel(m, w, ncel, pseed + 7 * paso)
            M = medir(adj, cs, k, w)
            cur = M.lam
        end
        M2 = medir(adj2, cs, k, w)
        admisible = true
        if restringido
            ok, _ = cumple(st2, M2.sum_nF, R)
            if !ok
                rech += 1
                admisible = false
            end
        elseif (dens_flag && !dens_ok(st2)) || (degwin && !degwin_ok(st2))
            rech += 1
            admisible = false
        end
        if admisible
            d = M2.lam - cur
            if d >= 0 || runif(r) < exp(d / T)
                adj = adj2; cur = M2.lam; st = st2; M = M2; acept += 1
                if !resample && cur > best && (!restringido || cumple(st, M.sum_nF, R)[1])
                    best = cur; best_adj = copy(adj); best_M = M; best_st = st
                end
            end
        end
        if paso % ckpt == 0 || paso == pasos
            Mo = medir(adj, cs_oos, k, w)           # OOS del estado ACTUAL (sin seleccion)
            if resample && Mo.lam > best_oos && (!restringido || cumple(st, M.sum_nF, R)[1])
                best_oos = Mo.lam; best = cur; best_adj = copy(adj); best_M = M; best_st = st
            end
            println(log, "$paso $(fmt(cur)) $(fmt(best)) $(fmt(best_M.tasa_lam)) $(fmt(best_M.tasa_agg)) $(st.hom) $acept $rech | oos tasa_lam=$(fmt(Mo.tasa_lam)) tasa_agg=$(fmt(Mo.tasa_agg)) piso=$(fmt(Mo.piso)) sum_nF=$(Mo.sum_nF) | $(round(time()-t_ini, digits=0)) s")
            flush(log)
            escribir_host(out * "_final.txt", adj)
            escribir_host(out * "_best.txt", best_adj)
            Mo2 = medir(best_adj, cs_oos2, k, w)
            open(out * "_best.json", "w") do io
                println(io, "{\"modo\":\"$(restringido ? "adv" : "poder")\",\"m\":$m,\"k\":$k,\"w\":$w,\"seed\":$seed,\"sem\":\"$sem\",\"paso\":$paso,\"resample\":$(resample ? 1 : 0),")
                println(io, "\"final_stats\":$(json_stats(st, m)),\"final_oos\":$(json_medida(Mo)),")
                println(io, "\"best_stats\":$(json_stats(best_st, m)),\"best_panel\":$(json_medida(best_M)),\"best_oos2\":$(json_medida(Mo2)),")
                println(io, "\"acept\":$acept,\"rech_restr\":$rech}")
            end
            println("[$out] paso $paso cur lam=$(fmt(cur)) | oos(final) tasa_lam=$(fmt(Mo.tasa_lam)) tasa_agg=$(fmt(Mo.tasa_agg)) sum_nF=$(Mo.sum_nF) hom=$(st.hom) | best oos2 tasa_lam=$(fmt(Mo2.tasa_lam)) ($(round(time()-t_ini, digits=0)) s)")
            flush(stdout)
        end
    end
    close(log)
end

function main()
    args = ARGS
    isempty(args) && (println("modos: baseline | adv | poder | validar | eval"); return)
    modo = args[1]
    if modo == "validar"
        modo_validar(args)
    elseif modo == "baseline"
        modo_baseline(args)
    elseif modo == "eval"
        modo_eval(args)
    elseif modo == "adv"
        modo_recocido(args, true)
    elseif modo == "poder"
        modo_recocido(args, false)
    else
        println("modo desconocido: $modo")
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
