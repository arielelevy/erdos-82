# (P-2): los arcos son COLAS GAUSSIANAS — la forma analitica, y su test.
#
# La corrida cruda (R1_p2_arcos.jl) dio dos cosas: el arco dominante es w = 1, y el split
# depende de rho. Lo segundo dice que "el aporte del arco" no es un numero intrinseco: es
# una COLA, y depende de cuanto se excise. La forma analitica sale de la aproximacion
# cuadratica, que es exacta donde W no es despreciable:
#
#   log W = sum_{i<j} log|cos(pi(th_i+th_j))| ~ -(pi^2/2) sum_{i<j}(th_i+th_j)^2
#                                             = -(pi^2/2)[(y-2)|th|^2 + (sum th)^2]
#   ⟹ el pico es una gaussiana de desvio  sigma = 1/(pi sqrt(y-2))  por coordenada.
#
# Excisando el nucleo |th_i| <= rho = k*sigma (o sea k desvios), el arco w = 1 aporta
#
#   Q(1)/Q(0) ~ C(y,1) * T(rho,y-1) * sqrt(pi y/2)  ~  y * erfc(k/sqrt 2) = y * P(|N|>k)
#
# y en general  Q(w)/Q(0) ~ C(y,w) * P(|N|>k)^w ~ (y P(|N|>k))^w / w!  — o sea una cola de
# POISSON con parametro lambda = y*P(|N|>k). Entonces
#
#   sum_{w>=1} Q(w) / Q(0) ~ exp(lambda) - 1,   y basta k = sqrt(2 log y) para lambda = O(1/y).
#
# ⟹ SI ESTO VALE, la jerarquia de arcos NO es la obstruccion: se mata subiendo el radio de
# excision en un factor log. Lo que quedaria como obstruccion es la parte de FLUCTUACION
# (|Phi| - |E Phi|), que es el piso de sqrt(C(m,y)) y el techo y <~ 1,3 sqrt m.
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (H-1) CONTROL DE VERDAD, el que fallo antes: 2*Q(0) tiene que reproducir p_eq dentro de
#        un factor 2 y MEJORAR al subir k (mas nucleo = mas del pico). Con muestreo uniforme
#        esto fallaba (2Q(0) daba 1e-54 contra p_eq 2,5e-25 a y=30); con muestreo por
#        IMPORTANCIA gaussiano tiene que pasar. Si no pasa, no se lee nada.
#  (H-2) VEREDICTO: Q(1)/Q(0) medido contra y*P(|N|>k) predicho. Acuerdo dentro de 2x en
#        todo el rango ⟹ la forma de cola esta confirmada y la conclusion de arriba vale.
#  (H-3) POISSON: Q(2)/Q(0) ~ (Q(1)/Q(0))^2/2. Es el test que distingue "cola de Poisson"
#        (arcos casi independientes) de "algo peor".
#  (H-4) LO QUE NO SE TESTEA: esto es el MODELO W = |E_gnp[Phi]|/Phi(0), o sea la parte
#        COHERENTE. La fluctuacion por-instancia es otra cosa y no entra acá.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random

function logW(th::Vector{Float64})
    y = length(th)
    s = 0.0
    @inbounds for i in 1:y, j in (i+1):y
        c = abs(cospi(th[i] + th[j]))
        s += c < 1e-300 ? -700.0 : log(c)
    end
    s
end

function p_eq(y::Int)
    b = [Float64(binomial(big(y - 1), big(d))) / 2.0^(y - 1) for d in 0:(y-1)]
    2 * sum(b[d+1]^y for d in 0:(y-1) if iseven(y * d))
end

"""P(|N(0,1)| < k) y P(k < |N(0,1)| < K), por MC fijo (no hay SpecialFunctions)."""
function masas_normales(k::Float64, K::Float64, n::Int, rng)
    dentro = 0; fuera = 0
    for _ in 1:n
        z = abs(randn(rng))
        z < k ? (dentro += 1) : (z < K && (fuera += 1))
    end
    (dentro / n, fuera / n)
end

"""log Q(w) por muestreo de IMPORTANCIA: nucleo ~ N(0,sig_c) truncada a |th|<rho,
   coordenada libre ~ N(0,sig_f) truncada a rho<|t|<0,5."""
function logQ_arco(y::Int, w::Int, k::Float64, muestras::Int, rng, Ac, Af)
    sig_c = 1 / (π * sqrt(max(y - 2, 1)))
    sig_f = 1 / (π * sqrt(max(y - w - 1, 1)))
    rho = k * sig_c
    rho >= 0.5 && return -Inf
    th = zeros(Float64, y)
    ls = Float64[]
    for _ in 1:muestras
        ok = true
        # nucleo (y-w coordenadas)
        for i in 1:(y-w)
            local z
            for _try in 1:200
                z = sig_c * randn(rng)
                abs(z) < rho && break
                z = NaN
            end
            isnan(z) && (ok = false; break)
            th[i] = z
        end
        ok || continue
        # libres (w coordenadas)
        for i in (y-w+1):y
            local z
            for _try in 1:400000
                z = sig_f * randn(rng)
                (rho < abs(z) < 0.5) && break
                z = NaN
            end
            isnan(z) && (ok = false; break)
            th[i] = z
        end
        ok || continue
        # peso = W / densidad de propuesta  (en logs)
        lp = 0.0
        for i in 1:(y-w)
            lp += -0.5 * (th[i] / sig_c)^2 - log(sig_c * sqrt(2π)) - log(Ac)
        end
        for i in (y-w+1):y
            lp += -0.5 * (th[i] / sig_f)^2 - log(sig_f * sqrt(2π)) - log(Af)
        end
        push!(ls, logW(th) - lp)
    end
    isempty(ls) && return -Inf
    mx = maximum(ls)
    mx + log(sum(exp(l - mx) for l in ls) / length(ls)) + lbinom(y, w)
end

lbinom(n, k) = log(Float64(binomial(big(n), big(k))))

function main()
    ys = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [10, 20, 30, 50, 80, 120]
    muestras = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 20_000
    rng = MersenneTwister(20260817)
    println("(P-2) — los arcos como COLAS gaussianas: medido contra la forma analitica\n")
    @printf(" %4s %4s %8s %11s %11s %7s %11s %11s %7s %10s\n",
            "y", "k", "rho", "2*Q(0)", "p_eq", "razon",
            "Q1/Q0 med", "y*P(|N|>k)", "med/pre", "Q2/Q0 vs")
    for y in ys
        sig_c = 1 / (π * sqrt(y - 2))
        for k in (2.0, 3.0, 4.0)
            rho = k * sig_c
            rho >= 0.5 && continue
            (Ac, Af) = masas_normales(k, 0.5 / sig_c, 4_000_000, rng)
            Af <= 0 && continue
            l0 = logQ_arco(y, 0, k, muestras, rng, Ac, 1.0)
            l1 = logQ_arco(y, 1, k, muestras, rng, Ac, Af)
            l2 = logQ_arco(y, 2, k, muestras, rng, Ac, Af)
            pe = p_eq(y)
            pred = y * (1 - Ac)
            r10 = exp(l1 - l0)
            r20 = exp(l2 - l0)
            @printf(" %4d %4.1f %8.4f %11.3e %11.3e %7.2f %11.3e %11.3e %7.2f %10.2e\n",
                    y, k, rho, 2exp(l0), pe, 2exp(l0) / pe, r10, pred,
                    pred > 0 ? r10 / pred : NaN, r20 / (r10^2 / 2))
            flush(stdout)
        end
        println()
    end
    println("(H-1) razon = 2Q(0)/p_eq ~ 1 y mejorando con k")
    println("(H-2) med/pre ~ 1 confirma Q(1)/Q(0) = y*P(|N|>k), o sea COLA")
    println("(H-3) ultima columna ~ 1 confirma la estructura de POISSON en w")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
