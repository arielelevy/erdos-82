# El test decisivo, adversario POR ADVERSARIO.
#
# El promedio del grupo a m=28 mezcla dos cosas muy distintas:
#   - los del objetivo MAXIMO: los legitimos, que cumplen (H1) y (H2) y solo hunden UNA escala
#   - los del objetivo SUMA:   hundieron TODO 240x, probablemente fuera de la clase
# y el rango lo delata: S|lam*corr| entre 0,14 y 1680 en el mismo grupo.
#
# Estadistico: S|lam*corr| — el UNICO con poder segun E2_reparacion_2026-08-16 §3
# (sanos 0,12-0,88 · twin 9-43, separacion 30x). E_rel NO discrimina (R4 falla).
#
# Lo que decide: si un adversario del objetivo MAXIMO, que cumple (H1) y (H2), da
# S|lam*corr| en el rango del twin o peor, entonces las hipotesis de host de (RAM) NO
# excluyen un host que el propio estadistico de la cadena marca como patologico.

using Base.Threads, Printf, Random
include("e2_reparacion_vm.jl")

function desde_hex_mat(hx::String, m::Int)
    cod = parse(BigInt, hx, base = 16); A = zeros(Int, m, m); k = 0
    for i in 1:m, j in (i+1):m
        e = ((cod >> k) & 1) == 1 ? 1 : 0
        A[i, j] = e; A[j, i] = e; k += 1
    end
    A
end

function gap_gemelos(A::Matrix{Int}, m::Int)
    q = [sum(A[u, :]) / m for u in 1:m]; peor = -Inf
    for u in 1:m, v in (u+1):m
        num = 0.0; nu = 0.0; nv = 0.0
        for w in 1:m
            (w == u || w == v) && continue
            zu = A[u, w] - q[u]; zv = A[v, w] - q[v]
            num += zu * zv; nu += zu^2; nv += zv^2
        end
        c = num / sqrt(max(nu * nv, 1e-12)); c > peor && (peor = c)
    end
    peor
end

function lambda_max(A::Matrix{Int}, m::Int)
    p = sum(A) / (m * (m - 1))
    M = [i == j ? 0.0 : A[i, j] - p for i in 1:m, j in 1:m]
    x = randn(MersenneTwister(7), m); lam = 0.0
    for _ in 1:3000
        y = M * x; n = sqrt(sum(y .^ 2)); n < 1e-300 && break
        x = y / n; lam = n
    end
    lam
end

function sabs_de(A, m, k1)
    wadm = max(1, div(binomial(k1, 2), 2))
    nb, num, lam, den, W, WD, N = corrida(A, m, k1, wadm)
    W == 0 && return NaN
    lam0 = lam[1]; s = 0.0
    @inbounds for T in 2:(1 << nb)
        s += abs((lam[T] / lam0) * (num[T] / den))
    end
    s
end

function main16()
    m = 28
    filas = Tuple{String,Matrix{Int}}[]
    for ln in eachline("resultados_funsearch/R1_adv_todos.txt")
        isempty(strip(ln)) && continue
        p = split(strip(ln))
        nb = String(p[1])
        occursin("_m$(m)_", nb) || continue
        push!(filas, (nb, desde_hex_mat(String(p[2]), m)))
    end
    push!(filas, ("REF_gnp", gnp_host(m, 13)))
    push!(filas, ("REF_twin(patol)", twin_host(m, 13)))
    println("Adversario por adversario, m=$m.  Estadistico con poder: S|lam*corr|")
    println("referencia: sanos 0,12-0,88 (k1=3) · twin 9-43 · umbrales (H2) 1,947 y (H1) 0,912\n")
    @printf(" %-26s %10s %10s %9s %9s  %s\n",
            "host", "S|.| k1=3", "S|.| k1=4", "B_spec", "gap(H1)", "veredicto")
    for (nb, A) in filas
        s3 = sabs_de(A, m, 3)
        s4 = sabs_de(A, m, 4)
        bs = lambda_max(A, m)^2 / m
        gg = gap_gemelos(A, m)
        cumpleH = (bs <= m^0.20) && (gg <= 0.912)
        patol = (s3 >= 9.0) || (s4 >= 29.0)
        ver = patol ? (cumpleH ? "★ PATOLOGICO Y CUMPLE (H1)+(H2)" : "patologico, pero viola H") :
                      (cumpleH ? "sano" : "sano pero viola H")
        @printf(" %-26s %10.3f %10.3f %9.3f %9.4f  %s\n", nb, s3, s4, bs, gg, ver)
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main16()
end
