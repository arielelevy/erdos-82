# Gate de la Rama D: el regimen de spike difuso existe (RD1). 2026-08-15.
# Documento: ramaD_gate_2026-08-15.md.
#
# CRITERIO PREFIJADO (RD1): host = gnp(1024,1/2) con perturbacion rank-1 difusa
# (p_uv = 1/2 + eta*v_u*v_v, v = +-1 uniforme, eta = m^{-0.3} ~ 0.125):
#   (i)  B_spec(perturbado) >= 5 * B_spec(gnp);
#   (ii) max_{u!=v} |<x_u,x_v>|/m <= 0.1   (debajo de toda banda de sesgo constante).
# Si RD1 pasa, el regimen que los bancos NO cubren existe y el "delta' incondicional"
# de la Rama D queda condicional al frente espectral. Si falla, el gate de D pasa entero.
#
# Uso: julia ramaD_gate_test.jl

using LinearAlgebra, Random

function host(m, seed; eta = 0.0)
    rng = MersenneTwister(seed)
    v = [rand(rng) < 0.5 ? 1 : -1 for _ in 1:m]
    X = ones(Int, m, m)
    for u in 1:m, w in (u+1):m
        p = 0.5 + eta * v[u] * v[w]
        e = rand(rng) < p ? 1 : -1
        X[u, w] = e; X[w, u] = e
    end
    X
end

function stats(X, m)
    G = X * X
    mx = 0.0
    for u in 1:m, w in (u+1):m
        r = abs(G[u, w]) / m
        r > mx && (mx = r)
    end
    lmax = maximum(abs.(eigvals(Symmetric(Float64.(X)))))
    lmax^2 / m, mx
end

function frac_bancable(X, m; t = 0.08)
    G = X * X
    n = 0
    for u in 1:m, w in (u+1):m
        abs(G[u, w]) >= t * m && (n += 1)
    end
    n / binomial(m, 2)
end

function main()
    # RD1 original FALLO por criterio defectuoso: el max de ruido de gnp(1024) ya es
    # 0.148 > 0.1 (el host nulo tambien lo fallaba). Se registra. RD1' corregido:
    # el observable es el EXCESO de masa bancable (fraccion de pares con |corr| >= t*),
    # no el maximo.
    # CRITERIO (RD1'): m=2048, eta=0.08 (senal 4eta^2 = 0.026 < t* = 0.08):
    #   (i) B_spec >= 5x gnp;  (ii) frac_bancable(pert) <= 3 * frac_bancable(gnp).
    m = 2048
    eta = 0.08
    println("== RD1': spike difuso sin masa bancable, m=$m, eta=$eta (senal $(4eta^2)) ==")
    X0 = host(m, 13)
    X1 = host(m, 13; eta = eta)
    B0, _ = stats(X0, m)
    B1, _ = stats(X1, m)
    f0 = frac_bancable(X0, m)
    f1 = frac_bancable(X1, m)
    println(" gnp:        B = $(round(B0, digits=1))   frac bancable = $(round(f0, sigdigits=3))")
    println(" perturbado: B = $(round(B1, digits=1))   frac bancable = $(round(f1, sigdigits=3))")
    ok1 = B1 >= 5B0
    ok2 = f1 <= 3 * max(f0, 1e-7)
    println(" (i) ", ok1 ? "OK" : "FALLA", "   (ii) ", ok2 ? "OK" : "FALLA")
    println(ok1 && ok2 ? "== RD1' OK: el regimen EXISTE (B explota sin masa bancable) ==" :
                         "== RD1' FALLA ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
