# (P-2): la COTA contra el OBJETO. ¿falla el grafo o falla Cauchy-Schwarz?
#
# Con theta UNIFORME en [0,1)^y se tiene EXACTAMENTE
#     E_theta[|Phi|^2] = #colisiones      (Parseval)
# asi que un MC uniforme se AUTO-CALIBRA: lo que le falte al MC para llegar al conteo
# exacto de colisiones es la masa que vive en picos de medida ~0. No hace falta elegir
# ninguna caja alrededor de los picos (el (C-5) con caja de 3/(2 pi sqrt y) subestimaba:
# esa caja captura solo ~1,7 sigma por coordenada, o sea ~0,6 de la masa del pico a y=6).
#
# Se miden TRES numeros contra el termino principal N_y:
#   razon_CS    = sqrt(#colisiones) / N_y      <- LA COTA de la ruta A (exacta, global)
#   razon_L2gen = sqrt(E_MC[|Phi|^2]) / N_y    <- la misma cota, ya LOCALIZADA fuera de picos
#   razon_L1gen = E_MC[|Phi|] / N_y            <- EL OBJETO: el error generico de verdad
#
# ⚠ razon_L1gen es una COTA INFERIOR del error generico (el MC no ve los picos angostos),
# asi que NO certifica que (P-2) valga. Sirve para lo contrario: si el objeto es chico y la
# cota es grande, la que falla es la cota.
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (D-1) CONTROL DE CONSISTENCIA: E_MC[|Phi|^2] <= #colisiones (salvo error de MC). Si lo
#        excede por mas de 20 % el medidor esta roto y no se lee nada.
#  (D-2) VEREDICTO: si al crecer m con y FIJO, razon_L1gen BAJA (y cruza 1) mientras
#        razon_CS se queda PLANA, entonces la que falla es la COTA, no el grafo, y la ruta A
#        esta muerta como esta escrita — ninguna m la salva.
#  (D-3) SI razon_L1gen >= razon_CS: el analisis de arriba esta mal y hay que rehacerlo.
#  (D-4) GANANCIA POR LOCALIZAR = razon_L2gen / razon_CS. Si es ~1, localizar el L^2 fuera
#        de los picos no compra nada; si es << 1, la ruta A revive en forma localizada.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random

include("R1_p2_perdida.jl")     # trae R1_llt.jl, perfiles_exactos, prediccion

"""|Phi(theta)| y |Phi|^2 para muchos theta, en UNA pasada por los y-subconjuntos."""
function phi_muestras(adj, m::Int, y::Int, ths::Vector{Vector{Float64}})
    ns = length(ths)
    re = zeros(Float64, ns); im = zeros(Float64, ns)
    idx = zeros(Int, y)
    d = zeros(Int, y)
    function rec(pos::Int, start::Int, mask::UInt64)
        if pos > y
            for i in 1:y
                d[i] = count_ones(adj[idx[i]] & mask)
            end
            @inbounds for s in 1:ns
                th = ths[s]
                acc = 0.0
                for i in 1:y
                    acc += th[i] * d[i]
                end
                a = 2π * acc
                re[s] += cos(a); im[s] += sin(a)
            end
            return
        end
        for v in start:(m - (y - pos))
            idx[pos] = v
            rec(pos + 1, v + 1, mask | (UInt64(1) << (v - 1)))
        end
    end
    rec(1, 1, UInt64(0))
    [sqrt(re[s]^2 + im[s]^2) for s in 1:ns]
end

function barrido()
    println("(P-2): la COTA (colisiones) contra el OBJETO (error generico medido)\n")
    rng = MersenneTwister(20260817)
    @printf(" %-6s %3s %3s %10s %8s %13s %9s %11s %11s %8s %8s\n",
            "host", "m", "y", "#conj", "N_y", "#colisiones",
            "razon_CS", "razon_L2gen", "razon_L1gen", "fracpico", "gan_loc")
    for y in (4, 6)
        for nb in ("gnp", "aks")
            for m in (20, 24, 28, 30)
                y == 4 && m == 30 && continue
                adj = host(nb, m, UInt64(hash((nb, m)) | 1))
                (col, _, _, ncon, Ny) = perfiles_exactos(adj, m, y)
                ns = 400
                ths = [[rand(rng) for _ in 1:y] for _ in 1:ns]
                a = phi_muestras(adj, m, y, ths)
                l1 = sum(a) / ns
                l2 = sum(x -> x^2, a) / ns
                rCS = sqrt(col) / Ny
                rL2 = sqrt(l2) / Ny
                rL1 = l1 / Ny
                @printf(" %-6s %3d %3d %10d %8d %13.0f %9.2f %11.2f %11.2f %8.3f %8.3f\n",
                        nb, m, y, ncon, Ny, col, rCS, rL2, rL1, 1 - l2 / col, rL2 / rCS)
                flush(stdout)
            end
        end
    end
    println("\nrazon_CS = cota de la ruta A (exacta) · razon_L1gen = error generico medido")
    println("gan_loc  = lo maximo que se gana localizando el L^2 fuera de los picos")
end

if abspath(PROGRAM_FILE) == @__FILE__
    barrido()
end
