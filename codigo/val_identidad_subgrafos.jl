# Verificacion de la identidad que gobierna (P-2), con tolerancia numerica.
#
#   Phi(theta) := sum_{tuplas ordenadas (v_1..v_y)} e( sum_{i<j} (th_i+th_j) A_{v_i v_j} )
#
#   IDENTIDAD:  Phi(theta) = sum_{H subgrafo de K_y}  [ prod_{(i,j) in H} (e(th_i+th_j)-1) ]
#                                                     * N_H
#   donde N_H = #{tuplas inyectivas que realizan TODAS las aristas de H} = conteo de
#   copias etiquetadas de H en G.
#
# Si vale, toda la parte de error de (P-2) queda expresada en conteos de subgrafos, que es
# justo lo que una hipotesis espectral (lambda) controla.
#
# ⚠ Y el corolario que importa: en theta = (1/2,...,1/2) todas las sumas th_i+th_j valen 1,
# asi que Phi = Phi(0). El factor 2 de paridad NO se pone a mano: es el segundo punto del
# reticulo dual.

using Printf

function phi_directo(A, m, y, th)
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

function phi_subgrafos(A, m, y, th)
    pares = [(i, j) for i in 1:y for j in (i+1):y]
    np = length(pares)
    tot = ComplexF64(0)
    for mask in 0:((1 << np) - 1)
        coef = ComplexF64(1)
        for (k, (i, j)) in enumerate(pares)
            if (mask >> (k - 1)) & 1 == 1
                coef *= (cis(2π * (th[i] + th[j])) - 1)
            end
        end
        coef == 0 && continue
        # N_H: tuplas inyectivas que realizan todas las aristas de H
        NH = 0
        idx = zeros(Int, y)
        function rec2(pos, usados)
            if pos > y
                for (k, (i, j)) in enumerate(pares)
                    if (mask >> (k - 1)) & 1 == 1
                        A[idx[i], idx[j]] == 1 || return
                    end
                end
                NH += 1
                return
            end
            for v in 1:m
                (v in usados) && continue
                idx[pos] = v
                rec2(pos + 1, vcat(usados, v))
            end
        end
        rec2(1, Int[])
        tot += coef * NH
    end
    tot
end

function main17()
    println("Identidad Phi(theta) = sum_H [prod (e(th_i+th_j)-1)] * N_H")
    println("(tolerancia 1e-9; y el control theta=(1/2,..) debe dar Phi = Phi(0))\n")
    peor = 0.0
    for (m, y) in [(8, 3), (9, 3), (8, 4), (10, 4)]
        A = zeros(Int, m, m)
        s = UInt64(12345 + m * 100 + y)
        for i in 1:m, j in (i+1):m
            s = s * 6364136223846793005 + 1442695040888963407
            e = ((s >> 33) % 2 == 0) ? 1 : 0
            A[i, j] = e; A[j, i] = e
        end
        for t in 1:3
            th = [((t * 7 + i * 13) % 11) / 11.0 for i in 1:y]
            d = phi_directo(A, m, y, th)
            g = phi_subgrafos(A, m, y, th)
            err = abs(d - g) / max(abs(d), 1.0)
            peor = max(peor, err)
            @printf(" m=%2d y=%d  theta=%s  |Phi|=%9.2f  err rel=%.2e\n",
                    m, y, string([round(x, digits = 2) for x in th]), abs(d), err)
        end
        # control de paridad
        p0 = phi_directo(A, m, y, zeros(y))
        ph = phi_directo(A, m, y, fill(0.5, y))
        @printf("   control paridad: Phi(0)=%.1f   Phi(1/2,..)=%.1f   %s\n",
                real(p0), real(ph), abs(p0 - ph) < 1e-6 ? "IGUALES ✓" : "DISTINTOS ✗")
    end
    @printf("\npeor error relativo: %.2e   %s\n", peor, peor < 1e-9 ? "IDENTIDAD VERIFICADA" : "FALLA")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main17()
end
