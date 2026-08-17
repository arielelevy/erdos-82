# EL OBJETO QUE HAY QUE TEORIZAR: el sesgo de la forma cuadratica RESTRINGIDO A CAPAS.
#
# La sexta refutacion mostro que la degeneracion es un fenomeno de CAPA: el mismo grafo
# (2cliques) tiene sesgo 1 en la capa y=3 y ~0 en la capa y=8. Asi que hay que dibujar el
# objeto: sesgo(y) para y = 3..16, en cada host.
#
# PREDICCION EXACTA, a mano, para dos cliques con partes a y b: un y-conjunto con k de un
# lado tiene e = C(k,2) + C(y-k,2). Calculando la paridad:
#     y = 3: 3,1,1,3        todos IMPARES  ⟹ sesgo 1
#     y = 4: 6,3,...        no constante   ⟹ sesgo < 1
#     y = 5: 10,6,4,4,6,10  todos PARES    ⟹ sesgo 1
#     y = 7: 21,15,11,9,... todos IMPARES  ⟹ sesgo 1
# ⟹ conjetura: para dos cliques el sesgo es 1 en TODA capa IMPAR y < 1 en las pares.
# Si se verifica, el objeto tiene una estructura aritmetica limpia y es lo que hay que
# teorizar: sesgo de formas cuadraticas sobre capas de Hamming.

using Printf, Random

include("R1_llt.jl")

"""sesgo |E[(-1)^{e(S)}]| en la capa y, exacto si C(m,y) es chico, si no por MC."""
function sesgo_capa(adj, m, y; tope_exacto = 2_000_000, muestras = 200_000, rng = MersenneTwister(1))
    n_exact = try binomial(big(m), big(y)) catch; big(10)^18 end
    if n_exact <= tope_exacto
        acc = 0
        idx = zeros(Int, y)
        function rec(pos, start)
            if pos > y
                e = 0
                for a in 1:y, b in (a+1):y
                    ((adj[idx[a]] >> (idx[b]-1)) & 1) == 1 && (e += 1)
                end
                acc += iseven(e) ? 1 : -1
                return
            end
            for v in start:m
                idx[pos] = v; rec(pos+1, v+1)
            end
        end
        rec(1, 1)
        return abs(acc / Float64(n_exact))
    end
    acc = 0
    idx = zeros(Int, y)
    for _ in 1:muestras
        for i in 1:y
            while true
                v = rand(rng, 1:m)
                rep = false
                for j in 1:(i-1)
                    idx[j] == v && (rep = true; break)
                end
                rep || (idx[i] = v; break)
            end
        end
        e = 0
        for a in 1:y, b in (a+1):y
            ((adj[idx[a]] >> (idx[b]-1)) & 1) == 1 && (e += 1)
        end
        acc += iseven(e) ? 1 : -1
    end
    abs(acc / muestras)
end

function hostx(nb, m)
    if nb == "2cliques"
        adj = zeros(UInt64, m)
        for i in 1:m, j in (i+1):m
            ((i <= m÷2) == (j <= m÷2)) && (adj[i] |= UInt64(1)<<(j-1); adj[j] |= UInt64(1)<<(i-1))
        end
        return adj
    elseif nb == "bipartito"
        adj = zeros(UInt64, m)
        for i in 1:m, j in (i+1):m
            ((i <= m÷2) != (j <= m÷2)) && (adj[i] |= UInt64(1)<<(j-1); adj[j] |= UInt64(1)<<(i-1))
        end
        return adj
    elseif nb == "2cliq_desb"     # dos cliques DESBALANCEADAS (m/4 y 3m/4)
        adj = zeros(UInt64, m); h = m ÷ 4
        for i in 1:m, j in (i+1):m
            ((i <= h) == (j <= h)) && (adj[i] |= UInt64(1)<<(j-1); adj[j] |= UInt64(1)<<(i-1))
        end
        return adj
    end
    host(nb, m, UInt64(hash((nb, m)) | 1))
end

function main31()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 20
    println("EL OBJETO: sesgo |E[(-1)^{e(S)}]| por CAPA y.   m = $m")
    println("(exacto donde C(m,y) <= 2e6; si no, MC con 200k muestras)\n")
    ys = 3:12
    print(rpad("host", 14))
    for y in ys
        print(rpad("y=$y", 8))
    end
    println()
    for nb in ("gnp", "aks", "2cliques", "2cliq_desb", "bipartito", "umbral", "twin")
        adj = hostx(nb, m)
        print(rpad(nb, 14))
        for y in ys
            s = sesgo_capa(adj, m, y)
            print(rpad(round(s, digits = 4), 8))
            flush(stdout)
        end
        println()
    end
    println("\nLECTURA: si 2cliques da 1,0 en TODA capa impar y ~0 en las pares, el objeto")
    println("tiene estructura aritmetica limpia. Y hay que ver si el desbalance la rompe:")
    println("2cliq_desb tiene partes m/4 y 3m/4, o sea la misma forma con otra particion.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main31()
end
