# F1 (Claude Fable 5.1) — exponente del paso primo para k hijos: P(k) = min p tal que el paso cierra
# con las cotas disponibles sobre |S_t| = #{i : x_i > t}, x_i = a_i b_i, a_i = alpha_i/alpha, b_i = omega_i/omega.
#   C1  : solo pares (x_i + x_j <= 1)                       => P = log2 k  (cerrado en forma)
#   F2  : |S_t| <= min(k, R(v,v)-1), v = ceil(1/t)         (diagonal, hom(Q[S_t]) < 1/t)
#   F1  : particion S_t = A_t u B_t por a_i > sqrt(t) / b_i > sqrt(t):
#         |A_t| <= R(v,u)-1, |B_t| <= R(u,v)-1, u = ceil(1/sqrt(t))  => |S_t| <= min(k, 2(R(v,u)-1))
# Con R(a,b) <= C(a+b-2, a-1) (Erdos–Szekeres) y valores exactos clasicos chicos. Tratamiento del tope:
#   caso M = max x_i <= 1/2 : Sum x_i^p = int_0^{1/2} p t^{p-1} |S_t| dt <= int p t^{p-1} B(t) dt
#   caso M > 1/2            : x_i <= 1-M (i != 1), Sum <= M^p + int_0^{1-M} p t^{p-1} (B(t)-1) dt
# Ambos deben ser <= 1. P(k) por biseccion (ambas cotas son monotonas en p).
using Printf

const EXACT = Dict((2,2)=>2, (2,3)=>3, (3,3)=>6, (3,4)=>9, (3,5)=>14, (4,4)=>18, (4,5)=>25)
function Rup(a::Int, b::Int)
    a > b && ((a, b) = (b, a))
    a <= 1 && return 1
    haskey(EXACT, (a,b)) && return EXACT[(a,b)]
    (a + b - 2 > 140) && return 10^18     # saturado: solo importa min(k, .) y k < 2^61
    v = binomial(BigInt(a+b-2), BigInt(a-1))
    v > 10^18 ? 10^18 : Int(v)
end

# B(t) para t en (0,1): cota sobre |S_t|
function Bt(t::Float64, k::Int, mode::Symbol)
    v = ceil(Int, 1/t - 1e-12)
    u = ceil(Int, 1/sqrt(t) - 1e-12)
    b = k
    if mode == :C1
        b = t >= 0.5 ? 1 : k
    elseif mode == :F2
        b = min(k, Rup(v, v) - 1)
    else # :F1
        b = min(k, Rup(v, v) - 1, 2*(Rup(v, u) - 1))
    end
    max(b, 0)
end

# puntos de salto de B(t): t = 1/j y t = 1/j^2
function breakpoints(k)
    pts = Set{Float64}([1.0, 0.5])
    J = (ceil(Int, log2(k)) + 2)^2 + 10   # mas alla, B(t) = k constante
    for j in 2:J
        push!(pts, 1/j); push!(pts, 1/(j*j))
    end
    sort(collect(pts))
end

# int_lo^hi p t^{p-1} g(t) dt con g constante por tramos (= B(t) - off)
function integral(lo, hi, p, k, mode, off, pts)
    s = 0.0
    prev = lo
    for q in pts
        q <= lo && continue
        q >= hi && break
        mid = (prev + q)/2
        s += (q^p - prev^p) * (Bt(mid, k, mode) - off)
        prev = q
    end
    mid = (prev + hi)/2
    s += (hi^p - prev^p) * (Bt(mid, k, mode) - off)
    s
end

function worst(p, k, mode, pts)
    c1 = integral(1e-12, 0.5, p, k, mode, 0, pts)   # tramo (0,1/2]: B(t) ya vale 1 en (1/2,1), no suma aqui
    c2 = 0.0
    for M in range(0.5, 1.0; length=401)
        v = M^p + integral(1e-12, 1-M, p, k, mode, 1, pts)
        c2 = max(c2, v)
    end
    max(c1, c2)
end

function Pmin(k, mode)
    pts = breakpoints(k)
    lo = 1.0; hi = max(2.0, 2*log2(k))
    while worst(hi, k, mode, pts) > 1; hi *= 2; end
    for _ in 1:40
        mid = (lo+hi)/2
        worst(mid, k, mode, pts) > 1 ? (lo = mid) : (hi = mid)
    end
    hi
end

println("k | log2 k (C1) | P_F2(k) | P_F1(k) | ln k/lnln k | (1/2) ln k/lnln k")
ks = vcat(4:12, [16, 32, 64, 128, 256, 1024, 4096, 2^14, 2^16, 2^20, 2^24, 2^30, 2^40, 2^50, 2^60])
for k in ks
    pf2 = Pmin(k, :F2); pf1 = Pmin(k, :F1)
    l = log(k); ll = log(log(k))
    @printf("%d | %.4f | %.4f | %.4f | %.4f | %.4f\n", k, log2(k), pf2, pf1, ll > 0 ? l/ll : NaN, ll > 0 ? l/(2ll) : NaN)
    flush(stdout)
end
