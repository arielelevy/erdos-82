# (S2): verificacion del esqueleto — Parseval de perfiles (Lema S2.1), la restriccion por
# admisibilidad, y el control discriminante sano vs gemelos-en-bloque. 2026-08-14.
# Documento: SMOOTH_S2_2026-08-14.md.
#
# Lema S2.1 (Parseval de perfiles, EXACTO, por F0 fijo, host arbitrario):
#   Sum_{pi} ( Sum_{v en T_pi} xi_v )^2  =  2^{-k} Sum_{mask} B_mask^2
# donde pi recorre los 2^k perfiles (k-1 bits de adyacencia a F0 + el b-bit),
# xi_v = 1[v ~ a] - q_a, y B_mask = Sum_v xi_v (-1)^{popcount(perfil(v) & mask)} son los
# sesgos cruzados de la familia (H_w) con N(a).
#
# CRITERIOS PREFIJADOS:
#   (SQ1) Identidad EXACTA en Rational{Int} para todo F0 muestreado, en host sano Y en
#         host de bloques-gemelos. Un desajuste = el lema esta mal.
#   (SQ2) M2_adm := Sum_{pi admisible} (.)^2 <= Sum_{pi} (.)^2 en todo F0 (positividad).
#   (SQ3) Discriminacion: R := Sum_F0 M2_adm / Sum_F0 Sum_adm |T_pi|^2 debe ser
#         ~t veces mayor en el host de bloques de tamano t que en el sano a igual (m,k).
#         Si no discrimina, el estadistico no mide alineacion con gemelos y (S2) esta
#         mal planteado.
#
# Uso: julia smooth_s2_test.jl

using Random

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

function host_sano(m::Int, seed::Int)
    rng = MersenneTwister(seed)
    A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5 ? 1 : 0
        A[u, v] = e; A[v, u] = e
    end
    A
end

"bloques gemelos de tamano t entre los vertices 4..m; 1,2,3 (=a,b,c) singletons."
function host_bloques(m::Int, t::Int, seed::Int)
    rng = MersenneTwister(seed)
    blk = zeros(Int, m)
    blk[1] = 1; blk[2] = 2; blk[3] = 3
    nb = 3
    v = 4
    while v <= m
        nb += 1
        for j in 0:(t-1)
            v + j > m && break
            blk[v+j] = nb
        end
        v += t
    end
    E = Dict{Tuple{Int,Int},Int}()
    A = zeros(Int, m, m)
    for u in 1:m, v2 in (u+1):m
        bu, bv = blk[u], blk[v2]
        bu == bv && continue                     # intra-bloque: sin aristas (gemelos)
        key = bu < bv ? (bu, bv) : (bv, bu)
        e = get!(E, key) do
            rand(rng) < 0.5 ? 1 : 0
        end
        A[u, v2] = e; A[v2, u] = e
    end
    A
end

function plantilla_fija(A::Matrix{Int})
    # a=1, b=2, c=3; exigir a !~ b y c ~ b (los hosts sembrados los cumplen o se re-siembra)
    (A[1, 2] == 0 && A[3, 2] == 1) ? (1, 2, 3) : nothing
end

function correr(A::Matrix{Int}, m::Int, k::Int, nombre::String)
    pl = plantilla_fija(A)
    pl === nothing && (println("  [$nombre] plantilla no cumple, saltear"); return nothing)
    (a, b, c) = pl
    U = [v for v in 1:m if v != a && v != b && v != c]
    nU = length(U)
    da = count(v -> A[v, a] == 1, U)
    qa = da // nU
    k0 = k - 1
    nprof = 1 << k
    fallas_id = 0; fallas_pos = 0
    M2a = 0.0; D2a = 0.0; nF0 = 0
    Scell = zeros(Rational{Int}, nprof)
    Tcell = zeros(Int, nprof)
    deg0 = zeros(Int, k0); a0 = zeros(Int, k0); b0 = zeros(Int, k0)
    forcomb(nU, k0) do idx
        F0 = [U[i] for i in idx]
        fill!(Scell, 0 // 1); fill!(Tcell, 0)
        for i in 1:k0
            d = 0
            for j in 1:k0
                i != j && (d += A[F0[i], F0[j]])
            end
            deg0[i] = d; a0[i] = A[F0[i], a]; b0[i] = A[F0[i], b]
        end
        for v in U
            enF0 = false
            for x in F0
                x == v && (enF0 = true; break)
            end
            enF0 && continue
            prof = 0
            for i in 1:k0
                prof |= A[v, F0[i]] << (i - 1)
            end
            prof |= A[v, b] << k0
            Scell[prof+1] += (A[v, a] == 1 ? 1 - qa : -qa)
            Tcell[prof+1] += 1
        end
        # (SQ1) Parseval exacto
        LHS = sum(s^2 for s in Scell)
        RHS = 0 // 1
        for mask in 0:(nprof-1)
            B = 0 // 1
            for p in 0:(nprof-1)
                B += isodd(count_ones(p & mask)) ? -Scell[p+1] : Scell[p+1]
            end
            RHS += B^2
        end
        RHS //= nprof
        LHS != RHS && (fallas_id += 1)
        # (SQ2)+(SQ3): restringir a perfiles ADMISIBLES (ventana con slot high forzado)
        m2 = 0 // 1; d2 = 0
        for pb in 0:1, Sm in 0:(1<<k0)-1
            q = count_ones(Sm) + pb
            ok = true
            for i in 1:k0
                di = deg0[i] + ((Sm >> (i - 1)) & 1) + a0[i] + b0[i]
                (di == q || di == q + 1) || (ok = false; break)
            end
            ok || continue
            p = Sm | (pb << k0)
            m2 += Scell[p+1]^2
            d2 += Tcell[p+1]^2
        end
        m2 > LHS && (fallas_pos += 1)
        M2a += Float64(m2); D2a += Float64(d2); nF0 += 1
    end
    R = M2a / D2a
    println("  [$nombre] m=$m k=$k | F0: $nF0 | (SQ1) fallas: $fallas_id | (SQ2) fallas: ",
            "$fallas_pos | R = M2adm/Sum|T|^2 = ", round(R, digits = 5))
    (fallas_id, fallas_pos, R)
end

"busca una semilla cuyo host cumpla la plantilla fija a=1,b=2,c=3"
function con_plantilla(gen::Function, s0::Int)
    for s in s0:(s0+200)
        A = gen(s)
        A[1, 2] == 0 && A[3, 2] == 1 && return A
    end
    error("sin semilla con plantilla")
end

function main()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 96
    ks = length(ARGS) >= 2 ? [parse(Int, x) for x in split(ARGS[2], ",")] : [3, 4]
    t = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 4
    println("== (S2): Parseval de perfiles + admisibilidad + control de gemelos ==")
    println("   m=$m ks=$ks t=$t")
    As = con_plantilla(s -> host_sano(m, s), 41)
    Ab = con_plantilla(s -> host_bloques(m, t, s), 43)
    rs = Tuple{Int,Int,Float64}[]
    for k in ks
        r1 = correr(As, m, k, "sano   ")
        r2 = correr(Ab, m, k, "bloq t=$t")
        (r1 === nothing || r2 === nothing) && continue
        push!(rs, (r1[1] + r2[1], r1[2] + r2[2], r2[3] / r1[3]))
        println("    k=$k: R_bloq/R_sano = ", round(r2[3] / r1[3], digits = 2),
                "  (esperado ~t=$t)")
        flush(stdout)
    end
    if all(x -> x[1] == 0 && x[2] == 0, rs)
        println("\n(SQ1)(SQ2) EXACTAS en todos los casos.")
    else
        println("\nFALLAS: revisar el lema.")
    end
end

function main_viejo()
    m = 96; t = 4
    As = con_plantilla(s -> host_sano(m, s), 41)
    Ab = con_plantilla(s -> host_bloques(m, t, s), 43)
    k = 3
    r1 = correr(As, m, k, "sano   ")
    r2 = correr(Ab, m, k, "bloq t=$t")
    k = 4
    r3 = correr(As, m, k, "sano   ")
    r4 = correr(Ab, m, k, "bloq t=$t")
    if all(x -> x !== nothing && x[1] == 0 && x[2] == 0, (r1, r2, r3, r4))
        println("\n(SQ1)(SQ2) EXACTAS en los 4 casos.")
        println("(SQ3) discriminacion k=3: R_bloq/R_sano = ", round(r2[3] / r1[3], digits = 2),
                " | k=4: ", round(r4[3] / r3[3], digits = 2), "  (esperado ~t=$t)")
    else
        println("\nFALLAS: revisar el lema.")
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
