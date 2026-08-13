# delta*(gamma) — la palanca que el repo autorizo y nunca barrio. 2026-08-13.
#
# Hcola_layercake §3 dice textual: "gamma -> 0, r = 2: C > c + 4gamma -> c
# (w3 = O(c/gamma) crece)". Y perfil_capas §5 lo repite: "gamma arbitrariamente chico
# pagando w3 = O(c/gamma) constante". Pero delta* SOLO se evaluo en gamma = 0.02/0.01/0.005.
#
# CONTROL: gamma = 0.01 debe dar 0.02489 y gamma = 0.005 debe dar 0.03024 (publicados).
#
# Ojo con la confusion de simbolos: en el min de layercake §2(v),
#   delta = min(2*gamma_0, 1/2, C-c-1/2, w3/16-c, 3/2-c)
# el gamma_0 = c*kappa/4 es el GAP DE GEMELOS (sale de eps_0), NO la gamma de la torta.
# Al bajar gamma: 2*gamma_0 no se mueve, C-c-4gamma se RELAJA y w3/16-c MEJORA.

include(joinpath(@__DIR__, "conjunta.jl"))

Hbin(s) = (s <= 0 || s >= 1) ? 0.0 : -s*log2(s) - (1-s)*log2(1-s)
cake(s, t, c, g) = c*(Hbin(s) - max(s, 1-s)*log2(1/t)) + 4g

function cubre(delta, g, kc, ns, nt)
    c = 0.5 + delta
    for i in 1:(ns-1)
        s = i/ns
        for j in 1:(nt-1)
            t = j/nt
            cc = cake(s, t, c, g)
            cc <= 0 && continue
            C_boost(t, delta, kc) < cc && return false
        end
    end
    true
end

function dstar(g, kc, ns, nt)
    lo, hi = 0.0, 0.40
    cubre(lo, g, kc, ns, nt) || return 0.0
    for _ in 1:40
        mid = (lo+hi)/2
        cubre(mid, g, kc, ns, nt) ? (lo = mid) : (hi = mid)
    end
    lo
end

function peor(d, g, kc, ns, nt)
    best = 1e9; arg = (0.0, 0.0); c = 0.5+d
    for i in 1:(ns-1)
        s = i/ns
        for j in 1:(nt-1)
            t = j/nt; cc = cake(s, t, c, g)
            cc <= 0 && continue
            v = C_boost(t, d, kc) - cc
            v < best && (best = v; arg = (s, t))
        end
    end
    arg
end

function main()
    kc = KCache()
    println("CONTROL de grilla (publicados: g=0.01 -> 0.02489, g=0.005 -> 0.03024)")
    for (ns, nt) in ((400, 2000), (800, 4000))
        a = dstar(0.01, kc, ns, nt); b = dstar(0.005, kc, ns, nt)
        println("  ns=$ns nt=$nt :  $(round(a, digits=6))   $(round(b, digits=6))")
    end
    println()
    println("  gamma      delta*      binding (s,t)        p        w3 ~ c/gamma")
    for g in (0.02, 0.01, 0.005, 0.002, 0.001, 0.0005, 0.0002, 0.0001, 0.0)
        d = dstar(g, kc, 800, 4000)
        s, t = peor(d, g, kc, 800, 4000)
        w3 = g > 0 ? string(round(Int, (0.5+d)/g)) : "inf"
        println("  $(rpad(g,9)) $(rpad(round(d,digits=6),11)) s=$(round(s,digits=3)) t=$(round(t,digits=4))   $(round(0.5+t/2,digits=4))    $w3")
        flush(stdout)
    end
end
main()
