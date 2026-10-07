# O2_modelos.jl — F exacto de muestras de modelos aleatorios a igual n, apareadas por semilla:
# gnp(1/2), DM aditivo p_ij=(a_i+a_j)/2 con a_i=i/n, y AKS producto p_ij=p_i p_j (p_i=1/4+i/2n).
# O2, sin gate. uso: julia O2_modelos.jl n reps
include("O2_F.jl")
using Random
function modelo(n, f, rng)
    g = Grafo(n, zeros(W, n))
    for i in 1:n, j in i+1:n
        rand(rng) < f(i, j) && flip!(g, i, j)
    end
    g
end
n = parse(Int, ARGS[1]); reps = parse(Int, ARGS[2])
fs = [("gnp", (i, j) -> 0.5), ("DMadit", (i, j) -> (i / n + j / n) / 2),
      ("AKSprod", (i, j) -> (0.25 + i / (2n)) * (0.25 + j / (2n)))]
for (nom, f) in fs
    Fs = Int[]
    for s in 1:reps
        push!(Fs, Fexacto(modelo(n, f, MersenneTwister(s)))[1])
    end
    println("n=$n $nom F: min=$(minimum(Fs)) media=$(round(sum(Fs)/reps,digits=2)) max=$(maximum(Fs)) hist=$(sort(collect(Dict(k=>count(==(k),Fs) for k in unique(Fs)))))")
    flush(stdout)
end
