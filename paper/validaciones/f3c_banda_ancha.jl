# FC2: F.3c con BANDA ANCHA — el enunciado generalizado, contra la prediccion por esquinas.
#
# F.3c (2026-08-15) esta PROBADO para q_uv en [1/2-eta_b, 1/2+eta_b] con eta_b <= 0,044.
# Su prueba, sin embargo, NO usa que eta_b sea chico: usa que el cociente M^\/M^cap es un
# PROMEDIO PONDERADO de (1-q)/q sobre vertices, que por lo tanto queda entre las ESQUINAS
# de la banda. Eso vale para cualquier banda separada de 0 y de 1.
#
# CRITERIO PREFIJADO (FC2): para eta en {0,044 .. 0,24} (la ultima es la banda que produce
# la referencia del CORTE, medida en rq_modulado_ventana.py),
#      |R_mod / R_hom|  <=  rho^3,     rho := ((1/2+eta)/(1/2-eta))
# es decir la distorsion es CONSTANTE (no poly(k)) y la da la esquina, con <= 3 movimientos.
# Si algun eta lo viola, la generalizacion de F.3c a banda ancha es FALSA.

include("f3c_test.jl")

function fc2()
    m, k = 16, 4
    rng = MersenneTwister(3)
    v = [rand(rng) < 0.5 ? 1 : -1 for _ in 1:m]
    combo1 = (2, 2, 2, 2)
    combo2 = (2, 1, 2, 3)
    qhom(u, w) = 0.5
    ahom(u) = 0.5
    Nh1 = conteo_ventana(m, k, qhom, ahom, ahom, combo1)
    Nh2 = conteo_ventana(m, k, qhom, ahom, ahom, combo2)
    Rh = Nh2 / Nh1

    println("== FC2: F.3c con BANDA ANCHA (m=$m, k=$k, enumeracion exacta) ==")
    println("R_hom = $(round(Rh, digits=5))")
    println()
    println(rpad("eta", 7), rpad("banda", 18), rpad("rho", 9), rpad("rho^3", 9),
            rpad("R_mod", 10), rpad("|Rm/Rh|", 10), rpad("vs rho^3", 10), "veredicto")
    todas_ok = true
    for eta in (0.044, 0.10, 0.15, 0.20, 0.24)
        qmod(u, w) = 0.5 + eta * v[u] * v[w]
        amod(u) = 0.5 + eta * v[u]
        Nm1 = conteo_ventana(m, k, qmod, amod, ahom, combo1)
        Nm2 = conteo_ventana(m, k, qmod, amod, ahom, combo2)
        Rm = Nm2 / Nm1
        rho = (0.5 + eta) / (0.5 - eta)
        r3 = rho^3
        razon = max(Rm / Rh, Rh / Rm)
        ok = razon <= r3
        todas_ok &= ok
        banda = "[$(round(0.5-eta,digits=3)), $(round(0.5+eta,digits=3))]"
        println(rpad(eta, 7), rpad(banda, 18), rpad(round(rho, digits=4), 9),
                rpad(round(r3, digits=3), 9), rpad(round(Rm, digits=5), 10),
                rpad(round(razon, digits=4), 10),
                rpad(round(razon / r3, digits=4), 10),
                ok ? "CUMPLE" : "!! FALLA")
    end
    println()
    println(todas_ok ? "== FC2 OK: la cota por esquinas vale en toda la banda ==" :
                       "== FC2 FALLA: la generalizacion de F.3c NO es valida ==")
    println()
    println("Lectura: si la columna |Rm/Rh| se queda MUY por debajo de rho^3, la cota por")
    println("esquinas es correcta pero floja — que es lo que F.3c ya observaba a eta chico")
    println("(distorsion ~ eta/2 en vez de 10eta). Lo que importa para (SMOOTH) es que la")
    println("distorsion sea CONSTANTE en k y en m, no su valor exacto.")
end

fc2()
