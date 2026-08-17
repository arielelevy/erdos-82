# ★★★ EL ATAQUE DIRECTO al unico enunciado abierto de (P-3) cuantitativo.
#
# En vez de medir un proxy (N_eps), el adversario MAXIMIZA LA CANTIDAD QUE EL TEOREMA
# ACOTA, que ahora tiene formula cerrada exacta:
#
#     Q_t  =  E_T[g~(T)^2] * m  =  (1/m) sum_{u,u'} K_t(d(u,u');m) / C(m,t)
#
# sujeto a  hom <= 2,5 log2 m  (la clase C-Ramsey). Valor generico: Q_t = 1.
#
# ★ Y LA OBSERVACION QUE CAMBIA EL BLANCO: la hipotesis se DEBILITA cuando y crece. Un par
#   a correlacion rho aporta rho^t ~ e^{-delta t}, asi que con t grande solo sobreviven los
#   pares casi-gemelos EXACTOS — y R1 puede elegir y en todo el rango omega(log m) .. sqrt(m).
#   Por eso se barre t, no se fija.
#
# ═══ CRITERIOS v2 (17/08) — DECIDE EL ESCALADO, NO LA CONSTANTE ═══
#
# ⚠ ENMIENDA, y queda escrita. Los criterios v1 eran por CONSTANTE:
#     (C-A) muere si Q >= 0,1 m   ·   (C-B) sostiene si Q <= 5 log m
#   y SE PISAN a m chico: a m=96 valen 9,6 y 22,8. Peor: el maximo SANO alcanzable
#   —clases de gemelos exactos de tamano hom, que es lo que la clase C-Ramsey permite—
#   vale Q ~ hom ~ 2,5 log2 m = 16, que disparia (C-A) estando en el regimen BUENO.
#   La constante no separa las hipotesis; las separa el ESCALADO EN m.
#
#   (C-A) MUERE si max Q crece como m^c: ajuste log-log sobre m = 64..512 con
#         pendiente >= 0,25 y R^2 >= 0,9. Entonces beta no es o(1) y (P-3) cuant. cae.
#
#   (C-B) SOSTIENE si max Q = O(log m) (pendiente log-log -> 0). Es exactamente
#         beta = O(sqrt(log m / m)) = o(1), que es lo que la prueba necesita.
#
#   (C-C) Zona gris: pendiente en (0, 0,25). Se resuelve agregando m = 1024.
#
#   (C-D) Barrido en t: si Q_t BAJA al crecer t, la hipotesis se debilita subiendo la
#         capa; y como R1 elige y en todo omega(log m)..sqrt(m), eso juega a favor.
#
# ═══ CONTROLES ═══
#   (V) verdad:  gnp debe dar Q_t ~ 1,0 en todo t. Si no, el medidor esta mal.
#   (D) dientes: 2cliques debe dar Q_t ~ m (el maximo). Si no, el medidor no ve la senal.
#   (P) poder:   el recocido SIN restriccion de hom debe subir Q_t bien arriba de 1.
#   (H) hom:     el greedy es COTA INFERIOR, no sirve para certificar C-Ramsey. Se usa
#                para penalizar durante el recocido y se CERTIFICA aparte con CP-SAT.
#                ⚠ el greedy fallo (dio 9 donde habia un independiente de 16).

using Printf, Random
include("R1_codigo.jl")

function kraw_norm(t::Int, k::Int, m::Int)
    num = big(0)
    for j in 0:t
        (j <= k && (t-j) <= (m-k)) || continue
        num += (-1)^j * binomial(big(k), big(j)) * binomial(big(m-k), big(t-j))
    end
    Float64(num / binomial(big(m), big(t)))
end

"""Q_t = E[g~^2]*m, exacto. Tabla de Krawtchouk precomputada por distancia."""
function Q_exacto(A, m, t, tabla)
    s = 0.0
    for u in 1:m
        ru = A[u, :]
        for v in 1:m
            k = u == v ? 0 : count(ru .⊻ A[v, :])
            s += tabla[k+1]
        end
    end
    s / m
end

tabla_kraw(t, m) = [kraw_norm(t, k, m) for k in 0:m]

"""hom greedy con reinicios aleatorios: cota INFERIOR, mas ajustada que el greedy simple."""
function hom_greedy(A, m, rng; reinicios = 8)
    mejor = 0
    d = [count(A[v, :]) for v in 1:m]
    ordenes = [sortperm(d), sortperm(-d)]
    for _ in 1:reinicios
        push!(ordenes, randperm(rng, m))
    end
    for ord in ordenes
        ind = Int[]
        for v in ord
            all(!A[v, u] for u in ind) && push!(ind, v)
        end
        cl = Int[]
        for v in ord
            all(A[v, u] for u in cl) && push!(cl, v)
        end
        mejor = max(mejor, length(ind), length(cl))
    end
    mejor
end

function main41()
    m      = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 96
    pasos  = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 4000
    modo   = length(ARGS) >= 3 ? ARGS[3] : "cramsey"     # o "libre" (control de poder)
    sem    = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 1

    rng = MersenneTwister(9100 + sem)
    umbral = 2.5 * log2(m)
    L = round(Int, log2(m))
    ts = [L, 2L, 3L, 4L]                     # el rango [log2 m, 4 log2 m] de (C-A)
    tablas = Dict(t => tabla_kraw(t, m) for t in ts)
    t_obj = 2L                               # el que optimiza el adversario

    println("★ ADVERSARIO contra Q_t = E[g~^2]*m   (formula cerrada exacta, Krawtchouk)")
    println("  m=$m  modo=$modo  pasos=$pasos  sem=$sem   hom umbral = $(round(umbral,digits=1))")
    println("  t barridos: $ts   (optimiza t = $t_obj)")
    println("  CRITERIOS v2: decide el ESCALADO de max Q en m (log-log sobre 64..512),")
    println("  no una constante. Referencia sana: Q ~ hom ~ $(round(umbral, digits=1)).")

    # (V) verdad y (D) dientes
    for nb in ("gnp", "2cliques")
        A = hostB(nb, m, 7)
        qs = [round(Q_exacto(A, m, t, tablas[t]), digits=3) for t in ts]
        println("  ($(nb == "gnp" ? "V" : "D")) $nb: Q = $qs   (esperado: $(nb=="gnp" ? "~1,0" : "~$m"))")
        flush(stdout)
    end

    A = hostB("gnp", m, 6000 + sem)
    Q = Q_exacto(A, m, t_obj, tablas[t_obj])
    h = hom_greedy(A, m, rng)
    pen(hh) = modo == "cramsey" ? 1.20 * max(0.0, hh - umbral) : 0.0
    E = Q - pen(h)
    mejorQ = Q; mejorH = h; mejorA = copy(A); mejorE = E
    @printf("  arranque gnp: Q = %.3f  hom_greedy = %d\n\n", Q, h)
    flush(stdout)

    # ⚠ INSTRUMENTO CORREGIDO (los criterios NO se tocan). Dos arreglos, los dos por falta
    # de PODER medida en la corrida del 17/08 (Q se quedo en 1,000 los 4000 pasos):
    #  (a) T0 = 0,6 con incrementos de ~1e-3 es paseo aleatorio puro. T0 baja a 0,01.
    #  (b) voltear UNA arista no puede crear casi-gemelos. Se agrega el movimiento que SI
    #      los crea: COPIAR PARCIALMENTE la fila de u sobre la de v. Sin ese movimiento el
    #      adversario no puede alcanzar la familia que romperia la estabilidad, y un "no
    #      encontro" no significaria nada.
    T0, T1 = 0.05, 0.001
    for s in 1:pasos
        T = T0 * (T1/T0)^(s/pasos)
        i = rand(rng, 1:m); j = rand(rng, 1:m)
        i == j && continue
        deshacer = Tuple{Int,Int}[]
        r = rand(rng)
        if r < 0.35
            A[i,j] = !A[i,j]; A[j,i] = A[i,j]
            push!(deshacer, (i,j))
        elseif r < 0.6
            cuantos = rand(rng, 1:max(2, m ÷ 8))
            for _ in 1:cuantos
                w = rand(rng, 1:m)
                (w == i || w == j) && continue
                if A[j,w] != A[i,w]
                    A[j,w] = A[i,w]; A[w,j] = A[j,w]
                    push!(deshacer, (j,w))
                end
            end
        else
            # ★ COPIA DE FILA ENTERA: crea un GEMELO EXACTO en UN paso. Sin esto el paisaje
            # es una aguja en un pajar (copiar m/8 posiciones deja rho ~ 0,12, y 0,12^t ~ 0:
            # CERO gradiente) y el recocido no tiene poder — medido dos veces, 17/08.
            for w in 1:m
                (w == i || w == j) && continue
                if A[j,w] != A[i,w]
                    A[j,w] = A[i,w]; A[w,j] = A[j,w]
                    push!(deshacer, (j,w))
                end
            end
        end
        isempty(deshacer) && continue
        Q2 = Q_exacto(A, m, t_obj, tablas[t_obj])
        h2 = hom_greedy(A, m, rng; reinicios = 14)   # ⚠ con 3 el adversario
        # explotaba la subestimacion del greedy: los mejores grafos daban hom 28 y 32 con
        # umbrales 15 y 20. Sube a 14 reinicios y la penalizacion se endurece.
        # ⚠ RESTRICCION DURA. La penalizacion blanda NO restringe: es un peaje. Medido el
        # 17/08 — a m=64 con 30k pasos el adversario alcanzo Q = 64,0 (el maximo) pagando
        # hom = 63 contra umbral 15, porque 1,20*(63-15) = 58 < 63 de ganancia. Con
        # rechazo duro la busqueda se queda DENTRO de la clase por construccion.
        if modo == "cramsey" && h2 > umbral
            for (a,b) in deshacer
                A[a,b] = !A[a,b]; A[b,a] = A[a,b]
            end
            continue
        end
        E2 = Q2 - pen(h2)
        if E2 >= E || rand(rng) < exp((E2 - E)/T)
            E = E2; Q = Q2; h = h2
            if E > mejorE
                mejorE = E; mejorQ = Q2; mejorH = h2; mejorA = copy(A)
            end
        else
            for (a,b) in deshacer
                A[a,b] = !A[a,b]; A[b,a] = A[a,b]
            end
        end
        if s % 400 == 0
            @printf("  paso %d/%d T=%.4f  Q=%.3f  hom=%d  mejorQ=%.3f\n",
                    s, pasos, T, Q, h, mejorQ)
            flush(stdout)
        end
    end

    hf = hom_greedy(mejorA, m, rng; reinicios = 40)
    println("\n=== RESULTADO ===")
    @printf(" mejor Q(t=%d) = %.3f   hom_greedy(40 reinicios) = %d   umbral = %.1f\n",
            t_obj, mejorQ, hf, umbral)
    println("\n (C-D) el barrido en t sobre el grafo adversario:")
    @printf(" %6s %12s %14s\n", "t", "Q_t", "vs generico")
    for t in ts
        q = Q_exacto(mejorA, m, t, tablas[t])
        @printf(" %6d %12.4f %14.2f x\n", t, q, q)
        flush(stdout)
    end
    println("\n VEREDICTO (criterios v2: decide EL ESCALADO en m, no la constante):")
    if modo != "cramsey"
        println(" (P) control de PODER: Q libre = $(round(mejorQ, digits=3)).",
                mejorQ >= 10 ? "  ✓ el instrumento TIENE poder" :
                "  ✗✗ SIN PODER: las corridas con restriccion NO DECIDEN NADA")
    else
        val = hf <= umbral ? "VALIDA" : "COTA-SUP(hom $hf > $(round(umbral,digits=1)))"
        println(" AJUSTE| $m $(round(mejorQ, digits=4)) $hf $(round(umbral, digits=2)) $val")
        println(" (las lineas AJUSTE| se juntan sobre m = 64..512 y se ajusta log-log:")
        println("  pendiente >= 0,25 con R^2 >= 0,9 ⟹ (C-A) MUERE; pendiente -> 0 ⟹ (C-B) sostiene)")
    end
    println(" ⚠ hom es GREEDY = cota INFERIOR. Certificar el grafo final con CP-SAT (R1_hom.py).")
    open("grafo_adv_m$(m)_s$(sem).txt", "w") do io
        println(io, m)
        for u in 1:m
            println(io, join([mejorA[u,v] ? "1" : "0" for v in 1:m]))
        end
    end
    println("grafo guardado: grafo_adv_m$(m)_s$(sem).txt  (para certificar hom con CP-SAT)")
    println("hex: ", join([string(sum(UInt128(mejorA[u,v]) << (v-1) for v in 1:min(m,128)), base=16) for u in 1:min(m,8)], ","), " ...")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main41()
end
