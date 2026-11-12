# Frente E. Tres candidatos sobre cografos (y control sobre todos los grafos etiquetados chicos):
#  (PISO)  h_D(H) >= floor(n (D+1)/(s+1))  para todo 0<=D<=s
#  (BIP)   V = X ⊔ Y con spread(H[X]), spread(H[Y]) <= floor(s/2)   (X o Y puede ser vacío)
#  (FMIN)  min F(H)/n
include("E_cografos_lib.jl")
const NC = parse(Int, ARGS[1]); const NG = parse(Int, ARGS[2])
function tabla(g)
    n = length(g); full = (UInt32(1) << n) - UInt32(1)
    sp = Vector{Int8}(undef, full + 1); sp[1] = 0
    for S in UInt32(1):full
        lo = 99; hi = 0; T = S
        while T != 0
            v = trailing_zeros(T) + 1; T &= T - UInt32(1)
            d = count_ones(g[v] & S); d < lo && (lo = d); d > hi && (hi = d)
        end
        sp[S+1] = hi - lo
    end
    sp
end
function test(gs, n, tag)
    vP = 0; vB = 0; fmin = 9.0; wP = nothing; wB = nothing; wF = nothing; tot = 0
    full = (UInt32(1) << n) - UInt32(1)
    for g in gs
        sp = tabla(g); s = Int(sp[full+1]); D2 = s ÷ 2
        hD = zeros(Int, n + 1)
        for S in UInt32(1):full
            k = count_ones(S); k > hD[sp[S+1]+1] && (hD[sp[S+1]+1] = k)
        end
        for D in 2:n+1; hD[D] = max(hD[D], hD[D-1]); end
        if hD[1]/n < fmin; fmin = hD[1]/n; wF = (Int.(g), s, hD[1]); end
        for D in 0:s
            tot += 1
            if hD[D+1] < (n*(D+1)) ÷ (s+1); vP += 1; wP === nothing && (wP = (Int.(g), s, D, hD[D+1])); end
        end
        ok = false
        for S in UInt32(0):full
            if sp[S+1] <= D2 && sp[(full ⊻ S)+1] <= D2; ok = true; break; end
        end
        if !ok; vB += 1; wB === nothing && (wB = (Int.(g), s)); end
    end
    println("$tag n=$n grafos=$(length(gs)) | PISO: pares=$tot viol=$vP testigo=$wP | BIP: viol=$vB testigo=$wB | min F/n=$(round(fmin,digits=4)) $wF"); flush(stdout)
end
C, Dd = gen(NC)
for n in 2:NC; test(vcat(C[n], Dd[n]), n, "COGRAFOS"); end
for n in 2:NG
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
