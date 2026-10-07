# Validacion de O2_F.jl contra fuerza bruta (n <= 13) y conteo exhaustivo. O2, sin gate.
include("O2_F.jl")
using Random

function bruto(g::Grafo)
    n = g.n; best = 0; cnt = zeros(Int, n)
    for S in W(1):W((1 << n) - 1)
        if esregular(g, S)
            s = pc(S); best = max(best, s); cnt[s] += 1
        end
    end
    best, cnt
end

function main()
    rng = MersenneTwister(1)
    malos = 0; tot = 0
    for rep in 1:400
        n = rand(rng, 4:13); p = rand(rng, [0.2, 0.35, 0.5, 0.65, 0.8])
        g = gnp(n, p, rng)
        F, S, d = Fexacto(g)
        Fb, cnt = bruto(g)
        ok = F == Fb && esregular(g, S) && pc(S) == F
        for k in 3:n
            ok &= contar(g, k) == cnt[k]
        end
        tot += 1
        ok || (malos += 1; println("FALLA n=$n p=$p F=$F Fb=$Fb"))
    end
    println("validacion bruta: $malos fallas / $tot grafos (F, testigo y conteos por tamano)")
    flush(stdout)
    # tiempos a n = 20..40 en G(n,1/2)
    for n in (20, 24, 28, 32, 36, 40)
        ts = Float64[]; Fs = Int[]
        for r in 1:5
            g = gnp(n, 0.5, rng)
            t = @elapsed (F, _, _) = Fexacto(g)
            push!(ts, t); push!(Fs, F)
        end
        println("n=$n  F(G(n,1/2)) = $Fs  t(s) = $(round.(ts, digits=4))"); flush(stdout)
    end
end
main()
