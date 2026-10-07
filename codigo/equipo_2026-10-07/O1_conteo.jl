# O1 — Ruta O1-A, primer test: ¿los minimizadores de F son minimizadores del CONTEO
# N(G) = #{U ≠ ∅ : G[U] regular}?  Criterio fijado ANTES de medir (O1_literatura_rutas §4.1):
#   por n, Spearman(F, N) sobre >= 30 grafos: >= 0,7 sigue la ruta; < 0,3 en >= 2 de 3 n, se archiva.
# Enumeración exhaustiva de los 2^n subconjuntos (n <= 20). Sin paquetes.
using Random

function regcount(adj::Vector{UInt32}, n::Int)
    N = 0; F = 0
    @inbounds for S in UInt32(1):UInt32((1 << n) - 1)
        s = S; d0 = -1; ok = true
        while s != 0
            v = trailing_zeros(s); s &= s - 1
            d = count_ones(adj[v+1] & S)
            if d0 < 0; d0 = d; elseif d != d0; ok = false; break; end
        end
        if ok
            N += 1; c = count_ones(S); c > F && (F = c)
        end
    end
    return N, F
end

function gnp(n, p, rng)
    adj = zeros(UInt32, n)
    for i in 0:n-1, j in i+1:n-1
        if rand(rng) < p
            adj[i+1] |= UInt32(1) << j; adj[j+1] |= UInt32(1) << i
        end
    end
    adj
end

function leer_edgelist(path)
    n = 0; E = Tuple{Int,Int}[]
    for l in eachline(path)
        if startswith(l, "# n=")
            n = parse(Int, split(split(l)[2], "=")[2])
        elseif !startswith(l, "#") && !isempty(strip(l))
            a, b = parse.(Int, split(l)); push!(E, (a, b))
        end
    end
    adj = zeros(UInt32, n)
    for (a, b) in E
        adj[a+1] |= UInt32(1) << b; adj[b+1] |= UInt32(1) << a
    end
    n, adj
end

ranks(x) = (p = sortperm(x); r = zeros(Float64, length(x));
    i = 1; while i <= length(x)
        j = i; while j < length(x) && x[p[j+1]] == x[p[i]]; j += 1; end
        for t in i:j; r[p[t]] = (i + j) / 2; end; i = j + 1
    end; r)
function spearman(a, b)
    ra = ranks(Float64.(a)); rb = ranks(Float64.(b))
    ma = sum(ra) / length(ra); mb = sum(rb) / length(rb)
    sum((ra .- ma) .* (rb .- mb)) / sqrt(sum((ra .- ma) .^ 2) * sum((rb .- mb) .^ 2))
end

function main()
    dir = joinpath(@__DIR__, "O2_extremales")
    ext = Dict{Int,Vector{Tuple{String,Vector{UInt32}}}}()
    for f in readdir(dir)
        endswith(f, ".edgelist") || continue
        n, adj = leer_edgelist(joinpath(dir, f))
        push!(get!(ext, n, Tuple{String,Vector{UInt32}}[]), (f, adj))
    end
    for n in (14, 16, 18, 20)
        rng = MersenneTwister(1000 + n)
        Fs = Int[]; Ns = Int[]; tag = String[]
        for (f, adj) in get(ext, n, [])
            N, F = regcount(adj, n); push!(Fs, F); push!(Ns, N); push!(tag, "O2:" * f)
            println("n=$n  $f  F=$F  N=$N"); flush(stdout)
        end
        ngnp = n <= 18 ? 40 : 30
        for s in 1:ngnp
            adj = gnp(n, 0.5, rng)
            N, F = regcount(adj, n); push!(Fs, F); push!(Ns, N); push!(tag, "gnp$s")
        end
        # sólo gnp (sin extremales) y pooled
        g = [startswith(t, "gnp") for t in tag]
        rs_all = spearman(Fs, Ns); rs_g = spearman(Fs[g], Ns[g])
        println("n=$n  #grafos=$(length(Fs))  F∈[$(minimum(Fs)),$(maximum(Fs))]  N∈[$(minimum(Ns)),$(maximum(Ns))]")
        println("n=$n  Spearman(F,N) todos=$(round(rs_all, digits=3))  sólo_gnp=$(round(rs_g, digits=3))")
        for F in sort(unique(Fs))
            idx = findall(==(F), Fs)
            println("   F=$F  cnt=$(length(idx))  N mediana=$(sort(Ns[idx])[(length(idx)+1)÷2])  min=$(minimum(Ns[idx]))  max=$(maximum(Ns[idx]))")
        end
        flush(stdout)
    end
end
main()
