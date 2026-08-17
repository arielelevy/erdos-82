# (P-2) sin Fourier: la identidad de PARSEVAL lo reduce a contar COLISIONES.
#
#   ∫_{[0,1)^y} |Phi(theta)|^2 dtheta = sum_{T,T'} ∫ e(<theta, d(T)-d(T')>) dtheta
#                                     = #{(T,T') : d(T) = d(T')}
#
# EXACTO (la integral de un caracter no trivial es 0). Y como en cualquier region R
#   ∫_R |Phi| <= |R|^{1/2} (∫_R |Phi|^2)^{1/2} <= (#colisiones)^{1/2},
# acotar el error de (P-2) se reduce a CONTAR COLISIONES del mapa T -> d(T): un objeto
# puramente combinatorio, sin theta y sin caracteres.
#
# Lo que hay que verificar antes de usarlo:
#   (1) la identidad, numericamente (integral de MC contra el conteo exacto de colisiones);
#   (2) cuanto de las colisiones es TRIVIAL (T = T' y las permutaciones) — porque esa parte
#       es la que produce el termino principal y hay que separarla;
#   (3) como escala el exceso sobre lo trivial, que es lo que (P-2) tiene que acotar.

using Printf, Random

include("R1_llt.jl")

"""colisiones exactas: #{(T,T') tuplas ordenadas : d(T) = d(T')}, con d el vector de grados
   ORDENADO por posicion (no como multiconjunto)."""
function colisiones(adj, m, y)
    perfiles = Dict{Vector{Int},Int}()
    idx = zeros(Int, y)
    function rec(pos, start)
        if pos > y
            mask = UInt64(0)
            for i in 1:y
                mask |= UInt64(1) << (idx[i] - 1)
            end
            d = [count_ones(adj[idx[i]] & mask) for i in 1:y]
            perfiles[d] = get(perfiles, d, 0) + 1
            return
        end
        for v in start:m
            idx[pos] = v
            rec(pos + 1, v + 1)
        end
    end
    rec(1, 1)
    # conjuntos (no tuplas): las colisiones sobre CONJUNTOS con el vector ordenado por
    # posicion creciente de vertice
    tot = sum(c^2 for c in values(perfiles))
    (tot, length(perfiles), sum(values(perfiles)))
end

"""la misma cantidad por integracion MC en theta, para verificar la identidad."""
function integral_mc(adj, m, y, muestras, rng)
    # ∫|Phi|^2 = E_theta[|Phi|^2] con theta uniforme
    acc = 0.0
    conj = Vector{Vector{Int}}()
    idx = zeros(Int, y)
    function rec(pos, start)
        if pos > y
            push!(conj, copy(idx)); return
        end
        for v in start:m
            idx[pos] = v; rec(pos + 1, v + 1)
        end
    end
    rec(1, 1)
    ds = Vector{Vector{Int}}()
    for S in conj
        mask = UInt64(0)
        for v in S
            mask |= UInt64(1) << (v - 1)
        end
        push!(ds, [count_ones(adj[v] & mask) for v in S])
    end
    for _ in 1:muestras
        th = [rand(rng) for _ in 1:y]
        z = ComplexF64(0)
        for d in ds
            s = 0.0
            for i in 1:y
                s += th[i] * d[i]
            end
            z += cis(2π * s)
        end
        acc += abs2(z)
    end
    acc / muestras
end

function main28()
    println("(P-2) sin Fourier: ∫|Phi|^2 = #colisiones del mapa T -> d(T)\n")
    rng = MersenneTwister(4242)
    @printf(" %-8s %3s %2s %12s %12s %10s %12s %9s\n", "host", "m", "y", "#conjuntos",
            "#perfiles", "colisiones", "MC ∫|Phi|^2", "razon")
    for nb in ("gnp", "aks", "2cliques", "umbral")
        for (m, y) in ((14, 4), (16, 4), (14, 5))
            adj = host(nb, m, UInt64(hash((nb, m)) | 1))
            (col, nper, ncon) = colisiones(adj, m, y)
            mc = integral_mc(adj, m, y, 3000, rng)
            @printf(" %-8s %3d %2d %12d %12d %10d %12.1f %9.4f\n",
                    nb, m, y, ncon, nper, col, mc, mc / col)
            flush(stdout)
        end
    end
    println("\nLECTURA: la razon debe dar ~1,00 (la identidad es EXACTA; lo que se desvia")
    println("es el error de MC). Y #colisiones / #conjuntos^2 es la probabilidad de que dos")
    println("conjuntos al azar tengan el MISMO vector de grados: eso es lo que (P-2) acota.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main28()
end
