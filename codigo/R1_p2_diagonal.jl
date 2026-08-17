# (P-2) en la DIAGONAL — y resulta ser el objeto de Erdos-McKay / KSSS.
#
# LA IDENTIDAD (Cuenta, de una linea): sobre theta = t*1,
#     sum_{i<j} (th_i + th_j) A_{v_i v_j} = 2t * #aristas(tupla)
# asi que
#     Phi(t*1) / Phi(0) = E[ e(2t * E(S)) ]
# es la FUNCION CARACTERISTICA del numero de aristas de un subgrafo inducido aleatorio.
#
# ⟹ (P-2) restringida a la diagonal ES la anticoncentracion del conteo de aristas en
#    subgrafos inducidos, que es exactamente la conjetura de Erdos-McKay — probada por
#    Kwan-Sah-Sauermann-Sawhney (2023) para grafos C-Ramsey.
#
# Y ademas resuelve el limite de tamano: esto se estima por MONTE CARLO sobre tuplas, sin
# contar conjuntos regulares, asi que corre a m grande — que es justo lo que la ley de
# intercambio necesitaba y el conteo exhaustivo no permitia.
#
# CONTROLES (fijados antes de medir):
#   (V) verdad:   gnp debe dar |chi(t)| chico salvo en t = 0 y t = 1/2
#   (D) dientes:  2cliques y bipartito deben mostrar picos ESPURIOS en t = 1/4 y 3/4
#                 (verificado antes por enumeracion exacta a m=10)

using Printf, Random

function host_grande(nombre::String, m::Int, semilla::Int)
    rng = MersenneTwister(semilla)
    A = falses(m, m)
    if nombre == "gnp"
        for i in 1:m, j in (i+1):m
            e = rand(rng) < 0.5
            A[i, j] = e; A[j, i] = e
        end
    elseif nombre == "2cliques"
        h = m ÷ 2
        for i in 1:m, j in (i+1):m
            e = (i <= h) == (j <= h)
            A[i, j] = e; A[j, i] = e
        end
    elseif nombre == "bipartito"
        h = m ÷ 2
        for i in 1:m, j in (i+1):m
            e = (i <= h) != (j <= h)
            A[i, j] = e; A[j, i] = e
        end
    elseif nombre == "clique_plantada"
        k = round(Int, 3 * log2(m))            # hom ~ 3 log2 m: C-Ramsey con constante 3
        for i in 1:m, j in (i+1):m
            e = (i <= k && j <= k) ? true : (rand(rng) < 0.5)
            A[i, j] = e; A[j, i] = e
        end
    elseif nombre == "clique_grande"
        k = round(Int, sqrt(m))                # hom ~ sqrt(m): FUERA de la clase
        for i in 1:m, j in (i+1):m
            e = (i <= k && j <= k) ? true : (rand(rng) < 0.5)
            A[i, j] = e; A[j, i] = e
        end
    else
        error("host $nombre")
    end
    A
end

"""chi(t) = E[e(2t E(S))] estimado por MC sobre y-subconjuntos."""
function chi_diagonal(A, m::Int, y::Int, ts::Vector{Float64}, muestras::Int, rng)
    acc = [ComplexF64(0) for _ in ts]
    idx = zeros(Int, y)
    for _ in 1:muestras
        for i in 1:y
            while true
                v = rand(rng, 1:m)
                rep = false
                for j in 1:(i-1)
                    idx[j] == v && (rep = true; break)
                end
                rep || (idx[i] = v; break)
            end
        end
        E = 0
        @inbounds for i in 1:y, j in (i+1):y
            A[idx[i], idx[j]] && (E += 1)
        end
        for (k, t) in enumerate(ts)
            acc[k] += cis(4π * t * E)
        end
    end
    [abs(a) / muestras for a in acc]
end

function main21()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [64, 256, 1024]
    muestras = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 200_000
    nombres = ["gnp", "clique_plantada", "clique_grande", "2cliques", "bipartito"]
    ts = [0.0, 0.125, 0.25, 0.3333, 0.375, 0.5, 0.625, 0.75]
    println("(P-2) en la diagonal: |chi(t)| = |E[e(2t E(S))]|, la func. caracteristica del")
    println("numero de ARISTAS de un subgrafo inducido aleatorio = objeto de Erdos-McKay/KSSS")
    println("MC con $muestras tuplas; piso de ruido ~ 1/sqrt(muestras) = ",
            round(1 / sqrt(muestras), digits = 5), "\n")
    rng = MersenneTwister(20260817)
    for m in ms
        y = max(6, round(Int, 2 * log2(m)))
        println("=== m = $m   y = $y ===")
        print(rpad("host", 18))
        for t in ts
            print(rpad("t=$(round(t, digits=3))", 10))
        end
        println()
        for nb in nombres
            A = host_grande(nb, m, 7)
            v = chi_diagonal(A, m, y, ts, muestras, rng)
            print(rpad(nb, 18))
            for x in v
                print(rpad(round(x, digits = 4), 10))
            end
            println()
            flush(stdout)
        end
        println()
    end
    println("LECTURA: (V) gnp chico salvo t=0 y t=1/2.  (D) 2cliques/bipartito con picos")
    println("espurios. Y si 'clique_plantada' (hom ~ 3log2m, C-Ramsey) NO muestra picos")
    println("mientras 'clique_grande' (hom ~ sqrt m, fuera) SI, entonces la ley de")
    println("intercambio queda testeada a m grande — que es lo que el conteo no permitia.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main21()
end
