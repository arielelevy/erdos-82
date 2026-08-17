# ★ LA ESTABILIDAD, con demostracion ELEMENTAL — verificacion de la formula cerrada.
#
# Desarrollando E_T[g(T)^2] sobre (y-1)-conjuntos T:
#   E_T[g^2] = (1/m^2) sum_{u,u'} E_T[ prod_{i in T} (-1)^{A_iu + A_iu'} ]
# Para u,u' fijos, (-1)^{A_iu + A_iu'} = +1 si la fila i coincide en u,u' y -1 si no, asi
# que el promedio sobre T es (1 - 2 d(u,u')/m)^{y-1} = rho(u,u')^{y-1}, con rho la
# CORRELACION entre las filas u y u'. Luego
#
#     E_T[g^2] * m  =  1  +  (1/m) sum_{u != u'} rho(u,u')^{y-1}
#
# (el 1 es la diagonal u = u', donde rho = 1: EL VALOR GENERICO MEDIDO).
#
# ⟹ TEOREMA (estabilidad). Si todos los pares cumplen |rho(u,u')| <= 1-eps —o sea (H1)
#    BILATERAL: ni casi-gemelos ni casi-anti-gemelos— entonces
#        E_T[g^2] * m <= 1 + m (1-eps)^{y-1} <= 2   apenas   y >= 1 + log(m)/eps,
#    y por Cauchy-Schwarz  beta <= sqrt(E[g^2]) <= sqrt(2/m): EL SESGO ESTA EN EL PISO.
#
# Este script verifica la formula cerrada contra la medicion directa.

using Printf, Random

include("R1_codigo.jl")

"""rho(u,u') = 1 - 2 d(u,u')/m, la correlacion entre las filas u y u'."""
function rho_pares(A, m)
    R = zeros(Float64, m, m)
    for u in 1:m
        ru = A[u, :]
        for v in 1:m
            u == v && continue
            d = count(ru .⊻ A[v, :])
            R[u, v] = 1 - 2 * d / m
        end
    end
    R
end

function formula_cerrada(A, m, y)
    R = rho_pares(A, m)
    s = 0.0
    for u in 1:m, v in 1:m
        u == v && continue
        s += R[u, v]^(y-1)
    end
    (1 + s / m, maximum(abs(R[u,v]) for u in 1:m for v in 1:m if u != v))
end

function medido(A, m, y, rng; nT = 3000)
    s2 = 0.0
    for _ in 1:nT
        T = Int[]
        while length(T) < y-1
            v = rand(rng, 1:m); v in T || push!(T, v)
        end
        g = g_directo(A, m, T)
        s2 += g^2
    end
    (s2 / nT) * m
end

function main36()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [64, 256]
    ys = length(ARGS) >= 2 ? parse.(Int, split(ARGS[2], ",")) : [5, 7, 9]
    println("★ ESTABILIDAD: verificacion de  E[g^2]*m = 1 + (1/m) sum_{u≠u'} rho^{y-1}\n")
    rng = MersenneTwister(11235)
    @printf(" %-10s %5s %2s %12s %12s %8s %10s %12s\n", "host", "m", "y",
            "formula", "medido", "razon", "max |rho|", "cota (H1)")
    for nb in ("gnp", "aks", "umbral", "2cliques", "bipartito")
        for m in ms, y in ys
            A = hostB(nb, m, 99)
            (f, mx) = formula_cerrada(A, m, y)
            md = medido(A, m, y, rng)
            # cota del teorema con eps = 1 - max|rho|
            eps = 1 - mx
            cota = eps > 0 ? 1 + m * (1 - eps)^(y-1) : Inf
            @printf(" %-10s %5d %2d %12.3f %12.3f %8.3f %10.4f %12.3f\n",
                    nb, m, y, f, md, md / max(f, 1e-12), mx, cota)
            flush(stdout)
        end
    end
    println("\nLECTURA: razon ~ 1,0 valida la formula cerrada. Y 'cota (H1)' es lo que el")
    println("teorema garantiza con eps = 1 - max|rho|: si esa cota es ~1, el sesgo esta")
    println("PROBADO en el piso, sin medir nada mas.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main36()
end
