# R1 — ¿el adversario que mata una escala es ESPECTRALMENTE distinguible?
#
# Por que importa: la reformulacion dice que el problema es de DESALEATORIZACION —
# reemplazar "el host es aleatorio" por una hipotesis verificable dentro de un argumento
# de segundo momento. La candidata natural es la que el repo ya usa: B_spec, o sea
# lambda = norma espectral de la adyacencia RE-CENTRADA.
#
#   si el adversario tiene lambda grande  ⟹  "lambda chico" es la hipotesis correcta, y
#                                            bajo ella hay teorema posible
#   si el adversario tiene lambda chico   ⟹  lambda NO alcanza, y hay que buscar otra
#
# Sin paquetes: Jacobi ciclico para autovalores de matriz simetrica (exacto a 1e-12).

include("R1_llt.jl")

"""autovalores de una matriz simetrica por Jacobi ciclico (sin paquetes)."""
function jacobi_autovalores(Ain::Matrix{Float64}; iters = 100, tol = 1e-12)
    A = copy(Ain)
    n = size(A, 1)
    for _ in 1:iters
        off = 0.0
        for i in 1:n, j in (i+1):n
            off += A[i, j]^2
        end
        off <= tol && break
        for p in 1:(n-1), q in (p+1):n
            abs(A[p, q]) < 1e-15 && continue
            theta = (A[q, q] - A[p, p]) / (2 * A[p, q])
            t = sign(theta) / (abs(theta) + sqrt(theta^2 + 1))
            theta == 0 && (t = 1.0)
            c = 1 / sqrt(t^2 + 1); s = t * c
            for k in 1:n
                akp = A[k, p]; akq = A[k, q]
                A[k, p] = c * akp - s * akq
                A[k, q] = s * akp + c * akq
            end
            for k in 1:n
                apk = A[p, k]; aqk = A[q, k]
                A[p, k] = c * apk - s * aqk
                A[q, k] = s * apk + c * aqk
            end
        end
    end
    sort([A[i, i] for i in 1:n])
end

"""lambda = norma espectral de A - p*(J - I), con p la densidad (la RE-CENTRADA)."""
function lambda_recentrada(adj::Vector{UInt64}, m::Int)
    e = sum(count_ones(adj[v]) for v in 1:m) / 2
    p = 2e / (m * (m - 1))
    M = zeros(Float64, m, m)
    for i in 1:m, j in 1:m
        i == j && continue
        M[i, j] = (((adj[i] >> (j-1)) & 1) == 1 ? 1.0 : 0.0) - p
    end
    ev = jacobi_autovalores(M)
    (maximum(abs, ev), p, ev)
end

function main12()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 28
    archivo = length(ARGS) >= 2 ? ARGS[2] : ""
    hosts = Tuple{String,Vector{UInt64}}[]
    for nb in ("gnp", "gnp2", "aks", "logi", "spike", "twin", "cascada", "2cliques", "umbral")
        sem = UInt64(hash((nb == "gnp2" ? "gnp" : nb, m, nb == "gnp2" ? 2 : 1)) | 1)
        push!(hosts, (nb, host(nb == "gnp2" ? "gnp" : nb, m, sem)))
    end
    if archivo != ""
        for ln in eachline(archivo)
            isempty(strip(ln)) && continue
            pp = split(strip(ln))
            cod = parse(BigInt, String(pp[2]), base = 16)
            adj = zeros(UInt64, m); k = 0
            for i in 1:m, j in (i+1):m
                if (cod >> k) & 1 == 1
                    adj[i] |= UInt64(1) << (j-1); adj[j] |= UInt64(1) << (i-1)
                end
                k += 1
            end
            push!(hosts, (String(pp[1]), adj))
        end
    end
    println("R1 — espectro de la adyacencia RE-CENTRADA vs supresion de escala.  m=$m")
    println("referencia aleatoria: lambda ~ 2*sqrt(m*p*(1-p)) = ",
            round(2 * sqrt(m * 0.25), digits = 2), " a p=1/2\n")
    println(rpad("host", 14), rpad("lambda", 9), rpad("lam/2sqrt(mpq)", 16),
            rpad("min_y ϱ", 10), rpad("max_y ϱ", 10), " ϱ por y=4..9")
    # referencia gnp para los cocientes
    gref = hosts[1][2]
    razones = Dict{String,Vector{Float64}}()
    for (nb, adj) in hosts
        vs = Float64[]
        for y in 4:9
            N = contar_regulares(adj, m, y)
            (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
            P = pred_perfil(m, y, muv, s2v, rho, UInt64(12345 + y); muestras = 5000) * binom(m, y)
            Ng = contar_regulares(gref, m, y)
            (mg, s2g, rg, muvg, s2vg, ddg) = momentos(gref, m, y)
            Pg = pred_perfil(m, y, muvg, s2vg, rg, UInt64(12345 + y); muestras = 5000) * binom(m, y)
            push!(vs, (N / P) / (Ng / Pg))
        end
        razones[nb] = vs
        (lam, p, _) = lambda_recentrada(adj, m)
        ref = 2 * sqrt(m * p * (1 - p))
        println(rpad(nb, 14), rpad(round(lam, digits = 2), 9),
                rpad(round(lam / ref, digits = 3), 16),
                rpad(round(minimum(vs), digits = 3), 10),
                rpad(round(maximum(vs), digits = 3), 10), " ",
                [round(v, digits = 2) for v in vs])
        flush(stdout)
    end
    println("\nLECTURA: si el adversario (advlibre/advcramsey) tiene lambda/ref claramente")
    println("mayor que gnp, entonces 'lambda chico' SEPARA a los que matan una escala, y")
    println("es la hipotesis bajo la cual buscar el teorema. Si no, lambda no alcanza.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main12()
end
