# G2_p4.jl -- frente G2, blanco 2(c): control de COMPLETITUD sin cotree.
# Recorre TODOS los grafos etiquetados de orden n (2 <= n <= NMAX), se queda con los conexos sin P4 inducido
# (test directo sobre la adyacencia), y calcula su fila del par (delta,s) por fuerza bruta.  La fila es
# invariante por isomorfismo, asi que el CONJUNTO de filas se compara con el que sale del generador por cotree
# (G2_gen.py + G2_filas.jl) restringido a orden <= NMAX.  Control adicional: numero de cografos conexos
# etiquetados = 1, 4, 26, 236, 2752, 39208, 660032 (n = 2..8).
# uso: julia -t 6 G2_p4.jl NMAX delta s filas_cotree.txt
function tiene_p4(adj, n)
    @inbounds for b in 0:n-1
        nb = adj[b+1]
        cs = nb
        while cs != 0
            c = trailing_zeros(cs); cs &= cs - UInt32(1)
            c > b || continue
            nc = adj[c+1]
            as = nb & ~nc & ~(UInt32(1) << c)
            ds = nc & ~nb & ~(UInt32(1) << b)
            (as == 0 || ds == 0) && continue
            while as != 0
                a = trailing_zeros(as); as &= as - UInt32(1)
                # d en ds no adyacente a 'a'
                if (ds & ~adj[a+1]) != 0
                    return true
                end
            end
        end
    end
    false
end
function conexo(adj, n)
    vis = UInt32(1); fr = UInt32(1)
    full = (UInt32(1) << n) - UInt32(1)
    @inbounds while fr != 0
        v = trailing_zeros(fr); fr &= fr - UInt32(1)
        nw = adj[v+1] & ~vis
        vis |= nw; fr |= nw
    end
    vis == full
end
function fila!(g, n, adj, lo, hi, D)
    fill!(g, 0)
    @inbounds for S in UInt32(1):(UInt32(1) << n) - UInt32(1)
        k = count_ones(S); mn = 64; mx = -1; T = S
        while T != 0
            v = trailing_zeros(T); T &= T - UInt32(1)
            dv = count_ones(adj[v+1] & S)
            dv < mn && (mn = dv); dv > mx && (mx = dv)
        end
        for a in max(mx - D, lo):min(mn, hi)
            g[a-lo+1] < k && (g[a-lo+1] = k)
        end
    end
end
function main(NMAX, delta, s, archivo)
    D = fld(s, 2); lo = min(delta - D, 0); hi = delta + s
    esperado = Dict(2 => 1, 3 => 4, 4 => 26, 5 => 236, 6 => 2752, 7 => 39208, 8 => 660032)
    todas = Set{Vector{Int}}()
    for n in 2:NMAX
        pares = [(i, j) for i in 0:n-2 for j in i+1:n-1]
        m = length(pares)
        nt = Threads.nthreads()
        sets = [Set{Vector{Int}}() for _ in 1:nt]
        cnt = zeros(Int, nt); cntsel = zeros(Int, nt)
        total = UInt64(1) << m
        Threads.@threads :static for th in 1:nt
            adj = zeros(UInt32, n); g = zeros(Int, hi - lo + 1)
            x = UInt64(th - 1)
            while x < total
                fill!(adj, 0)
                y = x
                while y != 0
                    e = trailing_zeros(y); y &= y - UInt64(1)
                    (i, j) = pares[e+1]
                    adj[i+1] |= UInt32(1) << j; adj[j+1] |= UInt32(1) << i
                end
                if conexo(adj, n) && !tiene_p4(adj, n)
                    cnt[th] += 1
                    mnd = minimum(count_ones, adj); mxd = maximum(count_ones, adj)
                    if mnd >= delta && mxd <= delta + s
                        cntsel[th] += 1
                        fila!(g, n, adj, lo, hi, D)
                        push!(sets[th], vcat(n, g))
                    end
                end
                x += UInt64(nt)
            end
        end
        U = union(sets...)
        union!(todas, U)
        println("n=$n: grafos etiquetados=$(total) cografos conexos etiquetados=$(sum(cnt)) (esperado $(get(esperado, n, -1)), ok=$(sum(cnt) == get(esperado, n, -1))) con grados en [$delta,$(delta+s)]=$(sum(cntsel)) filas distintas=$(length(U))"); flush(stdout)
    end
    cot = Set{Vector{Int}}()
    for l in eachline(archivo)
        f = parse.(Int, split(split(l, " | ")[1]))
        f[1] <= NMAX && push!(cot, f)
    end
    println("COMPARACION orden <= $NMAX, par ($delta,$s): filas por P4-libre etiquetado=$(length(todas)) filas por cotree=$(length(cot)) iguales=$(todas == cot) solo_P4=$(length(setdiff(todas, cot))) solo_cotree=$(length(setdiff(cot, todas)))")
    println("FIN")
end
main(parse(Int, ARGS[1]), parse(Int, ARGS[2]), parse(Int, ARGS[3]), ARGS[4])
