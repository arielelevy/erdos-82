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

function nivel_k_dft_w(k::Int, w::Int, T::Type=Float64)
    b = [T(binomial(big(k - 1), big(d))) / T(big(2)^(k - 1)) for d in 0:(k-1)]
    est = [(a, bb, lo) for a in 0:1, bb in 0:1, lo in (true, false)][:]
    ne = length(est)
    n1 = k + 1
    wu = [exp(Complex{T}(0, 2) * T(pi) * T(j) / T(n1)) for j in 0:(n1-1)]
    NUM = zero(T); DEN = zero(T)
    par = iseven(w)
    for pa in 0:1, pb in 0:1
        # (-1)^{w*pa}
        sg_tau0 = (w * pa) % 2 == 1 ? -one(T) : one(T)
        for q in 0:(2k)
            alpha = q - pa; beta = q - pb; L = q + 1 - pa - pb
            (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
            degof = [q + (lo ? 0 : 1) - a - bb for (a, bb, lo) in est]
            ok_e = [0 <= degof[j] <= k - 1 for j in 1:ne]
            accN = zero(Complex{T}); accD = zero(Complex{T})
            for iu in 1:n1, iv in 1:n1, it in 1:n1, iz in 1:2
                u = wu[iu]; v = wu[iv]; t = wu[it]; z = iz == 1 ? one(T) : -one(T)
                fD = zero(Complex{T}); fN = zero(Complex{T})
                @inbounds for j in 1:ne
                    ok_e[j] || continue
                    (aj, bj, lj) = est[j]
                    d = degof[j]
                    mono = b[d+1] * (aj == 1 ? u : one(Complex{T})) * (bj == 1 ? v : one(Complex{T})) *
                           (lj ? t : one(Complex{T})) * (isodd(d) ? Complex{T}(z) : one(Complex{T}))
                    fD += mono
                    # w PAR: el 'a' NO entra en J' => sin twist en el resto
                    fN += par ? mono : (aj == 1 ? -mono : mono)
                end
                pD = iszero(fD) ? zero(Complex{T}) : exp(T(k - w) * log(fD))
                pN = iszero(fN) ? zero(Complex{T}) : exp(T(k - w) * log(fN))
                # los w vertices MARCADOS: cada uno con el twist (-1)^{deg}
                v1D = zero(Complex{T}); v1N = zero(Complex{T})
                @inbounds for j1 in 1:ne
                    ok_e[j1] || continue
                    (a1, b1, l1) = est[j1]
                    d1 = degof[j1]
                    mono = b[d1+1] * (a1 == 1 ? u : one(Complex{T})) * (b1 == 1 ? v : one(Complex{T})) *
                           (l1 ? t : one(Complex{T})) * (isodd(d1) ? Complex{T}(z) : one(Complex{T}))
                    v1D += mono
                    v1N += (isodd(d1) ? -mono : mono)
                end
                mD = iszero(v1D) ? zero(Complex{T}) : exp(T(w) * log(v1D))
                mN = iszero(v1N) ? zero(Complex{T}) : exp(T(w) * log(v1N))
                fase = conj(wu[mod(alpha * (iu - 1), n1)+1] * wu[mod(beta * (iv - 1), n1)+1] *
                            wu[mod(L * (it - 1), n1)+1])
                accD += fase * pD * mD
                accN += fase * pN * mN
            end
            M = T(n1)^3 * T(2)
            NUM += sg_tau0 * real(accN) / M * 2.0
            DEN += real(accD) / M * 2.0
        end
    end
    (abs(NUM), DEN)
end


# ---- control: BigFloat debe reproducir Float64 donde Float64 es confiable ----
setprecision(BigFloat, 256)
println("== CONTROL: BigFloat vs Float64 donde Float64 ES confiable (w = k/2) ==")
for k in (12, 16)
    w = div(k,2)
    n1,d1 = nivel_k_dft_w(k,w,Float64);  r1 = n1/d1
    n2,d2 = nivel_k_dft_w(k,w,BigFloat); r2 = Float64(n2/d2)
    println(" k=", k, "  F64=", rpad(round(r1,digits=10),13), " Big=", rpad(round(r2,digits=10),13),
            " err.rel=", round(abs(r1-r2)/r2, digits=8))
    flush(stdout)
end
println("
== ★ w = k/2 EN BigFloat — el rango que en Float64 era ruido ==")
println(" vara de T1 = 0.90995")
for k in (12, 16, 24, 32, 48)
    w = div(k,2)
    t0 = time()
    n,d = nivel_k_dft_w(k,w,BigFloat)
    r = n/d
    tasa = Float64(r^(1/BigFloat(k-w)))
    println(" k=", rpad(k,3), " w=", rpad(w,3), " ratio=", rpad(Float64(r),13),
            " tasa=", rpad(round(tasa,digits=4),8),
            tasa <= 0.90995 ? " <= vara" : " !! EXCEDE", "   (", round(time()-t0,digits=1), " s)")
    flush(stdout)
end
