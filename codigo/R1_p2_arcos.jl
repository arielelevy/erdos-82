# (P-2): EL APORTE DE CADA ARCO, contado.
#
# El objeto es exacto, no un modelo ad hoc:
#     W(theta) := prod_{i<j} |cos(pi (th_i + th_j))|  =  |E_gnp[Phi(theta)]| / Phi(0)
# (la esperanza sobre el sorteo de gnp factoriza por aristas y da exactamente eso).
#
# LA PREGUNTA. El error de (P-2) es int_R |Phi| con R = complemento de los arcos excisados.
# Los arcos se indexan por w = cuantas coordenadas de theta estan LEJOS del nucleo. Si
#     Q(w) := aporte del arco w a int W        (particion exacta del toro)
# resulta que sum_{w>=1} Q(w) >> Q(0), entonces NINGUNA cota en valor absoluto sirve y
# (P-2) necesita CANCELACION ENTRE ARCOS. Si queda O(1), el presupuesto cierra arco por
# arco y (P-2) pasa a ser un problema de acotar cada arco — mucho mejor noticia.
#
# Q(w) = C(y,w) * (2rho)^{y-w} * (1-2rho)^w * E[W | arco w]      <- medida EXACTA del arco
# y sum_w Q(w) = int_{T^y} W dtheta exactamente (los arcos parten el toro).
#
# ⚠ El pico en 1/2 * 1 cae en el arco w = y (porque "nucleo" es cerca de 0 y todas sus
# coordenadas estan cerca de 1/2). Es el MISMO pico que el de 0: W(th + 1/2*1) = W(th)
# porque (th_i+1/2)+(th_j+1/2) = th_i+th_j+1. Por eso el termino principal es 2*Q(0) y el
# arco w=y se reporta aparte y NO se cuenta como error.
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (G-1) CONTROL DE VERDAD: 2*Q(0) tiene que reproducir p_eq (la probabilidad exacta de que
#        un y-conjunto sea regular, por CLT local) dentro de un factor ~2. Si la verdad no
#        pasa, la estratificacion esta mal y no se lee nada.
#  (G-2) VEREDICTO: R := sum_{1<=w<=y-1} Q(w) / (2 Q(0)) = error/principal en el modelo.
#        Si R CRECE exponencialmente en y ⟹ los arcos no se pueden acotar en valor
#        absoluto: (P-2) necesita cancelacion ENTRE arcos.
#        Si R queda O(1) o decae ⟹ el presupuesto cierra arco por arco.
#  (G-3) ROBUSTEZ: el veredicto no puede depender de rho. Se corre rho*sqrt(y) = 1, 2, 3.
#  (G-4) DONDE ESTA LA MASA: reportar el w que maximiza Q(w). Si es w=1 o 2, el problema es
#        de pocas coordenadas (clases de patron de orden bajo, Lemas 2-3). Si es w ~ y/2,
#        es un problema global y los lemas de clases no alcanzan.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random

"""log W(theta) = sum_{i<j} log|cos(pi(th_i+th_j))|."""
function logW(th::Vector{Float64})
    y = length(th)
    s = 0.0
    @inbounds for i in 1:y, j in (i+1):y
        c = abs(cospi(th[i] + th[j]))
        s += c < 1e-300 ? -700.0 : log(c)
    end
    s
end

"""E[W | arco w] por MC, con las y-w coordenadas del nucleo en [-rho,rho] y las w
   restantes uniformes FUERA del nucleo."""
function EW_arco(y::Int, w::Int, rho::Float64, muestras::Int, rng)
    th = zeros(Float64, y)
    ls = Vector{Float64}(undef, muestras)
    for k in 1:muestras
        for i in 1:(y-w)
            th[i] = (2rand(rng) - 1) * rho          # nucleo: cerca de 0
        end
        for i in (y-w+1):y
            th[i] = rho + rand(rng) * (1 - 2rho)    # fuera del nucleo
        end
        ls[k] = logW(th)
    end
    # logsumexp: sin underflow, que a y grande es obligatorio
    lmax = maximum(ls)
    lmax == -Inf && return (-Inf, -Inf)
    s = 0.0
    for l in ls
        s += exp(l - lmax)
    end
    (lmax + log(s / muestras), lmax)   # log E[W | arco]
end

"""p_eq exacta del CLT local: P(el vector de grados es constante)."""
function p_eq(y::Int)
    b = [binomial(y - 1, d) / 2.0^(y - 1) for d in 0:(y-1)]
    2 * sum(b[d+1]^y for d in 0:(y-1) if iseven(y * d))
end

function corrida(y::Int, cfac::Float64, muestras::Int, rng)
    rho = min(cfac / sqrt(y), 0.35)
    logQ = fill(-Inf, y + 1)
    for w in 0:y
        (lew, _) = EW_arco(y, w, rho, muestras, rng)
        lew == -Inf && continue
        logQ[w+1] = lbinom(y, w) + (y - w) * log(2rho) + w * log(1 - 2rho) + lew
    end
    (rho, logQ)
end

lbinom(n, k) = log(Float64(binomial(big(n), big(k))))

"""logsumexp, para sumar aportes de arcos que difieren en cientos de ordenes."""
function lse(v)
    mx = maximum(v)
    mx == -Inf && return -Inf
    mx + log(sum(exp(x - mx) for x in v))
end

function main()
    ys = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [6, 8, 10, 14, 20, 30, 40]
    muestras = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 20_000
    println("(P-2) — el aporte de cada ARCO al int W, con W = |E_gnp[Phi]|/Phi(0)\n")
    @printf(" %3s %5s %7s %12s %12s %10s %10s %6s %9s\n",
            "y", "rho*√y", "rho", "2*Q(0)", "p_eq", "sum_err", "R", "argmax", "Q(1)/Q(0)")
    for y in ys
        for cfac in (1.0, 2.0, 3.0)
            rng = MersenneTwister(hash((y, cfac)) % 1000000)
            (rho, logQ) = corrida(y, cfac, muestras, rng)
            lp = logQ[1] + log(2)                      # log del principal 2Q(0)
            lerr = lse([logQ[w+1] for w in 1:(y-1)])   # log del error total
            pe = p_eq(y)
            am = argmax([logQ[w+1] for w in 1:(y-1)])
            @printf(" %3d %5.1f %7.4f %12.3e %12.3e %10.3e %10.2e %6d %9.2e\n",
                    y, cfac, rho, exp(lp), pe, exp(lerr), exp(lerr - lp), am,
                    exp(logQ[2] - logQ[1]))
            flush(stdout)
        end
        println()
    end
    println("(G-1) 2*Q(0) contra p_eq: tienen que coincidir dentro de ~2x")
    println("(G-2) R = error/principal en el modelo. Crece exp. en y ⟹ hace falta CANCELACION")
    println("(G-4) argmax = el arco que aporta mas (w=1,2 ⟹ clases de patron de orden bajo)")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
