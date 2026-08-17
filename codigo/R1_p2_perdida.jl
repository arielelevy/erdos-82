# (P-2) por COLISIONES: ¿cuánto pierde la cota, y crece con y?
#
# La ruta A dice:  error de (P-2)  <=  |R|^{1/2} (∫_R |Phi|^2)^{1/2}  <=  sqrt(#colisiones),
# con #colisiones = #{(T,T') : d(T) = d(T')} (Parseval, exacta).
# Para que sirva hace falta   sqrt(#colisiones)  <<  termino principal ~ N_y.
#
# LA CUENTA QUE HAY QUE TESTEAR (heuristica de CLT local, hosts sanos):
#   #colisiones / C(m,y)^2  ~  2 (sum_d b_d^2)^y        b_d = C(y-1,d)/2^{y-1}
#   N_y        / C(m,y)     ~  2 sum_{d: yd par} b_d^y
# Las dos son LINEALES en C(m,y), asi que la razon
#   razon = sqrt(#colisiones) / N_y
# NO depende de m — depende solo de y, y crece como y^{(y-2)/4}.
# Si eso es cierto, la ruta A esta muerta estructuralmente: ninguna eleccion de m la salva,
# y la unica salida seria localizar el L^2 fuera de los picos (ganancia acotada por la
# fraccion de masa que vive en los picos, que se mide abajo).
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER (regla del repo)
#
#  (C-1) PODER / dientes. El control degenerado (2cliques) tiene que dar una razon
#        MUCHO peor que los sanos. Si no separa, el instrumento no mide nada.
#  (C-2) CONTROL DE VERDAD. sum_p c_p = C(m,y) exacto, y la prediccion de N_y tiene que
#        reproducir el N_y medido en gnp dentro de 1,5x. Si la verdad no pasa, el
#        criterio esta mal, no el resultado.
#  (C-3) VEREDICTO — MUERE la ruta A si, en los hosts sanos:
#        (a) razon > 1 ya en el mayor y accesible, Y
#        (b) razon CRECE monotona en y (a m fijo), Y
#        (c) razon es esencialmente INDEPENDIENTE de m (mismo y, distinto m: dentro de 20 %)
#        Las tres juntas dicen "la perdida es estructural y crece", no "m es chico".
#  (C-4) VIVE la ruta A si razon <= 1 y no creciente en y. Cualquier otra cosa: INDECISO,
#        y entonces se mide mas antes de decidir.
#  (C-5) SALIDA POR LOCALIZACION: se mide la fraccion de la masa L^2 que vive en los dos
#        picos (0 y 1/2 * 1). La ganancia maxima de localizar es sqrt(1 - frac_pico).
#        Si frac_pico << 1, localizar NO salva la cota.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random

include("R1_llt.jl")

"""histograma exacto de perfiles de grado (ordenados por posicion) sobre y-subconjuntos.
   Devuelve (#colisiones, #colisiones_offdiag, #perfiles, #conjuntos, N_y)."""
function perfiles_exactos(adj, m::Int, y::Int)
    @assert y <= 15 "el empaque usa 4 bits por coordenada"
    h = Dict{UInt64,Int32}()
    idx = zeros(Int, y)
    ncon = 0
    Ny = 0
    function rec(pos::Int, start::Int, mask::UInt64)
        if pos > y
            ncon += 1
            key = UInt64(0)
            d1 = count_ones(adj[idx[1]] & mask)
            const_deg = true
            for i in 1:y
                di = count_ones(adj[idx[i]] & mask)
                di != d1 && (const_deg = false)
                key |= UInt64(di) << (4 * (i - 1))
            end
            const_deg && (Ny += 1)
            h[key] = get(h, key, Int32(0)) + Int32(1)
            return
        end
        # poda: hacen falta y-pos+1 vertices desde start
        for v in start:(m - (y - pos))
            idx[pos] = v
            rec(pos + 1, v + 1, mask | (UInt64(1) << (v - 1)))
        end
    end
    rec(1, 1, UInt64(0))
    col = 0.0
    for c in values(h)
        col += Float64(c)^2
    end
    (col, col - ncon, length(h), ncon, Ny)
end

"""prediccion CLT local: (colisiones/C^2 , N_y/C)."""
function prediccion(y::Int)
    b = [binomial(y - 1, d) / 2.0^(y - 1) for d in 0:(y-1)]
    s2 = sum(x -> x^2, b)
    pcol = 2 * s2^y
    peq = 2 * sum(b[d+1]^y for d in 0:(y-1) if iseven(y * d))
    (pcol, peq)
end

comb(m, y) = Float64(binomial(big(m), big(y)))

"""|Phi(theta)| para un theta dado, por enumeracion (solo casos chicos)."""
function phi_abs2(adj, m::Int, y::Int, th::Vector{Float64})
    re = 0.0; im = 0.0
    idx = zeros(Int, y)
    function rec(pos::Int, start::Int, mask::UInt64)
        if pos > y
            s = 0.0
            for i in 1:y
                s += th[i] * count_ones(adj[idx[i]] & mask)
            end
            a = 2π * s
            re += cos(a); im += sin(a)
            return
        end
        for v in start:(m - (y - pos))
            idx[pos] = v
            rec(pos + 1, v + 1, mask | (UInt64(1) << (v - 1)))
        end
    end
    rec(1, 1, UInt64(0))
    re^2 + im^2
end

"""(C-5) fraccion de la masa L^2 en los dos picos (cajas de semiancho 3/(2 pi sqrt y))."""
function fraccion_pico(adj, m::Int, y::Int, col::Float64, muestras::Int, rng)
    hw = 3.0 / (2π * sqrt(y))
    hw >= 0.5 && return (NaN, NaN)
    med = (2hw)^y                      # medida de UNA caja
    acc = 0.0
    for _ in 1:muestras
        th = [(2rand(rng) - 1) * hw for _ in 1:y]
        acc += phi_abs2(adj, m, y, th)
    end
    masa0 = med * acc / muestras       # pico en 0
    acc2 = 0.0
    for _ in 1:muestras
        th = [0.5 + (2rand(rng) - 1) * hw for _ in 1:y]
        acc2 += phi_abs2(adj, m, y, th)
    end
    masa1 = med * acc2 / muestras      # pico en 1/2 * 1
    (2med, (masa0 + masa1) / col)
end

function tabla()
    println("(P-2) por colisiones: cuanto pierde la cota sqrt(#col) contra el termino principal\n")
    @printf(" %-9s %3s %3s %13s %11s %13s %8s %9s %9s %9s\n",
            "host", "m", "y", "#conjuntos", "#perfiles", "#colisiones",
            "N_y", "razon", "razon_od", "pred")
    for y in (4, 6, 8, 10)
        for nb in ("gnp", "aks", "umbral", "2cliques")
            for m in (20, 24)
                (nb != "gnp" && m == 20) && continue
                adj = host(nb, m, UInt64(hash((nb, m)) | 1))
                (col, colod, nper, ncon, Ny) = perfiles_exactos(adj, m, y)
                (pcol, peq) = prediccion(y)
                C = comb(m, y)
                pred = sqrt(pcol) / peq    # sqrt(C^2 pcol) / (C peq): C se cancela
                raz = Ny == 0 ? NaN : sqrt(col) / Ny
                razod = Ny == 0 ? NaN : sqrt(max(colod, 0.0)) / Ny
                @printf(" %-9s %3d %3d %13.0f %11d %13.0f %8d %9.2f %9.2f %9.2f\n",
                        nb, m, y, Float64(ncon), nper, col, Ny, raz, razod, pred)
                flush(stdout)
            end
        end
    end
    println()
    println("razon    = sqrt(#colisiones) / N_y      <- lo que la ruta A necesita << 1")
    println("razon_od = idem sin la diagonal (T=T')  <- separa el piso de fluctuacion")
    println("pred     = sqrt(pcol)/peq, la prediccion CLT (depende SOLO de y)")
end

function picos()
    println("\n(C-5) fraccion de la masa L^2 que vive en los DOS picos (0 y 1/2*1)\n")
    rng = MersenneTwister(20260817)
    @printf(" %-9s %3s %3s %12s %12s %12s\n", "host", "m", "y", "medida", "frac_pico", "gan_max")
    for (nb, m, y) in (("gnp", 16, 4), ("gnp", 18, 5), ("gnp", 18, 6), ("aks", 18, 6))
        adj = host(nb, m, UInt64(hash((nb, m)) | 1))
        (col, _, _, _, _) = perfiles_exactos(adj, m, y)
        (med, frac) = fraccion_pico(adj, m, y, col, 400, rng)
        @printf(" %-9s %3d %3d %12.2e %12.4f %12.3f\n", nb, m, y, med, frac, sqrt(1 - frac))
        flush(stdout)
    end
    println("\ngan_max = sqrt(1 - frac_pico): el factor MAXIMO que se gana localizando fuera")
    println("de los picos. Si da ~1, localizar no salva nada.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    tabla()
    picos()
end
