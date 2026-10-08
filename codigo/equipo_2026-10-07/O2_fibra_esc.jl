# O2_fibra_esc.jl — COORD 22:30: escalado de rho = f'Af/sum f^2 vs F en la fibra {deg=d}, n = 32, 40, 48.
# Base: la muestra DM-aditiva (p_ij=(i+j)/2n) de menor F entre 6 semillas (F chico RELATIVO, no minimizador).
# Por signo: cadena RESTRINGIDA a F <= F0+delta con la decision incremental exacta (O2_Finc.jl) y cadena LIBRE
# apareada (misma semilla, mismos P pasos y temperatura); ademas libre larga (20P) como referencia del extremo.
# Reporta aceptados/rechazos (si la restringida se congela, su extremo es cota de BUSQUEDA, no restriccion).
# O2 (Claude Opus 5.5), sin gate. uso: julia O2_fibra_esc.jl n P delta1[,delta2...] [signos] [semilla_cadena]
include("O2_Finc.jl")
using Random
adjb(g, i, j) = (g.adj[i] >> (j - 1)) & 1 == 1
grados(g) = [pc(g.adj[v]) for v in 1:g.n]
fAf(g, f) = (s = 0.0; for u in 1:g.n, v in u+1:g.n; adjb(g, u, v) && (s += 2f[u] * f[v]); end; s)
dm(n, rng) = (g = Grafo(n, zeros(W, n)); for i in 1:n, j in i+1:n; rand(rng) < (i + j) / (2n) && flip!(g, i, j); end; g)

function cadena(g0, f, S2, signo, P, seed, cap)   # cap = typemax(Int) => libre
    rng = MersenneTwister(seed); h = deepcopy(g0); val = fAf(h, f); best = val; bh = deepcopy(h)
    n = h.n; acc = 0; rech = 0; T0 = 0.5 * S2 / n
    for t in 1:P
        T = T0 * (0.01)^(t / P)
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
    best / S2, acc, rech, bh
end

function main(n, P, deltas, signos, sc = 7)
    dir = "D:/Apps/Teorema/codigo/equipo_2026-10-07/O2_extremales/fibra_esc"; mkpath(dir)
    base = nothing; F0 = typemax(Int); sb = 0
    for s in 1:6
        g = dm(n, MersenneTwister(1000n + s)); F = Fexacto(g)[1]
        F < F0 && (F0 = F; base = g; sb = s)
    end
    d = grados(base); f = d .- sum(d) / n; S2 = sum(f .^ 2)
    escribir_edgelist("$dir/G_base_DM_n$(n)_s$(sb)_F$(F0).edgelist", base; cabecera = "O2 base DM n=$n seed=$(1000n+sb) F=$F0")
    println("{\"n\":$n,\"base_F\":$F0,\"rho0\":$(round(fAf(base,f)/S2,digits=3)),\"VarD\":$(round(S2/n,digits=2))}"); flush(stdout)
    for signo in signos
        t = @elapsed (rL, aL, _, bL) = cadena(base, f, S2, signo, 20P, sc, typemax(Int))
        tF = @elapsed FL = Fexacto(bL)[1]
        escribir_edgelist("$dir/G_n$(n)_sc$(sc)_libre20P_s$(signo)_F$(FL).edgelist", bL; cabecera = "O2 fibra libre 20P signo=$signo rho=$rL F=$FL")
        println("{\"n\":$n,\"signo\":$signo,\"libre20P\":[$(round(rL,digits=3)),$FL],\"seg\":$(round(t,digits=1)),\"tF\":$(round(tF,digits=1))}"); flush(stdout)
        rl, al, _, bl = cadena(base, f, S2, signo, P, sc, typemax(Int))
        Fl = Fexacto(bl)[1]
        for δ in deltas
            t = @elapsed (rc, ac, rech, bc) = cadena(base, f, S2, signo, P, sc, F0 + δ)
            escribir_edgelist("$dir/G_n$(n)_sc$(sc)_cons_d$(δ)_s$(signo).edgelist", bc; cabecera = "O2 fibra restringida F<=$(F0+δ) signo=$signo rho=$rc")
            println("{\"n\":$n,\"signo\":$signo,\"delta\":$δ,\"cap\":$(F0+δ),\"P\":$P,\"libreP\":[$(round(rl,digits=3)),$Fl,$al],\"restringido\":[$(round(rc,digits=3)),$ac,$rech],\"seg\":$(round(t,digits=1))}")
            flush(stdout)
        end
    end
end
n = parse(Int, ARGS[1]); P = parse(Int, ARGS[2]); deltas = parse.(Int, split(ARGS[3], ","))
signos = length(ARGS) >= 4 ? parse.(Int, split(ARGS[4], ",")) : [1, -1]
sc = length(ARGS) >= 5 ? parse(Int, ARGS[5]) : 7
main(n, P, deltas, signos, sc)
