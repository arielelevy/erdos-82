# G2_filas.jl -- frente G2, blanco 2(c): filas g_C(a) por FUERZA BRUTA sobre subconjuntos (sin DP, sin cotree).
# Lee la salida de G2_gen.py ("n mindeg maxdeg m0,m1,... | cotree"), y para cada grafo con grados en
# [delta, delta+s] recorre TODOS los subconjuntos S, calcula (|S|, min deg, max deg) de C[S] por popcount sobre
# la adyacencia literal, y actualiza g(a) = max{|S| : grados de C[S] en [a, a+D]} para cada a entero con
# max(a,0) <= mindeg(S) y maxdeg(S) <= a + D.   D = floor(s/2).   Columnas: a = min(delta-D,0) .. delta+s
# (las a < 0 se guardan solo para poder comparar el numero de filas distintas con el del autor).
# uso: julia -t 6 G2_filas.jl grafos.txt delta s salida.txt
function fila(n::Int, adj::Vector{UInt32}, lo::Int, hi::Int, D::Int)
    g = zeros(Int, hi - lo + 1)
    @inbounds for S in UInt32(1):(UInt32(1) << n) - UInt32(1)
        k = count_ones(S)
        mn = 64; mx = -1
        T = S
        while T != 0
            v = trailing_zeros(T)
            T &= T - UInt32(1)
            dv = count_ones(adj[v+1] & S)
            dv < mn && (mn = dv)
            dv > mx && (mx = dv)
        end
        # ventanas a con a <= mn y mx <= a + D
        a1 = max(mx - D, lo); a2 = min(mn, hi)
        for a in a1:a2
            if g[a-lo+1] < k; g[a-lo+1] = k; end
        end
    end
    g
end

function main(entrada, delta, s, salida)
    D = fld(s, 2)
    lo = min(delta - D, 0); hi = delta + s
    lineas = readlines(entrada)
    sel = Tuple{Int,Vector{UInt32},String}[]
    for l in lineas
        a, b = split(l, " | ")
        f = split(a)
        n = parse(Int, f[1]); mn = parse(Int, f[2]); mx = parse(Int, f[3])
        (mn >= delta && mx <= delta + s) || continue
        adj = [parse(UInt32, x; base = 16) for x in split(f[4], ",")]
        @assert length(adj) == n
        push!(sel, (n, adj, String(b)))
    end
    println("grafos leidos=$(length(lineas)) seleccionados (grados en [$delta,$(delta+s)])=$(length(sel)) D=$D ventanas a=$lo..$hi hilos=$(Threads.nthreads())"); flush(stdout)
    # ordenar por n para repartir bien
    res = Vector{Vector{Int}}(undef, length(sel))
    hecho = Threads.Atomic{Int}(0)
    t0 = time()
    Threads.@threads :dynamic for i in length(sel):-1:1
        n, adj, _ = sel[i]
        res[i] = fila(n, adj, lo, hi, D)
        c = Threads.atomic_add!(hecho, 1) + 1
        if c % 2000 == 0
            println("  hechos $c / $(length(sel))  t=$(round(time()-t0, digits=1)) s"); flush(stdout)
        end
    end
    open(salida, "w") do io
        for i in eachindex(sel)
            println(io, sel[i][1], " ", join(res[i], " "), " | ", sel[i][3])
        end
    end
    distintas = Set((sel[i][1], res[i]) for i in eachindex(sel))
    println("FIN grafos=$(length(sel)) filas_distintas=$(length(distintas)) t=$(round(time()-t0, digits=1)) s"); flush(stdout)
end
main(ARGS[1], parse(Int, ARGS[2]), parse(Int, ARGS[3]), ARGS[4])
