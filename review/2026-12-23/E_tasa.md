# E · ¿Qué tasa da la prueba?

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PARCIAL.** La cuenta es heurística, a mano y sin gate. No
se afirma ninguna tasa como teorema.

> **Reemplazado en la tasa por `L_tasa_umbrales.md`** (23/12): la «lectura tentativa» de abajo, con tres logaritmos,
> no se sostuvo. La candidata tiene siete y tampoco está decidida (`GATE_L.md`). Esto queda como registro.

## Lo que está probado
El enunciado es sólo cualitativo: `∀ C ∃ N(C)`. `N(C)` sale de muchos «para todo `n` suficientemente grande»
encadenados, sin cota escrita. **De la prueba, tal como está, no se lee ninguna función explícita.**

## Dónde se pierde, siguiendo las constantes en `C`
Escribo `L = log n`.

| Paso | Dependencia | Exige |
|---|---|---|
| Reservorio (Part001) | `σ ~ 1/(C log C)`, `ρ ~ 1/(C² log C)`, `log N ≥ 64/ρ` | `C ≤ L^{1/2−o(1)}` |
| Escalas de paquetes (Part033) | radio `C^{1+o(1)}`, escala inicial `C^{O(1)}` | primos `q ≤ Q = C^{1+o(1)}` |
| PFR por primo | constante `64q³`; `eps(C) = 1/(10⁴(C+1))` (Part005) da exponente `α ~ q^{−3}` | escala `d_q ≤ exp(C^{3+o(1)})` |
| Divisor común de todas las escalas | `H ⊇ ∏(2d_q)!` | `H ~ exp exp(C^{3+o(1)})` |
| Uso de `H` | `H ≤ L^ε` | **`C ≤ (log log log n)^{1/3−o(1)}`** |
| Extracción de bloques (Part008/014) | `ξ = 2^{−poly(C)}` y `log log n ≥ 1/ξ^{O(1)}` | `C ≤ (log log log n)^c` |

**Cuello de botella:** no es Fourier ni PFR por sí solos. Es el factorial de escalas que ya son exponenciales, más
el umbral en `log log n`.

## Lectura tentativa
Si todos los umbrales restantes fueran a lo sumo de ese orden, saldría
`F(n) ≥ log n · (log log log n)^c` para algún `c > 0`. **No está verificado.** Faltan auditar, entre otros:
- `Post.parameters` (Part014), que encadena cinco elecciones existenciales;
- `affine_tiles`, `nonbinary_test` y el tipo binario;
- los umbrales de `ScaleCB.choose` y `Tilt.eventually_sampling`.

No vi un paso que impida en principio una cota efectiva. La compacidad aparece sólo dentro de PFR, y ahí la constante
final es explícita.

## Qué mejoraría primero
1. Cambiar el producto de factoriales por un mínimo común múltiplo. Es una idea sin probar; ahorraría a lo sumo un
   logaritmo iterado en ese renglón.
2. Hacer cuantitativo el umbral de `ξ`.

Ninguna de las dos acerca la cota a una potencia de `n`.
