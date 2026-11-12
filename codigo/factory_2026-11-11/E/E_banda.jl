# Frente E. Selección por BANDA DE GRADOS: B(x,y) = {v : x <= d_H(v) <= y}.
# banda*(H) = max |B(x,y)| con spread(H[B]) <= floor(s/2).  Se compara con h(H) exacto.
# (a) cografos hasta NC; (b) todos los grafos etiquetados hasta NG (s>=2).
include("E_cografos_lib.jl")
const NC = parse(Int, ARGS[1]); const NG = parse(Int, ARGS[2])
function spreadS(g, S)
    lo = 99; hi = 0; T = S
    while T != 0
        v = trailing_zeros(T) + 1; T &= T - UInt32(1)
        d = count_ones(g[v] & S); d < lo && (lo = d); d > hi && (hi = d)
    end
    hi - lo
end
function banda(g)
    n = length(g); deg = [count_ones(a) for a in g]
    a = minimum(deg); b = maximum(deg); s = b - a; D = s ÷ 2
    best = 0
    for x in a:b, y in x:b
        S = UInt32(0)
        for v in 1:n; (x <= deg[v] <= y) && (S |= UInt32(1) << (v-1)); end
        S == 0 && continue
        k = count_ones(S)
        (k > best && spreadS(g, S) <= D) && (best = k)
    end
    h = 0; full = (UInt32(1) << n) - UInt32(1)
    for S in UInt32(1):full
        k = count_ones(S); k <= h && continue
        spreadS(g, S) <= D && (h = k)
    end
    s, best, h
end
function test(gs, n, tag)
    mb = (9.0, nothing); cnt = 0; below = 0; mh = 9.0
    for g in gs
        s, bd, h = banda(g); s < 2 && continue
        cnt += 1; r = bd / n
        2bd < n && (below += 1)
        h/n < mh && (mh = h/n)
        r < mb[1] && (mb = (r, (Int.(g), s, bd, h)))
    end
    println("$tag n=$n con s>=2: $cnt | min banda*/n=$(round(mb[1],digits=4)) testigo(adj,s,banda,h)=$(mb[2]) | #(banda*<n/2)=$below | min h/n=$(round(mh,digits=4))"); flush(stdout)
end
C, Dd = gen(NC)
for n in 4:NC; test(vcat(C[n], Dd[n]), n, "COGRAFOS"); end
for n in 4:NG
    pairs = [(i,j) for i in 1:n for j in i+1:n]; ne = length(pairs)
    gs = Vector{Vector{UInt32}}()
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
