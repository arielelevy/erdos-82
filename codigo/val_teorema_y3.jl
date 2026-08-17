# VERIFICACION del teorema: si TODA terna tiene el mismo numero de aristas mod 2
# (= degeneracion de reticulo a y = 3), entonces hom(G) es GRANDE.
#
# Teorema (probado a mano, 5 lineas):
#   paridad IMPAR: sea u no adyacente a v. Toda w es adyacente a exactamente una de las
#     dos (0 + A_uw + A_vw impar). Y si w,w' estan las dos en N(u), la terna (u,w,w') da
#     2 + A_ww' impar ⟹ A_ww' = 1 ⟹ N(u) es CLIQUE. Idem N(v). Como N(u) y N(v)
#     particionan V∖{u,v}: omega >= (m-2)/2.
#     (si no hay ningun par no adyacente, el grafo es completo y omega = m.)
#   paridad PAR: sea u no adyacente a v. Toda w es adyacente a las dos o a ninguna
#     ⟹ N(u) = N(v) ⟹ los no adyacentes son GEMELOS ⟹ el grafo es multipartito
#     completo ⟹ max(alpha, omega) >= sqrt(m).
#
# ⟹ degeneracion a y=3 ⟹ hom = Omega(sqrt m) = omega(log m) ⟹ IMPOSIBLE en C-Ramsey.

function paridad_constante(A, m)
    p = -1
    for i in 1:m, j in (i+1):m, k in (j+1):m
        e = (A[i,j] ? 1 : 0) + (A[i,k] ? 1 : 0) + (A[j,k] ? 1 : 0)
        p == -1 && (p = e % 2)
        (e % 2) != p && return (false, -1)
    end
    (true, p)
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

function main24()
    println("Busqueda EXHAUSTIVA de grafos con paridad de terna constante")
    println("teorema: IMPAR ⟹ omega >= (m-2)/2 · PAR ⟹ multipartito completo ⟹ hom >= sqrt(m)\n")
    for m in 5:7
        n_imp = 0; n_par = 0; peor_i = 99; peor_p = 99
        for cod in 0:(2^(m*(m-1)÷2) - 1)
            A = falses(m, m); k = 0
            for i in 1:m, j in (i+1):m
                e = ((cod >> k) & 1) == 1
                A[i,j] = e; A[j,i] = e; k += 1
            end
            (pc, p) = paridad_constante(A, m)
            pc || continue
            h = homex(A, m)
            if p == 1
                n_imp += 1; h < peor_i && (peor_i = h)
            else
                n_par += 1; h < peor_p && (peor_p = h)
            end
        end
        cota_i = max(1, cld(m - 2, 2)); cota_p = ceil(Int, sqrt(m))
        println("  m=$m  IMPAR: $n_imp grafos, hom min = $peor_i (cota $cota_i) ",
                peor_i >= cota_i ? "✓" : "✗",
                "   PAR: $n_par grafos, hom min = $peor_p (cota $cota_p) ",
                peor_p >= cota_p ? "✓" : "✗")
        flush(stdout)
    end
    println("\ny el contraste: ¿cuantos grafos hay en total y cuantos degeneran?")
    for m in 5:7
        tot = 2^(m*(m-1)÷2)
        deg = 0
        for cod in 0:(tot-1)
            A = falses(m, m); k = 0
            for i in 1:m, j in (i+1):m
                e = ((cod >> k) & 1) == 1
                A[i,j] = e; A[j,i] = e; k += 1
            end
            paridad_constante(A, m)[1] && (deg += 1)
        end
        println("  m=$m: $deg de $tot grafos degeneran ($(round(100*deg/tot, digits=4)) %)")
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main24()
end
