# (P-2) por WEYL: cuanto ahorro hace falta, y cuanto da un paso de diferenciacion.
#
# EL BLANCO. Con el radio de excision arreglado (R1_p2_arcos), hace falta
#     |Phi(theta)| / Phi(0)  <=  p_eq / polylog        para theta fuera de las bolas,
# porque |R| ~ 1 y el principal es Phi(0)*p_eq. Y p_eq ~ (2/(pi(y-1)))^{(y-1)/2} ~ y^{-y/2}:
# el blanco es SUPERPOLINOMIALMENTE chico en m cuando y >> log m.
#
# LA DESCOMPOSICION DE UN PASO. Con T = (v_1..v_{y-1}) y u = v_y,
#     Phi(theta) = sum_T e(ph(T)) * f_T,     f_T = sum_{u notin T} e( sum_{i<y} psi_i A_{v_i u} )
# con psi_i = th_i + th_y. Cauchy-Schwarz en T:
#     |Phi|^2 <= (#T) * sum_T |f_T|^2
# y desarrollando el cuadrado, con delta_v = A_{vu} - A_{vu'} en {-1,0,1},
#     sum_T |f_T|^2 = sum_{u,u'} sum_T prod_i e(psi_i delta_{v_i}) ~ sum_{u,u'} prod_i S_i(u,u')
#     S_i(u,u') = sum_v e(psi_i delta_v) = (m-d) + d*cos(2 pi psi_i)   (si +-1 balanceados)
# o sea  prod_i S_i/m ~ exp(-2 (d/m) sum_i sin^2(pi psi_i)) ~ e^{-c y}  para el par tipico.
# ⟹ el paso da  |Phi|/Phi(0) <~ m^{-1/2} sqrt(1 + m e^{-c y}) ~ m^{-1/2}:
#
#     UN paso de Weyl compra m^{-1/2}. Iterar compra MENOS (Cauchy-Schwarz degrada el
#     exponente). Y el blanco es m^{-y/2}(y!)^{1/2}. La brecha es EXPONENCIAL en y.
#
# Este script mide las tres cosas a la vez y exhibe la brecha.
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (I-1) CONTROL DE VERDAD: la descomposicion Phi = sum_T e(ph(T)) f_T tiene que reproducir
#        Phi calculada de cero, a 1e-10. Si no, el peel esta mal escrito y no se lee nada.
#  (I-2) CONTROL: la cota de un paso tiene que ser >= |Phi| SIEMPRE (es una cota). Si alguna
#        vez es menor, hay un error.
#  (I-3) VEREDICTO: cota_1paso / blanco. Si crece con y, Weyl no llega, y crece
#        exponencialmente ⟹ ninguna cantidad de pasos arregla nada (los pasos empeoran).
#  (I-4) el peel por CLASES: max_T |f_T|/m contra prod_i |cos(pi psi_i)|. Da c^y, y hay que
#        compararlo con el blanco (y/(e m))^{y/2}: si c^y >> blanco, ese peel tampoco llega.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random

include("R1_llt.jl")

"""todas las tuplas ORDENADAS de longitud L de vertices distintos de 1..m."""
function tuplas(m::Int, L::Int)
    out = Vector{Vector{Int}}()
    idx = zeros(Int, L)
    usado = falses(m)
    function rec(pos)
        if pos > L
            push!(out, copy(idx)); return
        end
        for v in 1:m
            usado[v] && continue
            usado[v] = true; idx[pos] = v
            rec(pos + 1)
            usado[v] = false
        end
    end
    rec(1)
    out
end

adjac(adj, i, j) = (adj[i] >> (j - 1)) & UInt64(1) == UInt64(1)

"""Phi(theta) directo sobre tuplas ordenadas."""
function phi_directo(adj, m::Int, y::Int, th::Vector{Float64})
    z = ComplexF64(0)
    for tt in tuplas(m, y)
        s = 0.0
        for i in 1:y, j in (i+1):y
            adjac(adj, tt[i], tt[j]) && (s += th[i] + th[j])
        end
        z += cis(2π * s)
    end
    z
end

"""Phi por el peel + los f_T, y sum_T |f_T|^2 y max|f_T|."""
function peel(adj, m::Int, y::Int, th::Vector{Float64})
    psi = [th[i] + th[y] for i in 1:(y-1)]
    z = ComplexF64(0)
    sumf2 = 0.0
    maxf = 0.0
    Ts = tuplas(m, y - 1)
    for T in Ts
        # f_T
        f = ComplexF64(0)
        for u in 1:m
            u in T && continue
            s = 0.0
            for i in 1:(y-1)
                adjac(adj, T[i], u) && (s += psi[i])
            end
            f += cis(2π * s)
        end
        sumf2 += abs2(f)
        af = abs(f); af > maxf && (maxf = af)
        # fase interna de T
        s = 0.0
        for i in 1:(y-1), j in (i+1):(y-1)
            adjac(adj, T[i], T[j]) && (s += th[i] + th[j])
        end
        z += cis(2π * s) * f
    end
    (z, sumf2, maxf, length(Ts))
end

function p_eq(y::Int)
    b = [Float64(binomial(big(y - 1), big(d))) / 2.0^(y - 1) for d in 0:(y-1)]
    2 * sum(b[d+1]^y for d in 0:(y-1) if iseven(y * d))
end

function main()
    rng = MersenneTwister(20260817)
    println("(P-2) por Weyl: el ahorro que hace falta contra el que da un paso\n")
    @printf(" %-6s %3s %2s %10s %10s %10s %10s %11s %11s %9s\n",
            "host", "m", "y", "|Phi|/Phi0", "cota1paso", "blanco", "cota/blanco",
            "max|f|/m", "prod|cos|", "peel^y/bl")
    for nb in ("gnp", "aks")
        for (m, y) in ((12, 4), (12, 5), (14, 4), (14, 5), (12, 6))
            adj = host(nb, m, UInt64(hash((nb, m)) | 1))
            th = [rand(rng) for _ in 1:y]
            phi0 = Float64(factorial(big(m)) / factorial(big(m - y)))
            zd = phi_directo(adj, m, y, th)
            (zp, sumf2, maxf, nT) = peel(adj, m, y, th)
            err = abs(zd - zp) / max(abs(zd), 1.0)
            err > 1e-9 && println("  ⚠ (I-1) FALLA: desacuerdo $err")
            cota = sqrt(nT * sumf2)
            bl = p_eq(y)
            psi = [th[i] + th[y] for i in 1:(y-1)]
            pc = prod(abs(cospi(p)) for p in psi)
            @printf(" %-6s %3d %2d %10.3e %10.3e %10.3e %10.2e %11.3e %11.3e %9.2e\n",
                    nb, m, y, abs(zd) / phi0, cota / phi0, bl, (cota / phi0) / bl,
                    maxf / m, pc, (maxf / m)^y / bl)
            flush(stdout)
        end
    end
    println("\n(I-2) cota1paso >= |Phi|/Phi0 siempre (es cota)")
    println("(I-3) cota/blanco: si crece con y, Weyl no llega — y los pasos EMPEORAN")
    println("(I-4) peel^y/bl: el peel por clases da (max|f|/m)^y; si >> 1, tampoco llega")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
