# F.3(c): el cociente de ventana en el modelo producto MODULADO vs el homogeneo,
# EXACTO por enumeracion. 2026-08-15.
# Documento: F3c_2026-08-15.md.
#
# CRITERIO PREFIJADO (FC1): modelo modulado rank-1 EN BANDA (q_uv = 1/2 + eta*v_u*v_v,
# eta = 0.044), m = 16, k = 4: para el combo central, el cociente de conteos esperados
# de ventana bajo el corrimiento unitario de a-bit,
#     R := N(q, alpha-1, beta, L+1) / N(q, alpha, beta, L)
# cumple |R_mod / R_hom - 1| <= 10*eta = 0.44.  (La prediccion del Lema F.3c es
# (1+O(eta)) por movimiento — corners de banda.)
# N exacto: suma sobre todos los cores F (C(16,4)) y todas las configs internas/bits,
# con pesos producto del modelo.
#
# Uso: julia f3c_test.jl

using Random

function conteo_ventana(m, k, qfun, afun, bfun, combo)
    # N(q,alpha,beta,L) esperado = sum_F sum_configs P[config] * 1[ventana]
    (qq, alpha, beta, L) = combo
    ne = k * (k - 1) ÷ 2
    pares = Tuple{Int,Int}[]
    for i in 1:k, j in (i+1):k
        push!(pares, (i, j))
    end
    total = 0.0
    idx = collect(1:m)
    # enumerar cores F de tamano k
    stack = [(Int[], 1)]
    Fs = Vector{Vector{Int}}()
    function rec(cur, start)
        if length(cur) == k
            push!(Fs, copy(cur)); return
        end
        for x in start:m
            push!(cur, x); rec(cur, x + 1); pop!(cur)
        end
    end
    rec(Int[], 1)
    deg = zeros(Int, k)
    for F in Fs
        for cfg in 0:(1<<(ne+2k))-1
            fill!(deg, 0)
            w = 1.0
            for (e, (i, j)) in enumerate(pares)
                bit = (cfg >> (e - 1)) & 1
                p = qfun(F[i], F[j])
                w *= bit == 1 ? p : 1 - p
                if bit == 1
                    deg[i] += 1; deg[j] += 1
                end
            end
            al = 0; be = 0; lo = 0; okw = true
            for i in 1:k
                ai = (cfg >> (ne + i - 1)) & 1
                bi = (cfg >> (ne + k + i - 1)) & 1
                w *= ai == 1 ? afun(F[i]) : 1 - afun(F[i])
                w *= bi == 1 ? bfun(F[i]) : 1 - bfun(F[i])
                dt = deg[i] + ai + bi
                if dt == qq
                    lo += 1
                elseif dt != qq + 1
                    okw = false; break
                end
                al += ai; be += bi
            end
            okw && al == alpha && be == beta && lo == L && (total += w)
        end
    end
    total
end

function main()
    m, k = 16, 4
    eta = 0.044
    rng = MersenneTwister(3)
    v = [rand(rng) < 0.5 ? 1 : -1 for _ in 1:m]
    qmod(u, w) = 0.5 + eta * v[u] * v[w]
    qhom(u, w) = 0.5
    ahom(u) = 0.5; amod(u) = 0.5 + eta * v[u]      # a tambien modulado (peor caso)
    combo1 = (2, 2, 2, 2)   # (q, alpha, beta, L) central para k=4
    combo2 = (2, 1, 2, 3)   # corrimiento unitario de a-bit: alpha-1, L+1
    println("== FC1: cociente de ventana modulado vs homogeneo, m=$m k=$k eta=$eta ==")
    Nh1 = conteo_ventana(m, k, qhom, ahom, ahom, combo1)
    Nh2 = conteo_ventana(m, k, qhom, ahom, ahom, combo2)
    Nm1 = conteo_ventana(m, k, qmod, amod, ahom, combo1)
    Nm2 = conteo_ventana(m, k, qmod, amod, ahom, combo2)
    Rh = Nh2 / Nh1
    Rm = Nm2 / Nm1
    dist = abs(Rm / Rh - 1)
    ok = dist <= 10eta
    println(" R_hom = $(round(Rh, digits=5))   R_mod = $(round(Rm, digits=5))",
            "   |R_mod/R_hom - 1| = $(round(dist, digits=4))  vs cota $(10eta)",
            ok ? "   OK" : "   !! FALLA")
    println(ok ? "== FC1 OK ==" : "== FC1 FALLA ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
