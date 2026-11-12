# Frente E. Test de la conjetura de interpolación:  h_D(H) >= n (D+1)/(s+1)  para todo 0<=D<=s,
# h_D(H) = max |S| con spread(H[S]) <= D.  (a) cografos hasta NC; (b) TODOS los grafos etiquetados hasta NG.
include("E_cografos_lib.jl")
const NC = parse(Int, ARGS[1]); const NG = parse(Int, ARGS[2])

function hD_all(g)
    n = length(g)
    deg = [count_ones(a) for a in g]
    s = maximum(deg) - minimum(deg)
    hD = zeros(Int, n)   # hD[D+1]
    full = (UInt32(1) << n) - UInt32(1)
    for S in UInt32(1):full
        k = count_ones(S)
        lo = n; hi = 0; T = S
        while T != 0
            v = trailing_zeros(T) + 1; T &= T - UInt32(1)
            d = count_ones(g[v] & S)
            d < lo && (lo = d); d > hi && (hi = d)
        end
        sp = hi - lo
        k > hD[sp+1] && (hD[sp+1] = k)
    end
    for D in 2:n; hD[D] = max(hD[D], hD[D-1]); end
    s, hD
end

function test(gs, n, tag)
    viol = 0; mindef = Inf; wit = nothing; tot = 0
    for g in gs
        s, hD = hD_all(g)
        for D in 0:s
            tot += 1
            # h_D (s+1) >= n (D+1) ?
            slack = hD[D+1]*(s+1) - n*(D+1)
            if slack < mindef; mindef = slack; wit = (Int.(g), s, D, hD[D+1]); end
            slack < 0 && (viol += 1)
        end
    end
    println("$tag n=$n grafos=$(length(gs)) pares(H,D)=$tot violaciones=$viol min_holgura=$mindef testigo=$wit"); flush(stdout)
end

C, Dd = gen(NC)
for n in 2:NC; test(vcat(C[n], Dd[n]), n, "COGRAFOS"); end
for n in 2:NG
    ne = n*(n-1)÷2
    gs = Vector{Vector{UInt32}}()
    pairs = [(i,j) for i in 1:n for j in i+1:n]
    for code in 0:(1<<ne)-1
        g = zeros(UInt32, n)
        for (b,(i,j)) in enumerate(pairs)
            if (code >> (b-1)) & 1 == 1
                g[i] |= UInt32(1) << (j-1); g[j] |= UInt32(1) << (i-1)
            end
        end
        push!(gs, g)
    end
    test(gs, n, "TODOS(etiq)")
end
