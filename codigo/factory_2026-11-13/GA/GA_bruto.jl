# Frente GA (ola 5), instrumento propio. NO importa codigo de los autores (G/S).
# Fuerza bruta exhaustiva sobre TODOS los subconjuntos S de V (n <= 40):
#   F  = max |S| con H[S] regular           (spread 0)
#   h1 = max |S| con spr(H[S]) = Delta-delta <= 1
# Entrada: lista de lineas "id<TAB>hexrows" (hexrows: filas hex separadas por '.',
# bit v-1 de la fila u = arista uv). Salida incremental (flush) por instancia.
# Uso: julia -t 22 GA_bruto.jl lista.tsv salida.tsv

function leer_adj(hx::AbstractString)
    rows = split(strip(hx), '.')
    n = length(rows)
    @assert n <= 63
    adj = [parse(UInt64, r; base=16) for r in rows]
    for u in 1:n
        @assert (adj[u] >> (u-1)) & 1 == 0 "lazo en $u"
        @assert adj[u] >> n == 0 "bit fuera de rango en fila $u"
        for v in 1:n
            @assert ((adj[u] >> (v-1)) & 1) == ((adj[v] >> (u-1)) & 1) "asimetria $u,$v"
        end
    end
    adj, n
end

function bruto(adj::Vector{UInt64}, n::Int)
    N = UInt64(1) << n
    nch = n <= 16 ? 1 : 1 << 12
    chunk = N ÷ UInt64(nch)
    B0 = zeros(Int, nch); B1 = zeros(Int, nch)
    W0 = zeros(UInt64, nch); W1 = zeros(UInt64, nch)
    Threads.@threads :dynamic for c in 0:nch-1
        b0 = 0; b1 = 0; w0 = UInt64(0); w1 = UInt64(0)
        lo = UInt64(c) * chunk
        hi = lo + chunk - UInt64(1)
        mask = lo
        while true
            pc = count_ones(mask)
            if pc > b0
                mn = 64; mx = -1; ok = true
                m = mask
                while m != 0
                    v = trailing_zeros(m)
                    @inbounds d = count_ones(adj[v+1] & mask)
                    d < mn && (mn = d)
                    d > mx && (mx = d)
                    if mx - mn > 1
                        ok = false; break
                    end
                    m &= m - UInt64(1)
                end
                if ok
                    if pc > b1; b1 = pc; w1 = mask; end
                    if mx == mn && pc > b0; b0 = pc; w0 = mask; end
                end
            end
            mask == hi && break
            mask += UInt64(1)
        end
        B0[c+1] = b0; B1[c+1] = b1; W0[c+1] = w0; W1[c+1] = w1
    end
    i0 = argmax(B0); i1 = argmax(B1)
    return B0[i0], W0[i0], B1[i1], W1[i1]
end

function spread_de(adj, mask)
    mn = 64; mx = -1; m = mask
    while m != 0
        v = trailing_zeros(m)
        d = count_ones(adj[v+1] & mask)
        mn = min(mn, d); mx = max(mx, d)
        m &= m - UInt64(1)
    end
    mx - mn, mn, mx
end

function main()
    lista, salida = ARGS[1], ARGS[2]
    open(salida, "a") do io
        println(io, "# hilos=", Threads.nthreads())
        flush(io)
        for ln in eachline(lista)
            isempty(strip(ln)) && continue
            startswith(ln, "#") && continue
            id, hx = split(ln, '\t')
            adj, n = leer_adj(hx)
            sp, dmin, dmax = spread_de(adj, (UInt64(1) << n) - 1)
            t = @elapsed (F, w0, h1, w1) = bruto(adj, n)
            s0 = spread_de(adj, w0); s1 = spread_de(adj, w1)
            @assert count_ones(w0) == F && s0[1] == 0
            @assert count_ones(w1) == h1 && s1[1] <= 1
            println(io, join([id, n, sp, dmin, dmax, F, h1, string(w0, base=16), string(w1, base=16), round(t, digits=1)], '\t'))
            flush(io)
        end
    end
end

main()
