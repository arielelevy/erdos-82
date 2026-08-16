# R1 — ¿existe ALGUN grafo que hunda la BANDA entera? Candidatos: los mas rigidos
# que hay (Paley, y por extension los fuertemente regulares).
#
# Por que importa: el recocido libre solo logra -0.15 sobre la banda (contra -1.95
# sobre un solo y). Antes de leer eso como "no se puede", hace falta un host que SI la
# hunda — si no existe ninguno, el control de poder del objetivo de banda es
# insatisfacible y hay que decirlo, no esconderlo.

include("R1_llt.jl")

function paley(p::Int)
    qr = falses(p)
    for a in 1:(p-1)
        qr[mod(a * a, p) + 1] = true
    end
    adj = zeros(UInt64, p)
    for i in 0:(p-1), j in (i+1):(p-1)
        if qr[mod(i - j, p) + 1]
            adj[i+1] |= UInt64(1) << j
            adj[j+1] |= UInt64(1) << i
        end
    end
    adj
end

"""grafo aleatorio d-REGULAR: circulante + 2-switches que preservan los grados.
   (el modelo de configuracion rechaza con probabilidad e^{-d^2/4} y a d ~ m/2 nunca
    acepta: devolvia el grafo VACIO y el observable daba 0.0 — bug detectado y corregido)"""
function regular_aleatorio(m::Int, d::Int, r::RNG, switches::Int = 40000)
    @assert iseven(d) "d debe ser par para el circulante"
    A = zeros(UInt64, m)
    aristas = Tuple{Int,Int}[]
    for v in 1:m, s in 1:(d ÷ 2)
        w = mod(v - 1 + s, m) + 1
        A[v] |= UInt64(1) << (w-1); A[w] |= UInt64(1) << (v-1)
        push!(aristas, (v, w))
    end
    tiene(u, v) = ((A[u] >> (v-1)) & 1) == 1
    for _ in 1:switches
        i = 1 + Int(nextu(r) % UInt64(length(aristas)))
        j = 1 + Int(nextu(r) % UInt64(length(aristas)))
        i == j && continue
        (a, b) = aristas[i]; (c, e) = aristas[j]
        if nextu(r) % 2 == 0
            c, e = e, c
        end
        (a == c || a == e || b == c || b == e) && continue
        (tiene(a, c) || tiene(b, e)) && continue
        A[a] ⊻= UInt64(1) << (b-1); A[b] ⊻= UInt64(1) << (a-1)
        A[c] ⊻= UInt64(1) << (e-1); A[e] ⊻= UInt64(1) << (c-1)
        A[a] |= UInt64(1) << (c-1); A[c] |= UInt64(1) << (a-1)
        A[b] |= UInt64(1) << (e-1); A[e] |= UInt64(1) << (b-1)
        aristas[i] = (a, c); aristas[j] = (b, e)
    end
    A
end

function evalua(nombre, adj, m, gref)
    print(rpad(nombre, 14))
    vs = Float64[]
    for y in 4:9
        N = contar_regulares(adj, m, y)
        (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
        P = pred_perfil(m, y, muv, s2v, rho, UInt64(12345 + y); muestras = 6000) * binom(m, y)
        Ng = contar_regulares(gref, m, y)
        (mg, s2g, rg, muvg, s2vg, ddg) = momentos(gref, m, y)
        Pg = pred_perfil(m, y, muvg, s2vg, rg, UInt64(12345 + y); muestras = 6000) * binom(m, y)
        v = (Ng > 0 && N >= 0 && P > 0 && Pg > 0) ? (N / P) / (Ng / Pg) : NaN
        push!(vs, v)
        print(rpad(round(v, digits = 3), 9))
    end
    println("  max=", round(maximum(vs), digits = 3))
    flush(stdout)
end

function main6()
    r = RNG(UInt64(7777))
    for p in (29, 37, 41)
        gref = host("gnp", p, UInt64(hash(("gnp", p, 1)) | 1))
        println("=== m = $p ===   ", join([rpad("y=$y", 9) for y in 4:9]))
        evalua("gnp(ref)", gref, p, gref)
        evalua("paley", paley(p), p, gref)
        d = 2 * (p ÷ 4)                       # par ⟹ p*d par para todo p
        evalua("d-regular", regular_aleatorio(p, d, r), p, gref)
        println()
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main6()
end
