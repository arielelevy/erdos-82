# cuantificadores.jl — FRENTE A, factory 2026-11-11.
# Chequeo en aritmetica racional exacta de las desigualdades de constantes del informe §3-§4.
# No es una prueba (las desigualdades se prueban a mano en el informe); es el control de que
# las constantes escritas son las que salen de la cuenta, y de que las alteradas fallan.
#
# Notacion: C > 0 constante de ¬#82 (F(G_j) <= C log n_j), L parametro de clase, r >= 1 entero.
#  (orig)  r = floor(L/4C), cota eps < 2/r            => L*eps < 16C   para todo L >= 4C
#  (fina)  r = floor(L/2C), cota eps < 1/r  (r >= 2)  => L*eps <  3C   para todo L >= 4C, y -> 2C
#  pertenencia a la clase: F(H) <= 4rC log n <= L log(4rn)   (orig);  F(H) = 2rC log n <= L log(4rn) (fina, r>=2)

function main()
    fallas = 0; casos = 0
    ctrl16 = 0; ctrl3 = 0
    supO = 0 // 1; supF = 0 // 1
    for Cn in 1:40, Cd in 1:7, Ln in 1:4000
        C = Cn // Cd; L = Ln // 3
        if L >= 4C
            casos += 1
            r = floor(Int, L / (4C))
            (r >= 1 && 4r * C <= L) || (fallas += 1)                 # H_j en la clase L
            x = L * (2 // r) / C                                     # L*eps/C en el borde, original
            x <= 16 || (fallas += 1)
            x <= 12 || (ctrl16 += 1)                                 # control: 12C en vez de 16C debe fallar
            supO = max(supO, x)
            r2 = floor(Int, L / (2C))
            (r2 >= 2 && 2r2 * C <= L) || (fallas += 1)
            y = L * (1 // r2) / C
            y <= 3 || (fallas += 1)
            y <= 5 // 2 || (ctrl3 += 1)                              # control: 5C/2 en vez de 3C debe fallar
            supF = max(supF, y)
        end
    end
    println("casos=$casos fallas=$fallas")
    println("sup L*eps/C original (cota 16, abierta) = $supO = $(Float64(supO))")
    println("sup L*eps/C afinada  (cota 3, abierta)  = $supF = $(Float64(supF))")
    println("CTRL 12C (debe fallar): $ctrl16 casos ; CTRL 5C/2 (debe fallar): $ctrl3 casos")
    # limites: L -> infinito
    for Lbig in (10^3, 10^5, 10^7)
        C = 7 // 3; L = Lbig // 1
        println("L=$Lbig: orig L*2/floor(L/4C) /C = $(Float64(L*(2//floor(Int,L/(4C)))/C)) (->8) ; fina L/floor(L/2C)/C = $(Float64(L*(1//floor(Int,L/(2C)))/C)) (->2)")
    end
end
main()
