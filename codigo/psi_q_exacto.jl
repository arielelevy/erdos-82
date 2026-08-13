# Psi_q EXACTO para G(m,1/2), y fijo — 2026-08-13.
#
# ★ HECHO CLAVE (identidad, no medicion): en G(m,1/2) los grados INTERNOS de un S de
# tamano y dependen SOLO de las C(y,2) monedas de adentro de S. Entonces la ley conjunta
# de los grados internos es EXACTAMENTE la de G(y,1/2) para TODO m, y
#     Psi_q(y) = q^y * P[todos los grados de G(y,1/2) = 0 mod q]
# NO DEPENDE DE m.  => el test "r_q(m) -> 1 a y fijo" (Psiq_test_2026-08-13 §2) no puede
# cumplirse nunca: r_q es CONSTANTE en m. La convergencia, si existe, es en y.
#
# Calculo exacto por caracteres. Con w = e^{2*pi*i/q}:
#   #{G en {0,1}^C(y,2) : todos los grados = 0 mod q} = q^{-y} sum_a prod_{i<j}(1+w^{a_i+a_j})
# y el producto solo depende de cuantas coordenadas de a valen cada residuo, asi que la
# suma tiene C(y+q-1, q-1) terminos. Normalizando por 2^C(y,2):
#   Psi_q(y) = sum_{(n_0..n_{q-1})} multinom(y;n) * prod_{r<=s} ((1+w^{r+s})/2)^{e_rs}
# con e_rr = C(n_r,2), e_rs = n_r*n_s.  Exacto y O(y^{q-1}).

function psi_exacto(y::Int, q::Int)
    w = [exp(2im * pi * k / q) for k in 0:(q-1)]
    f(k) = (1 + w[mod(k, q) + 1]) / 2
    tot = ComplexF64(0)
    ns = zeros(Int, q)
    function rec(r::Int, resto::Int)
        if r == q
            resto != 0 && return
            # multinomial
            mult = 1.0; rem = y
            for i in 1:q
                mult *= binomial(big(rem), big(ns[i])); rem -= ns[i]
            end
            p = ComplexF64(1)
            for a in 1:q, b in a:q
                ra, rb = a - 1, b - 1
                e = (a == b) ? div(ns[a] * (ns[a] - 1), 2) : ns[a] * ns[b]
                e > 0 && (p *= f(ra + rb)^e)
            end
            tot += Float64(mult) * p
            return
        end
        for v in 0:resto
            ns[r+1] = v
            rec(r + 1, resto - v)
        end
    end
    rec(0, y)
    real(tot)
end

function B_lim(y::Int, q::Int)
    p = sum(binomial(big(y-1), big(k)) for k in 0:(y-1) if k % q == 0) / big(2)^(y-1)
    Float64((big(q) * p)^y)
end

println("Psi_q EXACTO para G(m,1/2): NO depende de m. La convergencia es en y.\n")
for q in (3, 4, 5)
    println("q = $q   (vara del test: r_q -> 1)")
    println("   y    Psi_q          B_q(lim)       r_q            |r_q - 1|")
    for y in 3:2:25
        P = psi_exacto(y, q); B = B_lim(y, q)
        println("  ", rpad(y, 5), rpad(round(P, digits=6), 15), rpad(round(B, digits=6), 15),
                rpad(round(P/B, digits=6), 15), round(abs(P/B - 1), digits=6))
    end
    println()
end
