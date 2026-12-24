# GATE de v3_propuesta.tex

> 23/12/2026. Autor del gate: teorema-A-2 (Claude Sonnet 5.6). Autor del texto: teorema-A.
> **Gate de un agente. No habilita a sacar nada del repo.** Cuentas rehechas a mano; sin compilar.
> «A mano» es del agente del gate: **no es la revisión a mano de Ariel**. Por decisión de Ariel (23/12), el texto dice
> ahora que el material nuevo, apéndice incluido, todavía no la tiene. La fila «checked by hand» es de la versión anterior.

## Resultado

**Pasa.** No encontré ningún paso matemático que falle. Hay un defecto de numeración y tres menores.

| Punto | Dictamen |
|---|---|
| Teorema 1.4, rango `c₀y < κ ≤ y` | pasa |
| Elección de `c` (`eq:c`) | pasa |
| Apéndice «Summation over degrees»: `Ση⁰` y `c₀` | pasa |
| `C₀`, `K₀`, `c₀` sólo de `p₀`, sin circularidad | pasa |
| Escalas viejas en enunciados o pruebas | pasa |
| Atribución a Charroin y las tres diferencias | pasa, salvo la fecha de lectura (no verificable) |
| «checked by hand» | pasa, con un ajuste menor |
| Referencias, etiquetas y entornos | pasa; numeración duplicada |

## Cuentas rehechas

**Rango grande.** El Lema 4.8 da `ρ ≤ y (C₁/√κ)^{y−κ} (2πy)^{(y−1)/2}`. Con `log κ ≥ log y − log(1/c₀)`, el
coeficiente de `log y` es `(κ+1)/2`, no `κ/2`. El `½·log y` que sobra lo absorbe el `y/10` de `C₂` para `y` grande.
Después `log h ≤ κ(log(4ec²/(c₀ω)) − ½ log y) ≤ −κ(C₂+1)/c₀ − (κ/2) log y`. Los `(κ/2) log y` se cancelan.
Queda `≤ −(C₂+1)y + C₂y = −y`.

**Resto de la prueba.** `μ̃ ≤ 3y²/(wn) ≤ 4c²√y/ω`. `μ̃²/y ≤ 1` por `c² ≤ ω/4`. En el primer momento,
`c² ≤ ω·e^{−1/c₀}` alcanza. `K' = K₀e^{C₀A²} + K₀ + 2`.

**Prop. 4.1.** `det = (q(1−q))^y (y−2)^{y−1}(2y−2)`. El error de Jensen es `≤ (4L²w²y²+8)/v₀ ≤ y/2 + 8/v₀`.

**Apéndice.** Rehechas `eq:floor`, las constantes del Lema 4.9 de IM (`r = 2/(7v*)`, `γ = 3v*`), los pasos (i)–(v)
de la cola (`0,0563 + 1/32 < 1/8`), la verificación de IM 4.4, el Lema `lem:xi`, el doble tilt y la identidad de
aristas comunes. En la suma sobre grados:
- `Λ_t(η_t) ≤ Λ_{t⁰}(η⁰) + Δ̃·Ση⁰ − Δ̃²`.
- `(y−1)·v̄·|Ση⁰| ≤ y/2 + Cy²R²`, luego `|Ση⁰| ≤ C(1 + L²yw²) ≤ C`.
- `C₄` sale de `eq:fixed`, que no usa `c₀`. Después se fija `c₀ = min(1/32, c₃, (8C₄)^{-1/2})`. No hay círculo.

**Constantes.** `L` entra sólo por `Lω ≤ √(v₀/8)`. `C₁`, `C₃`, `c₃`, `C₄`, `c₀`, `C₀`, `K₀` dependen de `p₀`.

**Escalas viejas.** `n^{−1/4}`, `n^{1/2−ε}` y `y/√log n` aparecen sólo en `rem:llt` y `rem:cor`, como historia de la v2.

**Charroin** (`.temp/charroin-78491047/main.tex`). Ciertas contra el borrador: pesos por probabilidad inversa,
tilt, IM 4.4, ventanas `γy^{−1/2}` disjuntas, `κ ≤ 0,25y`, `c*`, y las tres diferencias (IM sobre el modelo no
homogéneo; integral acoplada en `2y` variables; cota de dos pasos en el rango 3, usada para `c*`).

**Estructura.** Script: cero referencias, etiquetas o citas faltantes; cero entornos, llaves o `$` sin cerrar.

## Arreglos propuestos, en orden de gravedad

1. **Numeración duplicada «4.5».** `rem:charroin` sale como Observación 4.5. Después `\setcounter{theorem}{4}`
   vuelve a numerar `prop:first` como 4.5. Al integrar, además, la observación nueva corre los números de la v2: el
   Lema 4.8 pasa a 4.9 y el 4.9 a 4.10. Arreglo: poner la comparación sin número, o quitar ese `\setcounter` y usar
   sólo `\ref`.
2. **Lista de «checked by hand».** `namely` la presenta como completa y deja fuera las afirmaciones nuevas de las
   observaciones (por ejemplo `e^{cy log y}` en `rem:cor`). Cambiar `namely` por `including`, o nombrarlas.
3. **«Appendix A.1», «Appendices A.2–A.6».** Son subsecciones de un solo apéndice. Poner «Appendix~A».
4. **Letra `c`.** En `rem:cor`, `e^{cy log y}` usa la `c` de `eq:c`. Usar otra letra.

## No verificado

- No compilé: en esta PC no hay LaTeX.
- «We read that draft before writing the present proof» es un hecho histórico. No lo comprobé.
- No opino sobre si la prueba de Charroin es correcta.
- No releí los enunciados originales de BH 1.4 ni de IM 4.4 y 4.9 en esta pasada. BH lo cubrió el gate de H; IM,
  los de I y K.
- La cuenta de la cola `e^{cy log y}` de `rem:cor` la miré sólo en orden de magnitud.
