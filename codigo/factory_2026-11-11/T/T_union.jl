# Frente T -- familia de control de poder  U(t,d) = R ⊔ R',  R d-regular y R' (d+2)-regular al azar,
# ambos de orden t (n = 2t, spread exactamente 2, F >= t).
#   julia -t 8 T_union.jl <salida.log> <t1,t2,...> <muestras> [d (0 => t/2 - 1)]
# Exacto por barrido de subconjuntos de cada componente:
#   g_c(G) = max |S| con todos los grados de G[S] en {c, c+1}   (0 si no hay);   r_c(G) = max |S| con G[S] c-regular
#   h1(R ⊔ R') = max_c [g_c(R) + g_c(R')] ,   F(R ⊔ R') = max_c [r_c(R) + r_c(R')]
# (un inducido de la union con grados en {c,c+1} es la union de uno de cada componente; el vacio vale).
include(joinpath(@__DIR__, "D2_lib.jl"))

function havel_hakimi(n::Int, degs::Vector{Int})
    adj = zeros(M, n); rem = copy(degs)
    while true
        ord = sortperm(rem, rev=true)
        v = ord[1]; k = rem[v]
        k == 0 && break
        rem[v] = 0
        for u in ord[2:k+1]
            rem[u] > 0 || error("secuencia no grafica")
            flip!(adj, v, u); rem[u] -= 1
        end
    end
    return adj
end
function nth_bit(m::M, k::Int)
    for _ in 1:k-1
        m &= m - M(1)
    end
    return trailing_zeros(m) + 1
end
function swap_only!(adj::Vector{M}, n::Int, x::XS)
    a = randint!(x, n); adj[a] == 0 && return false
    c = randint!(x, n); (c == a || adj[c] == 0) && return false
    b = nth_bit(adj[a], randint!(x, count_ones(adj[a])))
    d = nth_bit(adj[c], randint!(x, count_ones(adj[c])))
    (b == c || d == a || b == d) && return false
    ((adj[a] >> (c - 1)) & 1 == 1 || (adj[b] >> (d - 1)) & 1 == 1) && return false
    flip!(adj, a, b); flip!(adj, c, d); flip!(adj, a, c); flip!(adj, b, d)
    return true
end
function random_regular(t::Int, d::Int, x::XS)
    adj = havel_hakimi(t, fill(d, t))
    for _ in 1:(80*t*t)
        swap_only!(adj, t, x)
    end
    return adj
end

# perfiles g_c y r_c por barrido completo (t <= 32)
function profiles(adj::Vector{M}, t::Int)
    nth = Threads.nthreads()
    G = [zeros(Int, t + 2) for _ in 1:nth]; R = [zeros(Int, t + 2) for _ in 1:nth]
    a32 = UInt32.(adj)
    total = UInt64(1) << t
    Threads.@threads for th in 1:nth
        g = G[th]; r = R[th]
        lo0 = (total * UInt64(th - 1)) ÷ UInt64(nth); hi0 = (total * UInt64(th)) ÷ UInt64(nth) - UInt64(1)
        @inbounds for mm in lo0:hi0
            mask = UInt32(mm)
            mask == 0 && continue
            l = 1000; u = -1; a = mask; ok = true
            while a != 0
                v = trailing_zeros(a) + 1; a &= a - UInt32(1)
                dg = count_ones(a32[v] & mask)
                dg < l && (l = dg); dg > u && (u = dg)
                if u - l > 1
                    ok = false; break
                end
            end
            ok || continue
            sz = count_ones(mask)
            if u == l
                sz > r[l+1] && (r[l+1] = sz)
                sz > g[l+1] && (g[l+1] = sz)             # ventana {l, l+1}
                l >= 1 && sz > g[l] && (g[l] = sz)        # ventana {l-1, l}
            else
                sz > g[l+1] && (g[l+1] = sz)
            end
        end
    end
    g = zeros(Int, t + 2); r = zeros(Int, t + 2)
    for th in 1:nth
        g .= max.(g, G[th]); r .= max.(r, R[th])
    end
    return g, r
end

function main()
    out = ARGS[1]; ts = parse.(Int, split(ARGS[2], ",")); ns = parse(Int, ARGS[3])
    d0 = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 0
    io = open(out, "a")
    println(io, "INICIO pid=$(getpid()) hilos=$(Threads.nthreads()) t=$ts muestras=$ns d0=$d0"); flush(io)
    for t in ts, s in 1:ns
        d = d0 == 0 ? t ÷ 2 - 1 : d0
        (t * d) % 2 == 1 && (d -= 1)
        x = XS(31337 * t + 17 * s + d)
        R = random_regular(t, d, x); R2 = random_regular(t, d + 2, x)
        t0 = time()
        g1, r1 = profiles(R, t); g2, r2 = profiles(R2, t)
        h1 = maximum(g1 .+ g2); cs = argmax(g1 .+ g2) - 1
        F = maximum(r1 .+ r2)
        n = 2t
        println(io, "UNION t=$t n=$n seed=$s d=$d h1=$h1 (c=$cs: $(g1[cs+1])+$(g2[cs+1])) g_d(R')=$(g2[d+1]) g_{d-1}(R)=$(g1[d]) g_{d-1}(R')=$(g2[d]) F=$F exceso=$(h1 - t) seg=$(round(time() - t0, digits=1)) R=$(hexrows(R)) R'=$(hexrows(R2))")
        flush(io)
    end
    println(io, "TERMINADO"); close(io)
end
main()
