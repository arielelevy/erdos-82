# Frente C, factory 2026-11-11 (claude, sin gate).
# Recurrencias ESCALARES del presupuesto de la reduccion con potencial (INFORME §3-§5).
# Solo aritmetica: un adversario escalar elige, paso a paso, halving o descenso, respetando
#   - monotonia de F y el piso de Ramsey  F >= c0*log2|H|  (c0 = 1/2 en log2),
#   - F(G0) <= K log2 n, descenso: F -> F/lam0, |H| -> |H|/p,
#   - halving: |H| -> rho|H|, spr -> spr/2 (theta = 1/2), rho = (1+eps)/2.
# El adversario GANA si alcanza x = log|H|/log n <= K/L (ahi salir de clase no contradice nada);
# PIERDE si llega a spread <= 1 con x > K/L (lo mata Q); mientras x > K/L esta en clase gratis.
# Modos del descenso:  :ctrl  spr -> sigma*spr ;  :libre  spr -> |G| (reinicio total).
# No verifica disponibilidad en grafos: solo que las cotas de los teoremas U/A/B son las del esquema.
# Todas las unidades en log2. Uso: julia C_presupuesto.jl   (segundos)

const C0 = 0.5   # Ramsey: F >= (1/2) log2 m

struct Par
    u::Float64      # log2 n
    K::Float64
    L::Float64
    eps::Float64
    p::Float64
    lam0::Float64
    sigma::Float64
    modo::Symbol
end

a_de(eps) = log2(1 + eps)

# Busqueda exhaustiva (pila explicita + memo) sobre TODAS las estrategias del adversario.
# Devuelve (min x alcanzado en un estado final, max #descensos usados en algun camino).
function peor(P::Par)
    a = a_de(P.eps)
    best = Inf
    dmax = 0
    vis = Set{NTuple{3,Int}}()
    pila = Tuple{Float64,Float64,Int}[(P.u, P.u, 0)]
    while !isempty(pila)
        lm, ls, d = pop!(pila)
        clave = (round(Int, lm * 1e6), round(Int, ls * 1e6), d)
        if clave in vis
            continue
        end
        push!(vis, clave)
        x = lm / P.u
        if x <= P.K / P.L || ls <= 0.0
            best = min(best, x)
            dmax = max(dmax, d)
            continue
        end
        push!(pila, (lm - (1 - a), ls - 1.0, d))
        lm2 = lm - log2(P.p)
        if lm2 > 0 && P.K * P.u / P.lam0^(d + 1) >= C0 * lm2
            ls2 = P.modo == :ctrl ? ls + log2(P.sigma) : lm2   # :ctrl sin tope spr<=|G|: favorece al adversario
            push!(pila, (lm2, ls2, d + 1))
        end
    end
    return best, dmax
end

# Adversario voraz (descender lo mas tarde posible en cada fase), para u enorme.
function voraz(P::Par)
    lm = P.u; ls = P.u; d = 0
    a = a_de(P.eps)
    while true
        if lm / P.u <= P.K / P.L
            return lm / P.u, d, :gana
        end
        if ls <= 0
            return lm / P.u, d, :pierde
        end
        lm2 = lm - log2(P.p)
        puede = lm2 > 0 && P.K * P.u / P.lam0^(d + 1) >= C0 * lm2
        if ls <= 1.0 && puede
            lm = lm2; d += 1
            ls = P.modo == :ctrl ? ls + log2(P.sigma) : lm
        else
            # saltar de a muchos halvings cuando ls es grande (misma aritmetica, menos iteraciones)
            k = ls > 2.0 ? floor(ls - 1.0) : 1.0
            lm -= k * (1 - a); ls -= k
        end
    end
end

function tabla_ctrl()
    println("== Teorema A (spread controlado): min x del adversario (exhaustivo) vs cota a - (D*c + 1-a)/u ==")
    println("   D = floor(log(2K/(c0 a))/log lam0), c = log2 p + (1-a) log2 sigma, umbral u0 = 2(D+1)c/a")
    println("u | K L eps p lam0 sigma | a | D u0 | x_min d_usados | cota | K/L | lectura")
    viol = 0
    for (K, L, eps, p, lam0, sigma) in ((2.0, 40.0, 0.25, 4.0, 2.0, 1.0),
                                         (2.0, 40.0, 0.25, 16.0, 2.0, 4.0),
                                         (2.0, 200.0, 0.05, 8.0, 1.5, 2.0),
                                         (1.0, 400.0, 0.02, 64.0, 3.0, 1.0),
                                         (5.0, 3000.0, 0.01, 32.0, 1.5, 2.0))
        a = a_de(eps)
        D = floor(Int, log(2K / (C0 * a)) / log(lam0))
        c = log2(p) + (1 - a) * log2(sigma)
        u0 = 2 * (D + 1) * c / a
        for u in (40.0, 0.5 * u0, 1.01 * u0, 4 * u0, 10 * u0)
            P = Par(u, K, L, eps, p, lam0, sigma, :ctrl)
            x, d = peor(P)
            cota = a - (D * c + (1 - a)) / u
            lect = u <= u0 ? "bajo umbral (el teorema no afirma nada)" :
                   (x > K / L ? "adversario PIERDE" : "sobre umbral pero L*a<=K o cota<=K/L")
            if u > u0 && (x < cota - 1e-9 || d > D)
                viol += 1
                lect *= "  **VIOLA**"
            end
            println("$(round(u, digits=1)) | $K $L $eps $p $lam0 $sigma | $(round(a, digits=5)) | $D $(round(u0, digits=1)) | ",
                "$(round(x, digits=5)) $d | $(round(cota, digits=5)) | $(round(K/L, digits=5)) | $lect")
        end
    end
    println("violaciones sobre umbral: ", viol)
end

function tabla_libre()
    println("== Spread libre (reinicio total en el descenso), exhaustivo a u chico ==")
    println("u | K L eps lam0 p | a lam0*a | x_min d | voraz x d | K/L | veredicto")
    for u in (30.0, 60.0, 120.0)
        for (K, L, eps, lam0, p) in ((2.0, 40.0, 0.25, 2.0, 2.0),
                                       (2.0, 4000.0, 0.25, 2.0, 2.0),
                                       (2.0, 40.0, 0.25, 4.0, 2.0),
                                       (2.0, 4000.0, 0.25, 4.0, 2.0),
                                       (2.0, 4000.0, 0.5, 4.0, 2.0))
            P = Par(u, K, L, eps, p, lam0, 1.0, :libre)
            a = a_de(eps)
            x, d = peor(P)
            xv, dv, _ = voraz(P)
            ver = x > K / L ? "adversario PIERDE" : "adversario GANA"
            println("$u | $K $L $eps $lam0 $p | $(round(a, digits=3)) $(round(lam0*a, digits=3)) | $(round(x, digits=5)) $d | ",
                "$(round(xv, digits=5)) $dv | $(round(K/L, digits=5)) | $ver")
        end
    end
    println("-- voraz a u grande: con lam0*a < 1 el adversario gana para todo L al crecer u; con lam0*a > 1 el numero de descensos queda acotado --")
    println("u | K L eps lam0 | lam0*a D_B | x_final d resultado | a^(d+1)")
    for (K, L, eps, lam0) in ((2.0, 1e3, 0.25, 2.0), (2.0, 1e9, 0.25, 2.0), (2.0, 1e9, 0.25, 3.0),
                               (2.0, 1e3, 0.25, 4.0), (2.0, 1e9, 0.25, 4.0), (2.0, 1e9, 0.5, 2.0), (2.0, 1e3, 0.5, 4.0))
        a = a_de(eps)
        DB = lam0 * a > 1 ? string(floor(Int, log(2K / C0) / log(lam0 * a))) : "--"
        for u in (1e3, 1e6, 1e9, 1e12)
            P = Par(u, K, L, eps, 2.0, lam0, 1.0, :libre)
            x, d, res = voraz(P)
            println("$u | $K $L $eps $lam0 | $(round(lam0*a, digits=3)) $DB | $(round(x, sigdigits=4)) $d $res | $(round(a^(d+1), sigdigits=4))")
        end
    end
end

function tabla_condicionB()
    println("== Condicion del Teorema B: L * a^(D_B+1) > K, D_B = floor(log(2K/c0)/log(lam0*a)) ==")
    println("K eps lam0 | a lam0*a D_B | L minimo = K/a^(D_B+1)")
    for K in (1.0, 10.0, 100.0)
        for (eps, lam0) in ((0.25, 2.0), (0.25, 4.0), (0.5, 2.0), (0.5, 4.0), (1 / 6, 8.0), (0.05, 30.0))
            a = a_de(eps)
            if lam0 * a <= 1
                println("$K $(round(eps, digits=3)) $lam0 | $(round(a, digits=3)) $(round(lam0*a, digits=3)) -- | no aplica (lam0*a <= 1)")
            else
                D = floor(Int, log(2K / C0) / log(lam0 * a))
                println("$K $(round(eps, digits=3)) $lam0 | $(round(a, digits=3)) $(round(lam0*a, digits=3)) $D | $(round(K / a^(D+1), sigdigits=4))")
            end
        end
    end
end

function tabla_tau()
    println("== Crecimiento polinomial del spread en el descenso: spr(G) <= |H|^tau * spr(H) ==")
    println("exponente garantizado a' = a - D*(1-a)*tau ; hace falta L*a' > K")
    println("eps tau D | a a'")
    for (eps, tau, D) in ((0.25, 0.01, 3), (0.25, 0.05, 3), (0.25, 0.2, 3), (0.05, 0.01, 6), (0.05, 0.02, 6))
        a = a_de(eps)
        println("$eps $tau $D | $(round(a, digits=4)) $(round(a - D*(1-a)*tau, digits=4))")
    end
end

function main()
    tabla_ctrl()
    tabla_libre()
    tabla_condicionB()
    tabla_tau()
end

main()
