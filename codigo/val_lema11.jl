# Lema 11: degeneracion mod q con q >= 3, a nivel y >= 3 ⟹ hom >= ceil(m/3).
#
# Prueba. El mismo primer paso que el Lema 10: si todo y-conjunto tiene e(S) = c (mod q),
# entonces deg_T(u) = deg_T(v) (mod q) para todo (y-1)-conjunto T y todo u,v fuera. Y
# cambiando un elemento de T (c -> d):
#     A_cu - A_du = const (mod q)   para todo u.
# ⚠ Pero A_cu - A_du pertenece a {-1, 0, 1}, y para q >= 3 esos tres valores son DISTINTOS
# mod q. Asi que la diferencia es literalmente constante:
#     const = 0   ⟹ c y d son GEMELOS exactos
#     const = ±1  ⟹ uno es UNIVERSAL y el otro AISLADO
# Luego V = U (universales) ∪ I (aislados) ∪ R (una clase de gemelos): U es clique, I es
# independiente, y R es clique o independiente por el Lema A1. ⟹ hom >= ceil(m/3). ∎
#
# ⟹ junto con el Lema 10 (q = 2), la diagonal queda CERRADA: para todo t = p/q, el modulo
# efectivo es q' = q/gcd(2p,q) >= 2, y en todos los casos degenerar cuesta hom = Omega(m).

function e_const_modq(A, m, y, q)
    r = -1
    idx = zeros(Int, y)
    function rec(pos, start)
        if pos > y
            e = 0
            for a in 1:y, b in (a+1):y
                A[idx[a], idx[b]] && (e += 1)
            end
            if r == -1
                r = e % q
            elseif (e % q) != r
                return false
            end
            return true
        end
        for v in start:m
            idx[pos] = v
            rec(pos+1, v+1) || return false
        end
        true
    end
    rec(1, 1)
end

function estructura(A, m)
    U = [v for v in 1:m if count(u -> u != v && A[v,u], 1:m) == m-1]
    I = [v for v in 1:m if count(u -> u != v && A[v,u], 1:m) == 0]
    R = [v for v in 1:m if !(v in U) && !(v in I)]
    # ¿R es una clase de gemelos?
    gem = true
    for a in R, b in R
        a >= b && continue
        for w in 1:m
            (w == a || w == b) && continue
            A[a,w] == A[b,w] || (gem = false)
        end
    end
    (length(U), length(I), length(R), gem)
end

function homex(A, m)
    best = 0
    for mask in 0:(2^m - 1)
        S = [v for v in 1:m if (mask >> (v-1)) & 1 == 1]
        length(S) <= best && continue
        okc = true; oki = true
        for a in 1:length(S), b in (a+1):length(S)
            A[S[a], S[b]] ? (oki = false) : (okc = false)
        end
        (okc || oki) && (best = length(S))
    end
    best
end

function main29()
    println("Lema 11: degeneracion mod q (q >= 3) ⟹ V = universales ∪ aislados ∪ gemelos")
    println("         ⟹ hom >= ceil(m/3).  Verificacion exhaustiva.\n")
    println("  q   y   m   #degen   ¿estructura U∪I∪gemelos?   hom min   cota ⌈m/3⌉")
    for q in 3:4, y in 3:4, m in 5:7
        m < y + 2 && continue
        n = 0; est_ok = true; peor = 99
        for cod in 0:(2^(m*(m-1)÷2) - 1)
            A = falses(m, m); k = 0
            for i in 1:m, j in (i+1):m
                e = ((cod >> k) & 1) == 1
                A[i,j] = e; A[j,i] = e; k += 1
            end
            e_const_modq(A, m, y, q) || continue
            n += 1
            (nu, ni, nr, gem) = estructura(A, m)
            (gem && nu + ni + nr == m) || (est_ok = false)
            h = homex(A, m); h < peor && (peor = h)
        end
        n == 0 && continue
        println("  $q   $y   $m    $n         ", est_ok ? "SI ✓" : "NO ✗",
                "                 $peor         $(cld(m,3))",
                peor >= cld(m,3) ? "  ✓" : "  ✗")
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main29()
end
