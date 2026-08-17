# (P-3), test DIRECTO: ¿los theta con |Phi| grande son EXACTAMENTE el dual del reticulo
# de clases de patron?
#
# Lo que (P-3) afirma, via el Lema 1:
#   {theta : |Phi(theta)| = Phi(0)}  =  Lambda*   (dual del reticulo generado por las
#                                                  diferencias de clases pobladas)
#   no-degeneracion  <=>  Lambda* = {0, (1/2,...,1/2)}  <=>  DOS puntos y ninguno mas
#
# TEST: barrer theta en una grilla fina y contar los puntos con |Phi|/Phi(0) > umbral.
#   host C-RamSEY (gnp, aks, spike)  -> deben aparecer SOLO 0 y (1/2,..)
#   host DEGENERADO (umbral, 2cliques) -> deben aparecer puntos duales ESPURIOS
# Si el degenerado no muestra espurios, el test no tiene dientes y no se lee.

using Printf

function phi_rel(A, m, y, th, P0)
    tot = ComplexF64(0)
    idx = zeros(Int, y)
    function rec(pos, usados)
        if pos > y
            s = 0.0
            @inbounds for i in 1:y, j in (i+1):y
                s += (th[i] + th[j]) * A[idx[i], idx[j]]
            end
            tot += cis(2π * s)
            return
        end
        for v in 1:m
            (v in usados) && continue
            idx[pos] = v
            rec(pos + 1, vcat(usados, v))
        end
    end
    rec(1, Int[])
    abs(tot) / P0
end

function hosts(m)
    hs = Tuple{String,Matrix{Int}}[]
    s = UInt64(2718281828)
    A = zeros(Int, m, m)
    for i in 1:m, j in (i+1):m
        s = s * 6364136223846793005 + 1442695040888963407
        e = ((s >> 33) % 2 == 0) ? 1 : 0
        A[i, j] = e; A[j, i] = e
    end
    push!(hs, ("gnp", A))
    B = zeros(Int, m, m)                       # umbral: i~j sii i+j > m  (ANIDADO)
    for i in 1:m, j in (i+1):m
        if i + j > m
            B[i, j] = 1; B[j, i] = 1
        end
    end
    push!(hs, ("umbral(degen)", B))
    C = zeros(Int, m, m); h = m ÷ 2            # dos cliques
    for i in 1:m, j in (i+1):m
        if (i <= h) == (j <= h)
            C[i, j] = 1; C[j, i] = 1
        end
    end
    push!(hs, ("2cliques(degen)", C))
    D = zeros(Int, m, m)                       # BIPARTITO COMPLETO: reticulo mod 2 puro
    for i in 1:m, j in (i+1):m
        if (i <= h) != (j <= h)
            D[i, j] = 1; D[j, i] = 1
        end
    end
    push!(hs, ("bipartito(degen)", D))
    hs
end

function main19()
    m = 10; y = 3; G = 12                      # grilla de G puntos por coordenada
    println("(P-3): puntos duales de |Phi|.  m=$m y=$y  grilla $(G)^$y")
    println("esperado: C-Ramsey -> solo theta=0 y theta=(1/2,..); degenerados -> espurios\n")
    for (nb, A) in hosts(m)
        P0 = phi_rel(A, m, y, zeros(y), 1.0)
        picos = Tuple{Vector{Float64},Float64}[]
        for a in 0:(G-1), b in 0:(G-1), c in 0:(G-1)
            th = [a / G, b / G, c / G]
            r = phi_rel(A, m, y, th, P0)
            r > 0.90 && push!(picos, (th, r))
        end
        # omega y alpha por greedy, para saber si el host esta en la clase
        deg = [sum(A[v, :]) for v in 1:m]
        orden = sortperm(deg); ind = Int[]
        for v in orden
            all(A[v, u] == 0 for u in ind) && push!(ind, v)
        end
        ordenw = sortperm(-deg); cl = Int[]
        for v in ordenw
            all(A[v, u] == 1 for u in cl) && push!(cl, v)
        end
        hom = max(length(ind), length(cl))
        @printf("%-18s hom≈%2d   puntos con |Phi|/Phi(0) > 0,90: %d\n", nb, hom, length(picos))
        for (th, r) in picos
            @printf("      %-22s  %.4f\n", string([round(x, digits = 3) for x in th]), r)
        end
        println()
    end
    println("LECTURA: si los degenerados muestran picos ADEMAS de 0 y (1/2,..) y los")
    println("C-Ramsey no, entonces (P-3) = no-degeneracion de clases queda verificado.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main19()
end
