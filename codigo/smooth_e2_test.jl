# Lema E.2: corr_T = Avg[phi_T * dev^2]/Avg[dev^2] EXACTO (enumeracion completa de
# tuplas) para todo T, en hosts sanos y twin. 2026-08-14.
# Documento: SMOOTH_E2_2026-08-14.md.
#
# CRITERIO PREFIJADO (E2T): en m=64, k=4 (n_c=9, 512 T), enumeracion EXACTA de las
# tuplas ordenadas (61*60*59):
#   (i)  gnp y dos-bloques: max_{T!=0} |corr_T| <= 0.25;
#   (ii) el max por nivel s NO crece con s (s=1..4: max_s <= max_1 * 1.5).
# Twin t=4: se reporta como discriminante (esperado: corr_T grande en algun T).
# Si (i)/(ii) fallan en hosts sanos, la cota de E.2 esta mal calibrada y ESE es el
# resultado.
#
# Uso: julia smooth_e2_test.jl

using Random

include_host = true

struct Host
    A::Matrix{Int}
    m::Int
    a::Int; b::Int; c::Int
end

function gnp_host(m::Int, seed::Int; bloques::Bool = false)
    rng = MersenneTwister(seed)
    A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        pv = 0.5
        if bloques
            pu_ = u <= m ÷ 2 ? 0.50 : 0.544
            pv_ = v <= m ÷ 2 ? 0.50 : 0.544
            pv = (pu_ + pv_) / 2
        end
        e = rand(rng) < pv ? 1 : 0
        A[u, v] = e; A[v, u] = e
    end
    Host(A, m, 1, 2, 3)
end

function twin_host(m::Int, seed::Int; t::Int = 4)
    rng = MersenneTwister(seed)
    g = m ÷ t
    As = zeros(Int, g, g)
    for u in 1:g, v in (u+1):g
        e = rand(rng) < 0.5 ? 1 : 0
        As[u, v] = e; As[v, u] = e
    end
    A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        gu = (u - 1) ÷ t + 1; gv = (v - 1) ÷ t + 1
        gu == gv && continue
        A[u, v] = As[gu, gv]; A[v, u] = As[gu, gv]
    end
    Host(A, m, 1, 2, 3)
end

function qbars(h::Host)
    m = h.m
    se = 0; np = 0
    for u in 4:m, v in (u+1):m
        se += h.A[u, v]; np += 1
    end
    sa = 0; sb = 0; nv = 0
    for v in 4:m
        sa += h.A[h.a, v]; sb += h.A[h.b, v]; nv += 1
    end
    se / np, sa / nv, sb / nv
end

"combo de masa maxima (muestreo)"
function mejor_combo(h::Host, k1::Int, rng)
    cnt = Dict{NTuple{6,Int},Int}()
    vs = collect(4:h.m)
    for _ in 1:20000
        tup = shuffle(rng, vs)[1:k1]
        for wp in 0:k1, pb in 0:1
            q = wp + pb
            sa = 0; sb = 0; lo = 0; okw = true
            for i in 1:k1
                deg = 0
                for j in 1:k1
                    j == i && continue
                    deg += h.A[tup[i], tup[j]]
                end
                ai = h.A[h.a, tup[i]]
                bi = h.A[h.b, tup[i]]
                dt = deg + (i <= wp ? 1 : 0) + ai + bi
                if dt == q
                    lo += 1
                elseif dt != q + 1
                    okw = false; break
                end
                sa += ai; sb += bi
            end
            okw || continue
            key = (wp, pb, q, sa + 1, sb + pb, lo)
            cnt[key] = get(cnt, key, 0) + 1
        end
    end
    sort(collect(cnt); by = x -> -x[2])[1][1]
end

function corrida(nombre::String, h::Host, k::Int)
    k1 = k - 1
    @assert k1 == 3 "exacto solo implementado para k=4"
    m = h.m
    rng = MersenneTwister(11)
    combo = mejor_combo(h, k1, rng)
    (wp, pb, q, alpha, beta, L) = combo
    qe, qa_, qb_ = qbars(h)
    qs = [qe, qe, qe, qa_, qa_, qa_, qb_, qb_, qb_]
    # slots: 1=(1,2) 2=(1,3) 3=(2,3) 4..6=a-bits 7..9=b-bits
    nb = 9
    sig = [sqrt(x * (1 - x)) for x in qs]
    acc_num = zeros(Float64, 1 << nb)   # sum phi_T * dev^2
    acc_den = 0.0                       # sum dev^2
    ntup = 0
    phis = zeros(Float64, nb)
    prodT = zeros(Float64, 1 << nb)
    for u1 in 4:m, u2 in 4:m, u3 in 4:m
        (u2 == u1 || u3 == u1 || u3 == u2) && continue
        tup = (u1, u2, u3)
        # bits
        z = (h.A[u1, u2], h.A[u1, u3], h.A[u2, u3],
             h.A[h.a, u1], h.A[h.a, u2], h.A[h.a, u3],
             h.A[h.b, u1], h.A[h.b, u2], h.A[h.b, u3])
        for i in 1:nb
            phis[i] = (z[i] - qs[i]) / sig[i]
        end
        # dev con q_a empirico por F0
        na = 0; ncand = 0
        d = 0.0
        for v in 4:m
            (v == u1 || v == u2 || v == u3) && continue
            ncand += 1; na += h.A[h.a, v]
        end
        qav = na / ncand
        for v in 4:m
            (v == u1 || v == u2 || v == u3) && continue
            h.A[h.b, v] == pb || continue
            ok = true
            for (i, u) in enumerate(tup)
                quiere = i <= wp ? 1 : 0
                if h.A[v, u] != quiere
                    ok = false; break
                end
            end
            ok || continue
            d += h.A[h.a, v] - qav
        end
        d2 = d * d
        # prodT por DP de subconjuntos
        prodT[1] = 1.0
        len = 1
        for i in 1:nb
            for t in 0:(len-1)
                prodT[len+t+1] = prodT[t+1] * phis[i]
            end
            len <<= 1
        end
        for T in 0:(511)
            acc_num[T+1] += prodT[T+1] * d2
        end
        acc_den += d2
        ntup += 1
    end
    Bref = sqrt(1 / m)   # escala beta2 ~ sqrt(B/m), B~1
    println("[$nombre] combo=$combo  tuplas=$ntup  Avg[dev2]=$(round(acc_den/ntup, digits=4))",
            "  ref sqrt(1/m)=$(round(Bref, digits=3))")
    println("  s   max|corr_T|   rms|corr_T|   (#T)")
    maxs = zeros(Float64, nb)
    for s in 1:4
        mx = 0.0; ss = 0.0; cnt = 0
        for T in 1:511
            count_ones(T) == s || continue
            c = acc_num[T+1] / acc_den
            abs(c) > mx && (mx = abs(c))
            ss += c^2; cnt += 1
        end
        maxs[s] = mx
        println("  ", s, "   ", rpad(round(mx, digits = 4), 12),
                rpad(round(sqrt(ss / cnt), digits = 4), 13), "(", cnt, ")")
    end
    mx_all = maximum(maxs[1:4])
    mx_all, maxs
end

function main()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 64
    println("== E.2: corr_T exacto por enumeracion completa, k=4, m=$m ==")
    r1, m1 = corrida("gnp 1/2", gnp_host(m, 13), 4)
    r2, m2 = corrida("dos bloques perfil", gnp_host(m, 17; bloques = true), 4)
    rt, mt = corrida("twin t=4 (informativo)", twin_host(m, 19), 4)
    ok1 = r1 <= 0.25 && r2 <= 0.25
    ok2 = maximum(m1[2:4]) <= m1[1] * 1.5 && maximum(m2[2:4]) <= m2[1] * 1.5
    println("\nE2T (i) max sanos = $(round(max(r1,r2),digits=4)) <= 0.25 : ", ok1 ? "OK" : "!! FALLA")
    println("E2T (ii) sin crecimiento en s (<=1.5x el nivel 1): ", ok2 ? "OK" : "!! FALLA")
    println("twin: max|corr_T| = $(round(rt,digits=4))  (discriminante)")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
