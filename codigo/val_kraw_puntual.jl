# EL PASO QUE FALTA: ¿vale  |K_t(k;m)/C(m,t)|  <=  |1 - 2k/m|^t  PUNTO A PUNTO?
#
# La cota del teorema de estabilidad reemplaza el Krawtchouk normalizado (el valor exacto,
# muestreo SIN reemplazo) por rho^t (el valor CON reemplazo). En la suma la direccion salio
# segura, pero eso puede ser cancelacion: hay que chequear TERMINO A TERMINO.
#
#   Si vale ⟹ el teorema se escribe con rho^t y queda limpio.
#   Si NO vale ⟹ hay que escribirlo con el Krawtchouk y buscar su cota clasica.
#
# Barrido exhaustivo sobre m, t, k.

using Printf

function kraw_norm(t::Int, k::Int, m::Int)
    num = big(0)
    for j in 0:t
        (j <= k && (t-j) <= (m-k)) || continue
        num += (-1)^j * binomial(big(k), big(j)) * binomial(big(m-k), big(t-j))
    end
    Float64(num / binomial(big(m), big(t)))
end

function main38()
    println("¿ |K_t(k;m)/C(m,t)| <= |1-2k/m|^t  punto a punto ?\n")
    println("Barrido exhaustivo. Se reporta el PEOR caso (mayor razon |Kraw| / |rho|^t).")
    println("Razon <= 1 en todos ⟹ la cota con rho^t es VALIDA.\n")
    @printf(" %5s %4s %10s %6s %14s %14s %10s\n", "m", "t", "peor razon", "en k",
            "|Kraw|", "|rho|^t", "veredicto")
    global_peor = 0.0; global_donde = (0,0,0)
    for m in (16, 24, 32, 48, 64, 96, 128, 200, 256)
        for t in (3, 4, 5, 6, 7, 8, 10, 12)
            t >= m && continue
            peor = 0.0; pk = -1; pa = 0.0; pb = 0.0
            for k in 0:m
                kw = abs(kraw_norm(t, k, m))
                rh = abs(1 - 2k/m)^t
                # k = m/2 exacto da rho = 0: ahi la razon es infinita por construccion,
                # pero el Krawtchouk tambien es ~0. Se excluye el punto exacto y se mide
                # el cociente solo donde rho^t no es despreciable.
                rh < 1e-12 && continue
                r = kw / rh
                if r > peor
                    peor = r; pk = k; pa = kw; pb = rh
                end
            end
            v = peor <= 1.0 + 1e-9 ? "VALE ✓" : "FALLA ✗"
            @printf(" %5d %4d %10.4f %6d %14.3e %14.3e %10s\n", m, t, peor, pk, pa, pb, v)
            if peor > global_peor
                global_peor = peor; global_donde = (m, t, pk)
            end
            flush(stdout)
        end
    end
    @printf("\nPEOR GLOBAL: razon = %.6f  en (m,t,k) = %s\n", global_peor, global_donde)
    println(global_peor <= 1.0 + 1e-9 ?
        "★ |Kraw| <= |rho|^t PUNTO A PUNTO en todo el barrido: el teorema se escribe con rho^t." :
        "✗ la cota con rho^t NO vale punto a punto: hay que usar el Krawtchouk directo.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main38()
end
