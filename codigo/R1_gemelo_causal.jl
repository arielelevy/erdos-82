# ¿El par de gemelos CAUSA el hundimiento, o es incidental?
#
# Los tres adversarios que hunden la banda a m=28 (log varrho = -3,1 a -5,0) tienen
# gap(H1) = 1,0000 EXACTO, o sea un par de gemelos — pero tau = 2 o 3, o sea una clase
# chiquita, asi que el Lema A1 no los mata (solo daria F >= 2).
#
# LA PREGUNTA: si destruyo el par de gemelos con UNA sola arista, ¿el conteo se recupera?
#   se recupera  ⟹ el par de gemelos ES el mecanismo, y (H1) hace trabajo REAL
#   no se recupera ⟹ la violacion de (H1) es incidental, y la banda SE PUEDE hundir
#                    dentro de la clase ⟹ la rigidez de banda cae
#
# Control: la misma perturbacion de una arista sobre un host SANO no deberia mover nada.

include("R1_llt.jl")

const YS = [4, 5, 6, 7, 8]

function banda_max(adj, m)
    peor = -Inf
    det = Float64[]
    for y in YS
        N = contar_regulares(adj, m, y)
        if N == 0
            push!(det, -Inf); continue
        end
        (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
        P = pred_perfil(m, y, muv, s2v, rho, UInt64(999 + y); muestras = 4000) * binom(m, y)
        v = log(N / P); push!(det, v); peor = max(peor, v)
    end
    (peor, det)
end

function gap_gem(adj, m)
    q = [count_ones(adj[u]) / m for u in 1:m]
    peor = -Inf; par = (0, 0)
    for u in 1:m, v in (u+1):m
        num = 0.0; nu = 0.0; nv = 0.0
        for w in 1:m
            (w == u || w == v) && continue
            zu = Float64((adj[u] >> (w-1)) & 1) - q[u]
            zv = Float64((adj[v] >> (w-1)) & 1) - q[v]
            num += zu * zv; nu += zu^2; nv += zv^2
        end
        c = num / sqrt(max(nu * nv, 1e-12))
        if c > peor
            peor = c; par = (u, v)
        end
    end
    (peor, par)
end

function main20()
    m = 28
    hex = Dict{String,String}()
    for ln in eachline("resultados_funsearch/R1_adv_largos.txt")
        isempty(strip(ln)) && continue
        p = split(strip(ln))
        parse(Int, String(p[2])) == m && (hex[String(p[1])] = String(p[3]))
    end
    println("¿El par de gemelos CAUSA el hundimiento?  m=$m")
    println("perturbacion: UNA arista, la que rompe el par (u,v) de gap maximo\n")

    println(rpad("host", 22), rpad("gap antes", 11), rpad("banda antes", 13),
            rpad("gap despues", 12), rpad("banda despues", 14), "lectura")
    for nb in sort(collect(keys(hex)))
        cod = parse(BigInt, hex[nb], base = 16)
        adj = zeros(UInt64, m); k = 0
        for i in 1:m, j in (i+1):m
            if (cod >> k) & 1 == 1
                adj[i] |= UInt64(1) << (j-1); adj[j] |= UInt64(1) << (i-1)
            end
            k += 1
        end
        (g0, (u, v)) = gap_gem(adj, m)
        (b0, _) = banda_max(adj, m)
        # romper el par: elegir w != u,v y voltear la arista u-w
        w = findfirst(x -> x != u && x != v, 1:m)
        adj2 = copy(adj)
        adj2[u] ⊻= UInt64(1) << (w-1); adj2[w] ⊻= UInt64(1) << (u-1)
        (g1, _) = gap_gem(adj2, m)
        (b1, _) = banda_max(adj2, m)
        rec = (b0 < -1.0 && b1 > b0 + 1.0) ? "★ SE RECUPERA: el gemelo es el mecanismo" :
              (b0 < -1.0 ? "NO se recupera: la violacion era incidental" : "host ya sano")
        println(rpad(nb, 22), rpad(round(g0, digits = 4), 11), rpad(round(b0, digits = 3), 13),
                rpad(round(g1, digits = 4), 12), rpad(round(b1, digits = 3), 14), rec)
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main20()
end
