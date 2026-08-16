# R1 — (LLT) en dimension CONSTANTE, que es el objeto que la cadena realmente pide.
#
# (P1-EQ) no necesita un CLT local en dimension y: necesita EQUIDISTRIBUCION de los
# grados internos de w = O(1) vertices. Eso es lo que mide este script, y es ademas el
# regimen donde la tecnologia de anticoncentracion (Kwan-Sauermann, KSSS sobre grafos
# Ramsey) se aplica de verdad.
#
# Observable, para cada host, w in {1,2,3} y q in {3,4,5}:
#     r_q,w = q^w * max_c P[ (deg_S(v_1),...,deg_S(v_w)) = c  (mod q) ]
# sobre S uniforme de tamano y y w vertices al azar DENTRO de S.
#   r = 1   equidistribucion perfecta (lo que el host puro da: r_3 -> 1, r_5 -> 1)
#   r = 2   la paridad del handshake (r_4 -> 2 EXACTO en el puro: constante conocida)
#   r >> 1  degeneracion de reticulo  <- lo que mataria (LLT)
#
# El control de verdad son los valores EXACTOS ya conocidos del host puro
# (Psiq_resuelto_2026-08-13.md): r_3 -> 1 a seis decimales desde y = 13, r_4 -> 2 exacto.

include("R1_llt.jl")

function equidistribucion(adj::Vector{UInt64}, m::Int, y::Int, w::Int, q::Int,
                          muestras::Int, r::RNG)
    tabla = zeros(Int, q^w)
    idx = zeros(Int, y)
    for _ in 1:muestras
        # S uniforme de tamano y
        for i in 1:y
            while true
                v = 1 + Int(nextu(r) % UInt64(m))
                rep = false
                for j in 1:(i-1)
                    if idx[j] == v
                        rep = true
                        break
                    end
                end
                if !rep
                    idx[i] = v
                    break
                end
            end
        end
        mask = UInt64(0)
        for i in 1:y
            mask |= UInt64(1) << (idx[i] - 1)
        end
        cod = 0
        for i in 1:w                      # los w primeros de S ya son uniformes en S
            d = count_ones(adj[idx[i]] & mask)
            cod = cod * q + (d % q)
        end
        tabla[cod + 1] += 1
    end
    mx = maximum(tabla) / muestras
    chi2 = 0.0
    esp = muestras / q^w
    for t in tabla
        chi2 += (t - esp)^2 / esp
    end
    (q^w * mx, chi2 / (q^w - 1))          # (r_max, chi2 normalizado)
end

function main3()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [32, 64, 128]
    ys = length(ARGS) >= 2 ? parse.(Int, split(ARGS[2], ",")) : [8, 12, 16]
    nombres = length(ARGS) >= 3 ? String.(split(ARGS[3], ",")) :
        ["gnp", "aks", "logi", "spike", "twin", "2cliques", "umbral", "cascada"]
    muestras = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 400_000
    println("R1 — (LLT) en dimension CONSTANTE (el objeto de (P1-EQ))")
    println("m=$ms  y=$ys  hosts=$nombres  muestras=$muestras")
    println("r = q^w * max_c P[grados = c mod q].  puro: r_3->1, r_4->2 (handshake), r_5->1")
    println("MATA si r_3 o r_5 crecen con y en un host C-Ramsey (degeneracion de reticulo)\n")
    r = RNG(UInt64(20260816))
    for m in ms
        println("=== m = $m ===")
        print(rpad("host", 10), rpad("y", 4))
        for w in (1, 2), q in (3, 4, 5)
            print(rpad("r$(q)w$(w)", 9))
        end
        println()
        for y in ys
            y >= m - 2 && continue
            for nb in nombres
                adj = host(nb, m, UInt64(hash((nb, m, 1)) | 1))
                print(rpad(nb, 10), rpad(y, 4))
                for w in (1, 2), q in (3, 4, 5)
                    (rmax, chi2) = equidistribucion(adj, m, y, w, q, muestras, r)
                    print(rpad(round(rmax, digits = 3), 9))
                end
                println()
            end
            println()
            flush(stdout)
        end
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main3()
end
