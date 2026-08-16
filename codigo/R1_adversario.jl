# R1 / G3 — busqueda ADVERSARIAL dentro de la clase C-Ramsey.
#
# Protocolo (fijado en documentos/R1_criterios_2026-08-16.md; G3 no inventa criterio de
# muerte: PRODUCE candidatos y el veredicto lo da el criterio (P) de pendiente):
#
#   minimizar   L(G) = promedio_y log( N_y(G) / N_y^pred(G) )        y in {6,7,8}
#   sujeto a    hom(G) <= 2.5*log2(m)      (penalizado con cotas INFERIORES heuristicas
#                                           de omega y alpha; el ganador se certifica
#                                           despues con CP-SAT, que es lo unico que vale)
#
# CONTROL DE PODER: la misma busqueda SIN la restriccion debe alcanzar L <= -1.5. Si no
# lo logra, la busqueda no tiene poder y G3 no se lee.

include("R1_llt.jl")

# ⚠ REGLA DEL REPO, y aca la pago: "antes de leer un barrido, verificar que no este
#   saturado por el techo del host; correr solo donde quede holgura >= 3 vertices".
#   La primera version del objetivo usaba y = {6,7} a m = 24 y el recocido lo llevo a
#   N = 0 — pero eso NO es colapso del conteo: es que bajo F(G) por debajo de y. A esa
#   escala "suprimir el conteo" y "bajar F" son la misma cosa, y (LLT) habla del regimen
#   y << F. Ahora: y = {4,5} (lejos del techo) y PENALIZACION si se pierde la holgura.
const HOLGURA = 3

function objetivo(adj, m, ys)
    s = 0.0
    for y in ys
        N = contar_regulares(adj, m, y)
        N == 0 && return 0.0                          # sin holgura: no es una mejora
        (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
        P = pred_perfil(m, y, muv, s2v, rho, UInt64(999 + y); muestras = 1500) * binom(m, y)
        s += log(N / P)
    end
    s / length(ys)
end

# ⚠ El primer G3 (banda y = {6,7}) encontro un host C-Ramsey CERTIFICADO (hom = 6) que
#   suprime y = 7 por 40-90x — pero SOLO y = 7: los vecinos y = 6, 8, 9 quedan normales o
#   ELEVADOS, y la pendiente sobre la banda es -0.02. O sea: colapso PUNTUAL, no
#   asintotico. La pregunta que decide es la otra, y es esta funcion:
#   ¿puede un adversario de la clase hundir la BANDA ENTERA a la vez?
#   (si puede, la prueba no puede elegir la escala y (LLT) no sirve; si no puede, el
#    teorema elige y y el colapso puntual es irrelevante)
function objetivo_banda(adj, m, ys)
    peor = -Inf                                       # minimizamos el MEJOR y de la banda
    s = 0.0
    for y in ys
        N = contar_regulares(adj, m, y)
        N == 0 && continue
        (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
        P = pred_perfil(m, y, muv, s2v, rho, UInt64(999 + y); muestras = 800) * binom(m, y)
        v = log(N / P)
        peor = max(peor, v)                           # el mejor y disponible
        s += v
    end
    peor == -Inf && return 0.0
    peor                                              # <- hundir el MAXIMO sobre la banda
end

"""F(G) exacto por barrido hacia arriba (F = max y con N_y > 0)."""
function F_exacto(adj, m; tope = 14)
    mejor = 0
    for y in 1:min(tope, m)
        contar_regulares(adj, m, y) > 0 && (mejor = y)
    end
    mejor
end

"""cota INFERIOR de omega por greedy multi-arranque (si es grande, el host NO es C-Ramsey)."""
function omega_greedy(adj, m, r::RNG; arranques = 40)
    mejor = 0
    for _ in 1:arranques
        v0 = 1 + Int(nextu(r) % UInt64(m))
        S = UInt64(1) << (v0-1)
        cand = adj[v0]
        n = 1
        while cand != 0
            # elegir un candidato al azar entre los disponibles
            k = count_ones(cand)
            pick = 1 + Int(nextu(r) % UInt64(k))
            c = 0; v = 0
            for w in 1:m
                if (cand >> (w-1)) & 1 == 1
                    c += 1
                    if c == pick; v = w; break; end
                end
            end
            S |= UInt64(1) << (v-1); n += 1
            cand &= adj[v]
        end
        n > mejor && (mejor = n)
    end
    mejor
end

function hom_greedy(adj, m, r::RNG)
    comp = [(~adj[v]) & ((UInt64(1) << m) - 1) & ~(UInt64(1) << (v-1)) for v in 1:m]
    max(omega_greedy(adj, m, r), omega_greedy(comp, m, r))
end

function recocido(m::Int, ys, pasos::Int, con_restriccion::Bool, semilla::UInt64)
    r = RNG(semilla)
    adj = host("gnp", m, semilla ⊻ 0xabcdef)
    umbral = 2.5 * log2(m)
    L = objetivo_banda(adj, m, ys)
    pen = con_restriccion ? max(0.0, hom_greedy(adj, m, r) - umbral) : 0.0
    E = L + 3.0 * pen
    mejorE = E; mejor = copy(adj); mejorL = L
    # ⚠ calibrado: con T0 = 0.35 el recocido era un paseo aleatorio (un flip de arista
    #   mueve L en ~0.01-0.05, asi que T tiene que vivir en esa escala, no arriba).
    T0, T1 = 0.03, 0.0008
    for t in 1:pasos
        T = T0 * (T1 / T0)^(t / pasos)
        i = 1 + Int(nextu(r) % UInt64(m))
        j = 1 + Int(nextu(r) % UInt64(m))
        i == j && continue
        bi = UInt64(1) << (j-1); bj = UInt64(1) << (i-1)
        adj[i] ⊻= bi; adj[j] ⊻= bj
        L2 = objetivo_banda(adj, m, ys)
        pen2 = con_restriccion ? max(0.0, hom_greedy(adj, m, r) - umbral) : 0.0
        E2 = L2 + 3.0 * pen2
        if E2 <= E || rnd(r) < exp(-(E2 - E) / T)
            E = E2; L = L2
            if E < mejorE
                mejorE = E; mejor = copy(adj); mejorL = L
            end
        else
            adj[i] ⊻= bi; adj[j] ⊻= bj
        end
        if t % 200 == 0
            println("  paso $t/$pasos  T=$(round(T,digits=3))  L=$(round(L,digits=3))  ",
                    "mejorL=$(round(mejorL,digits=3))  hom_greedy=$(hom_greedy(adj,m,r))")
            flush(stdout)
        end
    end
    (mejor, mejorL)
end

function main2()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 28
    pasos = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 1500
    ys = [4, 5, 6, 7, 8]
    println("R1/G3 — adversario dentro de la clase.  m=$m  y=$ys  pasos=$pasos")
    println("umbral C-Ramsey: hom <= $(round(2.5*log2(m), digits=2))\n")

    r0 = RNG(UInt64(4242))
    gref = host("gnp", m, UInt64(hash(("gnp", m)) | 1))
    Lref = objetivo_banda(gref, m, ys)
    println("referencia gnp: L = $(round(Lref, digits=3))  (hom_greedy = $(hom_greedy(gref,m,r0)))")
    gum = host("umbral", m, UInt64(1))
    println("referencia umbral (dientes abajo): L = $(round(objetivo_banda(gum,m,ys), digits=3))",
            "  (hom_greedy = $(hom_greedy(gum,m,r0)))\n")

    println("--- CONTROL DE PODER: recocido SIN restriccion ---")
    (gl, Ll) = recocido(m, ys, pasos, false, UInt64(7))
    println("libre: mejor L = $(round(Ll, digits=3))  vs gnp $(round(Lref, digits=3))  ",
            "=> log varrho = $(round(Ll - Lref, digits=3))")
    println("  hom_greedy del ganador libre: $(hom_greedy(gl, m, r0))  F_exacto = $(F_exacto(gl, m))")
    println("  CONTROL: log varrho <= -1.5 -> ",
            (Ll - Lref) <= -1.5 ? "CUMPLE (la busqueda tiene poder)" :
            "NO CUMPLE (sin poder: G3 no se lee)")

    println("\n--- G3: recocido CON restriccion C-Ramsey ---")
    (gc, Lc) = recocido(m, ys, pasos, true, UInt64(11))
    println("restringido: mejor L = $(round(Lc, digits=3))  => log varrho = ",
            round(Lc - Lref, digits = 3))
    println("  hom_greedy del ganador: $(hom_greedy(gc, m, r0))  F_exacto = $(F_exacto(gc, m))  (certificar con CP-SAT)")

    open("resultados_funsearch/R1_adversario_hex_m$(m).txt", "w") do io
        println(io, "advlibre_$m ", a_hex(gl, m))
        println(io, "advcramsey_$m ", a_hex(gc, m))
        println(io, "gnpref_$m ", a_hex(gref, m))
    end
    println("\nguardado: resultados_funsearch/R1_adversario_hex.txt")
    println("SIGUIENTE: certificar hom exacto (R1_hom.py) y pasar el ganador por el ",
            "criterio (P) de pendiente — G3 no decide sola.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main2()
end
