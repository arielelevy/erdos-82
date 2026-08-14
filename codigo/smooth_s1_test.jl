# (S1): verificacion EXACTA de la identidad de switching de ventana (Lema S1.1).
# 2026-08-14. Documento: SMOOTH_S1_2026-08-14.md.
#
# En un host ARBITRARIO (aca G(m,1/2) sembrado — la identidad es combinatoria, vale para
# todo grafo), plantilla (a,b,c) con a !~ b, c ~ b. Ensamble de ventana:
#   N(q,alpha,beta,L) = { F : |F|=k, F cap {a,b,c} = vacio,
#                         dtilde_i := deg_F(i)+a_i+b_i en {q,q+1} para todo i,
#                         Sum a_i = alpha, Sum b_i = beta, #{dtilde_i=q} = L }
# Identidad (doble conteo por (F0, pi), pi = perfil (S, pb) del slot sobre F0 u {b}):
#   LHS1[key]  := Sum_{F en N(key)}  #{v en F : a_v=1, dtilde_v=q+1}   (marcados HIGH con a)
#   LHS0[key2] := Sum_{F en N(key2)} #{v en F : a_v=0, dtilde_v=q}     (marcados LOW sin a)
#   RHS1[key]  := Sum_{(F0,pi) adm} |T_pi cap N(a)|
#   RHS0[key2] := Sum_{(F0,pi) adm} |T_pi sin N(a)|
# con key2 = (q, alpha-1, beta, L+1) — el matching de estados high<->low.
#
# CRITERIO PREFIJADO: igualdad EXACTA (enteros) en TODAS las keys, por dos caminos de
# enumeracion independientes (cores completos vs perfiles abstractos). Un solo desajuste
# = el lema esta mal escrito.
#
# Uso: julia smooth_s1_test.jl

using Random

"itera f sobre todos los k-subconjuntos (indices crecientes) de 1..n"
function forcomb(f::Function, n::Int, k::Int)
    k > n && return
    idx = collect(1:k)
    while true
        f(idx)
        i = k
        while i >= 1 && idx[i] == n - k + i
            i -= 1
        end
        i == 0 && return
        idx[i] += 1
        for j in (i+1):k
            idx[j] = idx[j-1] + 1
        end
    end
end

function host(m::Int, seed::Int)
    rng = MersenneTwister(seed)
    A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5 ? 1 : 0
        A[u, v] = e; A[v, u] = e
    end
    A
end

function plantilla(A::Matrix{Int}, m::Int)
    for a in 1:m, b in 1:m
        (a != b && A[a, b] == 0) || continue
        for c in 1:m
            (c != a && c != b && A[c, b] == 1) || continue
            return (a, b, c)
        end
    end
    error("sin plantilla")
end

function testear(m::Int, k::Int, seed::Int)
    A = host(m, seed)
    (a, b, c) = plantilla(A, m)
    U = [v for v in 1:m if v != a && v != b && v != c]
    nU = length(U)

    # ---- LHS: enumeracion de cores completos ----
    M1 = Dict{NTuple{4,Int},Int}(); M0 = Dict{NTuple{4,Int},Int}()
    NN = Dict{NTuple{4,Int},Int}()   # tamanos de ensamble, para el reporte
    dt = zeros(Int, k); av = zeros(Int, k); bv = zeros(Int, k)
    forcomb(nU, k) do idx
        F = (U[i] for i in idx)
        Fv = collect(F)
        for i in 1:k
            d = 0
            for j in 1:k
                i != j && (d += A[Fv[i], Fv[j]])
            end
            av[i] = A[Fv[i], a]; bv[i] = A[Fv[i], b]
            dt[i] = d + av[i] + bv[i]
        end
        dmin, dmax = extrema(dt)
        dmax - dmin > 1 && return
        alpha = sum(av); beta = sum(bv)
        qs = dmax == dmin ? (dmin - 1 >= 0 ? (dmin - 1, dmin) : (dmin,)) : (dmin,)
        for q in qs
            L = count(==(q), dt)
            key = (q, alpha, beta, L)
            NN[key] = get(NN, key, 0) + 1
            m1 = 0; m0 = 0
            for i in 1:k
                (av[i] == 1 && dt[i] == q + 1) && (m1 += 1)
                (av[i] == 0 && dt[i] == q) && (m0 += 1)
            end
            m1 > 0 && (M1[key] = get(M1, key, 0) + m1)
            m0 > 0 && (M0[key] = get(M0, key, 0) + m0)
        end
    end

    # ---- RHS: enumeracion INDEPENDIENTE por (F0, pi) abstracto ----
    R1 = Dict{NTuple{4,Int},Int}(); R0 = Dict{NTuple{4,Int},Int}()
    k0 = k - 1
    deg0 = zeros(Int, k0); a0 = zeros(Int, k0); b0 = zeros(Int, k0)
    forcomb(nU, k0) do idx
        F0 = [U[i] for i in idx]
        for i in 1:k0
            d = 0
            for j in 1:k0
                i != j && (d += A[F0[i], F0[j]])
            end
            deg0[i] = d; a0[i] = A[F0[i], a]; b0[i] = A[F0[i], b]
        end
        sa0 = sum(a0); sb0 = sum(b0)
        for Sm in 0:(2^k0-1), pb in 0:1
            sS = count_ones(Sm)
            q = sS + pb                       # forzado por el slot: dtilde_slot alto = q+1
            ok = true; L0 = 0
            for i in 1:k0
                di = deg0[i] + ((Sm >> (i - 1)) & 1) + a0[i] + b0[i]
                if di == q
                    L0 += 1
                elseif di != q + 1
                    ok = false; break
                end
            end
            ok || continue
            # clase de tipo T_pi: candidatos fuera de F0 u {a,b,c} con perfil exacto
            t1 = 0; t0 = 0
            for v in U
                enF0 = false
                for x in F0
                    x == v && (enF0 = true; break)
                end
                enF0 && continue
                A[v, b] == pb || continue
                okS = true
                for i in 1:k0
                    if A[v, F0[i]] != ((Sm >> (i - 1)) & 1)
                        okS = false; break
                    end
                end
                okS || continue
                A[v, a] == 1 ? (t1 += 1) : (t0 += 1)
            end
            key1 = (q, sa0 + 1, sb0 + pb, L0)          # core con slot HIGH y a=1
            key2 = (q, sa0, sb0 + pb, L0 + 1)          # core con slot LOW  y a=0
            t1 > 0 && (R1[key1] = get(R1, key1, 0) + t1)
            t0 > 0 && (R0[key2] = get(R0, key2, 0) + t0)
        end
    end

    # ---- comparacion exacta ----
    fallas = 0
    for key in union(keys(M1), keys(R1))
        if get(M1, key, 0) != get(R1, key, 0)
            fallas += 1
            println("  !! LADO-1 key=$key : LHS=$(get(M1,key,0)) RHS=$(get(R1,key,0))")
        end
    end
    for key in union(keys(M0), keys(R0))
        if get(M0, key, 0) != get(R0, key, 0)
            fallas += 1
            println("  !! LADO-0 key=$key : LHS=$(get(M0,key,0)) RHS=$(get(R0,key,0))")
        end
    end
    nk = length(union(keys(M1), keys(R1))) + length(union(keys(M0), keys(R0)))
    println("  m=$m k=$k seed=$seed | keys comparadas: $nk | fallas: $fallas | ",
            fallas == 0 ? "EXACTO" : "ROTO")

    # reporte: un ejemplo de la descomposicion del cociente (la forma que usa (S2))
    ej = 0
    for (key, n1) in sort(collect(NN); by = x -> -x[2])
        (q, alpha, beta, L) = key
        key2 = (q, alpha - 1, beta, L + 1)
        haskey(NN, key2) || continue
        x1 = get(M1, key, 0); y0 = get(M0, key2, 0)
        (x1 > 0 && y0 > 0) || continue
        r = NN[key2] / NN[key]
        rf = (get(R0, key2, 0) / get(R1, key, 0)) * (x1 / NN[key]) / (y0 / NN[key2])
        println("    ej: N$key2/N$key = $(round(r,digits=5)) ",
                "= [T0/T1]*[Xbar/Ybar] = $(round(rf,digits=5))  ",
                "(Xbar=$(round(x1/NN[key],digits=3)), Ybar=$(round(y0/NN[key2],digits=3)))")
        ej += 1
        ej >= 3 && break
    end
    fallas
end

function main()
    println("== (S1): identidad de switching de ventana, verificacion exacta ==")
    tot = 0
    for (m, k, seed) in ((20, 4, 7), (22, 4, 11), (22, 5, 7), (24, 5, 13))
        tot += testear(m, k, seed)
    end
    println(tot == 0 ? "\nTODO EXACTO: el Lema S1.1 verifica en 4 hosts." :
            "\n$tot FALLAS: revisar el enunciado del lema.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
