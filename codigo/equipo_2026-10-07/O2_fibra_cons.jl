# O2_fibra_cons.jl — test (★) de COORD 21:45: extremo de rho = f'Af/sum f^2 en la fibra {deg=d} RESTRINGIDO a
# F(G) <= F0 + delta (F exacto de cada switch propuesto), contra el extremo SIN restriccion con la MISMA cadena
# (misma semilla, mismos pasos y temperatura: control de poder apareado). O2 (Claude Opus 5.5), sin gate.
# uso: julia O2_fibra_cons.jl seed pasos delta archivo...
include("O2_fibra.jl")

function extremo(g0, f, S2, signo, pasos, seed, Fcap)
    rng = MersenneTwister(seed); h = deepcopy(g0); val = fAf(h, f); best = val; bh = deepcopy(h)
    n = h.n; rech = 0
    for t in 1:pasos
        T = 50.0 * (0.01)^(t / pasos)
        a = rand(rng, 1:n); b = rand(rng, 1:n); c = rand(rng, 1:n); d = rand(rng, 1:n)
        (length(unique((a, b, c, d))) == 4 && adjb(h, a, b) && adjb(h, c, d) && !adjb(h, a, d) && !adjb(h, c, b)) || continue
        D = 2 * (f[a] * f[d] + f[c] * f[b] - f[a] * f[b] - f[c] * f[d])
        (signo * D >= 0 || rand(rng) < exp(signo * D / T)) || continue
        flip!(h, a, b); flip!(h, c, d); flip!(h, a, d); flip!(h, c, b)
        if Fcap < typemax(Int) && Fexacto(h)[1] > Fcap
            flip!(h, a, b); flip!(h, c, d); flip!(h, a, d); flip!(h, c, b); rech += 1; continue
        end
        val += D
        signo * val > signo * best && (best = val; bh = deepcopy(h))
    end
    @assert grados(bh) == grados(g0)
    best / S2, Fexacto(bh)[1], rech, bh
end

function main_cons(seed, pasos, delta, archivos)
    for path in archivos
        g0 = leer_edgelist(path); n = g0.n; d = grados(g0); f = d .- sum(d) / n; S2 = sum(f .^ 2)
        F0 = Fexacto(g0)[1]
        for signo in (1, -1)
            rl, Fl, _, _ = extremo(g0, f, S2, signo, pasos, seed, typemax(Int))
            rc, Fc, rech, bh = extremo(g0, f, S2, signo, pasos, seed, F0 + delta)
            escribir_edgelist(replace(path, ".edgelist" => "_cons$(signo > 0 ? "max" : "min")_d$(delta)_F$(Fc).edgelist"), bh;
                              cabecera = "O2 fibra restringida F<=$(F0+delta) signo=$signo rho=$rc F=$Fc")
            println("{\"archivo\":\"$(basename(path))\",\"n\":$n,\"F0\":$F0,\"delta\":$delta,\"signo\":$signo,\"rho0\":$(round(fAf(g0,f)/S2,digits=3)),",
                    "\"libre\":[$(round(rl,digits=3)),$Fl],\"restringido\":[$(round(rc,digits=3)),$Fc],\"rechazos_F\":$rech,\"seed\":$seed,\"pasos\":$pasos}")
            flush(stdout)
        end
    end
end
main_cons(parse(Int, ARGS[1]), parse(Int, ARGS[2]), parse(Int, ARGS[3]), ARGS[4:end])
