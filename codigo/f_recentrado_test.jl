# (F-recentrado), ataque: la dicotomia por spike (spread => re-centrable en banda;
# localizado => tipicidad lo absorbe). 2026-08-15.
# Documento: F_recentrado_2026-08-15.md.
#
# CRITERIOS PREFIJADOS:
#  FR1 (el re-centrado por pares repara): host difuso (p = 1/2 + eta*v_u*v_w, eta=0.08,
#    m=2048), L aleatorio |L|=8:
#    (a) centrado por VERTICE (el del stack actual): Q*m/2^l >= 10x el baseline gnp;
#    (b) centrado por PAR con el oraculo q_uv = 1/2 + eta*v_u*v_w:
#        Q*m/2^l in [0.05, 20]  Y  la identidad chi2 (L2.1 por-par) exacta a 1e-9.
#  FR2 (identificabilidad): idem (b) pero con q_uv estimado del PROPIO host via el
#    autovector top de Abar (rank-1): Q*m/2^l in [0.05, 20].
#  FR3 (localizado inofensivo por tipicidad): gnp + parche denso plantado (21 vertices,
#    p_int = 0.9): mediana de Q sobre 20 L aleatorios <= 3x la de gnp.
#
# Uso: julia f_recentrado_test.jl

using LinearAlgebra, Random, Statistics

function host_difuso(m, seed; eta = 0.08)
    rng = MersenneTwister(seed)
    v = [rand(rng) < 0.5 ? 1 : -1 for _ in 1:m]
    A = falses(m, m)
    for u in 1:m, w in (u+1):m
        p = 0.5 + eta * v[u] * v[w]
        e = rand(rng) < p
        A[u, w] = e; A[w, u] = e
    end
    A, v
end

function host_parche(m, seed; np = 21, pint = 0.9)
    rng = MersenneTwister(seed)
    A = falses(m, m)
    for u in 1:m, w in (u+1):m
        p = (u <= np && w <= np) ? pint : 0.5
        e = rand(rng) < p
        A[u, w] = e; A[w, u] = e
    end
    A
end

"chi2 del sublatico con referencia Q[u,v] por PAR (Q[u,v] = prob de arista u-v)"
function qchi_par(A, Qref, Lset, m)
    l = length(Lset)
    us = [u for u in 1:m if !(u in Lset)]
    nu = length(us)
    # lado exacto: sum_tau (sum_u prod 1[matches]/p_u(tau))-form:
    # chi2 = (1/nu^2) sum_{u,u'} prod_v (1 + z_v(u) z_v(u')) - 1, con z por par
    Z = zeros(nu, l)
    okid = true
    for (iu, u) in enumerate(us), (iv, v) in enumerate(Lset)
        q = clamp(Qref[u, v], 1e-6, 1 - 1e-6)
        x = A[u, v] ? 1.0 : 0.0
        Z[iu, iv] = (x - q) / sqrt(q * (1 - q))
    end
    lhs = 0.0
    for i in 1:nu, j in 1:nu
        p = 1.0
        for k in 1:l
            p *= 1 + Z[i, k] * Z[j, k]
            abs(p) < 1e-300 && break
        end
        lhs += p
    end
    # identidad por-par: sum_u prod(1+z_v(u)^2) = sum_u 1/prod p_u(bit) — chequear en
    # la diagonal: prod(1+z^2) = prod 1/p(bit observado)
    for (iu, u) in enumerate(us[1:min(50, nu)])
        pr = 1.0
        pd = 1.0
        for (iv, v) in enumerate(Lset)
            q = clamp(Qref[u, v], 1e-6, 1 - 1e-6)
            pr *= 1 + Z[iu, iv]^2
            pd *= A[u, v] ? q : 1 - q
        end
        abs(pr * pd - 1) > 1e-9 && (okid = false)
    end
    lhs / nu^2 - 1, okid
end

function q_mediana(A, Qref, m, l, rng; reps = 20)
    vals = Float64[]
    for _ in 1:reps
        L = Int[]
        while length(L) < l
            x = rand(rng, 1:m)
            x in L || push!(L, x)
        end
        q, _ = qchi_par(A, Qref, L, m)
        push!(vals, q)
    end
    median(vals)
end

function main()
    m = 2048
    l = 8
    esc = 2.0^l / m
    rng = MersenneTwister(7)
    # baseline gnp con centrado por vertice (referencia constante por columna)
    Agnp = host_difuso(m, 5; eta = 0.0)[1]
    Qv_gnp = [sum(Agnp[v, :]) / m for v in 1:m]
    Qref_gnp = [Qv_gnp[v] for u in 1:m, v in 1:m]
    q_gnp = q_mediana(Agnp, Qref_gnp, m, l, MersenneTwister(11); reps = 10) / esc
    println("== (F-recentrado): m=$m, l=$l ==")
    println(" baseline gnp (por vertice):        Q/esc = $(round(q_gnp, digits=2))")
    # host difuso
    A, v = host_difuso(m, 13)
    Qv = [sum(A[w, :]) / m for w in 1:m]
    Qref_vert = [Qv[w] for u in 1:m, w in 1:m]
    q_a = q_mediana(A, Qref_vert, m, l, MersenneTwister(11); reps = 10) / esc
    ok_a = q_a >= 10 * max(q_gnp, 0.01)
    println(" FR1a difuso, por vertice (roto):   Q/esc = $(round(q_a, digits=2))  ",
            ok_a ? "OK (inflado >=10x)" : "!! no inflado")
    # FR1b: oraculo por par
    Qref_or = [0.5 + 0.08 * v[u] * v[w] for u in 1:m, w in 1:m]
    L = Int[]; while length(L) < l; x = rand(rng, 1:m); x in L || push!(L, x); end
    qb, okid = qchi_par(A, Qref_or, L, m)
    q_b = q_mediana(A, Qref_or, m, l, MersenneTwister(11); reps = 10) / esc
    ok_b = 0.05 <= q_b <= 20 && okid
    println(" FR1b difuso, por PAR (oraculo):    Q/esc = $(round(q_b, digits=2))  identidad ",
            okid ? "EXACTA" : "!!", "  ", ok_b ? "OK" : "!! FALLA")
    # FR2: estimado del host (autovector top de Abar)
    qbar = sum(A) / (m * (m - 1))
    Ab = Float64.(A) .- qbar .* (ones(m, m) - I)
    E = eigen(Symmetric(Ab))
    i1 = argmax(abs.(E.values))
    lam, w1 = E.values[i1], E.vectors[:, i1]
    Qref_est = [clamp(qbar + lam * w1[u] * w1[w], 0.05, 0.95) for u in 1:m, w in 1:m]
    q_c = q_mediana(A, Qref_est, m, l, MersenneTwister(11); reps = 10) / esc
    ok_c = 0.05 <= q_c <= 20
    println(" FR2 difuso, por PAR (estimado):    Q/esc = $(round(q_c, digits=2))  ",
            ok_c ? "OK" : "!! FALLA")
    # FR3: parche localizado
    Ap = host_parche(m, 17)
    Qv_p = [sum(Ap[w, :]) / m for w in 1:m]
    Qref_p = [Qv_p[w] for u in 1:m, w in 1:m]
    q_d = q_mediana(Ap, Qref_p, m, l, MersenneTwister(11); reps = 20) / esc
    ok_d = q_d <= 3 * max(q_gnp, 0.01)
    println(" FR3 parche 21@0.9, por vertice:    Q/esc = $(round(q_d, digits=2))  ",
            ok_d ? "OK (tipicidad absorbe)" : "!! FALLA")
    println(ok_a && ok_b && ok_c && ok_d ? "== FR1/FR2/FR3 OK ==" : "== HAY FALLAS ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
