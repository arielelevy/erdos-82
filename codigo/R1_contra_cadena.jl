# ¿El adversario de R1 rompe la cadena de (RAM)? — se le corre el VALIDADOR PROPIO.
#
# El aviso: el adversario tiene lambda dentro del rango de gnp (cumple (H2) con margen
# enorme: B_spec = lambda^2/m ~ 0,9 contra el umbral m^0,20) y hunde el conteo a una
# escala 110x. La cadena de (RAM) trabaja a UNA escala fija y descansa en B_spec.
#
# El test que corresponde NO es mi prediccion: es el estadistico de la propia cadena.
# paper/validaciones/e2_reparacion_vm.jl mide E_rel (Lema D), con criterio R4 prefijado:
# el host patologico (twin) debe dar E_rel >= 5x los sanos. Entonces:
#
#   E_rel(adversario) ~ E_rel(gnp)    ⟹ la cadena NO lo ve, pero tampoco la rompe:
#                                        el aviso se CIERRA (su estadistico es robusto)
#   E_rel(adversario) >> E_rel(gnp)   ⟹ la cadena SI lo detecta ⟹ (H2) no basta para
#                                        excluirlo y hay un hueco en la hipotesis de host

using Base.Threads, Printf, Random

include("../paper/validaciones/e2_reparacion_vm.jl")

function desde_hex_mat(hx::String, m::Int)
    cod = parse(BigInt, hx, base = 16)
    A = zeros(Int, m, m)
    k = 0
    for i in 1:m, j in (i+1):m
        e = ((cod >> k) & 1) == 1 ? 1 : 0
        A[i, j] = e; A[j, i] = e
        k += 1
    end
    A
end

"""gap de gemelos (H1): max sobre pares del producto interno normalizado de los centrados."""
function gap_gemelos(A::Matrix{Int}, m::Int)
    q = [sum(A[u, :]) / m for u in 1:m]
    peor = -Inf
    for u in 1:m, v in (u+1):m
        num = 0.0; nu = 0.0; nv = 0.0
        for w in 1:m
            (w == u || w == v) && continue
            zu = A[u, w] - q[u]; zv = A[v, w] - q[v]
            num += zu * zv; nu += zu^2; nv += zv^2
        end
        c = num / sqrt(max(nu * nv, 1e-12))
        c > peor && (peor = c)
    end
    peor
end

function lambda_max(A::Matrix{Int}, m::Int)
    p = sum(A) / (m * (m - 1))
    M = [i == j ? 0.0 : A[i, j] - p for i in 1:m, j in 1:m]
    x = randn(MersenneTwister(7), m)
    lam = 0.0
    for _ in 1:2000
        y = M * x
        n = sqrt(sum(y .^ 2)); n < 1e-300 && break
        x = y / n; lam = n
    end
    lam
end

function main14()
    # ⚠ El criterio real del repo NO es el nivel de E_rel a un m: es la PENDIENTE en m
    #   (el twin se delata porque E_rel no decae como 1/m; criterio R2). Asi que se corre
    #   sobre adversarios de VARIOS tamanos y se ajusta la pendiente log-log.
    advs = Tuple{Int,String}[]
    for ln in eachline("resultados_funsearch/R1_adv_multim.txt")
        isempty(strip(ln)) && continue
        p = split(strip(ln))
        mm = parse(Int, replace(String(p[1]), "adv_m" => ""))
        push!(advs, (mm, String(p[2])))
    end
    sort!(advs)
    println("¿El adversario de R1 rompe la cadena de (RAM)?")
    println("Criterio R2 del repo: E_rel debe DECAER como ~1/m (pendiente log-log en")
    println("[-1.4,-0.6]) en hosts sanos. El twin NO decae (pendiente +2.83).
")
    @printf(" %-12s %4s %4s %9s %9s %9s
", "host", "m", "k1", "E_rel", "B_spec", "gap(H1)")
    series = Dict{Tuple{String,Int},Vector{Tuple{Int,Float64}}}()
    for (mm, hx) in advs
        for (nb, A) in [("gnp", gnp_host(mm, 13)), ("twin", twin_host(mm, 13)),
                        ("adversario", desde_hex_mat(hx, mm))]
            lam = lambda_max(A, mm); bspec = lam^2 / mm; gg = gap_gemelos(A, mm)
            for k1 in (3, 4)
                wadm = max(1, div(binomial(k1, 2), 2))
                nb_, num, lam_, den, W, WD, N = corrida(A, mm, k1, wadm)
                W == 0 && continue
                E_rel = abs((WD / W) / (den / N) - 1)
                push!(get!(series, (nb, k1), Tuple{Int,Float64}[]), (mm, E_rel))
                @printf(" %-12s %4d %4d %9.5f %9.3f %9.4f
", nb, mm, k1, E_rel, bspec, gg)
                flush(stdout)
            end
        end
    end
    println("
=== PENDIENTE log-log de E_rel contra m (sano: entre -1,4 y -0,6) ===")
    for k1 in (3, 4), nb in ("gnp", "twin", "adversario")
        v = get(series, (nb, k1), Tuple{Int,Float64}[])
        length(v) < 3 && continue
        xs = [log(x[1]) for x in v]; ys = [log(max(x[2], 1e-12)) for x in v]
        mx = sum(xs)/length(xs); my = sum(ys)/length(ys)
        pend = sum((x-mx)*(y-my) for (x,y) in zip(xs,ys)) / sum((x-mx)^2 for x in xs)
        estado = (-1.4 <= pend <= -0.6) ? "SANO" : "NO DECAE COMO 1/m"
        @printf("  k1=%d  %-12s pendiente %+7.3f   %s
", k1, nb, pend, estado)
    end
    return
    m = 28
    hexes = Dict{String,String}()
    hosts = Tuple{String,Matrix{Int}}[]
    println("¿El adversario de R1 rompe la cadena de (RAM)?  m=$m")
    println("Estadistico de la CADENA: E_rel (Lema D). Criterio R4 prefijado del repo:")
    println("el patologico (twin) debe dar E_rel >= 5x los sanos.\n")
    @printf(" %-14s %6s %8s %10s   %s\n", "host", "k1", "E_rel", "B_spec", "gap gemelos (H1)")
    for (nb, A) in hosts
        lam = lambda_max(A, m)
        bspec = lam^2 / m
        gg = gap_gemelos(A, m)
        for k1 in (3, 4)
            wadm = max(1, div(binomial(k1, 2), 2))
            nb_, num, lam_, den, W, WD, N = corrida(A, m, k1, wadm)
            W == 0 && continue
            E_rel = abs((WD / W) / (den / N) - 1)
            @printf(" %-14s %6d %8.5f %10.3f   %.4f%s\n", nb, k1, E_rel, bspec, gg,
                    k1 == 3 ? "" : "")
        end
        flush(stdout)
    end
    println("\numbral de (H2): B_spec <= m^0,20 = ", round(m^0.20, digits = 3),
            "   (el aleatorio da ~1)")
    println("umbral de (H1): gap <= 1 - 2*eps0 = ", round(1 - 2 * 0.04401, digits = 4))
end

if abspath(PROGRAM_FILE) == @__FILE__
    main14()
end
