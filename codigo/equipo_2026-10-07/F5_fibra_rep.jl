# F5_fibra_rep.jl — réplica de (★) (tarea 2 de F5): extremo de ρ = fᵀAf/Σf² en la fibra {deg = d} de una base
# con F chico, cadena LIBRE vs RESTRINGIDA a F ≤ cap (decisión incremental exacta O2_Finc.jl), con
#   * ≥ 3 semillas de cadena,
#   * PARIDAD DE PASOS ACEPTADOS: las dos cadenas corren hasta A pasos aceptados (la temperatura se indexa por
#     aceptados, no por propuestos); la restringida tiene tope Pmax de propuestas (si lo toca, se declara).
# Criterio FIJADO ANTES de medir (prompt F5): la curva restringida es plana si su pendiente en n es < 1/3 de la
# libre, para 3/3 semillas (por signo). Se reporta ρ extremo, aceptados, rechazos por F, propuestas y F exacto
# del extremo. F5 (Claude Fable 5.1), sin gate.
# uso: julia F5_fibra_rep.jl base.edgelist cap A Pmax semillas(coma) signos(coma) etiqueta
include("O2_Finc.jl")
using Random
adjb(g, i, j) = (g.adj[i] >> (j - 1)) & 1 == 1
grados(g) = [pc(g.adj[v]) for v in 1:g.n]
fAf(g, f) = (s = 0.0; for u in 1:g.n, v in u+1:g.n; adjb(g, u, v) && (s += 2f[u] * f[v]); end; s)

function cadena(g0, f, S2, signo, A, Pmax, seed, cap)   # cap = typemax(Int) => libre
    rng = MersenneTwister(seed); h = deepcopy(g0); val = fAf(h, f); best = val; bh = deepcopy(h)
    n = h.n; acc = 0; rech = 0; prop = 0; T0 = 0.5 * S2 / n
    while acc < A && prop < Pmax
        prop += 1
        T = T0 * (0.01)^(acc / A)
        a, b, c, d = rand(rng, 1:n, 4)
        (length(unique((a, b, c, d))) == 4 && adjb(h, a, b) && adjb(h, c, d) && !adjb(h, a, d) && !adjb(h, c, b)) || continue
        D = 2 * (f[a] * f[d] + f[c] * f[b] - f[a] * f[b] - f[c] * f[d])
        (signo * D >= 0 || rand(rng) < exp(signo * D / T)) || continue
        flip!(h, a, b); flip!(h, c, d); flip!(h, a, d); flip!(h, c, b)
        if cap < typemax(Int) && !F_le_cap(h, ((a, b), (c, d), (a, d), (c, b)), cap)
            flip!(h, a, b); flip!(h, c, d); flip!(h, a, d); flip!(h, c, b); rech += 1; continue
        end
        acc += 1; val += D
        signo * val > signo * best && (best = val; bh = deepcopy(h))
    end
    @assert grados(bh) == grados(g0)
    @assert abs(fAf(bh, f) - best) < 1e-6
    best / S2, acc, rech, prop, bh
end

function main(path, cap, A, Pmax, seeds, signos, etq)
    dir = "D:/Apps/Teorema/codigo/equipo_2026-10-07/O2_extremales/tanda2/rep"; mkpath(dir)
    base = leer_edgelist(path); n = base.n
    F0 = Fexacto(base)[1]; @assert F0 <= cap "la base tiene F=$F0 > cap=$cap"
    d = grados(base); f = d .- sum(d) / n; S2 = sum(f .^ 2)
    println("{\"etq\":\"$etq\",\"n\":$n,\"base\":\"$(basename(path))\",\"F0\":$F0,\"cap\":$cap,\"rho0\":$(round(fAf(base,f)/S2,digits=3)),\"VarD\":$(round(S2/n,digits=2)),\"A\":$A,\"Pmax\":$Pmax}"); flush(stdout)
    for sc in seeds, signo in signos
        tL = @elapsed (rL, aL, _, pL, bL) = cadena(base, f, S2, signo, A, Pmax, sc, typemax(Int))
        tFL = @elapsed FL = Fexacto(bL)[1]
        escribir_edgelist("$dir/G_$(etq)_sc$(sc)_libre_s$(signo)_F$(FL).edgelist", bL; cabecera = "F5 rep libre n=$n sc=$sc signo=$signo rho=$rL F=$FL A=$A")
        tR = @elapsed (rR, aR, rech, pR, bR) = cadena(base, f, S2, signo, A, Pmax, sc, cap)
        FR = Fexacto(bR)[1]; @assert FR <= cap
        escribir_edgelist("$dir/G_$(etq)_sc$(sc)_cons_s$(signo)_F$(FR).edgelist", bR; cabecera = "F5 rep restringida F<=$cap n=$n sc=$sc signo=$signo rho=$rR F=$FR A=$A")
        println("{\"etq\":\"$etq\",\"n\":$n,\"sc\":$sc,\"signo\":$signo,\"libre\":{\"rho\":$(round(rL,digits=3)),\"F\":$FL,\"acc\":$aL,\"prop\":$pL,\"seg\":$(round(tL,digits=1)),\"tF\":$(round(tFL,digits=1))}," *
                "\"restringida\":{\"rho\":$(round(rR,digits=3)),\"F\":$FR,\"acc\":$aR,\"rechF\":$rech,\"prop\":$pR,\"tope\":$(pR >= Pmax),\"seg\":$(round(tR,digits=1))}}"); flush(stdout)
    end
    println("FIN $etq")
end
main(ARGS[1], parse(Int, ARGS[2]), parse(Int, ARGS[3]), parse(Int, ARGS[4]), parse.(Int, split(ARGS[5], ",")), parse.(Int, split(ARGS[6], ",")), ARGS[7])
