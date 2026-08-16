# DFT de la transferencia para w = 2 (PAR).  Paso 3 del PLAN_T2_incondicional.
#
# De TD-F' especializado (verificado en exacto_w2.jl, control w=1 digito por digito):
#   w PAR:  signo = (-1)^{sum_{i in J0} deg(i)}   y   bit de eta = (t1*pa + t2*pb) mod 2
#   => NO hay twist individual sobre los k-w vertices del resto (el 'a' no entra en J'),
#      y cada vertice MARCADO lleva el factor (-1)^{deg}.
#
# En la transferencia:  fN = fD para el resto  y  el numerador se distingue solo por
# v1N^w en vez de v1D^w.
#
# CONTROL OBLIGATORIO antes de leer nada a k grande: reproducir la tabla exacta
#   k=3 -> 0.116279 ; k=4 -> 0.021459 ; k=5 -> 0.000348 ; k=6 -> 0.003189   (tau=0)

function nivel_k_dft_w(k::Int, w::Int)
    b = [Float64(binomial(big(k - 1), big(d))) / Float64(big(2)^(k - 1)) for d in 0:(k-1)]
    est = [(a, bb, lo) for a in 0:1, bb in 0:1, lo in (true, false)][:]
    ne = length(est)
    n1 = k + 1
    wu = [exp(2im * pi * j / n1) for j in 0:(n1-1)]
    NUM = 0.0; DEN = 0.0
    par = iseven(w)
    for pa in 0:1, pb in 0:1
        # (-1)^{w*pa}
        sg_tau0 = (w * pa) % 2 == 1 ? -1.0 : 1.0
        for q in 0:(2k)
            alpha = q - pa; beta = q - pb; L = q + 1 - pa - pb
            (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
            degof = [q + (lo ? 0 : 1) - a - bb for (a, bb, lo) in est]
            ok_e = [0 <= degof[j] <= k - 1 for j in 1:ne]
            accN = 0.0 + 0.0im; accD = 0.0 + 0.0im
            for iu in 1:n1, iv in 1:n1, it in 1:n1, iz in 1:2
                u = wu[iu]; v = wu[iv]; t = wu[it]; z = iz == 1 ? 1.0 : -1.0
                fD = 0.0 + 0.0im; fN = 0.0 + 0.0im
                @inbounds for j in 1:ne
                    ok_e[j] || continue
                    (aj, bj, lj) = est[j]
                    d = degof[j]
                    mono = b[d+1] * (aj == 1 ? u : 1.0) * (bj == 1 ? v : 1.0) *
                           (lj ? t : 1.0) * (isodd(d) ? z : 1.0)
                    fD += mono
                    # w PAR: el 'a' NO entra en J' => sin twist en el resto
                    fN += par ? mono : (aj == 1 ? -mono : mono)
                end
                pD = fD == 0 ? 0.0im : exp((k - w) * log(fD))
                pN = fN == 0 ? 0.0im : exp((k - w) * log(fN))
                # los w vertices MARCADOS: cada uno con el twist (-1)^{deg}
                v1D = 0.0 + 0.0im; v1N = 0.0 + 0.0im
                @inbounds for j1 in 1:ne
                    ok_e[j1] || continue
                    (a1, b1, l1) = est[j1]
                    d1 = degof[j1]
                    mono = b[d1+1] * (a1 == 1 ? u : 1.0) * (b1 == 1 ? v : 1.0) *
                           (l1 ? t : 1.0) * (isodd(d1) ? z : 1.0)
                    v1D += mono
                    v1N += (isodd(d1) ? -mono : mono)
                end
                mD = v1D == 0 ? 0.0im : exp(w * log(v1D))
                mN = v1N == 0 ? 0.0im : exp(w * log(v1N))
                fase = conj(wu[mod(alpha * (iu - 1), n1)+1] * wu[mod(beta * (iv - 1), n1)+1] *
                            wu[mod(L * (it - 1), n1)+1])
                accD += fase * pD * mD
                accN += fase * pN * mN
            end
            M = Float64(n1)^3 * 2.0
            NUM += sg_tau0 * real(accN) / M * 2.0
            DEN += real(accD) / M * 2.0
        end
    end
    (abs(NUM), DEN)
end

const EXACTO_W2 = Dict(3 => 0.116279, 4 => 0.021459, 5 => 0.000348, 6 => 0.003189)

function main()
    println("== CONTROL: DFT de w=2 contra la enumeracion EXACTA (tau=0) ==")
    ok = true
    for k in 3:6
        n, d = nivel_k_dft_w(k, 2)
        r = d != 0 ? n / d : NaN
        e = EXACTO_W2[k]
        er = abs(r - e) / max(e, 1e-12)
        bien = er < 1e-4
        ok &= bien
        println(" k=", k, "  dft=", rpad(round(r, digits=7), 11),
                " exacto=", rpad(e, 11), " err.rel=", rpad(round(er, digits=6), 10),
                bien ? "  OK" : "  !! NO COINCIDE")
        flush(stdout)
    end
    println(ok ? "\n== CONTROL OK: la DFT de w=2 reproduce el exacto ==" :
                 "\n== CONTROL FALLA: NO leer los k grandes ==")
    if !ok
        println("   (la implementacion o la especializacion estan mal; parar aca)")
        return
    end
    println("\n== w = 2 a k grande — la medicion que decide ==")
    println(" vara de T1 = 0.90995")
    for k in (8, 12, 16, 24, 32, 48, 60, 80)
        t0 = time()
        n, d = nivel_k_dft_w(k, 2)
        r = d != 0 ? n / d : NaN
        tasa = r > 0 ? r^(1 / (k - 2)) : 0.0
        println(" k=", rpad(k, 3), " ratio=", rpad(round(r, digits=8), 12),
                " tasa=", rpad(round(tasa, digits=4), 8),
                tasa <= 0.90995 ? " <= vara" : " !! EXCEDE",
                "   (", round(time() - t0, digits=1), " s)")
        flush(stdout)
    end
end

main()
