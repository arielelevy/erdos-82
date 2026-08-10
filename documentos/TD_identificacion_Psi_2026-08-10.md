
# (TD-η′) **es** el `β_c` del Teorema Ψ — la identificación, y el hueco que queda exactamente

**2026-08-10.** Después de la refutación del Lema TD-S (`TD_lema_swap`, retractación),
el ítem que le queda a (TD) es acotar el sesgo del carácter sobre una clase de grados.
Esta nota lo identifica: **no es un objeto nuevo ni parecido — es la misma cantidad que
el Teorema Ψ ya controla**, y el único hueco es el condicionamiento. Etiquetas:
**Probado (identidades) / Reducción / Pendiente localizado**.

## 1. Las dos identidades — **Probadas (doble conteo, inmediatas)**

Con `J' ⊆ J₀∪{a}` (Corolario TD-F′), `χ_{J'}(v) = (−1)^{|N(v)∩J'|}` y `σ(R) = Π_{u∈R}χ_{J'}(u)`:

> **(I) `σ` es la paridad de un corte.**
> ```
> σ(R) = (−1)^{Σ_{u∈R}|N(u)∩J'|} = (−1)^{e(R, J')} = (−1)^{Σ_{x∈J'} deg_R(x)} ,
> ```
> por doble conteo de las aristas entre `R` y `J'`. O sea: `σ` es el **carácter de la
> suma parcial del vector de grados sobre el conjunto fijo `J'`**.
>
> **(II) `Ω⁻` es el `O_c` de Ψ.**
> ```
> Ω⁻ := {v : χ_{J'}(v) = −1} = {v : |N(v)∩J'| impar} = supp( Σ_{x∈J'} fila_x )  sobre F₂ ,
> ```
> que es **textualmente** la definición de `O_c` en `R2_Rcount_capa2_2026-08-08.md` §1
> (*"`O_c` = soporte de `Σ` filas sobre F₂"*), con `c = J'`.

## 2. La identificación — **Reducción**

El Teorema Ψ (`R2_Rcount_capa2` §1–§2, probado condicional al perfil graduado vía
`Hcola_layercake` §3bis) se organiza exactamente así:

```
Ψ = Σ_w C(y,w)·β_w ,     β_c = E[ (−1)^{Σ_{v∈c} deg_S(v)} ] ,   cada término W1 puro
                                                                 con soporte O_c
```

Comparando con (I)–(II): **la cantidad que (TD-η′) necesita acotar es `β_c` con
`c = J'`**, ni más ni menos. El sesgo del carácter sobre la clase de grados y el término
de la capa mod-2 del conteo ventana-1 son **la misma esperanza**, escrita dos veces.

Esto explica de una las cuatro muertes registradas (ruta CV, gemelos generalizados I2/I3,
Parseval/C-S sobre cores, y el swap de TD-S): los cuatro intentaban producir cancelación
*por movimientos dentro de la familia*, y la cancelación de `β_c` **no es de movimientos:
es de W1** — el decaimiento del carácter hipergeométrico según el sesgo de `O_c`, que es
lo que W1 acota y lo que el layer-cake gradúa por escalas.

## 3. El hueco, ahora exacto — **Pendiente (localizado)**

La diferencia entre las dos escrituras **no es el integrando: es la familia**.

| | Ψ / `β_c` | (TD-η′) |
|---|---|---|
| carácter | `(−1)^{Σ_{v∈c}deg_S(v)}` | idéntico (por (I)) |
| soporte | `O_c` | idéntico (por (II)) |
| **familia** | conjuntos ventana-1 (todos) | ventana-1 **con la firma ordenada fija** |

Por el **Lema TD-C** la familia ventana-1 se parte en `O(y²)` clases de firma, así que

```
β_c^{ventana-1}  =  Σ_{𝒟}  (|𝒟|/N) · β_c^{𝒟}          (media ponderada, O(y²) términos)
```

y Ψ acota el lado izquierdo. **Lo que falta es pasar del promedio a cada clase**: los
signos de los `β_c^{𝒟}` podrían cancelarse entre clases. Dos salidas, ambas dentro de la
maquinaria existente y ninguna de mecanismo nuevo:

1. **Correr W1/layer-cake por clase.** La prueba de Ψ no usa que la familia sea *toda*
   la ventana-1: usa que el conteo sea un CLT local sobre el slice con el sesgo de `O_c`
   como parámetro. Una clase de firma es un patrón de grados **más fino**, del mismo
   género. Costo: reescribir W1 con el condicionamiento extra (es donde entra la firma).
2. **Positividad de los pesos.** Si se prueba que los `β_c^{𝒟}` tienen el **mismo signo**
   (o que uno domina), la media ponderada acota cada término salvo `polylog` — y
   `polylog^{1/(k−w)} → 1`, que es todo lo que la cadena tolera.

> **El enunciado que cierra (TD)**: `|β_c^{𝒟}| ≤ ϱ^{k−w}·polylog` para cada clase de
> firma `𝒟`, con `ϱ` el sesgo de `O_c`. Es Ψ con un condicionamiento más fino.

Y la negación sigue siendo la rama buena: `ϱ` cerca de 1 significa que el XOR de `≤ y+1`
filas es casi constante sobre `Ω` — XOR-módulo a escala lineal, sesgo `t ≈ 0.95` contra
`t_boost ≤ 0.11`, absorbido por el boost con margen 8×.

## 4. Estado

```
(I) σ = paridad del corte e(R,J')                    PROBADO    doble conteo
(II) Ω⁻ = O_{J'} (soporte del XOR de filas, F₂)      PROBADO    por definición
(TD-η′) = β_c del Teorema Ψ                          REDUCCIÓN  §2 — misma esperanza
Explica las 4 muertes: la cancelación es de W1,      —          no de movimientos
  no de movimientos dentro de la familia
Hueco exacto: de β_c^{ventana-1} a β_c^{clase}       PENDIENTE  §3, dos salidas
  (Lema TD-C da O(y²) clases: es un promedio                    dentro de la maquinaria
   ponderado con polylog términos)
```

**La foto**: el último ítem de (TD) dejó de ser "un sesgo que hay que acotar con un
mecanismo por encontrar" y pasó a ser "**el término `β_c` que el Teorema Ψ ya acota, con
un condicionamiento más fino**". Después de cuatro mecanismos muertos, la lección es
clara y quedó registrada: la cancelación acá no viene de mover elementos de la familia
—`χ` está determinado por los datos que definen la familia, por eso todos fallaron— sino
del decaimiento hipergeométrico de W1 contra el sesgo de `O_c`.
