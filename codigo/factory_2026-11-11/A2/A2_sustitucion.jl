# Frente A2. Lema de sustitucion  F(Q)*F(G) <= F(Q[G]) <= |Q|*F(G)   (Q[G] lexicografico).
# Instrumento propio: clases de isomorfismo generadas aca (forma canonica = minimo sobre S_n de la
# mascara de aristas), Q[G] construido literalmente por matriz de adyacencia, F por fuerza bruta
# sobre TODOS los subconjuntos (sin formula de grados). No importa nada de C ni de A.
# Uso: julia -t 4 A2_sustitucion.jl [limite_qn=21]

using Base.Threads

function perms(n)
    n == 0 && return [Int[]]
    out = Vector{Vector{Int}}()
    for p in perms(n - 1), i in 1:n
        q = copy(p); insert!(q, i, n); push!(out, q)
    end
    out
end

# grafo como vector de mascaras de adyacencia (UInt32), vertices 0..n-1
function adj_from_edges(n, mask::UInt64)
    adj = zeros(UInt32, n); k = 0
    for i in 0:n-2, j in i+1:n-1
        if (mask >> k) & 1 == 1
            adj[i+1] |= UInt32(1) << j; adj[j+1] |= UInt32(1) << i
        end
        k += 1
    end
    adj
end

function canon(n, adj, P)
    best = typemax(UInt64)
    for p in P
        m = UInt64(0); k = 0
        for i in 0:n-2, j in i+1:n-1
            if (adj[p[i+1]] >> (p[j+1] - 1)) & 1 == 1
                m |= UInt64(1) << k
            end
            k += 1
        end
        m < best && (best = m)
    end
    best
end

function clases(nmax)
    cl = Dict{Int,Vector{Vector{UInt32}}}()
    cl[1] = [zeros(UInt32, 1)]
    for n in 2:nmax
        P = perms(n)
        seen = Set{UInt64}(); out = Vector{Vector{UInt32}}()
        for g in cl[n-1], nb in 0:(1<<(n-1))-1
            adj = vcat(g, UInt32(0))
            for i in 0:n-2
                if (nb >> i) & 1 == 1
                    adj[i+1] |= UInt32(1) << (n - 1); adj[n] |= UInt32(1) << i
                end
            end
            c = canon(n, adj, P)
            if !(c in seen)
                push!(seen, c); push!(out, adj_from_edges(n, c))
            end
        end
        cl[n] = out
    end
    cl
end

# F por fuerza bruta: maximo |S| con G[S] regular
function Fbruta(adj::Vector{UInt32})
    m = length(adj); best = 1
    for S in UInt32(1):(UInt32(1) << m) - UInt32(1)
        c = count_ones(S)
        c <= best && continue
        T = S; d = -1; ok = true
        while T != 0
            v = trailing_zeros(T); T &= T - UInt32(1)
            dv = count_ones(adj[v+1] & S)
            if d < 0
                d = dv
            elseif dv != d
                ok = false; break
            end
        end
        ok && (best = c)
    end
    best
end

# Q[G]: vertice (x,i), x en Q, i en G, indice x*n+i ; (x,i)~(y,j) sii x~y en Q, o x=y e i~j en G
function lexico(Q::Vector{UInt32}, G::Vector{UInt32})
    q = length(Q); n = length(G)
    H = zeros(UInt32, q * n)
    for x in 0:q-1, i in 0:n-1, y in 0:q-1, j in 0:n-1
        a = (x == y) ? ((G[i+1] >> j) & 1 == 1) : ((Q[x+1] >> y) & 1 == 1)
        if a
            H[x*n+i+1] |= UInt32(1) << (y * n + j)
        end
    end
    # control de simetria y sin lazos
    for u in 0:q*n-1, v in 0:q*n-1
        @assert ((H[u+1] >> v) & 1) == ((H[v+1] >> u) & 1)
    end
    for u in 0:q*n-1
        @assert (H[u+1] >> u) & 1 == 0
    end
    H
end

function main()
    lim = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 21
    nmax = 7
    cl = clases(nmax)
    println("clases de isomorfismo n=1..$nmax: ", [length(cl[n]) for n in 1:nmax], "  (control: 1,2,4,11,34,156,1044)")
    FG = Dict{Int,Vector{Int}}()
    for n in 1:nmax
        FG[n] = [Fbruta(g) for g in cl[n]]
    end
    println("min F por orden: ", [minimum(FG[n]) for n in 1:nmax], "  (control repo: 1,2,2,2,3,3,...)")
    tot = 0; viol_inf = 0; viol_sup = 0; eq_inf = 0; eq_sup = 0; estr = 0
    maxratio = 0.0; ejemplo = ""
    println("q n | pares | viol_inf viol_sup | =inf =sup estrictas | max F(Q[G])/(F(Q)F(G)) | seg")
    flush(stdout)
    for q in 1:nmax, n in 1:nmax
        (q * n <= lim) || continue
        (q == 1 || n == 1) && q * n > 7 && continue
        t0 = time()
        pares = [(a, b) for a in 1:length(cl[q]) for b in 1:length(cl[n])]
        res = Vector{Int}(undef, length(pares))
        @threads for k in 1:length(pares)
            a, b = pares[k]
            res[k] = Fbruta(lexico(cl[q][a], cl[n][b]))
        end
        vi = 0; vs = 0; ei = 0; es = 0; st = 0; mr = 0.0
        for k in 1:length(pares)
            a, b = pares[k]
            lo = FG[q][a] * FG[n][b]; hi = q * FG[n][b]; f = res[k]
            f < lo && (vi += 1; println("CONTRAEJEMPLO cota inferior: Q=$(cl[q][a]) G=$(cl[n][b]) F(QG)=$f < $lo"))
            f > hi && (vs += 1; println("CONTRAEJEMPLO cota superior: Q=$(cl[q][a]) G=$(cl[n][b]) F(QG)=$f > $hi"))
            f == lo && (ei += 1); f == hi && (es += 1)
            (f > lo && f < hi) && (st += 1)
            r = f / lo
            if r > mr; mr = r; end
            if r > maxratio
                maxratio = r; ejemplo = "q=$q n=$n Q=$(cl[q][a]) G=$(cl[n][b]) F(Q)=$(FG[q][a]) F(G)=$(FG[n][b]) F(Q[G])=$f"
            end
        end
        tot += length(pares); viol_inf += vi; viol_sup += vs; eq_inf += ei; eq_sup += es; estr += st
        println("$q $n | $(length(pares)) | $vi $vs | $ei $es $st | $(round(mr,digits=3)) | $(round(time()-t0,digits=1))")
        flush(stdout)
    end
    println("TOTAL pares (clase Q, clase G): $tot ; violaciones inferior: $viol_inf ; superior: $viol_sup")
    println("igualdad en la inferior: $eq_inf ; en la superior: $eq_sup ; estrictas en ambas: $estr")
    println("mayor cociente F(Q[G])/(F(Q)F(G)): $maxratio en $ejemplo")
    # controles negativos: deben fallar
    c1 = 0; c2 = 0; nn = 0
    for q in 2:4, n in 2:4
        for a in 1:length(cl[q]), b in 1:length(cl[n])
            f = Fbruta(lexico(cl[q][a], cl[n][b])); nn += 1
            f > FG[q][a] * FG[n][b] && (c1 += 1)          # control "F(Q[G]) <= F(Q)F(G)"
            f < q * FG[n][b] && (c2 += 1)                 # control "F(Q[G]) >= |Q|F(G)"
        end
    end
    println("controles negativos (q,n en 2..4, $nn pares): 'F(Q[G]) = F(Q)F(G) siempre' falla en $c1 ; 'F(Q[G]) = |Q|F(G) siempre' falla en $c2")
end
main()
