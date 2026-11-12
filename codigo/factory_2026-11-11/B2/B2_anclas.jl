# Frente B2. Extension por ANCLAS iterada.  Nucleo C = (w, Qt, tipo) con grados -1/2 (tipo -1, bajos) y +1/2 (tipo +1, altos).
# Ext_a(C): se agregan A- (masa a, bajo) y A+ (masa a, alto); el nucleo se reescala a masa 1-2a y Qt_nucleo *= (1+2a)/(1-2a);
#   Qt(A+, i) = 1 si i es bajo, 0 si alto;  Qt(A-, i) = 0 si bajo, -1 si alto;  Qt(A+,A+) = 1, Qt(A-,A-) = -1, Qt(A+,A-) = 0.
# Entonces col(A+) - col(A-) = 1 (certificado concentrado en las anclas) y todos los grados quedan en -1/2, +1/2 (s = 1).
# T4 = Ext_{1/10}(C0), C0 = dos mitades con Qt = diag(-1, 1).  Se mide rho*, el perfil chi_mu y kappa*.
# Uso: julia B2_anclas.jl a1 a2 ... (anclas de adentro hacia afuera)
include(joinpath(@__DIR__, "B2_lib.jl"))
function ext(w, Q, tipo, a)
    K = length(w); phi = (1 + 2a) / (1 - 2a)
    w2 = vcat(w .* (1 - 2a), [a, a]); t2 = vcat(tipo, [-1, 1])
    Q2 = zeros(K + 2, K + 2); Q2[1:K, 1:K] .= phi .* Q
    for i in 1:K
        Q2[K + 2, i] = Q2[i, K + 2] = tipo[i] == -1 ? 1.0 : 0.0
        Q2[K + 1, i] = Q2[i, K + 1] = tipo[i] == -1 ? 0.0 : -1.0
    end
    Q2[K + 1, K + 1] = -1.0; Q2[K + 2, K + 2] = 1.0
    w2, Q2, t2
end
function main()
    as = [parse(Float64, x) for x in ARGS]
    w = [0.5, 0.5]; Q = [-1.0 0.0; 0.0 1.0]; tipo = [-1, 1]
    for a in as; w, Q, tipo = ext(w, Q, tipo, a); end
    K = length(w); ws = WS(K); prep!(ws, w, K); s = spread(w, Q, K)
    @printf("anclas=%s K=%d s=%.6f wmax=%.4f rho*=%.8f\n", string(as), K, s, maximum(w), rho_star!(ws, w, Q, K, s))
    println(" w = ", round.(w, digits = 4))
    for mu in (0.5, 0.45, 0.4, 0.35, 0.3, 0.25, 0.2, 0.15, 0.1)
        ch = chi!(ws, w, Q, K, s, mu)
        @printf("  mu=%.2f chi=%.4f chi/mu=%.4f  kappa*(mu)=%.4f  a(mu)=%.4f\n", mu, ch, ch / mu, kappa_star!(ws, w, Q, K, s, mu),
            ch <= 0 ? 1.0 : ch >= mu ? 0.0 : 1 - log(1 / mu) / log(1 / ch))
    end
end
main()
