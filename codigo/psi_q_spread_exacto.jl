# Psi_q EXACTO para el host `spread`, a y fijo — 2026-08-13.
#
# Cierra la reserva declarada en Psiq_perfil_2026-08-13 §3bis: spread desvia 0.053-0.069
# en y = 8,9,10 (3-4 sigmas: desviacion REAL) antes de colapsar a 0.004 en y=12. Esa
# desviacion tiene respuesta CALCULABLE, no hay que dejarla como residuo.
#
# POR QUE ES EXACTO. En `spread` (sigma_core.jl) la probabilidad de arista entre u<v es
# (p_u + p_v)/2 con p = 0.30 si el vertice esta en la mitad baja y 0.70 si en la alta.
# Entonces un y-subconjunto uniforme induce un modelo de DOS BLOQUES con
#     p_LL = 0.30 ,  p_LH = 0.50 ,  p_HH = 0.70
# y el unico aleatorio extra es el split (cuantos caen en cada mitad), que es
# Hipergeometrica(m, m/2, y) -> Binomial(y, 1/2) para m grande (aca m = 2^12..2^24).
# Como en Psiq_resuelto, esto NO depende de m salvo por el split.
#
# Por caracteres sobre (Z_q)^y, condicionando en el split j = |S en la mitad baja|:
#     Psi_q = sum_j C(y,j)/2^y * sum_{comp L, comp H} multinom_L * multinom_H * PROD
# con PROD = prod_{r<=s} fL(r+s)^{eL_rs} * prod_{r<=s} fH(r+s)^{eH_rs}
#                        * prod_{r,s} fM(r+s)^{nL_r * nH_s}
# y  f_p(k) = (1-p) + p*w^k,  w = e^{2*pi*i/q}.
# (Control: con p_LL = p_LH = p_HH = 1/2 tiene que dar el Psi_q de G(y,1/2).)

using Printf

function psi_spread(y::Int, q::Int; pLL = 0.30, pLH = 0.50, pHH = 0.70)
    w = [exp(2im * pi * k / q) for k in 0:(q-1)]
    f(p, k) = (1 - p) + p * w[mod(k, q) + 1]
    tot = ComplexF64(0)

    # composiciones de n en q partes
    function comps(n::Int)
        out = Vector{Vector{Int}}()
        v = zeros(Int, q)
        function rec(r, resto)
            if r == q
                resto != 0 && return
                push!(out, copy(v)); return
            end
            for a in 0:resto
                v[r+1] = a; rec(r+1, resto - a)
            end
        end
        rec(0, n); out
    end

    multinom(n, ns) = begin
        m = big(1); rem = n
        for x in ns; m *= binomial(big(rem), big(x)); rem -= x; end
        Float64(m)
    end

    for j in 0:y                      # j = cuantos caen en la mitad BAJA
        wj = Float64(binomial(big(y), big(j))) / 2.0^y
        wj == 0 && continue
        acc = ComplexF64(0)
        for nL in comps(j), nH in comps(y - j)
            p = ComplexF64(1)
            # pares dentro de L
            for a in 1:q, b in a:q
                e = a == b ? div(nL[a]*(nL[a]-1), 2) : nL[a]*nL[b]
                e > 0 && (p *= f(pLL, (a-1)+(b-1))^e)
            end
            # pares dentro de H
            for a in 1:q, b in a:q
                e = a == b ? div(nH[a]*(nH[a]-1), 2) : nH[a]*nH[b]
                e > 0 && (p *= f(pHH, (a-1)+(b-1))^e)
            end
            # pares cruzados
            for a in 1:q, b in 1:q
                e = nL[a]*nH[b]
                e > 0 && (p *= f(pLH, (a-1)+(b-1))^e)
            end
            acc += multinom(j, nL) * multinom(y - j, nH) * p
        end
        tot += wj * acc
    end
    real(tot)
end

function main()
    println("== Psi_q EXACTO del host `spread` (dos bloques 0.30 / 0.50 / 0.70) ==")
    println("   cierra la reserva de Psiq_perfil_2026-08-13 §3bis\n")

    println("CONTROL: con p_LL = p_LH = p_HH = 1/2 tiene que dar el Psi_q de G(y,1/2)")
    exa = Dict(6=>1.913269, 8=>1.103760, 10=>0.961785, 12=>1.006016)
    ok = true
    for y in (6, 8, 10, 12)
        v = psi_spread(y, 3; pLL = 0.5, pLH = 0.5, pHH = 0.5)
        d = abs(v - exa[y]); ok &= d < 1e-6
        @printf("   y=%2d  %.6f   (exacto G(y,1/2) %.6f)   %s\n", y, v, exa[y],
                d < 1e-6 ? "OK" : "MISMATCH")
    end
    ok || (println("\n!! CONTROL FALLADO"); return)

    println("\n  y     Psi_3(spread)   |Psi-1|    medido MC (4000 aciertos, +-0.016)")
    med = Dict(6=>1.5747, 7=>1.0525, 8=>0.9470, 9=>1.0622, 10=>1.0686, 11=>1.0101, 12=>1.0040)
    for y in 6:12
        v = psi_spread(y, 3)
        m = get(med, y, NaN)
        @printf("  %2d      %.5f       %.4f      %.4f   (z = %+.2f)\n",
                y, v, abs(v - 1), m, (m - v) / (abs(v) / sqrt(4000)))
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
