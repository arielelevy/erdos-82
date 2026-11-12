# Frente C, factory 2026-11-11 (claude, sin gate).
# Verificacion exhaustiva, por fuerza bruta sobre TODOS los subconjuntos, de las cuentas
# de las familias-obstruccion usadas en documentos/factory_2026-11-11/C/INFORME.md §6:
#   spread(H), F(H) (cotas por sustitucion), el halving optimo exacto
#   B_H(floor(spr/2)) = max |S| con spr(H[S]) <= floor(spr(H)/2), y el descenso a una copia de G.
# Instrumento propio: no importa codigo de otros frentes. Julia stdlib, sin paquetes.
# Uso: julia C_familias.jl   (segundos a pocos minutos; tope 24 vertices)

function adjmasks(A::Matrix{Bool})
    n = size(A, 1)
    m = zeros(UInt32, n)
    for i in 1:n, j in 1:n
        if A[i, j]
            m[i] |= UInt32(1) << (j - 1)
        end
    end
    return m
end

function spread_full(A::Matrix{Bool})
    d = vec(sum(A, dims=2))
    return maximum(d) - minimum(d)
end

# Devuelve (F, hopt): F = max orden de inducido regular; hopt = max |S| con spread <= cap.
function analizar(A::Matrix{Bool}, cap::Int)
    n = size(A, 1)
    @assert n <= 24
    adj = adjmasks(A)
    F = 0
    hopt = 0
    full = (UInt32(1) << n) - UInt32(1)
    mask = UInt32(1)
    while mask <= full
        sz = count_ones(mask)
        if sz > F || sz > hopt
            lo = 64
            hi = -1
            mm = mask
            while mm != 0
                v = trailing_zeros(mm)
                mm &= mm - UInt32(1)
                dv = count_ones(adj[v+1] & mask)
                if dv < lo
                    lo = dv
                end
                if dv > hi
                    hi = dv
                end
            end
            s = hi - lo
            if s == 0 && sz > F
                F = sz
            end
            if s <= cap && sz > hopt
                hopt = sz
            end
        end
        mask += UInt32(1)
    end
    return F, hopt
end

Fsolo(A) = analizar(A, 0)[1]

# Sustitucion: cada vertice del cociente Aq por una copia de Ag.
function subst(Aq::Matrix{Bool}, Ag::Matrix{Bool})
    q = size(Aq, 1)
    n = size(Ag, 1)
    A = falses(q * n, q * n)
    for i in 1:q, j in 1:q, u in 1:n, v in 1:n
        a = (i - 1) * n + u
        b = (j - 1) * n + v
        if i == j
            A[a, b] = Ag[u, v]
        else
            A[a, b] = Aq[i, j]
        end
    end
    return Matrix{Bool}(A)
end

function todos_los_grafos(n::Int)
    pares = [(i, j) for i in 1:n for j in i+1:n]
    out = Matrix{Bool}[]
    for code in 0:(2^length(pares) - 1)
        A = falses(n, n)
        for (k, (i, j)) in enumerate(pares)
            if (code >> (k - 1)) & 1 == 1
                A[i, j] = true
                A[j, i] = true
            end
        end
        push!(out, Matrix{Bool}(A))
    end
    return out
end

# Cociente de H_r: P4[I_r, K_r, K_r, I_r], orden punta, centro, centro, punta.
function cociente_Hr(r::Int)
    q = 4r
    A = falses(q, q)
    parte(i) = (i - 1) ÷ r + 1
    for i in 1:q, j in 1:q
        i == j && continue
        pi, pj = parte(i), parte(j)
        if pi == pj
            A[i, j] = (pi == 2 || pi == 3)
        else
            A[i, j] = abs(pi - pj) == 1
        end
    end
    return Matrix{Bool}(A)
end

# Q_t: altos K_t (1..t), bajos I_t (t+1..2t), cruce circulante t/2-regular.
function cociente_Qt(t::Int)
    A = falses(2t, 2t)
    for i in 1:t, j in 1:t
        if i != j
            A[i, j] = true
        end
    end
    for i in 0:t-1, s in 0:(t ÷ 2 - 1)
        j = (i + s) % t
        A[i+1, t+j+1] = true
        A[t+j+1, i+1] = true
    end
    return Matrix{Bool}(A)
end

# R_r: vectores no nulos de F_2^{2r}, arista si la forma simplectica vale 1.
function cociente_Rr(r::Int)
    k = 4^r - 1
    function B(u, v)
        s = 0
        for j in 0:r-1
            u1 = (u >> (2j)) & 1
            u2 = (u >> (2j + 1)) & 1
            v1 = (v >> (2j)) & 1
            v2 = (v >> (2j + 1)) & 1
            s ⊻= (u1 & v2) ⊻ (u2 & v1)
        end
        return s == 1
    end
    A = falses(k, k)
    for u in 1:k, v in 1:k
        if u != v
            A[u, v] = B(u, v)
        end
    end
    return Matrix{Bool}(A)
end

function union_disjunta(As::Vector{Matrix{Bool}})
    N = sum(size(A, 1) for A in As)
    M = falses(N, N)
    off = 0
    for A in As
        n = size(A, 1)
        M[off+1:off+n, off+1:off+n] .= A
        off += n
    end
    return Matrix{Bool}(M)
end

function join2(A::Matrix{Bool})
    n = size(A, 1)
    M = trues(2n, 2n)
    M[1:n, 1:n] .= A
    M[n+1:2n, n+1:2n] .= A
    return Matrix{Bool}(M)
end

mutable struct Cuenta
    casos::Int
    fallas::Int
end

function chequear!(c::Cuenta, cond::Bool, msg::String)
    c.casos += 1
    if !cond
        c.fallas += 1
        println("  FALLA: ", msg)
    end
end

function fam_Hr(c::Cuenta)
    println("== (a) H_r(G) = P4[rG, K_r[G], K_r[G], rG] ==")
    println("r n #G | min F(H)/F(G) max F(H)/F(G) [2r,4r] | ret_opt min..max | cota 1/2+1/r-1/(rn)")
    for (r, n) in ((1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (3, 2))
        Aq = cociente_Hr(r)
        N = r * n
        rmin, rmax = Inf, -Inf
        hmin, hmax = Inf, -Inf
        gs = todos_los_grafos(n)
        for Ag in gs
            H = subst(Aq, Ag)
            sG = spread_full(Ag)
            sH = spread_full(H)
            chequear!(c, sH == 2N - n + sG, "spread H_r r=$r n=$n")
            FG = Fsolo(Ag)
            FH, hopt = analizar(H, sH ÷ 2)
            chequear!(c, 2r * FG <= FH <= 4r * FG, "F H_r r=$r n=$n FG=$FG FH=$FH")
            chequear!(c, hopt >= 2N, "puntas admisibles r=$r n=$n")
            chequear!(c, hopt <= 2N + 4n - 4 || r == 1, "cota 2N+4n-4 r=$r n=$n hopt=$hopt")
            chequear!(c, sG < sH, "spread del descenso baja")
            rmin = min(rmin, FH / FG); rmax = max(rmax, FH / FG)
            hmin = min(hmin, hopt / (4N)); hmax = max(hmax, hopt / (4N))
        end
        println("$r $n $(length(gs)) | $(round(rmin, digits=3)) $(round(rmax, digits=3)) [$(2r),$(4r)] | ",
            "$(round(hmin, digits=4))..$(round(hmax, digits=4)) | $(round(0.5 + 1/r - 1/(r*n), digits=4))")
        flush(stdout)
    end
end

function fam_Qt(c::Cuenta)
    println("== (b) Q_t[G], cruce circulante t/2-regular ==")
    println("t n #G | F(H)/F(G) min..max [t,2t] | ret_opt min..max")
    for (t, n) in ((2, 2), (2, 3), (2, 4), (4, 1), (4, 2), (4, 3), (6, 2))
        Aq = cociente_Qt(t)
        rmin, rmax = Inf, -Inf
        hmin, hmax = Inf, -Inf
        gs = todos_los_grafos(n)
        for Ag in gs
            H = subst(Aq, Ag)
            sG = spread_full(Ag)
            sH = spread_full(H)
            chequear!(c, sH == (t - 1) * n + sG, "spread Q_t t=$t n=$n")
            FG = Fsolo(Ag)
            FH, hopt = analizar(H, sH ÷ 2)
            chequear!(c, t * FG <= FH <= 2t * FG, "F Q_t t=$t n=$n FG=$FG FH=$FH")
            chequear!(c, hopt >= t * n, "bajos admisibles t=$t n=$n")
            chequear!(c, sG < sH, "spread del descenso baja")
            rmin = min(rmin, FH / FG); rmax = max(rmax, FH / FG)
            hmin = min(hmin, hopt / (2t * n)); hmax = max(hmax, hopt / (2t * n))
        end
        println("$t $n $(length(gs)) | $(round(rmin, digits=3))..$(round(rmax, digits=3)) [$t,$(2t)] | ",
            "$(round(hmin, digits=4))..$(round(hmax, digits=4))")
        flush(stdout)
    end
end

function fam_Rr(c::Cuenta)
    println("== (c) T = R_r[G] y Q4[R_r[G]] ==")
    R1 = cociente_Rr(1)
    R2 = cociente_Rr(2)
    d1 = vec(sum(R1, dims=2)); d2 = vec(sum(R2, dims=2))
    chequear!(c, all(d1 .== 2) && size(R1, 1) == 3, "R_1 regular grado 2")
    chequear!(c, all(d2 .== 8) && size(R2, 1) == 15, "R_2 regular grado 8")
    println("F(R_1)=", Fsolo(R1), " (k=3)   F(R_2)=", Fsolo(R2), " (k=15)")
    Q4 = cociente_Qt(4)
    println("F(Q_4)=", Fsolo(Q4))
    for n in 1:4
        gs = todos_los_grafos(n)
        ok = true
        for Ag in gs
            T = subst(R1, Ag)
            FG = Fsolo(Ag)
            FT = Fsolo(T)
            chequear!(c, FT == 3 * FG, "F(R_1[G]) = 3F(G), n=$n")
            chequear!(c, spread_full(T) == spread_full(Ag), "spread(R_1[G]) = s_G")
        end
        println("R_1[G], n=$n, $(length(gs)) grafos: F(T)=3F(G) y spread(T)=s_G")
    end
    # R_2[K_1] y R_2 con G de orden 1: F = 15.
    # Q4[R_1[G]] con n=1: 24 vertices.
    for n in 1:1
        for Ag in todos_los_grafos(n)
            T = subst(R1, Ag)
            H = subst(Q4, T)
            sH = spread_full(H)
            N = 3n
            chequear!(c, sH == 3N + spread_full(Ag), "spread Q4[R_1[G]]")
            FG = Fsolo(Ag)
            FH, hopt = analizar(H, sH ÷ 2)
            chequear!(c, 4 * 3 * FG <= FH <= 8 * 3 * FG, "F Q4[R_1[G]] FH=$FH")
            println("Q4[R_1[G]], n=$n: |H|=$(size(H,1)) spr=$sH F(H)=$FH F(G)=$FG  [4k,8k]F(G)=[$(12FG),$(24FG)]  ret_opt=$(hopt)/$(size(H,1))")
        end
    end
    # Q4[G] con G general (t=4) ya esta en (b). Q4[T] con T=R_1[G], n=2 seria 48 vertices: fuera de tope.
    flush(stdout)
end

function fam_JJJ(c::Cuenta)
    println("== (d) J ⊔ (J∨J) ==")
    println("n #J | F(T)/F(J) min..max [2,3] | ret_opt min..max (join da 2/3)")
    for n in 2:5
        gs = todos_los_grafos(n)
        if n == 5
            gs = gs[1:7:end]   # muestra determinista: 1 de cada 7 codigos
        end
        rmin, rmax = Inf, -Inf
        hmin, hmax = Inf, -Inf
        for Ag in gs
            T = union_disjunta([Ag, join2(Ag)])
            sJ = spread_full(Ag)
            sT = spread_full(T)
            chequear!(c, sT == n + sJ, "spread J⊔(J∨J)")
            FJ = Fsolo(Ag)
            FT, hopt = analizar(T, sT ÷ 2)
            chequear!(c, 2FJ <= FT <= 3FJ, "F J⊔(J∨J) n=$n FJ=$FJ FT=$FT")
            chequear!(c, hopt >= 2n, "join admisible")
            rmin = min(rmin, FT / FJ); rmax = max(rmax, FT / FJ)
            hmin = min(hmin, hopt / (3n)); hmax = max(hmax, hopt / (3n))
        end
        println("$n $(length(gs)) | $(round(rmin, digits=3))..$(round(rmax, digits=3)) | $(round(hmin, digits=4))..$(round(hmax, digits=4))")
        flush(stdout)
    end
end

function fam_JJkJ(c::Cuenta)
    println("== (e) (J∨J) ⊔ kJ ==")
    println("k n #J | F(H)/F(J) min..max [k+1,k+2] | ret_opt min..max ((k+1)/(k+2) por copias)")
    for (k, n) in ((1, 3), (1, 4), (2, 3), (2, 4), (3, 3), (3, 4), (4, 3))
        gs = todos_los_grafos(n)
        rmin, rmax = Inf, -Inf
        hmin, hmax = Inf, -Inf
        for Ag in gs
            H = union_disjunta(vcat([join2(Ag)], [Ag for _ in 1:k]))
            sJ = spread_full(Ag)
            sH = spread_full(H)
            chequear!(c, sH == n + sJ, "spread (J∨J)⊔kJ")
            FJ = Fsolo(Ag)
            FH, hopt = analizar(H, sH ÷ 2)
            chequear!(c, (k + 1) * FJ <= FH <= (k + 2) * FJ, "F (J∨J)⊔kJ k=$k n=$n FJ=$FJ FH=$FH")
            chequear!(c, hopt >= (k + 1) * n, "(k+1) copias admisibles")
            rmin = min(rmin, FH / FJ); rmax = max(rmax, FH / FJ)
            hmin = min(hmin, hopt / ((k + 2) * n)); hmax = max(hmax, hopt / ((k + 2) * n))
        end
        println("$k $n $(length(gs)) | $(round(rmin, digits=3))..$(round(rmax, digits=3)) [$(k+1),$(k+2)] | ",
            "$(round(hmin, digits=4))..$(round(hmax, digits=4)) | $(round((k+1)/(k+2), digits=4))")
        flush(stdout)
    end
end

function main()
    c = Cuenta(0, 0)
    fam_Hr(c)
    fam_Qt(c)
    fam_Rr(c)
    fam_JJJ(c)
    fam_JJkJ(c)
    println("TOTAL chequeos: ", c.casos, "  fallas: ", c.fallas)
end

main()
