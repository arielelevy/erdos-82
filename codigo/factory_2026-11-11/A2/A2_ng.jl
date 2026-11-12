# Frente A2. Hecho NG usado por el frente A: dg(G) + dg(complemento) <= n-1,
# con dg(G) = max sobre T no vacio de delta(G[T]), calculado por fuerza bruta sobre TODOS los T
# (sin usar el algoritmo de pelado). Todos los grafos ETIQUETADOS de orden n <= 7.
function dg(adj, n)
    best = 0
    for T in 1:(1<<n)-1
        mn = n
        S = T
        while S != 0
            v = trailing_zeros(S); S &= S - 1
            d = count_ones(adj[v+1] & T)
            d < mn && (mn = d)
            mn <= best && break
        end
        mn > best && (best = mn)
    end
    best
end
function main()
    for n in 1:7
        ne = n * (n - 1) ÷ 2
        full = (1 << n) - 1
        viol = 0; mx = -1; cnt = 0; sat = 0
        adj = zeros(Int, n); cadj = zeros(Int, n)
        for mask in 0:(1<<ne)-1
            fill!(adj, 0); k = 0
            for i in 0:n-2, j in i+1:n-1
                if (mask >> k) & 1 == 1
                    adj[i+1] |= 1 << j; adj[j+1] |= 1 << i
                end
                k += 1
            end
            for v in 1:n
                cadj[v] = full & ~adj[v] & ~(1 << (v - 1))
            end
            s = dg(adj, n) + dg(cadj, n)
            cnt += 1
            s > n - 1 && (viol += 1)
            s == n - 1 && (sat += 1)
            s > mx && (mx = s)
        end
        println("n=$n grafos etiquetados=$cnt  max(dg+dg_c)=$mx  (cota n-1=$(n-1))  violaciones=$viol  saturan=$sat")
        flush(stdout)
    end
end
main()
