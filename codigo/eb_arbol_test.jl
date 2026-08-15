# (EB-cond) arbol: la tipicidad CONDICIONAL — extensiones F desde la celda viva no
# inflan el chi2 mas alla de C^l. 2026-08-15.
# Documento: EB_cond_arbol_2026-08-15.md.
#
# CRITERIO PREFIJADO (PL5): gnp(1024,1/2), L aleatorio |L|=4, celda = traza de un
# vertice al azar; 200 extensiones F (|F|=2) muestreadas DESDE LA CELDA:
#   E_F[ Q(L u F) ] * m / 2^{|L|+2}  in  [0.02, 50].
# Comparacion informativa: lo mismo con F uniformes (fuera de la celda) — la
# prediccion es que las dos escalas COINCIDEN en orden (el condicionamiento a la
# celda no sesga el chi2 del host completo).
#
# Uso: julia eb_arbol_test.jl

using Random, Statistics

function qchi(A, q, Lset::Vector{Int}, m::Int)
    l = length(Lset)
    us = [u for u in 1:m if !(u in Lset)]
    nu = length(us)
    Z = zeros(nu, l)
    for (iu, u) in enumerate(us), (iv, v) in enumerate(Lset)
        x = A[u, v] ? 1.0 : 0.0
        Z[iu, iv] = (x - q[v]) / sqrt(q[v] * (1 - q[v]))
    end
    lhs = 0.0
    for i in 1:nu, j in 1:nu
        p = 1.0
        for k in 1:l
            p *= 1 + Z[i, k] * Z[j, k]
            p == 0.0 && break
        end
        lhs += p
    end
    lhs / nu^2 - 1
end

function main()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 1024
    rng = MersenneTwister(31)
    A = falses(m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5
        A[u, v] = e; A[v, u] = e
    end
    q = [sum(A[v, :]) / m for v in 1:m]
    # L y celda
    L = Int[]
    while length(L) < 4
        x = rand(rng, 1:m)
        x in L || push!(L, x)
    end
    u0 = rand(rng, setdiff(1:m, L))
    celda = [u for u in 1:m if !(u in L) && all(A[u, v] == A[u0, v] for v in L)]
    println("== PL5: chi2 condicional al arbol, gnp($m), |L|=4, |celda|=$(length(celda)) ==")
    escala = 2.0^(4 + 2) / m
    qs_cel = Float64[]
    qs_uni = Float64[]
    for rep in 1:200
        # extension desde la celda
        F = shuffle(rng, celda)[1:2]
        push!(qs_cel, qchi(A, q, vcat(L, F), m))
        # extension uniforme (control)
        Fu = Int[]
        while length(Fu) < 2
            x = rand(rng, 1:m)
            (x in L || x in Fu) || push!(Fu, x)
        end
        push!(qs_uni, qchi(A, q, vcat(L, Fu), m))
    end
    r_cel = mean(qs_cel) / escala
    r_uni = mean(qs_uni) / escala
    ok = 0.02 <= r_cel <= 50
    println(" E_F[Q]/escala:  celda = $(round(r_cel, digits=2))   uniforme = $(round(r_uni, digits=2))",
            "   cociente celda/uniforme = $(round(r_cel/r_uni, digits=2))")
    println(ok ? "== PL5 OK ==" : "== PL5 FALLA ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
