# S_struct(G): el detector de duales espurios ARREGLADO — sin recocido a ciegas.
#
# EL DEFECTO QUE ARREGLA (verificado, R1_p2_aguja.jl): el recocido en theta de
# R1_p2_offdiag / R1_p2_banda es CIEGO a duales exactos. A m=128, y=21 la verdad vale
# |Phi(1/4 * 1)|/Phi(0) = 1,0000 (el maximo posible) y el recocido informa 0,0105, o sea
# "en el piso, sin degeneracion". La ceguera crece con y porque el dual es un PUNTO en un
# espacio de dimension y.
#
# EL ARREGLO, y sale de un teorema que este repo ya probo. (P-3) completa dice que si
# |Phi(theta)| = Phi(0) entonces psi_ij = th_i + th_j en {0, 1/2} para todo par, y de ahi
# que O todos los th_i estan en {0,1/2} O todos en {1/4,3/4}. Ademas Phi es SIMETRICA en
# las coordenadas de theta (la suma es sobre tuplas ORDENADAS de vertices distintos), asi
# que de un patron de dos valores solo importa CUANTAS coordenadas toman el valor alto.
# ⟹ la lista completa de candidatos a dual exacto tiene O(y) puntos, no 4^y:
#
#     (a) diagonal      t*1 con t = p/q racional, q <= QMAX   (Lema 11: q >= 3)
#     (b) dos valores   w coordenadas en b, y-w en a, con (a,b) par de {0,1/4,1/2,3/4}
#
# Se evalua la lista entera en grueso (pocas muestras: distinguir 1,00 de 0,02 es facil),
# se refinan los mejores, y se recocina LOCALMENTE alrededor del mejor para agarrar
# casi-duales. El recocido deja de ser el buscador y pasa a ser el refinador.
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (F-1) PODER, y esta vez es una VERDAD CONOCIDA, no una expectativa: en 2cliques y
#        bipartito con y IMPAR, e(S) = C(y,2) - a(y-a) es constante mod 2 (a(y-a) es par
#        cuando y es impar) ⟹ S = 1,0000 EXACTO en theta = 1/4 * 1. El instrumento tiene
#        que devolver 1,00 en TODOS esos casos. Si falla uno, esta roto y no se lee nada.
#  (F-2) VERDAD: gnp tiene que quedarse en el piso de MC en toda la banda.
#  (F-3) LECTURA: con (F-1) y (F-2) pasando, se leen los hosts DENTRO de la clase
#        (clique3log) y los de afuera (cliqueSqrt, indepSqrt, umbral) a lo largo de la
#        banda y en las dos paridades de y.
#  (F-4) LO QUE SIGUE SIN PODER HACER: la lista cubre los duales EXACTOS (por (P-3)). Un
#        casi-dual que no este cerca de ningun candidato de la lista sigue invisible, y el
#        piso de MC sigue MUY por encima del blanco de (P-2). Sigue siendo cota inferior,
#        pero ahora con un poder DEMOSTRABLE (F-1) en vez de ninguno.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random, Base.Threads

include("R1_p2_banda.jl")   # host_g, phi_mc, lejos_de_duales

const QMAX = 12

"""la lista completa de candidatos a dual espurio, con su etiqueta."""
function candidatos(y::Int)
    out = Tuple{Vector{Float64},String}[]
    for q in 3:QMAX, p in 1:(q-1)
        gcd(p, q) == 1 || continue
        t = p / q
        (abs(t) < 1e-9 || abs(t - 0.5) < 1e-9) && continue
        th = fill(t, y)
        lejos_de_duales(th) && push!(out, (th, "diag $p/$q"))
    end
    vals = [0.0, 0.25, 0.5, 0.75]
    nom = ["0", "1/4", "1/2", "3/4"]
    for ia in 1:4, ib in 1:4
        ia < ib || continue
        for w in 1:(y-1)
            th = fill(vals[ia], y)
            for i in 1:w
                th[i] = vals[ib]
            end
            lejos_de_duales(th) && push!(out, (th, "$(nom[ia])^$(y-w)|$(nom[ib])^$w"))
        end
    end
    out
end

"""S_struct: escaneo grueso de la lista + refinamiento + recocido LOCAL."""
function S_struct(A, m, y, muestras, rng)
    idx = zeros(Int, y)
    cand = candidatos(y)
    grueso = max(1000, muestras ÷ 20)
    vals = Vector{Float64}(undef, length(cand))
    for (i, (th, _)) in enumerate(cand)
        vals[i] = phi_mc(A, m, y, th, grueso, rng, idx)
    end
    orden = sortperm(vals, rev = true)
    mejor = -1.0; met = ""
    for i in orden[1:min(5, length(orden))]
        v = phi_mc(A, m, y, cand[i][1], muestras, rng, idx)
        if v > mejor
            mejor = v; met = cand[i][2]
        end
    end
    # recocido LOCAL alrededor del mejor candidato (agarra casi-duales)
    th = copy(cand[orden[1]][1])
    v = phi_mc(A, m, y, th, muestras, rng, idx)
    for t in 1:60
        T = 0.03 * (0.2)^(t / 60)
        i = rand(rng, 1:y)
        old = th[i]
        th[i] = mod(th[i] + T * randn(rng), 1.0)
        if !lejos_de_duales(th)
            th[i] = old; continue
        end
        v2 = phi_mc(A, m, y, th, muestras, rng, idx)
        if v2 >= v
            v = v2
            if v > mejor
                mejor = v; met = cand[orden[1]][2] * "+local"
            end
        else
            th[i] = old
        end
    end
    (mejor, met, length(cand))
end

function main()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [128, 256, 512, 1024, 2048, 4096]
    muestras = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 40_000
    nombres = ["gnp", "clique3log", "cliqueSqrt", "indepSqrt", "2cliques", "bipartito", "umbral"]
    piso = 1 / sqrt(muestras)
    salida = get(ENV, "SALIDA2", "p2_estruct_res.txt")
    io = open(salida, "a")
    cab = @sprintf("S_struct — muestras=%d piso=%.5f QMAX=%d hilos=%d", muestras, piso, QMAX, nthreads())
    println(cab); println(io, cab); flush(io)
    lk = ReentrantLock()
    for m in ms
        esc = escalas(m)
        @printf("\n=== m = %d   sqrt m = %.1f   escalas: %s ===\n",
                m, sqrt(m), join([string(e[1]) for e in esc], ","))
        @printf(" %-11s %5s %4s %9s %8s  %-16s %s\n",
                "host", "y", "par", "S_struct", "S/piso", "donde", "escala")
        flush(stdout)
        As = Dict(nb => host_g(nb, m, 11) for nb in nombres)
        trab = [(nb, y, et) for (y, et) in esc for nb in nombres]
        res = Vector{Any}(undef, length(trab))
        @threads for t in 1:length(trab)
            (nb, y, et) = trab[t]
            rng = MersenneTwister(hash((nb, m, y, 7)) % 100000000)
            (s, donde, nc) = S_struct(As[nb], m, y, muestras, rng)
            res[t] = (nb, y, et, s, donde, nc)
            lock(lk) do
                @printf(io, "%d\t%s\t%d\t%.6f\t%s\t%s\n", m, nb, y, s, donde, et)
                flush(io)
            end
        end
        for (y, et) in esc, nb in nombres
            for r in res
                if r[1] == nb && r[2] == y
                    @printf(" %-11s %5d %4s %9.4f %8.1f  %-16s %s\n",
                            r[1], r[2], isodd(r[2]) ? "imp" : "par", r[4], r[4] / piso, r[5], r[3])
                end
            end
        end
        flush(stdout)
    end
    close(io)
    println("\n(F-1) 2cliques/bipartito con y IMPAR deben dar 1,0000 en 1/4^0|... (dual exacto).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
