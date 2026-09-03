# heavy_adversario.jl (03/09) -- EL ADVERSARIO DE (HEAVY): hosts EN CLASE con la mayor fraccion posible
# de k-conjuntos PESADOS, e(S) >= m^{0,44} (equivalente: sum_pi N_S(pi)^2 >= (m^{0,44}+1) m^2 / 2^k; una clase
# de patron de tamano ~ m^{0,92}, o varias medianas). prueba_4a_nu_2026-09-03.md §5-§7.
#
# Restricciones de CLASE (duras, todas relativas a gnp del mismo m salvo (H1) y la ventana):
#   (P2) ventana de grados [0,455(m-1), 0,545(m-1)]     (RD) casi-regular
#   (H1) acuerdo maximo entre filas <= 0,91             (sin casi-gemelos)
#   (H2) B_spec (re-centrado por pares estimado) <= fac_B * B_gnp(m)   [fac_B = 1,5]
#   hom <= hom_gnp_med + 1 (B&B exacto)
# Objetivo (remuestreo por paso, numeros aleatorios comunes): frac_pesados(S) + 0,1 * E[e]/m^{0,44}
# sobre 300 k-conjuntos frescos por paso; OOS sobre 3000 k-conjuntos al final.
#
# CRITERIOS PREFIJADOS
#  (HV-1) Markov: frac_pesados_oos <= E_oos[e]/m^{0,44} siempre (control de consistencia del instrumento).
#  (HV-2) gnp: frac_pesados = 0 (ningun k-conjunto pesado) a m = 64, 96.
#  (HV-3) el adversario EN CLASE: si frac_pesados_oos >= 0,1 * m^{-0,72} en algun m, el adversario
#         produce pesados en clase a escala Markov => (HEAVY) queda como hipotesis genuina y hay que medir
#         la seleccion (fraccion de pesados entre los cores compatibles vs uniforme). Si queda por debajo
#         de 0,01 * m^{-0,72} en todos los m, la clase parece EXCLUIR los pesados (evidencia a favor de
#         que (HEAVY) es consecuencia de la clase por un mecanismo no visto).
#  (HV-4) control de poder: sin (H2) ni (H1) el adversario debe llegar a frac_pesados >= m^{-0,72}
#         (construir una clase grande homogenea a >= k vertices es facil sin restriccion espectral).
#  (HV-5) el lema de confinamiento (7b): en todo host, |C|*|H(C)| <= B_spec*m para la clase mayor (chequeo).
# julia --threads=4 heavy_adversario.jl adv --m 64 --seed 1 --pasos 20000 --out hv_m64_s1
using LinearAlgebra, Random, Statistics, Printf
BLAS.set_num_threads(4)

# ---------------------------------------------------------------- utilidades
mutable struct Rng; s::UInt64; end
function rnext!(r::Rng); r.s += 0x9E3779B97F4A7C15; z = r.s; z = (z ⊻ (z >> 30)) * 0xBF58476D1CE4E5B9
    z = (z ⊻ (z >> 27)) * 0x94D049BB133111EB; return z ⊻ (z >> 31); end
runif(r::Rng) = (rnext!(r) >> 11) * (1.0 / 9007199254740992.0)
rint(r::Rng, n::Int) = Int(rnext!(r) % UInt64(n)) + 1
function rsample(r::Rng, n::Int, s::Int)
    p = collect(1:n); out = Int[]
    for _ in 1:s; i = rint(r, length(p)); push!(out, p[i]); p[i] = p[end]; pop!(p); end
    out
end
bitv(x::UInt64, v::Int) = ((x >> (v - 1)) & 1) == 1
function flip!(adj::Vector{UInt64}, u::Int, v::Int)
    adj[u] = xor(adj[u], UInt64(1) << (v - 1)); adj[v] = xor(adj[v], UInt64(1) << (u - 1))
end
function gnp(m::Int, seed::Int)
    r = Rng(UInt64(seed) * 0x1234567 + 77); adj = zeros(UInt64, m)
    for i in 1:m, j in i+1:m
        runif(r) < 0.5 && flip!(adj, i, j)
    end
    adj
end
function reparar_grados!(adj, lo, hi, r::Rng)
    m = length(adj)
    for _ in 1:200000
        ds = count_ones.(adj)
        hv = [v for v in 1:m if ds[v] > hi]; lv = [v for v in 1:m if ds[v] < lo]
        isempty(hv) && isempty(lv) && return true
        if !isempty(hv)
            u = hv[rint(r, length(hv))]
            cand = [v for v in 1:m if v != u && bitv(adj[u], v)]
            dmx = maximum(ds[v] for v in cand); top = [v for v in cand if ds[v] == dmx]
            flip!(adj, u, top[rint(r, length(top))])
        else
            u = lv[rint(r, length(lv))]
            cand = [v for v in 1:m if v != u && !bitv(adj[u], v)]
            dmn = minimum(ds[v] for v in cand); bot = [v for v in cand if ds[v] == dmn]
            flip!(adj, u, bot[rint(r, length(bot))])
        end
    end
    false
end
function escribir_host(path, adj)
    m = length(adj)
    open(path, "w") do io
        println(io, m)
        for i in 1:m; println(io, join([bitv(adj[i], j) ? '1' : '0' for j in 1:m])); end
    end
end

# ---------------------------------------------------------------- estadisticas de clase
function bspec_est(adj::Vector{UInt64})
    m = length(adj)
    deg = count_ones.(adj); f = deg ./ m; fb = sum(f) / m
    X = zeros(Float64, m, m)
    @inbounds for u in 1:m, v in 1:m
        u == v && continue
        c = clamp(f[u] * f[v] / fb, 1e-6, 1 - 1e-6)
        X[u, v] = ((bitv(adj[u], v) ? 1.0 : 0.0) - c) / sqrt(c * (1 - c))
    end
    maximum(abs.(eigvals(Symmetric((X + X') / 2))))^2 / m
end
function maxclique(adj::Vector{UInt64}, m::Int)
    best = Ref(0)
    function expand(P::UInt64, size::Int)
        if P == 0; best[] = max(best[], size); return; end
        size + count_ones(P) <= best[] && return
        while P != 0
            v = trailing_zeros(P); expand(P & adj[v+1], size + 1); P &= ~(UInt64(1) << v)
            size + count_ones(P) <= best[] && return
        end
    end
    all = m == 64 ? typemax(UInt64) : (UInt64(1) << m) - 1
    expand(all, 0); best[]
end
function hom(adj::Vector{UInt64})
    m = length(adj); all = m == 64 ? typemax(UInt64) : (UInt64(1) << m) - 1
    cadj = [(~adj[u]) & all & ~(UInt64(1) << (u - 1)) for u in 1:m]
    max(maxclique(adj, m), maxclique(cadj, m))
end
function max_acuerdo(adj::Vector{UInt64})
    m = length(adj); all = m == 64 ? typemax(UInt64) : (UInt64(1) << m) - 1
    best = 0.0
    for u in 1:m, v in u+1:m
        d = count_ones((adj[u] ⊻ adj[v]) & all & ~(UInt64(1) << (u - 1)) & ~(UInt64(1) << (v - 1)))
        a = 1.0 - 2.0 * d / (m - 2)
        a > best && (best = a)
    end
    best
end

# ---------------------------------------------------------------- energia de un k-conjunto (Parseval crudo)
# e(S) = 2^k * sum_pi N_S(pi)^2 / m^2 - 1 ;  N_S(pi) por hashing de patrones
function energia(adj::Vector{UInt64}, S::Vector{Int}, m::Int, buf::Vector{UInt64})
    k = length(S)
    @inbounds for u in 1:m
        p = UInt64(0)
        for (t, i) in enumerate(S)
            p |= UInt64(bitv(adj[u], i)) << (t - 1)
        end
        buf[u] = p
    end
    sort!(buf)
    s2 = 0.0; run = 1
    @inbounds for u in 2:m
        if buf[u] == buf[u-1]; run += 1; else; s2 += run * run; run = 1; end
    end
    s2 += run * run
    (2.0^k) * s2 / (m * m) - 1.0
end
function clase_mayor(adj::Vector{UInt64}, S::Vector{Int}, m::Int, buf::Vector{UInt64})
    @inbounds for u in 1:m
        p = UInt64(0)
        for (t, i) in enumerate(S); p |= UInt64(bitv(adj[u], i)) << (t - 1); end
        buf[u] = p
    end
    sort!(buf); best = 1; run = 1
    for u in 2:m
        if buf[u] == buf[u-1]; run += 1; best = max(best, run); else; run = 1; end
    end
    best
end

struct Med; frac::Float64; Ee::Float64; emax::Float64; end
function medir(adj, m, k, umbral, nS, r::Rng, buf)
    heavy = 0; se = 0.0; emax = 0.0
    for _ in 1:nS
        S = rsample(r, m, k)
        e = energia(adj, S, m, buf)
        se += e; emax = max(emax, e)
        e >= umbral && (heavy += 1)
    end
    Med(heavy / nS, se / nS, emax)
end

# ---------------------------------------------------------------- argumentos
function getarg(args, name, default)
    i = findfirst(==(name), args); i === nothing ? default : args[i+1]
end
geti(a, n, d) = parse(Int, getarg(a, n, string(d))); getf(a, n, d) = parse(Float64, getarg(a, n, string(d)))

function main()
    args = ARGS
    modo = args[1]
    m = geti(args, "--m", 64); k = geti(args, "--k", 6); seed = geti(args, "--seed", 1)
    pasos = geti(args, "--pasos", 20000); out = getarg(args, "--out", "hv")
    facB = getf(args, "--facB", 1.5); T0 = getf(args, "--T0", 0.02); T1 = getf(args, "--T1", 0.0005)
    umbral = Float64(m)^0.44
    lo, hi = round(Int, 0.455 * (m - 1)), round(Int, 0.545 * (m - 1))
    buf = zeros(UInt64, m)
    # referencia gnp (5 seeds): B, hom, frac pesados, E[e]
    Bs = Float64[]; hs = Int[]; fr = Float64[]; Ees = Float64[]
    rref = Rng(UInt64(99))
    for s in 1:5
        g = gnp(m, 500 + s); reparar_grados!(g, lo, hi, Rng(UInt64(s)))
        push!(Bs, bspec_est(g)); push!(hs, hom(g))
        M = medir(g, m, k, umbral, 3000, rref, buf); push!(fr, M.frac); push!(Ees, M.Ee)
    end
    Bg = mean(Bs); hg = sort(hs)[3]
    @printf("gnp m=%d k=%d: B=%.2f hom_med=%d frac_pesados=%.5f E[e]=%.4f umbral e>=%.2f Markov=%.5f  m^-0.72=%.5f\n",
            m, k, Bg, hg, mean(fr), mean(Ees), umbral, mean(Ees) / umbral, Float64(m)^(-0.72))
    modo == "ref" && return
    restr = modo == "adv"
    adj = gnp(m, 1000 + seed); r = Rng(UInt64(seed) * 0x5151 + 9)
    reparar_grados!(adj, lo, hi, Rng(UInt64(seed) * 0x99 + 1))
    function cumple(a)
        ds = count_ones.(a)
        (minimum(ds) < lo || maximum(ds) > hi) && return false
        restr || return true
        max_acuerdo(a) > 0.91 && return false
        hom(a) > hg + 1 && return false
        bspec_est(a) > facB * Bg && return false
        true
    end
    # objetivo PANEL FIJO (legitimo aca: la pregunta es si ALGUN host en clase tiene pesados): maximizar la
    # energia de P k-conjuntos fijos, saturada en 2*umbral. Gradiente real, sin ruido de remuestreo.
    P = geti(args, "--panel", 20)
    rpan = Rng(UInt64(777) + UInt64(seed))
    panel = [rsample(rpan, m, k) for _ in 1:P]
    s0 = geti(args, "--s0", 0)
    function objpanel(a)
        t = 0.0
        if s0 > 0
            for S in panel; t += min(clase_mayor(a, S, m, buf), 2 * s0); end
        else
            for S in panel; t += min(energia(a, S, m, buf), 2 * umbral); end
        end
        t / P
    end
    function frac_clase(a, nS, r::Rng)
        c = 0; mx = 0
        for _ in 1:nS
            cm = clase_mayor(a, rsample(r, m, k), m, buf); mx = max(mx, cm); cm >= s0 && (c += 1)
        end
        (c / nS, mx)
    end
    if s0 > 0
        g = gnp(m, 501); reparar_grados!(g, lo, hi, Rng(UInt64(1)))
        fg, mg = frac_clase(g, 3000, Rng(UInt64(4242)))
        @printf("surrogate s0=%d: gnp frac(clase>=s0)=%.5f clase max=%d
", s0, fg, mg)
    end
    obj(M) = M.frac + 0.1 * M.Ee / umbral
    log = open(out * ".log", "w")
    println(log, "# modo=$modo m=$m k=$k seed=$seed pasos=$pasos facB=$facB umbral=$umbral Bg=$Bg hg=$hg")
    acept = 0; rech = 0; t0 = time()
    for paso in 1:pasos
        T = T0 * (T1 / T0)^((paso - 1) / max(pasos - 1, 1))
        a2 = copy(adj)
        u = rint(r, m)
        if runif(r) < 0.5
            v = rint(r, m); while v == u; v = rint(r, m); end
            flip!(a2, u, v)
        else   # mover arista u-v -> u-w (conserva deg u)
            nb = [x for x in 1:m if x != u && bitv(adj[u], x)]; nn = [x for x in 1:m if x != u && !bitv(adj[u], x)]
            if !isempty(nb) && !isempty(nn)
                flip!(a2, u, nb[rint(r, length(nb))]); flip!(a2, u, nn[rint(r, length(nn))])
            end
        end
        if !cumple(a2); rech += 1
        else
            d = objpanel(a2) - objpanel(adj)
            if d >= 0 || runif(r) < exp(d / T); adj = a2; acept += 1; end
        end
        if paso % 1000 == 0 || paso == pasos
            Mo = medir(adj, m, k, umbral, 3000, Rng(UInt64(4242)), buf)
            npan = s0 > 0 ? count(S -> clase_mayor(adj, S, m, buf) >= s0, panel) : count(S -> energia(adj, S, m, buf) >= umbral, panel); epan = objpanel(adj)
            if s0 > 0
                fc, mxc = frac_clase(adj, 3000, Rng(UInt64(4242)))
                @printf(log, "   [s0=%d] frac_oos(clase>=s0)=%.5f clase_max_oos=%d
", s0, fc, mxc)
            end
            B = bspec_est(adj); h = hom(adj); ma = max_acuerdo(adj)
            # (HV-5) confinamiento: clase mayor sobre los S pesados de la muestra
            @printf(log, "%d panel_pesados=%d/%d e_panel=%.3f frac_oos=%.5f E[e]=%.4f emax=%.2f Markov=%.5f | B=%.2f hom=%d acuerdo=%.3f acept=%d rech=%d | %.0f s\n",
                    paso, npan, P, epan, Mo.frac, Mo.Ee, Mo.emax, Mo.Ee / umbral, B, h, ma, acept, rech, time() - t0)
            flush(log)
            @printf("[%s] %d panel=%d/%d e_panel=%.3f frac_oos=%.5f E[e]=%.4f emax=%.2f | B=%.2f hom=%d acuerdo=%.3f\n", out, paso, npan, P, epan, Mo.frac, Mo.Ee, Mo.emax, B, h, ma)
            flush(stdout)
            escribir_host(out * "_final.txt", adj)
        end
    end
    close(log)
end
main()
