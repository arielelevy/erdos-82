# (LOW-W) a j = 4, sobre los grafos que YA estan certificados dentro de la clase.
#
# LA CUENTA que lo hace decisivo. El d minimo que queda en clase resulto d_in ~ 2log2m - 5
# (medido 9, 11, 13 a m = 128, 256, 512), asi que 2^{d_in} ~ m^2/32 y el conteo de codewords
# de peso <= theta a nivel j es ~ 2*C(m,j)/2^{d_in}:
#     j = 3  ->  2*(m^3/6)/(m^2/32)  =  10,7 m     (= los 10,6-10,9 medidos, EXACTO)
#     j = 4  ->  2*(m^4/24)/(m^2/32) =  2,67 m^2   (Theta(m^2), NO O(m polylog))
# Si se confirma, (LOW-W) a j=4 esta REFUTADA por un grafo ya certificado DENTRO de la clase
# (j3_m128_d9: hom = 13 <= 17,5, omega y alpha OPTIMOS por CP-SAT).
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (P-1) VERDAD: gnp tiene que dar 0 a j=4 (pesos ~ m/2 +- O(sqrt m)). Si no, theta esta mal.
#  (P-2) CONSISTENCIA: el j=3 recalculado tiene que reproducir el ya medido (1359 a m=128 d=9,
#        2793 a m=256 d=11). Si no coincide, el lector de archivos o el conteo estan mal.
#  (P-3) VEREDICTO: el conteo a j=4 contra m*log^2 m y contra 2,67 m^2. Si sigue la prediccion
#        m^2 ⟹ (LOW-W) a j=4 es FALSA con certificado, y la familia NO es uniforme en j.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf

function leer(path)
    ls = filter(!isempty, strip.(readlines(path)))
    m = parse(Int, ls[1])
    nw = cld(m, 64)
    A = zeros(UInt64, nw, m)
    for i in 1:m
        fila = ls[1+i]
        for j in 1:m
            fila[j] == '1' && (A[(j-1)÷64+1, i] |= UInt64(1) << ((j-1) % 64))
        end
    end
    (A, m, nw)
end

function conteo_j(A, m, nw, j, θ)
    c = 0
    if j == 3
        @inbounds for a in 1:m-2, b in (a+1):m-1, cc in (b+1):m
            s = 0
            for w in 1:nw
                s += count_ones(A[w,a] ⊻ A[w,b] ⊻ A[w,cc])
            end
            s <= θ && (c += 1)
        end
    elseif j == 4
        @inbounds for a in 1:m-3, b in (a+1):m-2
            for cc in (b+1):m-1
                xab = ntuple(w -> A[w,a] ⊻ A[w,b] ⊻ A[w,cc], nw)
                for dd in (cc+1):m
                    s = 0
                    for w in 1:nw
                        s += count_ones(xab[w] ⊻ A[w,dd])
                    end
                    s <= θ && (c += 1)
                end
            end
        end
    end
    c
end

function main()
    archivos = ARGS
    isempty(archivos) && (archivos = ["j3_m128_d9.txt"])
    @printf("%-22s %5s %4s %10s %10s %12s %12s %10s\n",
            "archivo", "m", "th", "j=3", "j=4", "m*log2^2m", "2,67 m^2", "j4/m")
    for f in archivos
        (A, m, nw) = leer(f)
        y = round(Int, 2.125 * log2(m)); θ = m ÷ y
        c3 = conteo_j(A, m, nw, 3, θ)
        c4 = conteo_j(A, m, nw, 4, θ)
        @printf("%-22s %5d %4d %10d %10d %12d %12.0f %10.1f\n",
                f, m, θ, c3, c4, round(Int, m*log2(m)^2), 2.67*m^2, c4/m)
        flush(stdout)
    end
    println("\n(P-1) gnp debe dar 0  ·  (P-2) el j=3 debe reproducir lo ya medido")
    println("(P-3) si j=4 sigue a 2,67 m^2 ⟹ (LOW-W) a j=4 es FALSA con certificado")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
