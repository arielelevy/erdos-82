# Techo del candidato (B,B,W) (auto-cluster t>1/2 + presupuesto 3I) contra el C_need
# CORREGIDO de la Rama C (sin el 3^l). 2026-08-15.
# Documento: pivotes_increment_2026-08-15.md §3.
#
# C_need(t) = [C_q - (c/2)*log2(1/t)]+   (correccion Rama C: BK-K.1 en capas malas)
# C_pivote(t) = 2 - (1+2delta)/K(1/2+t/2)
# C_3I(t)     = (3 - 2(1+2delta)/K)/2      [solo t > 1/2: auto-cluster]
# Cuenta pura (K(p) finos del blindaje). Reporta la banda cubierta/descubierta.
#
# Uso: julia techo_3i.jl

const KP_P = [0.500, 0.567, 0.600, 0.625, 0.700, 0.800, 0.815, 0.900, 1.000]
const KP_K = [0.5049, 0.5357, 0.5509, 0.5624, 0.5971, 0.6447, 0.6520, 0.6951, 0.7000]

function K_of(p)
    p >= 1.0 && return KP_K[end]
    i = searchsortedlast(KP_P, p)
    i == 0 && return KP_K[1]
    i >= length(KP_P) && return KP_K[end]
    f = (p - KP_P[i]) / (KP_P[i+1] - KP_P[i])
    KP_K[i] + f * (KP_K[i+1] - KP_K[i])
end

function corrida(c, delta; eps_slack = 0.02)
    Cq = c + eps_slack
    println("\n== c=$c delta=$delta Cq=$Cq (C_need CORREGIDO, sin 3^l) ==")
    println(" t      C_need   C_pivote  C_3I(t>1/2)  cubre")
    gap = String[]
    for t in 0.10:0.05:0.90
        K = K_of(0.5 + t / 2)
        cn = max(0.0, Cq - (c / 2) * log2(1 / t))
        cp = 2 - (1 + 2delta) / K
        # 3I: |B||B||W| = m^{3-2C}, hom >= K*(3-2C)/2 => C <= (3 - (1+2delta)/K)/2
        c3 = t > 0.5 ? (3 - (1 + 2delta) / K) / 2 : -Inf
        cstr = max(cp, c3)
        cubre = cn == 0.0 || cstr >= cn
        cubre || push!(gap, string(round(t, digits = 2)))
        println(" ", rpad(round(t, digits = 2), 7), rpad(round(cn, digits = 3), 9),
                rpad(round(cp, digits = 3), 10),
                rpad(c3 == -Inf ? "-" : string(round(c3, digits = 3)), 13),
                cubre ? "SI" : "NO <<<")
    end
    println(isempty(gap) ? " >>> CUBIERTO ENTERO" : " >>> descubierto: t in {$(join(gap, ", "))}")
end

function main()
    println("== TECHO-3I: auto-cluster + dos bolsillos vs C_need corregido ==")
    corrida(0.5202, 0.0202)
    corrida(0.5560, 0.0356)
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
