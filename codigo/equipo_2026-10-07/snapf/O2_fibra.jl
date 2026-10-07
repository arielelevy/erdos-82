# O2_fibra.jl — COORD 21:45 / Lema 4.5 de paper A: rho(G) = f'Af / sum f^2, f = d - dbar, en un grafo dado,
# en su FIBRA {deg = d} (muestras por switches dobles que preservan grados) y en los EXTREMOS de la fibra
# (recocido de switches que maximiza / minimiza f'Af), con F exacto de cada extremo.
# Prediccion Chung-Lu fijada ANTES de medir: rho_tipico ~ Var(d)/dbar.
# O2 (Claude Opus 5.5), sin gate. uso: julia O2_fibra.jl seed muestras pasos_ext archivo...
include("O2_F.jl")
using Random

adjb(g, i, j) = (g.adj[i] >> (j - 1)) & 1 == 1
grados(g) = [pc(g.adj[v]) for v in 1:g.n]
function fAf(g, f)
    s = 0.0
    for u in 1:g.n, v in u+1:g.n
        adjb(g, u, v) && (s += 2 * f[u] * f[v])
    end
    s
end
# switch doble: aristas ab, cd con a!~d, c!~b  ->  ad, cb.  Delta de f'Af = 2(f_a f_d + f_c f_b - f_a f_b - f_c f_d)
function intentar_switch!(g, rng, f, signo, T)
    n = g.n
    a = rand(rng, 1:n); b = rand(rng, 1:n); c = rand(rng, 1:n); d = rand(rng, 1:n)
    (length(unique((a, b, c, d))) == 4 && adjb(g, a, b) && adjb(g, c, d) && !adjb(g, a, d) && !adjb(g, c, b)) || return 0.0
    D = 2 * (f[a] * f[d] + f[c] * f[b] - f[a] * f[b] - f[c] * f[d])
    if signo == 0 || signo * D >= 0 || rand(rng) < exp(signo * D / T)
        flip!(g, a, b); flip!(g, c, d); flip!(g, a, d); flip!(g, c, b)
        return D
    end
    0.0
end

function main(seed, muestras, pasos_ext, archivos)
    for path in archivos
        g0 = leer_edgelist(path); n = g0.n; d = grados(g0); db = sum(d) / n
        f = d .- db; S2 = sum(f .^ 2)
        rho0 = fAf(g0, f) / S2
        pred = (S2 / n) / db
        F0 = Fexacto(g0)[1]
        # fibra tipica: cadena de switches, una muestra cada 20n intentos
        rng = MersenneTwister(seed); g = deepcopy(g0); rs = Float64[]
        for _ in 1:200n; intentar_switch!(g, rng, f, 0, 1.0); end
        for _ in 1:muestras
            for _ in 1:20n; intentar_switch!(g, rng, f, 0, 1.0); end
            push!(rs, fAf(g, f) / S2)
        end
        @assert grados(g) == d
        ms = sum(rs) / length(rs); sd = sqrt(sum((rs .- ms) .^ 2) / length(rs))
        # extremos: recocido sobre switches
        ext = Dict{Int,Tuple{Float64,Int}}()
        for signo in (1, -1)
            rng2 = MersenneTwister(seed + 7 + signo); h = deepcopy(g0); val = fAf(h, f); best = val; bh = deepcopy(h)
            for t in 1:pasos_ext
                T = 50.0 * (0.01)^(t / pasos_ext)
                val += intentar_switch!(h, rng2, f, signo, T)
                signo * val > signo * best && (best = val; bh = deepcopy(h))
            end
            @assert grados(bh) == d
            Fe = Fexacto(bh)[1]
            ext[signo] = (best / S2, Fe)
            escribir_edgelist(replace(path, ".edgelist" => "_fibra$(signo > 0 ? "max" : "min")_F$(Fe).edgelist"), bh;
                              cabecera = "O2 extremo de fibra signo=$signo rho=$(best/S2) F=$Fe (de $(basename(path)))")
        end
        println("{\"archivo\":\"$(basename(path))\",\"n\":$n,\"F\":$F0,\"VarD\":$(round(S2/n,digits=2)),\"dbar\":$(round(db,digits=2)),",
                "\"rho\":$(round(rho0,digits=3)),\"pred_CL\":$(round(pred,digits=3)),\"fibra_media\":$(round(ms,digits=3)),\"fibra_sd\":$(round(sd,digits=3)),",
                "\"fibra_max\":[$(round(ext[1][1],digits=3)),$(ext[1][2])],\"fibra_min\":[$(round(ext[-1][1],digits=3)),$(ext[-1][2])]}")
        flush(stdout)
    end
end
if abspath(PROGRAM_FILE) == (@__FILE__)
    main(parse(Int, ARGS[1]), parse(Int, ARGS[2]), parse(Int, ARGS[3]), ARGS[4:end])
end
