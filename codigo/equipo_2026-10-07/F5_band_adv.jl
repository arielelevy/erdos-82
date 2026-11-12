# F5_band_adv.jl — tarea (3) de F5, blanco propuesto por F4 (pizarra 23:05): MINIMIZAR ρ_band bajo F ≤ F₀.
#   ρ_band(G) = max |S|/n sobre bandas de grados S = {u : a ≤ d(u) ≤ b} con spread(G[S]) ≤ ⌊spread(G)/2⌋
#   (lectura de la definición de F4: s = spread de grados de G; entero, determinista, sin redondeo).
#   Como los extremales y las muestras son PRIMOS (tabla F5), Q = G y ρ_band(Q) = ρ_band(G).
# Recocido sobre flips de pares (i,j) con decisión incremental exacta F ≤ cap (O2_Finc.jl, un solo par).
# CONTROL DE PODER: la misma cadena (misma semilla, mismos pasos) SIN la restricción de F; se reporta F exacto
# del extremo libre. También se reporta ρ_band de la base y el valor de la cadena «azar» (muestreo de la fibra
# libre por flips aceptados sin criterio) para leer el signo del efecto.
# F5 (Claude Fable 5.1), sin gate. uso: julia F5_band_adv.jl base.edgelist cap pasos semillas(coma) etq
include("O2_Finc.jl")
using Random
adjb(g, i, j) = (g.adj[i] >> (j - 1)) & 1 == 1
grados(g) = [pc(g.adj[v]) for v in 1:g.n]

# spread de G[S] con S bitmask
function spread_S(g, S::W)
    lo = typemax(Int); hi = -1; x = S
    while x != 0
        v = trailing_zeros(x) + 1; x &= x - 1
        dv = pc(g.adj[v] & S); lo = min(lo, dv); hi = max(hi, dv)
    end
    hi - lo
end

"""ρ_band y la banda (a,b) que la realiza."""
function rho_band(g)
    n = g.n; d = grados(g); s = maximum(d) - minimum(d); tope = s ÷ 2
    vals = sort(unique(d)); best = 0; ba = bb = 0
    for ia in eachindex(vals), ib in ia:length(vals)
        a = vals[ia]; b = vals[ib]
        S = W(0)
        for v in 1:n; a <= d[v] <= b && (S |= bit(v)); end
        pc(S) <= best && continue
        spread_S(g, S) <= tope && (best = pc(S); ba = a; bb = b)
    end
    best / n, ba, bb, s
end

function cadena(g0, pasos, seed, cap, modo)   # modo: :sa (minimiza), :azar (acepta todo)
    rng = MersenneTwister(seed); h = deepcopy(g0); n = h.n
    val = rho_band(h)[1]; best = val; bh = deepcopy(h)
    acc = 0; rechF = 0; T0 = 0.05
    for t in 1:pasos
        T = T0 * (0.02)^(t / pasos)
        i = rand(rng, 1:n); j = rand(rng, 1:n); i == j && continue
        flip!(h, i, j)
        if cap < typemax(Int) && !F_le_cap(h, ((i, j),), cap)
            flip!(h, i, j); rechF += 1; continue
        end
        v2 = rho_band(h)[1]
        if modo == :azar || v2 <= val || rand(rng) < exp(-(v2 - val) / T)
            val = v2; acc += 1
            val < best && (best = val; bh = deepcopy(h))
        else
            flip!(h, i, j)
        end
    end
    best, acc, rechF, bh
end

function main(path, cap, pasos, seeds, etq)
    dir = "D:/Apps/Teorema/codigo/equipo_2026-10-07/O2_extremales/tanda2/band"; mkpath(dir)
    g = leer_edgelist(path); n = g.n; F0 = Fexacto(g)[1]; @assert F0 <= cap
    r0, a0, b0, s0 = rho_band(g)
    println("{\"etq\":\"$etq\",\"n\":$n,\"base\":\"$(basename(path))\",\"F0\":$F0,\"cap\":$cap,\"rho_band0\":$(round(r0,digits=4)),\"banda0\":[$a0,$b0],\"spread0\":$s0,\"pasos\":$pasos}"); flush(stdout)
    for sc in seeds
        tA = @elapsed (bA, accA, _, hA) = cadena(g, pasos, sc, typemax(Int), :azar)
        FA = Fexacto(hA)[1]
        tL = @elapsed (bL, accL, _, hL) = cadena(g, pasos, sc, typemax(Int), :sa)
        FL = Fexacto(hL)[1]
        tR = @elapsed (bR, accR, rechF, hR) = cadena(g, pasos, sc, cap, :sa)
        FR = Fexacto(hR)[1]; @assert FR <= cap
        escribir_edgelist("$dir/G_$(etq)_sc$(sc)_cons_F$(FR).edgelist", hR; cabecera = "F5 band adversario F<=$cap rho_band=$bR n=$n sc=$sc")
        escribir_edgelist("$dir/G_$(etq)_sc$(sc)_libre_F$(FL).edgelist", hL; cabecera = "F5 band adversario LIBRE rho_band=$bL F=$FL n=$n sc=$sc")
        sR = rho_band(hR)[4]; sL = rho_band(hL)[4]
        println("{\"etq\":\"$etq\",\"n\":$n,\"sc\":$sc,\"azar\":{\"rho_band\":$(round(bA,digits=4)),\"F\":$FA,\"acc\":$accA},\"libre\":{\"rho_band\":$(round(bL,digits=4)),\"F\":$FL,\"spread\":$sL,\"acc\":$accL,\"seg\":$(round(tL,digits=1))}," *
                "\"restringida\":{\"rho_band\":$(round(bR,digits=4)),\"F\":$FR,\"spread\":$sR,\"acc\":$accR,\"rechF\":$rechF,\"seg\":$(round(tR,digits=1))}}"); flush(stdout)
    end
    println("FIN $etq")
end
main(ARGS[1], parse(Int, ARGS[2]), parse(Int, ARGS[3]), parse.(Int, split(ARGS[4], ",")), ARGS[5])
