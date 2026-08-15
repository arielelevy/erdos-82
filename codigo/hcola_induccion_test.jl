# H-cola, la induccion: verificacion de las dos piezas cuantitativas. 2026-08-14.
# Documento: Hcola_induccion_2026-08-14.md.
#
# CRITERIOS PREFIJADOS:
#  HB0 (Lema W1-central, exacto en racionales): para m in {60, 200}, l in 1..12, todo
#    Delta in 0..m:  |K_l(Delta;m)/C(m,l)| <= (3*max(|mu|, sqrt(l/m)))^l.
#    PASS = 0 fallas. Si falla, la induccion del lema esta mal.
#  HB1 (momentos al nivel l): en gnp(1024,1/2) y dos-bloques perfil (0.50/0.544),
#    X_l = |sum_{v not in R} (-1)^{deg(v,R)}|/(m-l), R uniforme:
#    E[X_l^{2r}] <= 3*(2r-1)!! * m^{-r}   para l in {4,8,16}, r in {2,3}  (MC 20000).
#    Si falla en hosts sanos, la cota de momentos esta mal calibrada.
#  HB2 (informativo): twin t=4: se reporta la inflacion (esperado: ordenes de magnitud).
#
# Uso: julia hcola_induccion_test.jl

using Random

function kraw_exact(w::Int, d::Int, n::Int)
    s = big(0)
    for j in 0:min(w, d)
        w - j <= n - d || continue
        t = binomial(big(d), big(j)) * binomial(big(n - d), big(w - j))
        s += isodd(j) ? -t : t
    end
    s
end

function hb0()
    fallas = 0
    peor = 0.0
    for n in (60, 200), l in 1:12
        Cnl = binomial(big(n), big(l))
        for d in 0:n
            r = Float64(kraw_exact(l, d, n) // Cnl)
            mu = abs(1 - 2d / n)
            M = max(mu, sqrt(l / n))
            cota = (3M)^l
            ratio = abs(r) / cota
            ratio > 1 && (fallas += 1)
            ratio > peor && (peor = ratio)
        end
    end
    println("HB0: fallas = $fallas   peor |r|/(3M)^l = $(round(peor, digits=4))",
            fallas == 0 ? "   OK" : "   !! FALLA")
    fallas == 0
end

function make_gnp(m, seed; bloques = false)
    rng = MersenneTwister(seed)
    A = falses(m, m)
    for u in 1:m, v in (u+1):m
        p = 0.5
        if bloques
            pu = u <= m ÷ 2 ? 0.50 : 0.544
            pv = v <= m ÷ 2 ? 0.50 : 0.544
            p = (pu + pv) / 2
        end
        e = rand(rng) < p
        A[u, v] = e; A[v, u] = e
    end
    A
end

function make_twin(m, seed; t = 4)
    rng = MersenneTwister(seed)
    g = m ÷ t
    As = falses(g, g)
    for u in 1:g, v in (u+1):g
        e = rand(rng) < 0.5
        As[u, v] = e; As[v, u] = e
    end
    A = falses(m, m)
    for u in 1:m, v in (u+1):m
        gu = (u - 1) ÷ t + 1; gv = (v - 1) ÷ t + 1
        gu == gv && continue
        A[u, v] = As[gu, gv]; A[v, u] = As[gu, gv]
    end
    A
end

function momentos(nombre, A, m, ls, nsamp, seed; criterio = true)
    rng = MersenneTwister(seed)
    ok = true
    for l in ls
        s4 = 0.0; s6 = 0.0
        par = falses(m)
        for _ in 1:nsamp
            R = Set{Int}()
            while length(R) < l
                push!(R, rand(rng, 1:m))
            end
            fill!(par, false)
            for u in R, v in 1:m
                A[u, v] && (par[v] = !par[v])
            end
            T = 0
            for v in 1:m
                v in R && continue
                T += par[v] ? -1 : 1
            end
            X = abs(T) / (m - l)
            s4 += X^4; s6 += X^6
        end
        m4 = s4 / nsamp; m6 = s6 / nsamp
        c4 = 3 * 3 / m^2       # 3*(2r-1)!!, r=2: 3!!=3
        c6 = 3 * 15 / m^3      # r=3: 5!!=15
        o4 = m4 <= c4; o6 = m6 <= c6
        println("  [$nombre] l=$l  E[X^4]=$(round(m4, sigdigits=3)) vs $(round(c4, sigdigits=3)) ",
                o4 ? "OK" : "!!", "   E[X^6]=$(round(m6, sigdigits=3)) vs $(round(c6, sigdigits=3)) ",
                o6 ? "OK" : "!!")
        criterio && (ok &= o4 && o6)
    end
    ok
end

function main()
    println("== H-cola induccion: HB0 (W1-central) + HB1 (momentos) ==")
    o0 = hb0()
    m = 1024
    println("HB1: m=$m, 20000 muestras")
    o1 = momentos("gnp 1/2", make_gnp(m, 13), m, (4, 8, 16), 20000, 5)
    o2 = momentos("dos bloques", make_gnp(m, 17; bloques = true), m, (4, 8, 16), 20000, 5)
    println("HB2 (informativo): twin t=4")
    momentos("twin t=4", make_twin(m, 19), m, (4, 8, 16), 20000, 5; criterio = false)
    println(o0 && o1 && o2 ? "== HB0+HB1 OK ==" : "== HAY FALLAS ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
