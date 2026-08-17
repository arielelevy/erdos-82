# (P-2) OFF-DIAGONAL a escala — el test que el conteo exhaustivo no permitia.
#
# Por que off-diagonal: la restriccion diagonal theta = t*1 da la funcion caracteristica
# del numero de aristas (= objeto de Erdos-McKay / KSSS), pero MEDIDO no captura al
# adversario: un clique plantado de tamano sqrt(m) —bien fuera de la clase— no mueve la
# diagonal (|chi| = 0,002, igual que gnp). ⟹ el adversario opera fuera de la diagonal.
#
# QUE MIDE: S(G) := max_{theta lejos de {0, 1/2*1}} |Phi(theta)| / Phi(0), donde
#     Phi(theta) = sum_{tuplas} e( sum_{i<j} (th_i + th_j) A_{v_i v_j} )
# estimado por MONTE CARLO sobre tuplas (no hay que contar conjuntos regulares) ⟹ corre a
# m grande. El maximo en theta se busca por recocido sobre theta.
#
# S(G) es exactamente lo que (P-2) necesita acotar: si S(G) es chico, el error de la
# expansion de Fourier es chico y el conteo alcanza su prediccion.
#
# CONTROLES (fijados antes de medir):
#   (V) verdad:   gnp debe dar S ~ piso de MC (1/sqrt(muestras)); si da mucho mas, el
#                 buscador de theta esta sobreajustando el ruido y no se lee nada.
#   (D) dientes:  2cliques y bipartito deben dar S ~ 1.
#   (P) la ley:   comparar S para hom ~ 3log2m (dentro) contra hom ~ m^0,5 (fuera).
#                 Si S(dentro) se queda en el piso mientras S(fuera) sube, la ley de
#                 intercambio queda testeada A ESCALA, que es lo que faltaba.

using Printf, Random, Base.Threads

function host_g(nombre::String, m::Int, semilla::Int)
    rng = MersenneTwister(semilla)
    A = falses(m, m)
    k_pl = max(2, round(Int, 3 * log2(m)))
    k_gr = max(2, round(Int, sqrt(m)))
    for i in 1:m, j in (i+1):m
        e = if nombre == "gnp"
                rand(rng) < 0.5
            elseif nombre == "2cliques"
                (i <= m ÷ 2) == (j <= m ÷ 2)
            elseif nombre == "bipartito"
                (i <= m ÷ 2) != (j <= m ÷ 2)
            elseif nombre == "clique3log"
                (i <= k_pl && j <= k_pl) ? true : rand(rng) < 0.5
            elseif nombre == "cliqueSqrt"
                (i <= k_gr && j <= k_gr) ? true : rand(rng) < 0.5
            elseif nombre == "indepSqrt"
                (i <= k_gr && j <= k_gr) ? false : rand(rng) < 0.5
            elseif nombre == "umbral"
                i + j > m
            else
                error("host $nombre")
            end
        A[i, j] = e; A[j, i] = e
    end
    A
end

"""|Phi(theta)|/Phi(0) estimado por MC sobre tuplas."""
function phi_mc(A, m::Int, y::Int, th::Vector{Float64}, muestras::Int, rng)
    acc = ComplexF64(0)
    idx = zeros(Int, y)
    for _ in 1:muestras
        for i in 1:y
            while true
                v = rand(rng, 1:m)
                rep = false
                for j in 1:(i-1)
                    if idx[j] == v
                        rep = true
                        break
                    end
                end
                if !rep
                    idx[i] = v
                    break
                end
            end
        end
        s = 0.0
        @inbounds for i in 1:y, j in (i+1):y
            A[idx[i], idx[j]] && (s += th[i] + th[j])
        end
        acc += cis(2π * s)
    end
    abs(acc) / muestras
end

"""distancia al punto dual mas cercano ({0,1/2}*1, modulo 1 y modulo permutaciones)."""
function lejos_de_duales(th)
    d0 = maximum(min(abs(t), abs(t - 1.0)) for t in th)
    dh = maximum(abs(t - 0.5) for t in th)
    max(min(d0, dh), 0.0) >= 0.08
end

"""S(G) = max sobre theta (lejos de los duales) de |Phi|/Phi(0), por recocido en theta."""
function S_de(A, m, y, muestras, pasos, rng)
    th = [rand(rng) for _ in 1:y]
    while !lejos_de_duales(th)
        th = [rand(rng) for _ in 1:y]
    end
    v = phi_mc(A, m, y, th, muestras, rng)
    mejor = v; mth = copy(th)
    T0, T1 = 0.15, 0.005
    for t in 1:pasos
        T = T0 * (T1 / T0)^(t / pasos)
        i = rand(rng, 1:y)
        old = th[i]
        th[i] = mod(th[i] + T * randn(rng), 1.0)
        if !lejos_de_duales(th)
            th[i] = old
            continue
        end
        v2 = phi_mc(A, m, y, th, muestras, rng)
        if v2 >= v || rand(rng) < exp((v2 - v) / (0.02 * T / T0))
            v = v2
            v > mejor && (mejor = v; mth = copy(th))
        else
            th[i] = old
        end
    end
    (mejor, mth)
end

function main22()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [64, 256, 1024]
    muestras = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 40_000
    pasos = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 300
    nombres = ["gnp", "clique3log", "cliqueSqrt", "indepSqrt", "2cliques", "bipartito", "umbral"]
    println("(P-2) OFF-DIAGONAL: S(G) = max_{theta lejos de los duales} |Phi|/Phi(0)")
    println("MC con $muestras tuplas por evaluacion, $pasos pasos de recocido en theta")
    println("piso de MC ~ 1/sqrt(muestras) = ", round(1/sqrt(muestras), digits=5), "\n")
    for m in ms
        y = max(6, round(Int, 2 * log2(m)))
        println("=== m = $m   y = $y   (hom plantado: 3log2m = $(round(Int,3*log2(m))), sqrt m = $(round(Int,sqrt(m)))) ===")
        @printf(" %-13s %10s %10s   %s\n", "host", "S(G)", "S/piso", "veredicto")
        for nb in nombres
            A = host_g(nb, m, 11)
            rng = MersenneTwister(hash((nb, m)) % 100000)
            (s, th) = S_de(A, m, y, muestras, pasos, rng)
            piso = 1 / sqrt(muestras)
            @printf(" %-13s %10.4f %10.1f   %s\n", nb, s, s / piso,
                    s > 0.25 ? "★ DEGENERA (dual espurio)" :
                    (s > 8 * piso ? "senal por encima del piso" : "en el piso — sin degeneracion"))
            flush(stdout)
        end
        println()
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main22()
end
