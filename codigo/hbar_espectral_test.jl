# (H-bar) espectral (Rama B): verificacion del Lema B.1 (pares) y la identidad de
# orden j. 2026-08-15. Documento: Hbar_espectral_2026-08-15.md.
#
# CRITERIOS PREFIJADOS:
#  HE1 (identidad + cota, pares): en gnp(400,1/2) y en host plantado (40 filas
#    alineadas, flip 0.15):
#    (a) IDENTIDAD exacta: sum_{u!=v} <x_u,x_v>^2 = tr(X^4) - m^3  (entera, 0 error);
#    (b) COTA: N_t*(t*m)^2 <= tr(X^4) - m^3 <= (lmax^2 - m)*m^2   para t in {0.3, 0.4};
#    (c) MECANISMO: en el plantado, N_{0.3} >= C(40,2)*0.9  Y  B_spec >= 3x el de gnp.
#  HE2 (identidad de orden j): para m=60, j=3: sum_{|J|=j} T_J^2 = sum_{u,u'} e_j(w^{uu'})
#    con w_v = X_{vu}X_{vu'}, exacta en enteros (0 error). [la base del Lema B.2]
#
# Uso: julia hbar_espectral_test.jl

using LinearAlgebra, Random

function signed_host(m, seed; plant::Int = 0, flip::Float64 = 0.15)
    rng = MersenneTwister(seed)
    X = ones(Int, m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5 ? 1 : -1
        X[u, v] = e; X[v, u] = e
    end
    if plant > 0
        z = [rand(rng) < 0.5 ? 1 : -1 for _ in 1:m]
        for u in 1:plant
            for v in 1:m
                v == u && continue
                val = rand(rng) < flip ? -z[v] : z[v]
                X[u, v] = val; X[v, u] = val
            end
        end
    end
    X
end

function he1(nombre, X, m)
    G = X * X                       # G[u,v] = <x_u, x_v>
    s2 = 0
    for u in 1:m, v in 1:m
        u == v && continue
        s2 += G[u, v]^2
    end
    trX4 = sum(G .^ 2)
    ident = s2 == trX4 - m^3        # diag: <x_u,x_u> = m
    lmax = maximum(abs.(eigvals(Symmetric(Float64.(X)))))
    Bspec = lmax^2 / m              # escala tipo ||X||^2/m (senal + ruido)
    ok = ident
    println("[$nombre] identidad: ", ident ? "EXACTA" : "!! FALLA",
            "   lmax^2/m = $(round(Bspec, digits=2))")
    for t in (0.3, 0.4)
        Nt = 0
        for u in 1:m, v in (u+1):m
            abs(G[u, v]) >= t * m && (Nt += 1)
        end
        cota = (lmax^2 - m) * m^2 / (t * m)^2
        okc = Nt <= cota
        ok &= okc
        println("  t=$t: N_t = $Nt   cota espectral = $(round(cota, digits=1))",
                okc ? "   OK" : "   !! FALLA")
    end
    ok, Bspec, sum(abs.(G[u, v]) >= 0.3m for u in 1:m, v in 1:m if u < v)
end

function he2(m, seed)
    X = signed_host(m, seed)
    j = 3
    # lado 1: suma directa sobre J
    lhs = 0
    idx = collect(1:m)
    for a in 1:m, b in (a+1):m, c in (b+1):m
        T = 0
        for u in 1:m
            T += X[a, u] * X[b, u] * X[c, u]
        end
        lhs += T^2
    end
    # lado 2: sum_{u,u'} e_3(w), w_v = X[v,u]*X[v,u']
    rhs = 0
    for u in 1:m, up in 1:m
        p1 = 0; p2 = 0; p3 = 0
        for v in 1:m
            w = X[v, u] * X[v, up]
            p1 += w; p2 += w^2; p3 += w^3
        end
        e3 = (p1^3 - 3p1 * p2 + 2p3) ÷ 6
        rhs += e3
    end
    ok = lhs == rhs
    println("[HE2] j=3, m=$m: sum_J T_J^2 = $lhs  vs  sum e_3 = $rhs   ",
            ok ? "IDENTIDAD EXACTA" : "!! FALLA")
    ok
end

"HE3: e_j(w) = K_j(b; m) exacto para w en {+-1}^m (la identidad Krawtchouk del Lema B.2)"
function he3(m, seed)
    rng = MersenneTwister(seed)
    ok = true
    for rep in 1:20
        w = [rand(rng) < 0.5 ? 1 : -1 for _ in 1:m]
        b = count(==(-1), w)
        for j in 1:5
            # e_j directo (Newton via DP)
            e = zeros(BigInt, j + 1)
            e[1] = 1
            for x in w
                for i in min(j, 0) + j:-1:1
                    e[i+1] += e[i] * x
                end
            end
            # K_j(b; m) = sum_s (-1)^s C(b,s) C(m-b, j-s)
            K = sum((-1)^s * binomial(big(b), big(s)) * binomial(big(m - b), big(j - s))
                    for s in 0:j)
            if e[j+1] != K
                ok = false
                println("  !! HE3 falla: m=$m rep=$rep j=$j  e_j=$(e[j+1]) K=$K")
            end
        end
    end
    println("[HE3] e_j(w) = K_j(b;m), 20 vectores x j<=5: ", ok ? "IDENTIDAD EXACTA" : "!! FALLA")
    ok
end

function main()
    println("== (H-bar) espectral: HE1 (pares) + HE2 (orden j) ==")
    m = 400
    o1, B1, _ = he1("gnp 1/2", signed_host(m, 13), m)
    o2, B2, N2 = he1("plantado 40 filas", signed_host(m, 13; plant = 40), m)
    okmech = N2 >= binomial(40, 2) * 0.9 && B2 >= 3B1
    println("[mecanismo] N_{0.3}(plantado) = $N2 >= $(round(Int, binomial(40,2)*0.9))",
            "  y  B $(round(B2,digits=1)) >= 3x$(round(B1,digits=1)): ",
            okmech ? "OK" : "!! FALLA")
    o3 = he2(60, 7)
    o4 = he3(60, 11)
    println(o1 && o2 && okmech && o3 && o4 ? "== TODO OK ==" : "== HAY FALLAS ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
