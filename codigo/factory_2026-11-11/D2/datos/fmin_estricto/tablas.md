# D2 -- tablas del recocido (generado por D2_tabla.jl)

Presupuesto por corrida (pasos): n=12: 99000, n=16: 180000, n=24: 414000. Topes de F: n=12: 5, n=16: 5, n=24: 7.

## Clase H: minimo de h hallado con F <= tope, por n y estrato de spread

| n | estrato | spread del minimo | h min | retencion | (ret-1/2)*n | F | F^{<=1} | F^{<=1}/F | primo | mindist | omega/alpha | CP-SAT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | A: s=2-3 | — | no hallado | | | | | | | | | |
| 12 | B: s=4-7 | 4,5,6,7 | 8 | 0.667 | 2.0 | 4 | 7 | 1.75 | si | 2 | 4/4 | h=8, F=4, F1=7 |
| 12 | C: s>=8 | 8,9 | 9 | 0.75 | 3.0 | 4 | 8 | 2.0 | si | 1 | 4/4 | h=9, F=4, F1=8 |
| 12 | Q: s>=n/4 | 4,5,6,7 | 8 | 0.667 | 2.0 | 4 | 7 | 1.75 | si | 2 | 4/4 | h=8, F=4, F1=7 |
| 16 | A: s=2-3 | — | no hallado | | | | | | | | | |
| 16 | B: s=4-7 | 5 | 10 | 0.625 | 2.0 | 4 | 8 | 2.0 | si | 1 | 4/4 | h=10, F=4, F1=8 |
| 16 | C: s>=8 | — | no hallado | | | | | | | | | |
| 16 | Q: s>=n/4 | 5 | 10 | 0.625 | 2.0 | 4 | 8 | 2.0 | si | 1 | 4/4 | h=10, F=4, F1=8 |
| 24 | A: s=2-3 | — | no hallado | | | | | | | | | |
| 24 | B: s=4-7 | — | no hallado | | | | | | | | | |
| 24 | C: s>=8 | 9,10,11 | 15 | 0.625 | 3.0 | 6 | 10 | 1.67 | si | 4 | 6/6 | h=15, F=6, F1=10 |
| 24 | Q: s>=n/4 | 9,10,11 | 15 | 0.625 | 3.0 | 6 | 10 | 1.67 | si | 4 | 6/6 | h=15, F=6, F1=10 |

### Clase H: minimo de h hallado con F <= tope, por spread exacto

| n | spread | D | h min | ret | (ret-1/2)*n | nopt | F | F^{<=1} | primo | mindist | omega/alpha | m | CP-SAT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 4 | 2 | 8 | 0.667 | 2.0 | 14 | 4 | 7 | si | 2 | 4/4 | 32 | h=8, F=4, F1=7 |
| 12 | 5 | 2 | 8 | 0.667 | 2.0 | 9 | 4 | 7 | si | 1 | 4/4 | 32 | h=8, F=4, F1=7 |
| 12 | 6 | 3 | 8 | 0.667 | 2.0 | 68 | 4 | 8 | si | 1 | 4/4 | 33 | h=8, F=4, F1=8 |
| 12 | 7 | 3 | 8 | 0.667 | 2.0 | 51 | 4 | 8 | si | 1 | 4/4 | 33 | h=8, F=4, F1=8 |
| 12 | 8 | 4 | 9 | 0.75 | 3.0 | 28 | 4 | 8 | si | 1 | 4/4 | 34 | h=9, F=4, F1=8 |
| 12 | 9 | 4 | 9 | 0.75 | 3.0 | 28 | 4 | 8 | si | 1 | 4/4 | 33 | h=9, F=4, F1=8 |
| 16 | 5 | 2 | 10 | 0.625 | 2.0 | 7 | 4 | 8 | si | 1 | 4/4 | 59 | h=10, F=4, F1=8 |
| 16 | 6 | 3 | 11 | 0.688 | 3.0 | 25 | 4 | 8 | si | 2 | 4/4 | 58 | h=11, F=4, F1=8 |
| 16 | 7 | 3 | 12 | 0.75 | 4.0 | 1 | 4 | 8 | si | 1 | 4/4 | 60 | h=12, F=4, F1=8 |
| 24 | 9 | 4 | 15 | 0.625 | 3.0 | 201 | 6 | 10 | si | 4 | 6/6 | 145 | h=15, F=6, F1=10 |
| 24 | 10 | 5 | 15 | 0.625 | 3.0 | 86 | 6 | 11 | si | 4 | 6/6 | 142 | h=15, F=6, F1=11 |
| 24 | 11 | 5 | 15 | 0.625 | 3.0 | 230 | 6 | 12 | si | 4 | 6/6 | 143 | h=15, F=6, F1=12 |
| 24 | 12 | 6 | 16 | 0.667 | 4.0 | 138 | 6 | 11 | si | 3 | 6/6 | 137 | h=16, F=6, F1=11 |
| 24 | 13 | 6 | 16 | 0.667 | 4.0 | 98 | 6 | 11 | si | 5 | 6/6 | 134 | h=16, F=6, F1=11 |
| 24 | 14 | 7 | 17 | 0.708 | 5.0 | 240 | 6 | 12 | si | 3 | 6/6 | 142 | h=17, F=6, F1=12 |
| 24 | 15 | 7 | 17 | 0.708 | 5.0 | 246 | 6 | 11 | si | 3 | 6/6 | 132 | h=17, F=6, F1=11 |
| 24 | 16 | 8 | 18 | 0.75 | 6.0 | 151 | 6 | 11 | si | 4 | 6/6 | 133 | h=18, F=6, F1=11 |
| 24 | 17 | 8 | 19 | 0.792 | 7.0 | 15 | 6 | 10 | si | 4 | 6/6 | 134 | h=19, F=6, F1=10 |

### Clase H: minimo de h hallado con F <= tope: h final de cada corrida, por estrato pedido (min / mediana / max sobre semillas)

| n | estrato pedido | corridas | h final min | mediana | max | sin arranque |
|---|---|---|---|---|---|---|
| 12 | A | 0 | — | — | — | 0 |
| 12 | B | 6 | 8 | 8 | 8 | 0 |
| 12 | C | 6 | 9 | 9 | 9 | 0 |
| 12 | Q | 6 | 8 | 8 | 8 | 0 |
| 12 | Z | 0 | — | — | — | 0 |
| 16 | A | 0 | — | — | — | 0 |
| 16 | B | 3 | 10 | 10 | 10 | 3 |
| 16 | C | 0 | — | — | — | 6 |
| 16 | Q | 2 | 11 | 11 | 12 | 4 |
| 16 | Z | 0 | — | — | — | 0 |
| 24 | A | 0 | — | — | — | 0 |
| 24 | B | 0 | — | — | — | 6 |
| 24 | C | 6 | 15 | 15 | 15 | 0 |
| 24 | Q | 6 | 15 | 15 | 15 | 0 |
| 24 | Z | 0 | — | — | — | 0 |

## Clase C (control de poder): minimo de h hallado SIN restriccion de F, por n y estrato de spread

| n | estrato | spread del minimo | h min | retencion | (ret-1/2)*n | F | F^{<=1} | F^{<=1}/F | primo | mindist | omega/alpha | CP-SAT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | A: s=2-3 | — | no hallado | | | | | | | | | |
| 12 | B: s=4-7 | — | no hallado | | | | | | | | | |
| 12 | C: s>=8 | — | no hallado | | | | | | | | | |
| 12 | Q: s>=n/4 | — | no hallado | | | | | | | | | |
| 16 | A: s=2-3 | — | no hallado | | | | | | | | | |
| 16 | B: s=4-7 | — | no hallado | | | | | | | | | |
| 16 | C: s>=8 | — | no hallado | | | | | | | | | |
| 16 | Q: s>=n/4 | — | no hallado | | | | | | | | | |
| 24 | A: s=2-3 | — | no hallado | | | | | | | | | |
| 24 | B: s=4-7 | — | no hallado | | | | | | | | | |
| 24 | C: s>=8 | — | no hallado | | | | | | | | | |
| 24 | Q: s>=n/4 | — | no hallado | | | | | | | | | |

### Clase C (control de poder): minimo de h hallado SIN restriccion de F, por spread exacto

| n | spread | D | h min | ret | (ret-1/2)*n | nopt | F | F^{<=1} | primo | mindist | omega/alpha | m | CP-SAT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

### Clase C (control de poder): minimo de h hallado SIN restriccion de F: h final de cada corrida, por estrato pedido (min / mediana / max sobre semillas)

| n | estrato pedido | corridas | h final min | mediana | max | sin arranque |
|---|---|---|---|---|---|---|
| 12 | A | 0 | — | — | — | 0 |
| 12 | B | 0 | — | — | — | 0 |
| 12 | C | 0 | — | — | — | 0 |
| 12 | Q | 0 | — | — | — | 0 |
| 12 | Z | 0 | — | — | — | 0 |
| 16 | A | 0 | — | — | — | 0 |
| 16 | B | 0 | — | — | — | 0 |
| 16 | C | 0 | — | — | — | 0 |
| 16 | Q | 0 | — | — | — | 0 |
| 16 | Z | 0 | — | — | — | 0 |
| 24 | A | 0 | — | — | — | 0 |
| 24 | B | 0 | — | — | — | 0 |
| 24 | C | 0 | — | — | — | 0 |
| 24 | Q | 0 | — | — | — | 0 |
| 24 | Z | 0 | — | — | — | 0 |

## Solo-F: F minimo hallado (estrato '-' = sin restriccion de spread = control de poder)

| n | estrato | corridas | F min hallado | #corridas que lo alcanzan | spread de esos | F^{<=1} de esos | F^{<=1}/F |
|---|---|---|---|---|---|---|---|

