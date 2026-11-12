# F5_modular_emitir.jl — emite los cocientes primos de todos los grafos n<=6 (y 1024 muestras n=7,8,9, misma
# semilla que C1_PRIMO_RED: no hace falta, se muestrea aparte) para F5_modular_validar.py. F5, sin gate.
include("F5_modular.jl")
function emitir(io, n, code, g)
    raiz = descomponer(g, collect(1:n))
    qs = cocientes_primos(raiz)
    body = join([join(string.(Int.(q.adj)), ",") for q in qs], ";")
    println(io, "$n $code|$body")
end
open(ARGS[1], "w") do io
    for n in 1:6
        es = [(u, v) for u in 1:n for v in u+1:n]
        for code in 0:(1 << length(es))-1
            g = Grafo(n, zeros(W, n))
            for (j, (u, v)) in enumerate(es)
                (code >> (j - 1)) & 1 == 1 && flip!(g, u, v)
            end
            emitir(io, n, code, g)
        end
    end
    rng = MersenneTwister(5)
    for n in (7, 8, 9), _ in 1:300
        es = [(u, v) for u in 1:n for v in u+1:n]
        code = 0; g = Grafo(n, zeros(W, n))
        for (j, (u, v)) in enumerate(es)
            if rand(rng) < 0.5; code |= 1 << (j - 1); flip!(g, u, v); end
        end
        emitir(io, n, code, g)
    end
end
println("emitido")
