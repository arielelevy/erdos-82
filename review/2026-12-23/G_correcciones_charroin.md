# G · Las cuatro correcciones en el borrador de Charroin

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: las cuatro PROBADAS en su alcance local, con gate de un
agente (`GATE_coordinadora.md`): pasa, en ese alcance.** No se envió nada. Esto no avala el borrador entero.

Fuente: su repo público, commit `db5beb6` (16/12, sobre `7849104`). Sólo cambian `paper.pdf` y `paper/main.tex`
(sha256 `72f337fa…`).

| Punto | Qué hace ahora | Dictamen |
|---|---|---|
| **Prop. 3.5** | Uniformidad sólo en `v ∈ [v₀(1−o(1)), v_max]`, con `v_max ≥ 16/63` fijo; usa `1/3` | Correcta. Sin techo era falsa: con `δ = 1/160` el cociente pasa de 1,04 en `v = 1/3` a 477 en `v = 50` |
| **P. 22, `p_B = 1/2`** | Agrega error aditivo `O((Lw+\|Δ\|/y)/y)·ṽ` a la derivada de la varianza | Correcta. En `p̄ = 1/2` el término principal se anula y el error relativo no servía |
| **P. 13, Lema 3.1(a)** | Saca 0,70/0,74; usa `λ_min(M) ≥ λ_min(A)/λ_max(D₂) ≥ (2/5)(v_min/v_max)` | Correcta. Vale también en `κ = 2` |
| **P. 3, rango de `y₀`** | `y₀(p₀) = ⌈3 + 2/(3p₀(2−p₀))⌉`, con prueba | Correcta para la **absorción final** |

## Verificación propia (`controles.py`)
- `y₀(p₀)` alcanza para `p₀ = 0,001, …, 0,499`, con 60 valores de `y` cada uno.
- Los umbrales nítidos son 29, 6, 5 y 4 en `p₀ = 0,01; 0,10; 0,15; 0,25`, como dice el texto.
- `(1/4)/(1−1/64) = 16/63 < 1/3`, exacto.
- El piso `(2/5)(v_min/v_max)` se cumple en matrices de dos copias con `y = 8, 16, 24, 32` y varianzas al azar en `{0,05; 0,25}`.

El control del piso es numérico; la prueba es la del texto: `A ≥ ½v_min y` y `D₂ ≤ (5/4)v_max y`, y el cociente es `2/5`.

## Cosas menores que quedan en el texto
1. Cita «Remark 4.10» de la v2 dos veces en el PDF; el pasaje es la Observación 4.4.
2. `y₀` no es un rango de validez de la LLT, que sigue siendo asintótica. La frase «already holds for all
   `y ≥ y₀(p₀)`» se refiere a la absorción y conviene separarla.
3. La introducción sigue diciendo que `C(p₀)` es «asymptotically `1.05/(2v₀)`» junto a `4/(p₀(2−p₀))`; no lo revisé.

No verifiqué que el PDF coincida con el `.tex` punto por punto.
