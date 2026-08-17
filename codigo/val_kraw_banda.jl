# LA COTA EN SU FORMA CORRECTA: el MODULO MAXIMO del Krawtchouk en la banda central.
#
# El chequeo puntual anterior refuto la cota MULTIPLICATIVA |Kraw| <= |rho|^t, y refuto
# bien: falla siempre en k ~ m/2, donde rho -> 0 mas rapido que el Krawtchouk. Pero ahi los
# dos son ~1e-6 en valor ABSOLUTO. El criterio estaba mal, no el teorema.
#
# Lo que el teorema necesita es una cota ABSOLUTA sobre la banda que (H1) permite:
#
#     M_t(eps, m) = max{ |K_t(k;m)/C(m,t)|  :  |1 - 2k/m| <= 1-eps }
#
# y la conclusion  E[g~^2]*m <= 1 + m * M_t(eps,m)  es util sii  m * M_t <= 1.
#
# Estructura esperada:  M_t ~ max( (1-eps)^t ,  c_t * m^{-t/2} )
#   - el primer termino es el borde de la banda (casi-gemelos permitidos)
#   - el segundo es el centro k = m/2 (donde el Krawtchouk tiene su propio piso)
# Los dos bajan con t, asi que hay un t umbral y ESO es lo que hay que reportar.

using Printf

function kraw_norm(t::Int, k::Int, m::Int)
    num = big(0)
    for j in 0:t
        (j <= k && (t-j) <= (m-k)) || continue
        num += (-1)^j * binomial(big(k), big(j)) * binomial(big(m-k), big(t-j))
    end
    Float64(num / binomial(big(m), big(t)))
end

"""M_t(eps,m) y donde se alcanza."""
function banda(t, eps, m)
    peor = 0.0; pk = -1
    for k in 0:m
        abs(1 - 2k/m) <= 1 - eps || continue
        v = abs(kraw_norm(t, k, m))
        v > peor && (peor = v; pk = k)
    end
    (peor, pk)
end

function main39()
    println("M_t(eps,m) = max |Kraw normalizado| sobre la banda |rho| <= 1-eps")
    println("El teorema sirve cuando  m * M_t <= 1  (columna 'm*M').\n")
    for eps in (0.5, 0.25, 0.1)
        @printf("=== eps = %.2f  (o sea |rho| <= %.2f: gap de gemelos Y anti-gemelos) ===\n",
                eps, 1-eps)
        @printf(" %6s %4s %14s %8s %10s %12s %10s\n",
                "m", "t", "M_t", "en k", "m * M_t", "t umbral*", "util?")
        for m in (64, 128, 256, 512, 1024)
            tumbral = ceil(Int, log(m) / eps)
            for t in (4, 6, 8, 10, 12, 16, 20)
                t >= m ÷ 2 && continue
                (M, k) = banda(t, eps, m)
                mM = m * M
                @printf(" %6d %4d %14.4e %8d %10.4f %12d %10s\n", m, t, M, k, mM, tumbral,
                        mM <= 1 ? "SI ✓" : "no")
                flush(stdout)
            end
            println()
        end
    end
    println("* t umbral = ceil(log m / eps) es lo que predice el termino (1-eps)^t solo.")
    println("LECTURA: donde 'm*M <= 1', el sesgo de capa esta PROBADO en el piso para todo")
    println("grafo con gap bilateral eps, SIN medir nada mas. Y la comparacion con 't umbral'")
    println("dice si el centro del Krawtchouk pide mas capa que el borde de la banda.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main39()
end
