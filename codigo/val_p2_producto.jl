# (P-2): ¿el decaimiento de |Phi(theta)| es el PRODUCTO sobre pares de |cos(pi(th_i+th_j))|?
#
# Derivacion (heuristica que hay que verificar): aislando la coordenada v_y, la suma
# interna depende de v_y solo por su patron de adyacencia a los otros y-1 vertices, o sea
#     f = sum_{c in {0,1}^{y-1}} |C_c| e(<psi, c>)      (la DFT del perfil de clases)
# y si las clases fueran perfectas (|C_c| = m/2^{y-1}) eso da m * prod_i (1+e(psi_iy))/2,
# cuyo modulo es m * prod_i |cos(pi psi_iy)|. Iterando sobre las y coordenadas:
#
#     |Phi(theta)| / Phi(0)  ~  prod_{i<j} |cos(pi (th_i + th_j))|
#
# CRITERIO (fijado antes de mirar): la prediccion tiene que seguir a lo medido dentro de un
# factor ~2 en el rango donde el producto no es minusculo, y los dos maximos (theta = 0 y
# theta = 1/2 * 1) tienen que dar exactamente 1.
#
# Si vale, (P-2) tiene blanco: acotar |Phi| = producto de cosenos + error(lambda), y el
# error es la desviacion del perfil de clases respecto de m/2^{y-1}, que es discrepancia.

using Printf

function phi(A, m, y, th)
    tot = ComplexF64(0)
    idx = zeros(Int, y)
    function rec(pos, usados)
        if pos > y
            s = 0.0
            for i in 1:y, j in (i+1):y
                s += (th[i] + th[j]) * A[idx[i], idx[j]]
            end
            tot += cis(2π * s)
            return
        end
        for v in 1:m
            (v in usados) && continue
            idx[pos] = v
            rec(pos + 1, vcat(usados, v))
        end
    end
    rec(1, Int[])
    tot
end

prodcos(y, th) = prod(abs(cos(π * (th[i] + th[j]))) for i in 1:y for j in (i+1):y)

function main18()
    println("(P-2): |Phi(theta)|/Phi(0)  contra  prod_{i<j} |cos(pi(th_i+th_j))|\n")
    s = UInt64(987654321)
    for (m, y) in [(10, 3), (12, 3), (10, 4), (11, 4)]
        A = zeros(Int, m, m)
        for i in 1:m, j in (i+1):m
            s = s * 6364136223846793005 + 1442695040888963407
            e = ((s >> 33) % 2 == 0) ? 1 : 0
            A[i, j] = e; A[j, i] = e
        end
        P0 = abs(phi(A, m, y, zeros(y)))
        println("=== m=$m y=$y   Phi(0)=$(round(P0))")
        @printf("  %-28s %10s %10s %8s\n", "theta", "medido", "producto", "razon")
        casos = Vector{Vector{Float64}}()
        push!(casos, zeros(y))
        push!(casos, fill(0.5, y))
        push!(casos, fill(0.25, y))
        push!(casos, [0.1 * i for i in 1:y])
        push!(casos, [0.5, 0.5, 0.0, 0.0][1:y])
        push!(casos, [0.33, 0.17, 0.5, 0.9][1:y])
        push!(casos, [0.05, 0.05, 0.05, 0.05][1:y])
        for th in casos
            med = abs(phi(A, m, y, th)) / P0
            pre = prodcos(y, th)
            raz = pre > 1e-12 ? med / pre : NaN
            @printf("  %-28s %10.5f %10.5f %8.2f\n",
                    string([round(x, digits = 2) for x in th]), med, pre, raz)
        end
        println()
    end
    println("LECTURA: theta=0 y theta=(1/2,..) deben dar 1,00000 en las DOS columnas.")
    println("En el resto, la razon cerca de 1 confirma que el producto de cosenos ES la")
    println("forma del decaimiento, y que lo que falta acotar es la desviacion del perfil")
    println("de clases respecto de m/2^{y-1}, o sea DISCREPANCIA (lambda).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main18()
end
