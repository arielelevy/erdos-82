# Ensamble de (S2b-cond): la expansion en base producto SESGADA es identidad, y el
# condicionamiento por ventana es gratis (1+o(1)). 2026-08-14.
# Documento: SMOOTH_S2b_cond_ensamble_2026-08-14.md.
#
# CRITERIOS PREFIJADOS:
#  SC1 (identidad de la expansion): en un host real (gnp m=24), para el combo de masa
#    maxima, la reconstruccion sum_T lambda_T phi_T(x) = omega(x) vale PUNTUALMENTE
#    (|error| <= 1e-9) sobre todas las tuplas F0 muestreadas, con lambda_T calculados
#    SOLO desde la medida producto sesgada (sin mirar el host mas que via qbar_i).
#    Falla => la base o la implementacion estan mal.
#  SC2 (el condicionamiento es gratis): E_rel := |Avg_adm[dev^2]/Avg[dev^2] - 1|
#    <= 0.15 en (a) gnp(128,1/2) y (b) dos bloques perfil (0.50/0.544), con >= 2000
#    muestras admisibles. Si falla, el ensamble esta mal y ESE es el resultado.
#  Se reporta ademas el host de bloques-gemelos (t=4) como discriminante (informativo).
#
# Uso: julia smooth_s2bcond_ensamble.jl

using Random

struct Host
    A::Matrix{Int}
    m::Int
    a::Int; b::Int; c::Int
end

function gnp_host(m::Int, seed::Int; p::Float64 = 0.5, bloques::Bool = false)
    rng = MersenneTwister(seed)
    A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        pv = p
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

# --- estructura de slots internos: k1 = k-1 posiciones, S = primeras wp posiciones ---
# bits: aristas (i<j) en orden lexicografico, luego a-bits (k1), luego b-bits (k1).

function slots(k1::Int)
    pares = Tuple{Int,Int}[]
    for i in 1:k1, j in (i+1):k1
        push!(pares, (i, j))
    end
    pares, length(pares) + 2k1
end

"bits internos de una tupla concreta"
function bits_de(h::Host, tup::Vector{Int}, pares)
    k1 = length(tup)
    nb = length(pares) + 2k1
    z = falses(nb)
    for (e, (i, j)) in enumerate(pares)
        z[e] = h.A[tup[i], tup[j]] == 1
    end
    for i in 1:k1
        z[length(pares)+i] = h.A[h.a, tup[i]] == 1
        z[length(pares)+k1+i] = h.A[h.b, tup[i]] == 1
    end
    z
end

"omega (admisibilidad S1.1) como funcion de los bits internos + patron"
function omega_bits(z, k1::Int, pares, wp::Int, pb::Int, q::Int, alpha::Int, beta::Int, L::Int)
    ne = length(pares)
    deg = zeros(Int, k1)
    for (e, (i, j)) in enumerate(pares)
        if z[e]
            deg[i] += 1; deg[j] += 1
        end
    end
    sa = 0; sb = 0; lo = 0
    for i in 1:k1
        ai = z[ne+i] ? 1 : 0
        bi = z[ne+k1+i] ? 1 : 0
        dt = deg[i] + (i <= wp ? 1 : 0) + ai + bi
        (dt == q || dt == q + 1) || return false
        dt == q && (lo += 1)
        sa += ai; sb += bi
    end
    sa == alpha - 1 && sb + pb == beta && lo == L
end

"dev de la clase T_pi para una tupla concreta (centrado empirico q_a por F0)"
function dev_de(h::Host, tup::Vector{Int}, wp::Int, pb::Int)
    m = h.m
    enF = falses(m)
    for u in tup
        enF[u] = true
    end
    # candidatos y q_a empirico
    na = 0; nc_ = 0
    for v in 1:m
        (v == h.a || v == h.b || v == h.c || enF[v]) && continue
        nc_ += 1; na += h.A[h.a, v]
    end
    qa = na / nc_
    k1 = length(tup)
    d = 0.0
    for v in 1:m
        (v == h.a || v == h.b || v == h.c || enF[v]) && continue
        h.A[h.b, v] == pb || continue
        okv = true
        for i in 1:k1
            quiere = i <= wp ? 1 : 0
            if h.A[v, tup[i]] != quiere
                okv = false; break
            end
        end
        okv || continue
        d += h.A[h.a, v] - qa
    end
    d
end

"medias por tipo de slot (la medida producto sesgada)"
function qbars(h::Host)
    m = h.m
    se = 0; np = 0
    for u in 1:m, v in (u+1):m
        (u <= 3 || v <= 3) && continue          # V' excluye a,b,c = 1,2,3
        se += h.A[u, v]; np += 1
    end
    qe = se / np
    sa = 0; sb = 0; nv = 0
    for v in 4:m
        sa += h.A[h.a, v]; sb += h.A[h.b, v]; nv += 1
    end
    qe, sa / nv, sb / nv
end

"lambda_T exactos de omega en la base producto sesgada (enumeracion 2^nb)"
function lambdas(k1::Int, pares, wp, pb, q, alpha, beta, L, qe, qa, qb)
    ne = length(pares)
    nb = ne + 2k1
    qs = [i <= ne ? qe : (i <= ne + k1 ? qa : qb) for i in 1:nb]
    lam = zeros(Float64, 1 << nb)
    z = falses(nb)
    for x in 0:((1<<nb)-1)
        for i in 1:nb
            z[i] = (x >> (i - 1)) & 1 == 1
        end
        omega_bits(z, k1, pares, wp, pb, q, alpha, beta, L) || continue
        w = 1.0
        for i in 1:nb
            w *= z[i] ? qs[i] : 1 - qs[i]
        end
        # acumular w * phi_T(z) para todo T: transformada tipo WHT con phi por bit
        # phi_i = (z_i - q_i)/sigma_i
        lam[x+1] = w
    end
    # transformada: para cada bit, f_T <- suma_z f(z) prod phi; hacerlo bit a bit
    for i in 1:nb
        sig = sqrt(qs[i] * (1 - qs[i]))
        ph0 = (0 - qs[i]) / sig
        ph1 = (1 - qs[i]) / sig
        h = 1 << (i - 1)
        for base in 0:(2h):((1<<nb)-1)
            for j in (base+1):(base+h)
                f0 = lam[j]; f1 = lam[j+h]
                lam[j] = f0 + f1              # T sin bit i
                lam[j+h] = f0 * ph0 + f1 * ph1  # T con bit i
            end
        end
    end
    lam, qs
end

function phi_T(z, T::Int, qs)
    p = 1.0
    i = 1
    t = T
    while t != 0
        if t & 1 == 1
            sig = sqrt(qs[i] * (1 - qs[i]))
            p *= ((z[i] ? 1.0 : 0.0) - qs[i]) / sig
        end
        t >>= 1; i += 1
    end
    p
end

"combo de masa maxima admisible sobre muestras del host"
function mejor_combo(h::Host, k1::Int, pares, nsamp::Int, rng)
    cnt = Dict{NTuple{6,Int},Int}()
    vs = collect(4:h.m)
    for _ in 1:nsamp
        tup = shuffle(rng, vs)[1:k1]
        z = bits_de(h, tup, pares)
        ne = length(pares)
        for wp in 0:k1, pb in 0:1
            q = wp + pb
            deg = zeros(Int, k1)
            for (e, (i, j)) in enumerate(pares)
                if z[e]
                    deg[i] += 1; deg[j] += 1
                end
            end
            sa = 0; sb = 0; lo = 0; okw = true
            for i in 1:k1
                ai = z[ne+i] ? 1 : 0
                bi = z[ne+k1+i] ? 1 : 0
                dt = deg[i] + (i <= wp ? 1 : 0) + ai + bi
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
    sort(collect(cnt); by = x -> -x[2])[1]
end

function corrida(nombre::String, h::Host, k::Int, nsamp::Int; seed::Int = 11, sc1::Bool = false)
    k1 = k - 1
    pares, nb = slots(k1)
    rng = MersenneTwister(seed)
    (combo, masa) = mejor_combo(h, k1, pares, min(nsamp, 20000), rng)
    (wp, pb, q, alpha, beta, L) = combo
    qe, qa, qb = qbars(h)
    lam, qs = lambdas(k1, pares, wp, pb, q, alpha, beta, L, qe, qa, qb)
    println("[$nombre] combo (wp,pb,q,a,b,L)=$combo  masa~$masa  qbar=(",
            round(qe, digits=3), ",", round(qa, digits=3), ",", round(qb, digits=3), ")")
    vs = collect(4:h.m)
    s_all = 0.0; n_all = 0
    s_adm = 0.0; n_adm = 0
    maxerr = 0.0
    for it in 1:nsamp
        tup = shuffle(rng, vs)[1:k1]
        z = bits_de(h, tup, pares)
        om = omega_bits(z, k1, pares, wp, pb, q, alpha, beta, L)
        d2 = dev_de(h, tup, wp, pb)^2
        s_all += d2; n_all += 1
        om && (s_adm += d2; n_adm += 1)
        if sc1 && it <= 2000
            rec = 0.0
            for T in 0:((1<<nb)-1)
                lam[T+1] == 0.0 && continue
                rec += lam[T+1] * phi_T(z, T, qs)
            end
            e = abs(rec - (om ? 1.0 : 0.0))
            e > maxerr && (maxerr = e)
        end
    end
    sc1 && println("  SC1 reconstruccion puntual: max|err| = $maxerr ",
                   maxerr <= 1e-9 ? "  OK" : "  !! FALLA")
    Eall = s_all / n_all
    Eadm = n_adm > 0 ? s_adm / n_adm : NaN
    erel = abs(Eadm / Eall - 1)
    println("  n_adm = $n_adm   Avg[dev2] = $(round(Eall, digits=4))   ",
            "Avg_adm[dev2] = $(round(Eadm, digits=4))   E_rel = $(round(erel, digits=4))")
    erel, n_adm
end

function main()
    println("== (S2b-cond) ensamble: SC1 identidad + SC2 condicionamiento gratis ==")
    # SC1 en host chico
    h0 = gnp_host(24, 7)
    corrida("SC1 gnp m=24", h0, 4, 4000; sc1 = true)
    # SC2
    e1, n1 = corrida("gnp m=128", gnp_host(128, 13), 4, 400000)
    e2, n2 = corrida("dos bloques perfil m=128", gnp_host(128, 17; bloques = true), 4, 400000)
    et, nt = corrida("twin t=4 m=128 (informativo)", twin_host(128, 19), 4, 400000)
    ok = e1 <= 0.15 && n1 >= 2000 && e2 <= 0.15 && n2 >= 2000
    println("\nSC2: gnp E_rel=$(round(e1,digits=4)) (n=$n1), bloques E_rel=$(round(e2,digits=4)) (n=$n2)  ",
            ok ? "OK" : "!! FALLA")
    println("discriminante twin: E_rel=$(round(et,digits=4)) (n=$nt)")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
