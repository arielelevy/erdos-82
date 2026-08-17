# ¿El buscador de theta de S(G) es CIEGO a un dual espurio EXACTO?
#
# ARITMETICA (dos lineas, y es exacta). En 2cliques un y-conjunto con "a" vertices en la
# primera clique tiene   e(S) = C(a,2) + C(y-a,2) = C(y,2) - a(y-a).
# Si y es IMPAR, a e y-a tienen paridad opuesta ⟹ a(y-a) es SIEMPRE PAR ⟹
#     e(S) ≡ C(y,2)  (mod 2)  para TODO S.
# ⟹ en theta = 1/4 * 1 la fase es (1/2)*e(S) mod 1 = constante ⟹ |Phi| = Phi(0), o sea
#   S(G) = 1 EXACTO, el maximo posible. (A y PAR, a(y-a) puede ser impar y no hay dual.)
#
# Este script evalua |Phi|/Phi(0) DIRECTAMENTE en theta = 1/4*1 y lo compara con lo que el
# recocido de R1_p2_offdiag / R1_p2_banda reporta. Si el recocido da ~0,01 donde la verdad
# vale 1,00, el instrumento es una COTA INFERIOR sin poder: no puede sostener ningun
# "la busqueda adversarial no encontro degeneracion".

using Printf, Random

include("R1_p2_banda.jl")

function main()
    muestras = 40_000
    piso = 1 / sqrt(muestras)
    println("|Phi(theta)|/Phi(0) evaluado A MANO en los duales candidatos (MC, $muestras tuplas)")
    @printf("\n %-11s %5s %4s %10s %10s %10s   %s\n",
            "host", "m", "y", "en 1/4*1", "en 3/4*1", "S_recocido", "prediccion")
    for m in (64, 128, 256)
        for y in (11, 14, 21, 22)
            y > m ÷ 3 && continue
            for nb in ("2cliques", "bipartito", "gnp")
                A = host_g(nb, m, 11)
                rng = MersenneTwister(hash((nb, m, y)) % 100000)
                idx = zeros(Int, y)
                v14 = phi_mc(A, m, y, fill(0.25, y), muestras, rng, idx)
                v34 = phi_mc(A, m, y, fill(0.75, y), muestras, rng, idx)
                rng2 = MersenneTwister(hash((nb, m, y, 1)) % 100000000)
                sa = S_anneal(A, m, y, muestras, 300, rng2)
                pred = if nb == "gnp"
                           "piso"
                       elseif isodd(y)
                           "1,00 (dual EXACTO)"
                       else
                           "sin dual exacto"
                       end
                @printf(" %-11s %5d %4d %10.4f %10.4f %10.4f   %s\n", nb, m, y, v14, v34, sa, pred)
                flush(stdout)
            end
            println()
        end
    end
    @printf("\npiso de MC = %.5f\n", piso)
    println("LECTURA: si en y IMPAR la columna 1/4*1 da ~1,00 y S_recocido da ~0,01,")
    println("el buscador de theta NO ENCUENTRA un maximo global que esta en un punto fijo,")
    println("conocido y de medida cero ⟹ S es cota inferior SIN PODER.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
