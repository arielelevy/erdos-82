# ★★ LA FORMA EXACTA: no es rho^{y-1}, es un KRAWTCHOUK.
#
# Para u,u' fijos y T un (y-1)-conjunto UNIFORME (sin reemplazo), con eps_i = +-1 segun la
# fila i coincida o no en las columnas u,u', y k = d(u,u') el numero de -1:
#
#     E_T[ prod_{i in T} eps_i ]  =  sum_j (-1)^j C(k,j) C(m-k, y-1-j) / C(m, y-1)
#                                 =  K_{y-1}(k; m) / C(m, y-1)
#
# o sea EL POLINOMIO DE KRAWTCHOUK, normalizado. Luego, EXACTAMENTE:
#
#     E_T[g(T)^2] * m  =  (1/m) sum_{u,u'} K_{y-1}(d(u,u'); m) / C(m, y-1)
#
# El rho^{y-1} de la version anterior es el valor CON REEMPLAZO, o sea la asintotica
# principal del Krawtchouk. La diferencia se ve justo donde rho -> 1 (2cliques, razon 1,29
# a m=64), y hay que declararla porque el teorema necesita la direccion de COTA SUPERIOR.
#
# ⚠ Esto conecta la estabilidad de R1 con la maquinaria de Krawtchouk que el repo ya tiene
#   del lado de Sigma^{1/k} — el mismo objeto, otro uso.
#
# Este script verifica las DOS igualdades:
#   (A) la identidad exacta de Krawtchouk contra el promedio directo sobre TODOS los T
#   (B) cuanto se aparta la aproximacion rho^{y-1}, y en que direccion

using Printf, Random
include("R1_codigo.jl")

"""K_t(k; m) / C(m,t), exacto en BigInt."""
function kraw_norm(t::Int, k::Int, m::Int)
    num = big(0)
    for j in 0:t
        (j <= k && (t-j) <= (m-k)) || continue
        num += (-1)^j * binomial(big(k), big(j)) * binomial(big(m-k), big(t-j))
    end
    Float64(num / binomial(big(m), big(t)))
end

"""E_T[g^2]*m EXACTO por la formula de Krawtchouk."""
function formula_kraw(A, m, y)
    t = y - 1
    s = 0.0
    for u in 1:m, v in 1:m
        k = u == v ? 0 : count(A[u, :] .⊻ A[v, :])
        s += kraw_norm(t, k, m)
    end
    s / m
end

"""E_T[g^2]*m con la aproximacion CON REEMPLAZO rho^{y-1}."""
function formula_rho(A, m, y)
    s = 0.0
    for u in 1:m, v in 1:m
        k = u == v ? 0 : count(A[u, :] .⊻ A[v, :])
        s += (1 - 2k/m)^(y-1)
    end
    s / m
end

"""g~(T): el promedio sobre TODAS las m columnas (SIN excluir T). Es el objeto que la
   identidad de Krawtchouk describe exactamente."""
function g_tilde(A, m, T)
    acc = 0
    @inbounds for u in 1:m
        d = 0
        for v in T
            A[v, u] && (d += 1)
        end
        acc += iseven(d) ? 1 : -1
    end
    acc / m
end

"""E_T[g^2]*m y E_T[g~^2]*m EXACTOS por enumeracion de TODOS los (y-1)-subconjuntos."""
function exacto_enum(A, m, y)
    t = y - 1
    T = zeros(Int, t); s2 = 0.0; s2t = 0.0; n = 0
    function rec(pos, start)
        if pos > t
            s2 += g_directo(A, m, T)^2
            s2t += g_tilde(A, m, T)^2
            n += 1
            return
        end
        for v in start:m
            T[pos] = v; rec(pos+1, v+1)
        end
    end
    rec(1, 1)
    ((s2 / n) * m, (s2t / n) * m)
end

function main37()
    println("★★ (A) LA IDENTIDAD DE KRAWTCHOUK — exacta, por enumeracion completa")
    println("   La identidad describe g~ (promedio sobre las m columnas). El g de la cadena")
    println("   excluye T, y la diferencia es la correccion O(t/m) que hay que declarar.\n")
    @printf(" %-10s %4s %2s %13s %13s %11s %13s %11s\n", "host", "m", "y",
            "enum g~", "Krawtchouk", "err (g~)", "enum g", "|g - g~|")
    for nb in ("gnp", "aks", "2cliques", "bipartito", "umbral")
        for (m, y) in ((16, 4), (16, 5), (20, 4), (24, 5))
            A = hostB(nb, m, 99)
            (ex, ext) = exacto_enum(A, m, y)
            kw = formula_kraw(A, m, y)
            @printf(" %-10s %4d %2d %13.6f %13.6f %11.2e %13.6f %11.4f\n", nb, m, y, ext, kw,
                    abs(ext - kw), ex, abs(ex - ext))
            flush(stdout)
        end
    end
    println("\n★★ (B) LA DIRECCION DEL ERROR a m grande (importa para la COTA SUPERIOR)\n")
    @printf(" %-10s %5s %2s %14s %14s %10s\n", "host", "m", "y", "Krawtchouk", "rho^{y-1}", "razon")
    for nb in ("gnp", "aks", "2cliques", "umbral")
        for m in (64, 256), y in (7, 9)
            A = hostB(nb, m, 99)
            kw = formula_kraw(A, m, y); rh = formula_rho(A, m, y)
            @printf(" %-10s %5d %2d %14.4f %14.4f %10.4f\n", nb, m, y, kw, rh, rh / kw)
            flush(stdout)
        end
    end
    println("\nLECTURA: (A) err ~ 0 valida que el objeto EXACTO es el Krawtchouk normalizado.")
    println("(B) si la razon rho/Kraw es < 1 el rho^{y-1} SUBestima, y entonces la cota del")
    println("teorema hay que escribirla con el Krawtchouk (o con su cota clasica), no con rho.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main37()
end
