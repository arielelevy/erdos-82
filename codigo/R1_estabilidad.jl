# LA ESTABILIDAD — el punto que mas duele, atacado por formas cuadraticas sobre F_2.
#
# LA IDEA. e(S) mod 2 = sum_{i<j en S} A_ij = q(1_S): una FORMA CUADRATICA sobre F_2
# evaluada en el indicador de S. Y |Phi(1/4 * 1)|/Phi(0) = |E[(-1)^{e(S)}]| es su SESGO.
#
# Teorema clasico: para x UNIFORME en F_2^m, el sesgo de una forma cuadratica es
# exactamente 2^{-r/2} con r el rango de la forma bilineal asociada. Entonces:
#
#   sesgo >= delta  ⟹  rank_{F_2}(A) <= 2 log2(1/delta)
#                   ⟹  a lo sumo 2^r filas distintas
#                   ⟹  una clase de GEMELOS de tamano >= m / 2^r >= m delta^2
#                   ⟹  hom >= m delta^2   Y   F >= m delta^2  (Lema A1)
#
# Eso seria la ESTABILIDAD con constantes explicitas: no "el grafo esta cerca de XOR" sino
# "hay una clase de gemelos grande", que es mucho mas util porque A1 la convierte en F.
#
# ⚠ LO QUE HAY QUE VERIFICAR, y es la parte delicada: nuestro x NO es uniforme en F_2^m,
# esta restringido a la CAPA |x| = y. El sesgo en la capa no es el sesgo global. Este
# script mide las tres cantidades y su relacion para ver si la cadena sobrevive.

using Printf, Random

include("R1_llt.jl")

"""rango sobre F_2 de la matriz de adyacencia."""
function rank_f2(adj, m)
    filas = [adj[v] for v in 1:m]
    r = 0
    piv = Int[]
    for b in 0:(m-1)
        f = findfirst(i -> i > r && ((filas[i] >> b) & 1) == 1, 1:m)
        f === nothing && continue
        r += 1
        filas[r], filas[f] = filas[f], filas[r]
        for i in 1:m
            i == r && continue
            ((filas[i] >> b) & 1) == 1 && (filas[i] ⊻= filas[r])
        end
        push!(piv, b)
    end
    r
end

"""mayor clase de gemelos EXACTOS (filas identicas fuera del par)."""
function tau_gem(adj, m)
    mejor = 1
    for u in 1:m
        c = 1
        for v in (u+1):m
            du = adj[u] & ~(UInt64(1)<<(u-1)) & ~(UInt64(1)<<(v-1))
            dv = adj[v] & ~(UInt64(1)<<(u-1)) & ~(UInt64(1)<<(v-1))
            du == dv && (c += 1)
        end
        c > mejor && (mejor = c)
    end
    mejor
end

"""sesgo en la CAPA |S| = y (por MC) y sesgo GLOBAL (x uniforme en F_2^m, por MC)."""
function sesgos(adj, m, y, muestras, rng)
    # capa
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
    scapa = abs(acc / muestras)
    # global
    acc2 = 0
    for _ in 1:muestras
        x = UInt64(0)
        for v in 1:m
            rand(rng) < 0.5 && (x |= UInt64(1) << (v-1))
        end
        e = 0
        for v in 1:m
            ((x >> (v-1)) & 1) == 1 || continue
            e += count_ones(adj[v] & x & ~((UInt64(1) << v) - 1))
        end
        acc2 += iseven(e) ? 1 : -1
    end
    (scapa, abs(acc2 / muestras))
end

function hostx(nb, m, s)
    if nb == "xor"      # A_uv = x_u XOR x_v XOR 1  (dos cliques): rango F_2 chico
        adj = zeros(UInt64, m)
        for i in 1:m, j in (i+1):m
            if ((i <= m÷2) == (j <= m÷2))
                adj[i] |= UInt64(1)<<(j-1); adj[j] |= UInt64(1)<<(i-1)
            end
        end
        return adj
    elseif nb == "gemelos"   # gnp con una clase de gemelos plantada de tamano m/4
        adj = host("gnp", m, UInt64(s))
        k = m ÷ 4
        for v in 2:k
            adj[v] = adj[1]
            for w in 1:m
                b = UInt64(1) << (w-1)
                if (adj[1] & b) != 0
                    adj[w] |= UInt64(1) << (v-1)
                else
                    adj[w] &= ~(UInt64(1) << (v-1))
                end
            end
            adj[v] &= ~(UInt64(1) << (v-1))
        end
        return adj
    end
    host(nb, m, UInt64(s))
end

function main30()
    println("ESTABILIDAD: ¿sesgo grande ⟹ rango F_2 bajo ⟹ clase de gemelos grande?\n")
    rng = MersenneTwister(31415)
    @printf(" %-10s %4s %3s %10s %10s %8s %8s %10s\n", "host", "m", "y",
            "sesgo capa", "sesgo glob", "rank F2", "tau gem", "2^{-r/2}")
    for nb in ("gnp", "aks", "xor", "gemelos", "2cliques", "umbral")
        for m in (24, 32)
            y = 8
            adj = hostx(nb, m, 77)
            (sc, sg) = sesgos(adj, m, y, 60000, rng)
            r = rank_f2(adj, m)
            t = tau_gem(adj, m)
            @printf(" %-10s %4d %3d %10.4f %10.4f %8d %8d %10.5f\n",
                    nb, m, y, sc, sg, r, t, 2.0^(-r/2))
            flush(stdout)
        end
    end
    println("\nLECTURA: la teoria clasica dice sesgo GLOBAL = 2^{-r/2} exacto. Si eso se")
    println("verifica, y si el sesgo en la CAPA acompana al global, entonces sesgo grande")
    println("⟹ rango bajo ⟹ pocas filas distintas ⟹ clase de gemelos >= m/2^r, y por el")
    println("Lema A1 eso da F grande directamente: LA ESTABILIDAD CON CONSTANTES.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main30()
end
