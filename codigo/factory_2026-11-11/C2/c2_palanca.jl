# Frente C2 -- (a) palanca en theta -> 1 para G NO regular, literal;
#               (b) chequeo aritmetico de las constantes de la barrera.
# uso: julia c2_palanca.jl
include(joinpath(@__DIR__, "c2_common.jl"))

function a_region_alta(h, M, s)
    best = -Inf; bD = 0
    for D in 1:s-1
        if 2D >= s
            x = 1 - log(M / h[D+1]) / log(s / D)
            if x > best; best = x; bD = D; end
        end
    end
    return best, bD
end

function palanca()
    println("== (a) H_r(G) con G = K_{n-1} + K_1 (un vertice aislado): paso con theta cerca de 1")
    for (n, r) in ((3, 1), (4, 1), (5, 1), (6, 1), (3, 2))
        N = r * n; M = 4N
        G = zeros(UInt64, n)
        for i in 1:n-1, j in 1:n-1
            if i != j; G[i] |= UInt64(1) << (j - 1); end
        end
        adj = build_H(G, n, r)
        s = spread_total(adj, M)
        h = acumular(curva_exacta(adj, M))
        Dp = 2N - r - n                       # spread predicho al quitar el aislado de A y D
        ap = Dp >= 1 ? 1 - log(M / (M - 2r)) / log(s / Dp) : NaN
        aa, Da = a_region_alta(h, M, s)
        # misma cuenta con G vacio (regular) como referencia
        h0 = acumular(curva_exacta(build_H(zeros(UInt64, n), n, r), M))
        s0 = (2r - 1) * n
        a0, D0 = a_region_alta(h0, M, s0)
        println("(n,r)=($n,$r): s=$s (pred $(2N-2));  h_{$Dp}=$(h[Dp+1]) (pred >= $(M-2r));  a del paso predicho=$(round(ap,digits=4));  max a en theta>=1/2: $(round(aa,digits=4)) (D=$Da);  con G vacio: $(round(a0,digits=4));  log2(1+1/2r)=$(round(log2(1+1/(2r)),digits=4))")
    end
end

function constantes()
    println("== (b) constantes")
    # (b1) g(u) = ln(1+(u-1)/(2r))/ln(u) <= log2(1+1/(2r)) en u in (1,2]; creciente
    viol = 0; nomono = 0; tot = 0
    for r in 1:200
        cota = log2(1 + 1 / (2r)); prev = -Inf
        for k in 1:2000
            u = 1 + k / 2000
            g = log(1 + (u - 1) / (2r)) / log(u)
            tot += 1
            if g > cota + 1e-13; viol += 1; end
            if g < prev - 1e-13; nomono += 1; end
            prev = g
        end
    end
    println("(b1) pares (r,u): $tot  violaciones de g<=log2(1+1/2r): $viol  no monotonia: $nomono")
    # (b2) L*log2(1+1/(2 r_L)) con r_L = ceil(L/(2 lam)) - 1, L >= 4 lam:  < 2 lam/ln2 ; limite lam/ln2
    v1 = 0; c1 = 0; tot2 = 0; maxratio = 0.0
    for p in 1:60, q in 1:20              # lam = p/q
        lam = p / q
        for k in 0:4000
            L = 4lam + k * lam / 50
            rL = ceil(Int, L / (2lam) - 1e-12) - 1
            rL < 2 && (rL = 2)             # L = 4 lam exacto: r = 2 exige 4 lam < L; se salta el borde
            if !(2 * rL * lam < L); continue; end
            tot2 += 1
            x = L * log2(1 + 1 / (2rL))
            maxratio = max(maxratio, x / lam)
            if x >= 2lam / log(2); v1 += 1; end
            if x >= 1.05 * lam / log(2); c1 += 1; end       # control: la constante limite NO vale para L finito
        end
    end
    println("(b2) pares (lam,L): $tot2  violaciones de L*a < 2 lam/ln2: $v1   [control] casos con L*a >= 1.05 lam/ln2: $c1   max (L*a)/lam = $(round(maxratio,digits=4))  (2/ln2 = $(round(2/log(2),digits=4)), 1/ln2 = $(round(1/log(2),digits=4)))")
    # (b3) theta < 1/2: cota max(1/2, theta+(1-theta)/(2r)) y umbral theta* = (r-1)/(2r-1)
    v3 = 0; tot3 = 0
    for r in 2:100, k in 1:999
        th = k / 2000                      # theta en (0, 1/2)
        tot3 += 1
        ths = (r - 1) / (2r - 1)
        rho = max(0.5, th + (1 - th) / (2r))
        if (th <= ths) != (rho <= 0.5 + 1e-15); v3 += 1; end
    end
    println("(b3) pares (r,theta<1/2): $tot3  discrepancias del umbral theta*=(r-1)/(2r-1): $v3")
end

palanca()
constantes()
