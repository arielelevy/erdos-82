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
# Sin SpecialFunctions (no esta instalado, y no hace falta): con y = 6 el soporte de la
# hipergeometrica es n = y-1 = 5, asi que los binomios son EXACTOS en BigInt y el
# baseline sale sin ninguna aproximacion de lgamma.
bin(n::Integer, k::Integer) = (k < 0 || k > n) ? big(0) : binomial(big(n), big(k))

function P_hyp_mod(m::Int, d::Int, y::Int, q::Int)
    N, K, n = m-1, d, y-1
    tot = bin(N, n)
    tot == 0 && return 0.0
    s = big(0)
    for k in 0:min(K, n)
        k % q == 0 || continue
        s += bin(K, k) * bin(N-K, n-k)
    end
    Float64(s // tot)
end
B_q(m, d, y, q) = (q * P_hyp_mod(m, d, y, q))^y

# ---------- baseline CON PARIDAD (2026-08-13) ----------
# B_q ignora una restriccion EXACTA que no se desvanece con m: la suma de los grados
# internos de S es 2*(#aristas dentro de S), o sea PAR. Condicionando a que todos los
# grados sean ≡ 0 mod q, esa restriccion recorta el espacio en un factor O(1).
# Con eps = E[(-1)^deg | deg ≡ 0 mod q] bajo la marginal hipergeometrica,
#     P[suma par] = (1 + eps^y)/2
# y el baseline correcto es B_q * (1 + eps^y)/2.
"eps = E[(-1)^deg | deg ≡ 0 mod q] bajo Hipergeom(m-1, d, y-1)."
function eps_par(m::Int, d::Int, y::Int, q::Int)
    N, K, n = m-1, d, y-1
    tot = bin(N, n); tot == 0 && return 0.0
    num = big(0); den = big(0)
    for k in 0:min(K, n)
        k % q == 0 || continue
        w = bin(K, k) * bin(N-K, n-k)
        den += w
        num += isodd(k) ? -w : w
    end
    den == 0 ? 0.0 : Float64(num // den)
end
function B_q_par(m, d, y, q)
    e = eps_par(m, d, y, q)
    B_q(m, d, y, q) * (1.0 + e^y) / 2.0
end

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
    b3p = B_q_par(m, d, Y, 3)
    p4 = psi_q(adj, m, Y, 4, trials, semilla+1)
    b4 = B_q(m, d, Y, 4)
    b4p = B_q_par(m, d, Y, 4)
    @printf("%-22s %4d %4d  %8.4f %8.4f %8.4f %8.4f  |  %8.4f %8.4f %8.4f\n",
            nombre, m, d, p3, b3, p3/b3, b3p > 1e-12 ? p3/b3p : NaN,
            p4, b4, b4 > 1e-9 ? p4/b4 : NaN)
    flush(stdout)
    (nombre, m, p3/b3, b4 > 1e-9 ? p4/b4 : NaN, b3p > 1e-12 ? p3/b3p : NaN)
end

println("== Psi-q, test en m (criterio prefijado: documentos/Psiq_test_2026-08-13.md) ==")
println("y = $Y, MC = $TRIALS por celda, julia threads = $(Threads.nthreads())\n")
@printf("%-22s %4s %4s  %8s %8s %8s %8s  |  %8s %8s %8s\n",
        "host","m","d","Psi_3","B_3","r_3","r_3^par","Psi_4","B_4","r_4")
println("-"^104)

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

# ---- CRITERIO NUEVO Y SEPARADO (2026-08-13): baseline CON PARIDAD ----
# B_q ignora que la suma de grados internos de S es par (= 2*#aristas internas). Es una
# restriccion EXACTA que recorta el espacio en un factor O(1) y NO se desvanece con m,
# asi que r_q -> 1 es una premisa falsa tal como estaba escrita. Q1p/Q2p son la MISMA
# pregunta sobre el baseline corregido.
println("
  --- criterio nuevo: mismo test contra el baseline CON PARIDAD ---")
devp(r) = abs(r[5] - 1)
println("  |r_3^par - 1| sanos  : ", join([@sprintf("m=%d:%.4f", r[2], devp(r)) for r in san], "  "))
println("  |r_3^par - 1| cliques: ", join([@sprintf("m=%d:%.4f", r[2], devp(r)) for r in con], "  "))
q1p = all(devp(san[i]) >= devp(san[i+1]) for i in 1:length(san)-1)
q2p = devp(san[end]) <= 0.5 * devp(san[1])
q3p = devp(con[end]) >= 1.5 * maximum(devp.(san))
println("  (Q1p) |r_3^par-1| decreciente en m  : ", q1p ? "CUMPLE" : "FALLA")
println("  (Q2p) se parte al medio de 40 a 128 : ", q2p ? "CUMPLE" : "FALLA",
        @sprintf("   (%.4f vs %.4f/2)", devp(san[end]), devp(san[1])))
println("  (Q3p) contraejemplo no converge     : ", q3p ? "CUMPLE" : "FALLA",
        @sprintf("   (%.4f vs 1.5*%.4f)", devp(con[end]), maximum(devp.(san))))
