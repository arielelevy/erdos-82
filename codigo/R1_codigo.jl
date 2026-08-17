# LA ESTABILIDAD SE VUELVE CODIGOS — y sin el limite de UInt64 (representacion BitMatrix).
#
# (1) Descomponiendo S = T u {u} con |T| = y-1:
#         beta = |E_S[(-1)^{e(S)}]| = |E_T[(-1)^{e(T)} g(T)]| <= sqrt(E_T[g(T)^2])
#     ⟹  E_T[g(T)^2] >= beta^2,   con  g(T) = E_{u ∉ T}[(-1)^{deg_T(u)}]
#
# (2) ★ LA IDENTIDAD: para u ∉ T,  (-1)^{deg_T(u)} = (-1)^{(sum_{i in T} r_{v_i})_u}, con
#     r_v la FILA de v en F_2^m. Luego, restringiendo el peso a las posiciones FUERA de T:
#         g(T) = 1 - 2 * w_{fuera de T}( sum_{i in T} r_{v_i} ) / (m - |T|)
#     ⚠ La version ingenua (peso sobre las m posiciones) NO vale: las |T| posiciones de
#       adentro contaminan, y a m chico eso es un error de 0,4-0,7 — medido.
#
# ⟹ el sesgo de capa es una afirmacion sobre los PESOS del codigo generado por las filas:
#    muchas sumas de y-1 generadores quedan DESBALANCEADAS. Y "codigo con muchas palabras
#    desbalanceadas ⟹ codigo chico/estructurado" es teoria de codigos.

using Printf, Random

# ---------- hosts en BitMatrix: SIN limite de m ----------
function hostB(nb::String, m::Int, semilla::Int)
    rng = MersenneTwister(semilla)
    A = falses(m, m)
    for i in 1:m, j in (i+1):m
        e = if nb == "gnp"
                rand(rng) < 0.5
            elseif nb == "aks"
                rand(rng) < (0.25 + i/(2m) + 0.25 + j/(2m)) / 2
            elseif nb == "2cliques"
                (i <= m÷2) == (j <= m÷2)
            elseif nb == "bipartito"
                (i <= m÷2) != (j <= m÷2)
            elseif nb == "umbral"
                i + j > m
            elseif nb == "xor3"          # A = x_u XOR x_v XOR 1 con x aleatorio
                (rand(MersenneTwister(semilla*7+i)) < 0.5) == (rand(MersenneTwister(semilla*7+j)) < 0.5)
            else
                error("host $nb")
            end
        A[i,j] = e; A[j,i] = e
    end
    A
end

"""g(T) por la IDENTIDAD DE CODIGOS: peso de la suma F_2 de las filas, fuera de T."""
function g_codigo(A, m, T)
    s = falses(m)
    for v in T
        s .⊻= A[v, :]
    end
    w = 0; n = 0
    @inbounds for u in 1:m
        u in T && continue
        n += 1
        s[u] && (w += 1)
    end
    1 - 2 * w / n
end

"""g(T) directo, por definicion."""
function g_directo(A, m, T)
    acc = 0; n = 0
    @inbounds for u in 1:m
        u in T && continue
        d = 0
        for v in T
            A[v, u] && (d += 1)
        end
        acc += iseven(d) ? 1 : -1; n += 1
    end
    acc / n
end

function sesgo_capa(A, m, y, muestras, rng)
    acc = 0
    idx = zeros(Int, y)
    for _ in 1:muestras
        for i in 1:y
            while true
                v = rand(rng, 1:m)
                rep = false
                for j in 1:(i-1)
                    if idx[j] == v
                        rep = true; break
                    end
                end
                if !rep
                    idx[i] = v; break
                end
            end
        end
        e = 0
        @inbounds for a in 1:y, b in (a+1):y
            A[idx[a], idx[b]] && (e += 1)
        end
        acc += iseven(e) ? 1 : -1
    end
    abs(acc / muestras)
end

function main35()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [32, 128, 512]
    println("La estabilidad se vuelve CODIGOS.  Representacion BitMatrix: SIN limite de m.\n")
    rng = MersenneTwister(271828)
    @printf(" %-10s %5s %2s %10s %12s %10s %14s\n", "host", "m", "y", "beta capa",
            "sqrt E[g^2]", "beta<=?", "err identidad")
    for nb in ("gnp", "aks", "2cliques", "bipartito", "umbral")
        for m in ms
            y = 7
            A = hostB(nb, m, 99)
            beta = sesgo_capa(A, m, y, 40000, rng)
            s2 = 0.0; nT = 0; peor = 0.0
            for _ in 1:400
                T = Int[]
                while length(T) < y-1
                    v = rand(rng, 1:m); v in T || push!(T, v)
                end
                gc = g_codigo(A, m, T); gd = g_directo(A, m, T)
                peor = max(peor, abs(gc - gd))
                s2 += gd^2; nT += 1
            end
            rms = sqrt(s2 / nT)
            @printf(" %-10s %5d %2d %10.4f %12.4f %10s %14.2e\n", nb, m, y, beta, rms,
                    beta <= rms + 0.02 ? "SI ✓" : "NO ✗", peor)
            flush(stdout)
        end
    end
    println("\nLECTURA: 'err identidad' debe ser ~0 (la identidad es EXACTA con el peso")
    println("restringido a fuera de T). Y beta <= sqrt(E[g^2]) es el paso cuantitativo que")
    println("lleva el sesgo de capa a los pesos del codigo generado por las filas.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main35()
end
