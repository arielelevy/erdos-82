# Chequeo de no-perdida P1(i): eps2(F) por caracteres/directo == Q(F) por celdas,
# mismo host, mismo F. Convenciones: q_v = deg(v)/m sobre candidatos, mu_pi producto.
using Random
m = 512
rng = MersenneTwister(7)
A = falses(m, m)
for u in 1:m, v in (u+1):m
    e = rand(rng) < 0.5
    A[u, v] = e; A[v, u] = e
end
for l in (6, 8)
    F = Int[]
    while length(F) < l
        x = rand(rng, 1:m); x in F || push!(F, x)
    end
    us = [u for u in 1:m if !(u in F)]
    M = length(us)
    q = [sum(A[v, w] for w in us) / M for v in F]   # q_v sobre candidatos
    N = zeros(Int, 1 << l)
    for u in us
        t = 0
        for (iv, v) in enumerate(F)
            A[u, v] && (t |= 1 << (iv - 1))
        end
        N[t+1] += 1
    end
    # lado EB: eps2 = E_mu[e^2] = sum_pi mu_pi * (N/(M mu) - 1)^2
    eps2 = 0.0
    Qcell = 0.0
    for t in 0:(1<<l)-1
        mu = 1.0
        for iv in 1:l
            mu *= (t >> (iv - 1)) & 1 == 1 ? q[iv] : 1 - q[iv]
        end
        e = N[t+1] / (M * mu) - 1
        eps2 += mu * e^2
        Qcell += N[t+1]^2 / mu
    end
    Q = Qcell / M^2 - 1
    println("l=$l: eps2 = $eps2   Q = $Q   dif rel = $(abs(eps2-Q)/Q)")
end
