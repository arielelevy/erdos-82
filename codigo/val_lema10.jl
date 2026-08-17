# Lema 10 (general): degeneracion mod 2 a nivel y >= 3 ⟹ A_uv = x_u XOR x_v XOR k
#                    ⟹ dos cliques o bipartito completo ⟹ hom >= ceil(m/2).
#
# Prueba: si todos los y-conjuntos tienen e(S) constante mod 2, tomando S y S' que
# difieren en un vertice y comparten T (de tamano y-1):
#     e(S) = e(T) + deg_T(u)  ⟹  deg_T(u) = deg_T(v) mod 2  para todo u,v fuera de T.
# Cambiando un elemento de T (c -> d) y restando:
#     A_cu XOR A_du = constante en u   ⟹  todo par es gemelo o anti-gemelo
#     ⟹ A_cu = g(u) XOR x_c, y por simetria g(u) XOR x_u = const =: k
#     ⟹ A_uv = x_u XOR x_v XOR k.  ∎
#
# ⚠ Y por que importa: en la diagonal, |Phi(t*1)| = Phi(0) con t = 1/4 equivale
# exactamente a "e(S) constante mod 2" (la fase es 2t*E = E/2). O sea que el DUAL ESPURIO
# que medimos en 1/4 y 3/4 ES la degeneracion mod 2 ⟹ el Lema 10 CIERRA (P-3) en la
# diagonal: los unicos duales diagonales son 0 y 1/2 salvo que hom >= m/2.
#
# VERIFICACION: exhaustiva sobre todos los grafos de m pequeno, para y = 3, 4, 5.

function e_const_mod2(A, m, y)
    p = -1
    idx = collect(1:y)
    function rec(pos, start)
        if pos > y
            e = 0
            for a in 1:y, b in (a+1):y
                A[idx[a], idx[b]] && (e += 1)
            end
            if p == -1
                p = e % 2
            elseif (e % 2) != p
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
    (rec(1, 1), p)
end

function es_xor(A, m)
    # ¿A_uv = x_u XOR x_v XOR k para algun x, k?
    for k in 0:1
        x = zeros(Int, m)
        x[1] = 0
        ok = true
        for v in 2:m
            x[v] = (A[1, v] ? 1 : 0) ⊻ x[1] ⊻ k
        end
        for u in 1:m, v in (u+1):m
            if (A[u, v] ? 1 : 0) != (x[u] ⊻ x[v] ⊻ k)
                ok = false
                break
            end
        end
        ok && return true
    end
    false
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

function main27()
    println("Lema 10: degeneracion mod 2 a nivel y ⟹ A = x XOR x XOR k ⟹ hom >= ceil(m/2)")
    println("verificacion EXHAUSTIVA sobre todos los grafos\n")
    println(" y   m   #degenerados  todos son XOR?   hom minimo   cota ceil(m/2)")
    for y in 3:5, m in (y+2):7
        n = 0; todos_xor = true; peor = 99
        for cod in 0:(2^(m*(m-1)÷2) - 1)
            A = falses(m, m); k = 0
            for i in 1:m, j in (i+1):m
                e = ((cod >> k) & 1) == 1
                A[i,j] = e; A[j,i] = e; k += 1
            end
            (deg, _) = e_const_mod2(A, m, y)
            deg || continue
            n += 1
            es_xor(A, m) || (todos_xor = false)
            h = homex(A, m); h < peor && (peor = h)
        end
        println(" $y  $m       $n            ", todos_xor ? "SI ✓" : "NO ✗",
                "          $peor           $(cld(m,2))",
                peor >= cld(m,2) ? "  ✓" : "  ✗")
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main27()
end
