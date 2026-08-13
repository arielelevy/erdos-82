# Psi-q: test con criterio prefijado en documentos/Psiq_test_2026-08-13.md
#
# Psi_q = q^y * P(todos los grados internos de S = 0 mod q),  |S| = y, S uniforme.
# r_q   = Psi_q / B_q,  B_q = (q * P[Hipergeom(m-1,d,y-1) = 0 mod q])^y  (exacto).
# El test es en m (no en y): el Teorema Psi-q dice que las correlaciones aportan
# O(m^-delta), o sea r_q -> 1.
#
# Julia porque es muestreo con popcount sobre mascaras y el diseno pide ~2.4e8 muestras.
# Mascaras UInt128 => m <= 128.

using Random, Printf

const Mask = UInt128

# ---------- hosts ----------
function gnp(m::Int, rng)
    adj = zeros(Mask, m)
    for i in 1:m, j in (i+1):m
        if rand(rng) < 0.5
            adj[i] |= Mask(1) << (j-1); adj[j] |= Mask(1) << (i-1)
        end
    end
    adj
end

"union de omega cliques de m/omega (el contraejemplo: F = max(w,a) exacto)"
function union_cliques(m::Int, omega::Int)
    adj = zeros(Mask, m)
    sz = div(m, omega)
    for c in 0:(omega-1), i in 1:sz, j in 1:sz
        u, v = c*sz + i, c*sz + j
        u != v && (adj[u] |= Mask(1) << (v-1))
    end
    adj
end

grado_medio(adj, m) = sum(count_ones(adj[v]) for v in 1:m) / m

# ---------- baseline exacto ----------
using Base.MathConstants
function logbinom(n::Int, k::Int)
    (k < 0 || k > n) && return -Inf
    lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1)
end
lgamma(x) = logabsgamma(x)[1]
using SpecialFunctions: logabsgamma

function P_hyp_mod(m::Int, d::Int, y::Int, q::Int)
    N, K, n = m-1, d, y-1
    ltot = logbinom(N, n)
    s = 0.0
    for k in 0:min(K, n)
        k % q == 0 || continue
        s += exp(logbinom(K, k) + logbinom(N-K, n-k) - ltot)
    end
    s
end
B_q(m, d, y, q) = (q * P_hyp_mod(m, d, y, q))^y

# ---------- Psi_q por MC ----------
function psi_q(adj::Vector{Mask}, m::Int, y::Int, q::Int, trials::Int, semilla::Int)
    nt = Threads.nthreads()
    hits = zeros(Int, nt)
    por = cld(trials, nt)
    Threads.@threads for t in 1:nt
        rng = Xoshiro(semilla + 7919*t)
        S = Vector{Int}(undef, y)
        h = 0
        for _ in 1:por
            # muestreo sin reemplazo de y de m (y chico: rechazo)
            for i in 1:y
                while true
                    v = rand(rng, 1:m)
                    ok = true
                    for j in 1:(i-1)
                        S[j] == v && (ok = false; break)
                    end
                    if ok; S[i] = v; break; end
                end
            end
            mask = zero(Mask)
            for v in S; mask |= Mask(1) << (v-1); end
            todos = true
            for v in S
                if count_ones(adj[v] & mask) % q != 0
                    todos = false; break
                end
            end
            todos && (h += 1)
        end
        hits[t] = h
    end
    tot = por * nt
    q^y * sum(hits) / tot
end

# ---------- main ----------
const TRIALS = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 10_000_000
const Y = 6

function fila(nombre, adj, m, trials, semilla)
    d = round(Int, grado_medio(adj, m))
    p3 = psi_q(adj, m, Y, 3, trials, semilla)
    b3 = B_q(m, d, Y, 3)
    p4 = psi_q(adj, m, Y, 4, trials, semilla+1)
    b4 = B_q(m, d, Y, 4)
    @printf("%-22s %4d %4d  %8.4f %8.4f %8.4f   |  %8.4f %8.4f %8.4f\n",
            nombre, m, d, p3, b3, p3/b3, p4, b4, b4 > 1e-9 ? p4/b4 : NaN)
    flush(stdout)
    (nombre, m, p3/b3, b4 > 1e-9 ? p4/b4 : NaN)
end

println("== Psi-q, test en m (criterio prefijado: documentos/Psiq_test_2026-08-13.md) ==")
println("y = $Y, MC = $TRIALS por celda, julia threads = $(Threads.nthreads())\n")
@printf("%-22s %4s %4s  %8s %8s %8s   |  %8s %8s %8s\n",
        "host","m","d","Psi_3","B_3","r_3","Psi_4","B_4","r_4")
println("-"^96)

res = []
# VALIDACION primero: G(40,1/2) a y=6 debe reproducir Psi_3 = 1.883 del 2026-08-08
val = fila("G(40,1/2) [VALIDA]", gnp(40, Xoshiro(82)), 40, TRIALS, 1000)
println("   ^ validacion: Psi_3 esperado ~1.883 (medir_psi_q.py, 2026-08-08)\n")

for m in (40, 64, 96, 128)
    push!(res, fila("G($m,1/2)", gnp(m, Xoshiro(82+m)), m, TRIALS, 2000+m))
end
println()
for m in (40, 64, 96, 128)
    om = max(2, round(Int, sqrt(m)))
    push!(res, fila("cliques m=$m w=$om", union_cliques(m, om), m, TRIALS, 3000+m))
end

println("\n" * "="^96)
println("VEREDICTO (criterio prefijado, q=3; q=4 es descriptivo por (Q4))")
san = [r for r in res if startswith(r[1], "G(")]
con = [r for r in res if startswith(r[1], "cliques")]
dev(r) = abs(r[3] - 1)
println("  |r_3 - 1| sanos      : ", join([@sprintf("m=%d:%.4f", r[2], dev(r)) for r in san], "  "))
println("  |r_3 - 1| cliques    : ", join([@sprintf("m=%d:%.4f", r[2], dev(r)) for r in con], "  "))
q1 = all(dev(san[i]) >= dev(san[i+1]) for i in 1:length(san)-1)
q2 = dev(san[end]) <= 0.5 * dev(san[1])
q3 = dev(con[end]) >= 1.5 * maximum(dev.(san))
println("  (Q1) |r_3-1| decreciente en m      : ", q1 ? "CUMPLE" : "FALLA")
println("  (Q2) se parte al medio de 40 a 128 : ", q2 ? "CUMPLE" : "FALLA",
        @sprintf("   (%.4f vs %.4f/2)", dev(san[end]), dev(san[1])))
println("  (Q3) contraejemplo no converge     : ", q3 ? "CUMPLE" : "FALLA",
        @sprintf("   (%.4f vs 1.5*%.4f)", dev(con[end]), maximum(dev.(san))))
