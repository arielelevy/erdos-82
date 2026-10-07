# O2_Finc_validar.jl — (1) validacion de O2_Finc.jl contra Fexacto completo en switches aleatorios,
# (2) cronometro de la decision incremental a n = 24..48 en grafos DM-aditivos (F chico relativo).
# O2, sin gate. uso: julia O2_Finc_validar.jl
include("O2_Finc.jl")
using Random
adjb(g, i, j) = (g.adj[i] >> (j - 1)) & 1 == 1
function switch_aleatorio(g, rng)
    n = g.n
    while true
        a, b, c, d = rand(rng, 1:n, 4)
        if length(unique((a, b, c, d))) == 4 && adjb(g, a, b) && adjb(g, c, d) && !adjb(g, a, d) && !adjb(g, c, b)
            return (a, b, c, d)
        end
    end
end
function aplicar_sw!(g, s)
    a, b, c, d = s
    flip!(g, a, b); flip!(g, c, d); flip!(g, a, d); flip!(g, c, b)
end
dm(n, rng) = (g = Grafo(n, zeros(W, n)); for i in 1:n, j in i+1:n; rand(rng) < (i + j) / (2n) && flip!(g, i, j); end; g)

function validar()
    rng = MersenneTwister(11); malos = 0; tot = 0; nle = 0
    for rep in 1:600
        n = rand(rng, 10:22); g = rand(rng) < 0.5 ? gnp(n, 0.5, rng) : dm(n, rng)
        F = Fexacto(g)[1]
        cap = F + rand(rng, 0:1)                      # F(G) <= cap
        s = switch_aleatorio(g, rng); aplicar_sw!(g, s)
        a, b, c, d = s
        inc = F_le_cap(g, ((a, b), (c, d), (a, d), (c, b)), cap)
        ref = Fexacto(g)[1] <= cap
        tot += 1; nle += ref
        inc == ref || (malos += 1; println("FALLA n=$n cap=$cap inc=$inc ref=$ref"))
    end
    println("validacion incremental: $malos fallas / $tot switches ($nle con F'<=cap, $(tot-nle) con F'>cap)"); flush(stdout)
end

function cronometro()
    for n in (24, 32, 40, 48)
        rng = MersenneTwister(n)
        g = dm(n, rng)
        tF = @elapsed F = Fexacto(g)[1]
        ts = Float64[]; nsi = 0
        for k in 1:40
            s = switch_aleatorio(g, rng); aplicar_sw!(g, s); a, b, c, d = s
            t = @elapsed r = F_le_cap(g, ((a, b), (c, d), (a, d), (c, b)), F)
            push!(ts, t)
            r ? (nsi += 1) : aplicar_sw!(g, (a, d, c, b))   # si rompe el cap, deshacer (cadena restringida)
        end
        sort!(ts)
        println("n=$n F(DM)=$F (Fexacto $(round(tF,digits=2)) s)  incremental: mediana=$(round(ts[20],digits=4)) s  p90=$(round(ts[36],digits=4)) s  max=$(round(ts[end],digits=4)) s  aceptados=$nsi/40")
        flush(stdout)
    end
end
validar(); cronometro()
