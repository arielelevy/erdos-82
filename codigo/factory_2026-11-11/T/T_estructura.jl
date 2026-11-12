# Frente T -- estructura de un grafo de spread 2 (clases de grado, bloques, modulos, S optimos).
#   julia T_estructura.jl g6:<g6> | hex:<hexrows> ...      (o lineas por stdin con el mismo formato)
include(joinpath(@__DIR__, "D2_lib.jl"))

function comps(adj, n, mask)
    seen = M(0); k = 0; sizes = Int[]
    for v in 1:n
        ((mask >> (v - 1)) & 1 == 1 && (seen >> (v - 1)) & 1 == 0) || continue
        k += 1; fr = bit(v); c = M(0)
        while fr != 0
            c |= fr; nf = M(0); a = fr
            while a != 0
                u = trailing_zeros(a) + 1; a &= a - M(1)
                nf |= adj[u] & mask
            end
            fr = nf & ~c
        end
        seen |= c; push!(sizes, count_ones(c))
    end
    return sort(sizes, rev=true)
end

function describe(tag, adj, n)
    full = fullmask(n)
    lo, hi, s = degs_spread(adj, n)
    cls = [M(0), M(0), M(0)]
    for v in 1:n
        cls[count_ones(adj[v])-lo+1] |= bit(v)
    end
    F, Fm, _ = win_max(adj, n, 0)
    h, c, hm, _ = win_max_count(adj, n, 1; countcap=100000)
    pr, minc = is_prime(adj, n)
    comp = M[(~adj[v]) & full & ~bit(v) for v in 1:n]
    println("== ", tag, "  n=", n, " m=", nedges(adj), " grados ", lo, "..", hi, " clases ", [count_ones(x) for x in cls],
        "  F=", F, " h1=", h, " (nopt=", c, ")  h1-n/2=", h - n / 2, "  (h1/n-1/2)*F=", round((h / n - 0.5) * F, digits=3))
    println("   primo=", pr, " (menor clausura ", minc, ") mindist=", mindist_of(adj, n), " comps G=", comps(adj, n, full), " comps co-G=", comps(comp, n, full),
        " omega,alpha=", hom_numbers(adj, n))
    names = ["A(d)", "M(d+1)", "B(d+2)"]
    for i in 1:3
        cls[i] == 0 && continue
        di = sort([count_ones(adj[v] & cls[i]) for v in 1:n if (cls[i] >> (v - 1)) & 1 == 1])
        print("   ", names[i], ": |.|=", count_ones(cls[i]), " grados internos ", di, " comps ", comps(adj, n, cls[i]))
        for j in 1:3
            (j == i || cls[j] == 0) && continue
            dj = sort([count_ones(adj[v] & cls[j]) for v in 1:n if (cls[i] >> (v - 1)) & 1 == 1])
            print("  hacia ", names[j], " ", dj)
        end
        println()
    end
    ds = sort([count_ones(adj[v] & hm) for v in 1:n if (hm >> (v - 1)) & 1 == 1])
    println("   un S optimo: toma ", [count_ones(hm & x) for x in cls], " de las clases; grados en S ", ds[1], "..", ds[end],
        "; un regular maximo toma ", [count_ones(Fm & x) for x in cls])
    # particion en dos partes de spread <= 1 (control Lovasz): existe S con S y V\S ambos spread <= 1 ?
    if n <= 22
        found = false
        for mask in M(0):(fullmask(n - 1))
            ok = true
            for T in (mask, full & ~mask)
                l = 1000; u = -1; a = T
                while a != 0
                    v = trailing_zeros(a) + 1; a &= a - M(1)
                    d = count_ones(adj[v] & T); d < l && (l = d); d > u && (u = d)
                    u - l > 1 && break
                end
                if u - l > 1
                    ok = false; break
                end
            end
            if ok
                found = true; break
            end
        end
        println("   particion en dos partes de spread <= 1: ", found ? "existe" : "NO EXISTE")
    end
    flush(stdout)
end

function main()
    items = isempty(ARGS) ? readlines(stdin) : ARGS
    for it in items
        it = strip(it); isempty(it) && continue
        if startswith(it, "g6:")
            adj, n = parse_g6(it[4:end])
        else
            adj = parse_hexrows(startswith(it, "hex:") ? it[5:end] : it); n = length(adj)
        end
        describe(it, adj, n)
    end
end
main()
