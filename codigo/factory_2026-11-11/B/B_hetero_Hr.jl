# Frente B (factory 2026-11-11) -- H_r HETEROGENEO: P4[A1,B1,B2,A2] con 4r modulos DISTINTOS
# de orden n (A = union disjunta de r modulos, B = join de r modulos; A1-B1, B1-B2, B2-A2 completos).
# Chequea por fuerza bruta, sobre TODO S, la cota |S| <= 2N+4n-4 (N=rn) para S admisible
# (spread(H[S]) <= floor(spread(H)/2)).  Instrumento propio: no importa verif_halving_P4.py.
# Uso: julia B_hetero_Hr.jl r n [nmuestras] [seed]     (nmuestras=0 => todas las asignaciones)

function build(r, n, mods)   # mods: vector de 4r mascaras de aristas (labeled) sobre n vertices
    V = 4r * n
    adj = zeros(UInt32, V)
    pairs = [(i, j) for i in 1:n for j in i+1:n]
    part(v) = (v - 1) ÷ (r * n)            # 0..3
    modu(v) = (v - 1) ÷ n                  # 0..4r-1
    for u in 1:V, v in u+1:V
        pu, pv = part(u), part(v)
        e = false
        if modu(u) == modu(v)
            iu, iv = (u - 1) % n + 1, (v - 1) % n + 1
            k = findfirst(==((iu, iv)), pairs)
            e = (mods[modu(u)+1] >> (k - 1)) & 1 == 1
        elseif pu == pv
            e = (pu == 1 || pu == 2)        # centros: join; puntas: nada
        else
            e = abs(pu - pv) == 1           # P4
        end
        if e
            adj[u] |= UInt32(1) << (v - 1)
            adj[v] |= UInt32(1) << (u - 1)
        end
    end
    return adj
end

function best(adj)
    V = length(adj)
    degs = [count_ones(a) for a in adj]
    s = maximum(degs) - minimum(degs)
    D = s ÷ 2
    bestsz = 0
    for S in UInt32(1):UInt32((UInt64(1) << V) - 1)
        sz = count_ones(S)
        sz <= bestsz && continue
        lo = 99; hi = -1
        T = S
        ok = true
        while T != 0
            v = trailing_zeros(T) + 1
            T &= T - UInt32(1)
            d = count_ones(adj[v] & S)
            d < lo && (lo = d)
            d > hi && (hi = d)
            if hi - lo > D
                ok = false
                break
            end
        end
        ok && (bestsz = sz)
    end
    return s, D, bestsz
end

function main()
    r = parse(Int, ARGS[1]); n = parse(Int, ARGS[2])
    ns = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 0
    seed = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 1
    ne = n * (n - 1) ÷ 2
    nm = 4r
    N = r * n
    cota = 2N + 4n - 4
    total = (1 << ne)^nm
    println("r=$r n=$n |H|=$(4N) cota 2N+4n-4=$cota  asignaciones posibles=$total  muestras=$(ns == 0 ? total : ns)")
    x = UInt64(seed) * 0x9E3779B97F4A7C15 + 1
    viol = 0; mx = 0; cnt = 0
    function rnd()
        x ⊻= x << 13; x ⊻= x >> 7; x ⊻= x << 17
        return x
    end
    iter = ns == 0 ? (0:total-1) : (1:ns)
    for it in iter
        mods = Vector{Int}(undef, nm)
        if ns == 0
            c = it
            for i in 1:nm
                mods[i] = c % (1 << ne); c ÷= (1 << ne)
            end
        else
            for i in 1:nm
                mods[i] = Int(rnd() % UInt64(1 << ne))
            end
        end
        adj = build(r, n, mods)
        s, D, b = best(adj)
        cnt += 1
        b > mx && (mx = b)
        if b > cota
            viol += 1
            println("VIOLACION mods=$mods spread=$s D=$D max|S|=$b")
        end
        if ns != 0
            println("  mods=$mods spread=$s D=$D max|S|=$b  retencion=$(round(b/(4N), digits=4))")
            flush(stdout)
        end
    end
    println("RESUMEN r=$r n=$n: asignaciones=$cnt  max|S| admisible global=$mx  cota=$cota  violaciones=$viol")
end
main()
