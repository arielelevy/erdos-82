# Techo de la dicotomia (H-bar-final): C_need(t) de H-cola vs C_str(t) de la rama
# estructural (pivote / parche), con los K(p) verificados del blindaje. 2026-08-15.
# Documento: DIC_techo_2026-08-15.md.
#
# CRITERIO PREFIJADO (TECHO-DIC): la dicotomia cierra sii
#   max(C_pivote(t), C_parche(t)) >= C_need(t)  para todo t en (t*, 1-2eps0].
# Si no cierra, el resultado es la banda del gap (t's y C's descubiertos).
#
# C_need(t): fraccion de j-sets con bias > t que H-cola tolera SIN hipotesis:
#   contribucion capa t: frac * min(1,(3t))^l * amplificacion <= m^{-Cout-2rgam}
#   con l = y/2 = (c/2)log2 m  =>  C_need(t) = max(0, Cq - (c/2)*log2(1/(3t)))
#   con Cq = c + eps_slack (el tope de la union m^c mas margenes).
# C_str: la falla da pivote con m^{1-C} companeros alineados (bias t) =>
#   candidato (B,W), |W| >= (t/2)m, densidad >= 1/2+t/2 (o complemento):
#   pivote: producto m^{2-C}      => hom >= K(p)*(2-C)/2 * log2 m
#   parche: producto m^{2-C/2}    => hom >= K(p)*(2-C/2)/2 * log2 m  (solo caso denso)
#   cierra si hom-exponente > 1/2 + delta.
# K(p): tabla fina verificada (GNNW_lema11_blindaje §4C) + techo verdadero en p=1
#   (extremo completo: 2*0.5193, ver estado "K(1)=0.70 por nuestra region vs 1.0").
#
# Uso: julia dic_techo.jl

const KP_P = [0.500, 0.567, 0.600, 0.625, 0.700, 0.800, 0.815, 0.900, 1.000]
const KP_K = [0.5049, 0.5357, 0.5509, 0.5624, 0.5971, 0.6447, 0.6520, 0.6951, 0.7000]
const K_TRUE1 = 2 * 0.51929   # techo verdadero en p=1 (dos mitades completas)

function K_of(p; techo_verdadero::Bool = false)
    p >= 1.0 && return techo_verdadero ? K_TRUE1 : KP_K[end]
    i = searchsortedlast(KP_P, p)
    i == 0 && return KP_K[1]
    i >= length(KP_P) && return KP_K[end]
    f = (p - KP_P[i]) / (KP_P[i+1] - KP_P[i])
    k = KP_K[i] + f * (KP_K[i+1] - KP_K[i])
    if techo_verdadero && p > 0.9
        # interpolar hacia el techo verdadero en p=1
        f2 = (p - 0.9) / 0.1
        k = max(k, KP_K[8] + f2 * (K_TRUE1 - KP_K[8]))
    end
    k
end

function corrida(c::Float64, delta::Float64; eps_slack = 0.02, eps0 = 0.05,
                 techo_verdadero = false)
    Cq = c + eps_slack
    println("\n== c=$c delta=$delta Cq=$Cq  (K en p=1: ",
            techo_verdadero ? "techo verdadero $K_TRUE1" : "region 0.70", ") ==")
    println(" t      p=.5+t/2  K(p)    C_need   C_pivote  C_parche  cubre")
    gap_lo = Inf; gap_hi = -Inf
    for t in 0.05:0.05:(1 - 2eps0)
        p = 0.5 + t / 2
        K = K_of(p; techo_verdadero)
        cn = max(0.0, Cq - (c / 2) * log2(1 / min(3t, 1.0)))
        # pivote: K*(2-C)/2 > 1/2+delta  =>  C < 2 - (1+2delta)/K
        cp = 2 - (1 + 2delta) / K
        # parche: K*(2-C/2)/2 > 1/2+delta => C < 4 - 2(1+2delta)/K
        cpa = 4 - 2 * (1 + 2delta) / K
        cstr = max(cp, cpa)
        cubre = cstr >= cn
        if !cubre
            gap_lo = min(gap_lo, t); gap_hi = max(gap_hi, t)
        end
        println(" ", rpad(round(t, digits = 2), 7), rpad(round(p, digits = 3), 10),
                rpad(round(K, digits = 4), 8), rpad(round(cn, digits = 3), 9),
                rpad(round(cp, digits = 3), 10), rpad(round(cpa, digits = 3), 10),
                cubre ? "SI" : "NO  <<< GAP")
    end
    if gap_lo <= gap_hi
        println(" >>> NO CIERRA: gap en t = [$gap_lo, $gap_hi]")
    else
        println(" >>> CIERRA en toda la banda")
    end
    # el caso SPREAD (sin parche): pivote solo, con la masa m^{2-C} repartida:
    # estrella media m^{1-C}, producto m^{2-C} igual; el parche NO esta disponible.
    println(" spread (solo pivote): hom_max/log2m = K_max*(2-Cq)/2 = ",
            round(K_of(1.0; techo_verdadero) * (2 - Cq) / 2, digits = 4),
            "  vs  1/2+delta = ", 0.5 + delta,
            K_of(1.0; techo_verdadero) * (2 - Cq) / 2 >= 0.5 + delta ? "  CIERRA" : "  NO CIERRA")
end

function main()
    println("== TECHO-DIC: C_str(t) vs C_need(t) ==")
    for tv in (false, true)
        corrida(0.5202, 0.0202; techo_verdadero = tv)
        corrida(0.5560, 0.0356; techo_verdadero = tv)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
