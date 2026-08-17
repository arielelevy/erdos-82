# ★★★ LA LEY DE INTERCAMBIO:  ¿cuanto hom cuesta cada unidad de sesgo de capa?
#
# Tres corridas mostraron que pelear con la RESTRICCION no sirve: el greedy es cota
# inferior, subestima, y el adversario lo explota (hom real 23-33 contra umbrales 17,5-20,
# certificado OPTIMO por CP-SAT). Asi que se cambia el diseno:
#
#     en vez de RESTRINGIR hom y leer Q,  se BARRE un objetivo de hom y se MIDE el par
#     (hom certificado, max Q).  La curva Q(hom) es la ley de intercambio.
#
# Es inmune al problema del greedy: el greedy sirve para EMPUJAR hacia el objetivo durante
# el recocido, y el valor que se REPORTA sale de CP-SAT sobre el grafo guardado.
#
# Es el mismo patron que la ley de intercambio de (RAM) ("hundir el conteo de banda por e^t
# cuesta hom >~ 6 + 1,7t").
#
# ═══ CRITERIOS, ANTES DE MEDIR ═══
#   (L-A) MUERE si la curva alcanza Q >= 0,1 m en hom <= 2,5 log2 m (o sea: se puede
#         romper la estabilidad DENTRO de la clase C-Ramsey).
#   (L-B) SOSTIENE si Q(hom = 2,5 log2 m) = O(log m) y la curva sube LENTO — en particular
#         si hace falta hom = Omega(m^c) para llegar a Q = 0,1 m.
#   (L-C) Y se reporta la FORMA: donde esta el codo, y con que hom se llega a Q = m/2.
#
# ═══ CONTROLES ═══
#   (V) gnp da Q = 1,0 (el generico) con hom ~ 2 log2 m.
#   (D) 2cliques da Q ~ m con hom = m/2: el extremo de la curva, conocido.
#   (P) el objetivo hom = m/2 debe alcanzar Q >> 1, o el recocido no tiene poder.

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

tabla_kraw(t, m) = [kraw_norm(t, k, m) for k in 0:m]

function Q_exacto(A, m, tabla)
    s = 0.0
    for u in 1:m
        ru = A[u, :]
        for v in 1:m
            s += tabla[(u == v ? 0 : count(ru .⊻ A[v, :])) + 1]
        end
    end
    s / m
end

function hom_greedy(A, m, rng; reinicios = 20)
    mejor = 0
    d = [count(A[v, :]) for v in 1:m]
    ordenes = Any[sortperm(d), sortperm(-d)]
    for _ in 1:reinicios
        push!(ordenes, randperm(rng, m))
    end
    for ord in ordenes
        ind = Int[]; cl = Int[]
        for v in ord
            all(!A[v, u] for u in ind) && push!(ind, v)
            all(A[v, u] for u in cl) && push!(cl, v)
        end
        mejor = max(mejor, length(ind), length(cl))
    end
    mejor
end

function main42()
    m     = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 256
    pasos = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 4000
    sem   = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 1

    rng = MersenneTwister(9500 + sem)
    L = round(Int, log2(m))
    t_obj = 2L
    tabla = tabla_kraw(t_obj, m)
    umbral_cr = 2.5 * log2(m)

    println("★★★ LEY DE INTERCAMBIO  Q(hom)   m=$m  t=$t_obj  sem=$sem")
    println("  umbral C-Ramsey = $(round(umbral_cr, digits=1))   Q generico = 1   Q maximo = $m")
    # (V) y (D)
    Ag = hostB("gnp", m, 7); A2 = hostB("2cliques", m, 7)
    println("  (V) gnp:      Q = $(round(Q_exacto(Ag, m, tabla), digits=3))  hom_gr = $(hom_greedy(Ag, m, rng))")
    println("  (D) 2cliques: Q = $(round(Q_exacto(A2, m, tabla), digits=3))  hom = $(m÷2)")
    println()
    @printf(" %10s %10s %12s %10s %14s\n", "hom objet.", "hom_gr", "max Q", "Q/m", "archivo")
    flush(stdout)

    objetivos = unique([round(Int, umbral_cr), round(Int, 1.5umbral_cr),
                        round(Int, 2umbral_cr), round(Int, 3umbral_cr),
                        m ÷ 8, m ÷ 4, m ÷ 2])
    sort!(objetivos)
    A = hostB("gnp", m, 6500 + sem)
    for obj in objetivos
        Q = Q_exacto(A, m, tabla); h = hom_greedy(A, m, rng)
        # penalizacion de DOS LADOS: mantiene hom EN el objetivo, no debajo.
        # El peso escala con m porque la ganancia posible en Q escala con m (leccion del
        # 17/08: con peso fijo 1,20 el adversario paga el peaje y viola por 3x).
        w = max(2.0, m / 20)
        E = Q - w * abs(h - obj)
        mejorQ = -Inf; mejorA = copy(A); mejorH = h
        T0, T1 = 0.08, 0.002
        for s in 1:pasos
            T = T0 * (T1/T0)^(s/pasos)
            i = rand(rng, 1:m); j = rand(rng, 1:m)
            i == j && continue
            deshacer = Tuple{Int,Int}[]
            r = rand(rng)
            if r < 0.4
                A[i,j] = !A[i,j]; A[j,i] = A[i,j]; push!(deshacer, (i,j))
            else
                for w2 in 1:m
                    (w2 == i || w2 == j) && continue
                    if A[j,w2] != A[i,w2]
                        A[j,w2] = A[i,w2]; A[w2,j] = A[j,w2]; push!(deshacer, (j,w2))
                    end
                end
            end
            isempty(deshacer) && continue
            Q2 = Q_exacto(A, m, tabla); h2 = hom_greedy(A, m, rng; reinicios = 6)
            E2 = Q2 - w * abs(h2 - obj)
            if E2 >= E || rand(rng) < exp((E2 - E)/T)
                E = E2; Q = Q2; h = h2
                if abs(h2 - obj) <= 1 && Q2 > mejorQ
                    mejorQ = Q2; mejorA = copy(A); mejorH = h2
                end
            else
                for (a,b) in deshacer
                    A[a,b] = !A[a,b]; A[b,a] = A[a,b]
                end
            end
        end
        arch = "ley_m$(m)_obj$(obj)_s$(sem).txt"
        open(arch, "w") do io
            println(io, m)
            for u in 1:m
                println(io, join([mejorA[u,v] ? "1" : "0" for v in 1:m]))
            end
        end
        @printf(" %10d %10d %12.4f %10.4f %14s\n", obj, mejorH,
                mejorQ == -Inf ? NaN : mejorQ, (mejorQ == -Inf ? NaN : mejorQ)/m, arch)
        flush(stdout)
    end
    println("\n⚠ el hom de la tabla es GREEDY. Certificar TODOS los archivos con")
    println("  python3 certificar_hom.py 120 ley_m$(m)_*.txt   y leer la curva con ESE hom.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main42()
end
