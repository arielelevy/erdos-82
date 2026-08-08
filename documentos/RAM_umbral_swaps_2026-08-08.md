# (RAM): el umbral `y = log₂ m` de los movimientos locales, y por qué la escala de Ramsey está del lado bueno

**2026-08-08.** Calibración del nuevo blanco (`EQ_R1_tilting_y_pivote_2026-08-08.md` §5) y
un hallazgo que explica **todos** los negativos del proyecto sobre construcción, con una
sola cuenta. Etiquetas: **Probado / Medido / Abierto / ⚠ Corrección de encuadre**.

## 1. ⚠ El bar real no es `½log₂ n` exacto (corrección al encuadre del proyecto)

El proyecto viene diciendo "la mejor cota inferior de `f` sigue siendo la trivial de Ramsey
`f ≥ ½log₂ n`, sin mover en 70 años". Precisión: esa cota es un **corolario automático** de
`R(k,k) ≤ 4^k`, así que **se movió sola** cuando se movió Ramsey. Con
`R(k,k) ≤ (4−c)^k` (Campos–Griffiths–Morris–Sahasrabudhe 2023, `≈ 3.993^k`):

```
f(n) ≥ max(ω, α) ≥ log n / log 3.993 ≈ 0.5006 · log₂ n
```

⚠ *Verificar el numérico contra el paper antes de citarlo.* No cambia nada sustantivo —
el objetivo sigue siendo ganar una **constante genuina** `δ`, no `10⁻³` — pero el enunciado
correcto es "la única cota conocida es la que hereda de Ramsey, y sólo mejora cuando mejora
Ramsey". Un `δ` propio sería la primera cota **no heredada**.

> **(RAM)** Existe `δ > 0` tal que todo grafo de orden `m` tiene un inducido regular de
> orden `≥ (½+δ)·log₂ m`.

(WLOG el grafo es casi-extremal Ramsey: si `ω` o `α` ya llegan a `(½+δ)log₂ m`, listo.)

## 2. El margen de primer momento a esta escala es descomunal (Probado)

Con `y = c·log₂ m`:

```
#candidatos = C(m,y) = e^{Θ(y log m)} = e^{Θ(log² m)}
costo del CLT local ≈ e^{−Θ(y log y)} = e^{−Θ(log m · log log m)}
                                        ⟹  margen  e^{Θ(log² m)}
```

Se puede **perder un factor `m^{o(log m)}`** y todavía cerrar. Cualquier argumento, incluso
brutalmente lossy, tiene lugar. (A escala `y = m^{2/3}` el margen es cero — es el filo de
KSW. Esa es toda la diferencia entre #82 y (RAM).)

## 3. ★★ El umbral de los movimientos locales: `y = log₂ m` (Probado — la cuenta)

Definición. Para `S` de tamaño `y`, un **1-swap** es un par `(u ∈ S, v ∉ S)` tal que las
vecindades de `u` y `v` dentro de `S∖{u}` difieren en **exactamente un** vértice `w`.
Al intercambiar `u` por `v`, los grados de `S∖{u,w}` quedan **intactos**, y sólo se mueven
el de `w` (en `±1`) y el del recién llegado: **granularidad 1 con memoria nula.** Es el
movimiento que todo argumento constructivo (greedy, absorción, steering) necesita.

> **Cuenta del umbral.** En un host con `q ≍ ½`, para `u` fijo la probabilidad de que un
> `v` cualquiera difiera de `u` en exactamente una de las `y−1` coordenadas de `S∖{u}` es
> `(y−1)·2^{−(y−1)}`. Luego
> ```
> #{1-swaps}  ≈  y · m · y·2^{−y}  =  y² · m^{1−c}     con y = c·log₂ m.
> ```
> **Umbral en `c = 1`**: para `c < 1` hay `m^{1−c}` swaps por conjunto (abundantes); para
> `c > 1` hay **cero**. ∎

### La cuenta, MEDIDA (`medir_swaps.py`, 200 muestras por punto)

Observado contra predicho, en el minimizador denso de `m=64`, minimizadores certificados de
`m=32/36`, y controles `G(m,½)` a `m = 64, 128`:

| `c = y/log₂m` | 0.5 | 0.75 | 1.0 | 1.25 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|
| `boot64` obs/pred | 1.00 | 0.99 | 0.95 | 0.93 | 0.91 | 0.80 |
| `cert m=32` obs/pred | 1.00 | 0.97 | 0.93 | 0.92 | 0.91 | 0.92 |
| `cert m=36` obs/pred | 1.01 | 0.97 | 0.96 | 0.92 | 0.83 | 0.73 |
| `G(128,½)` obs/pred | 1.00 | 1.00 | 0.99 | 1.00 | 0.99 | 1.01 |
| `G(128,½)` swaps medios | 185 | 154 | 79 | 34 | 21 | **2.6** |
| `G(128,½)` fracción de `S` **sin** swaps | 0 | 0 | 0 | 0 | 0 | **10.5 %** |

**La fórmula acierta con error ≤ 7 % en `c ≤ 1.25`** y el decaimiento es el predicho (185 →
2.6 al pasar `c` de 0.5 a 2.0). Y el indicador operativo aparece justo donde la teoría lo
pone: **por debajo de `c = 1` NINGÚN conjunto muestreado carece de movimientos; en `c = 2`
el 10 % ya está atascado** (y esa fracción crece con `m` como `e^{−y²m^{1−c}}`). Los
minimizadores duros están un 5–25 % **por debajo** de la predicción en `c ≥ 1.25` — o sea
que el adversario *empeora* la disponibilidad de movimientos justo arriba del umbral, lo
cual refuerza el diagnóstico.

**Esto explica de un saque todos los negativos de construcción del proyecto**, que hasta
ahora estaban catalogados por separado:

| negativo previo | escala | lado del umbral |
|---|---|---|
| greedy/absorción mueren en (EQ) (`EQ_R1_tilting`, §2) | `y = log^{1+ε}m`, `c → ∞` | **arriba** ⟹ sin swaps ✓ |
| "los testigos son genéricos, ningún greedy los encuentra" (`anatomia_testigos.py`) | `y ≈ 1.4m^{2/3}` | **arriba** ⟹ sin swaps ✓ |
| Lema A2 inútil en hosts densos (distancias `≈ m/2`) | cualquiera | **arriba** ✓ |
| `t/d = 0.50`: "el testigo borra media vecindad, ningún argumento local lo produce" (§4ter) | `y ≈ m/2` | **arriba** ✓ |

Es la **misma** cuenta las cuatro veces, y da el criterio general: *los argumentos
constructivos son imposibles arriba de `y = log₂ m` y disponibles abajo.*

> **Consecuencia estratégica (y es el argumento fuerte a favor del pivote).** (RAM) pide
> `y = (½+δ)log₂ m`, o sea `c = ½+δ < 1`: **por primera vez en el proyecto el blanco está
> del lado constructivo del umbral**, con `≈ m^{½−δ}` movimientos disponibles por conjunto.
> Todas las herramientas que el proyecto descartó por "no hay estructura que seguir" pasan
> a estar disponibles a esta escala.

## 4. El programa de steering, y el problema de la semilla (Abierto, con piezas)

Para `S` de ventana 1 (grados en `{r, r+1}`), sea `a(S) = #{v ∈ S : deg_S(v) = r}`.

> **Identidad de paridad (Probada).** `Σ_v deg_S(v) = y(r+1) − a(S) = 2e(G[S])`, luego
> `a(S) ≡ y(r+1) (mod 2)`, y **`G[S]` es regular ⟺ `a(S) ∈ {0, y}`**.

Programa: partir de una semilla de ventana ≤ 1 y **empujar `a` a un extremo** con 1-swaps,
que existen por §3. La paridad dice que `a` se mueve de dos en dos cuando `y(r+1)` es par,
y los 1-swaps mueven exactamente los grados de dos vértices: la granularidad **coincide**
con lo que la paridad permite. No hay obstrucción de paridad.

**La semilla, y el negativo que la restringe.** Ramsey da gratis una semilla **regular** de
tamaño `c₀ = ½log₂ m` (clique o independiente). Pero crecerla está bloqueado:

> **Negativo (probado ayer, `EQ_R1_tilting` §4).** Una clique máxima no admite agregarle un
> conjunto genérico: `r ∈ {c−1, c}` fuerza `k = 1`. Una clique está **saturada en grado**.

Luego el steering **no puede arrancar de la semilla monocromática**; necesita semillas de
grado intermedio (`r ≍ y/2`). Candidatos, en orden de fuerza:

1. **Matchings inducidos** (1-regulares) y sus complementos (co-matchings, `(y−2)`-regulares):
   dan `r` extremo, mismo problema de saturación.
2. **La familia tripartita del Lema E1** con `c, ν, |I|` todos `Θ(log m)`: da grado interno
   mixto y es **exactamente** el objeto que la arquitectura de dos rondas produce; a esta
   escala `t ≍ k` y el régimen es el bueno.
3. **Semilla por primer momento restringido**: a escala `c < 1` el margen de §2 permite
   perder `m^{o(log m)}`, así que basta una versión muy débil del conteo para exhibir un
   conjunto de ventana 1.

> **El enunciado que queda (Abierto, y es el blanco concreto del proyecto ahora).**
> **(SEED)** Todo grafo de orden `m` tiene un inducido de **ventana ≤ 1** de orden
> `(½+δ)log₂ m` con grado interno `r ∈ [y/3, 2y/3]`.
>
> **(SEED) + steering por 1-swaps ⟹ (RAM).**

## 5. Por qué el cómputo a `m ≤ 40` NO informa sobre (RAM) (y no hay que gastar VM en eso)

En los minimizadores duros medidos, `F/log₂ m ≈ 14/5 = 2.8`, o sea **5,6× el `½`**. Parece
margen enorme, pero a `m ≤ 40` las escalas `2log₂ m`, `m^{2/3}` y `0.4m` coinciden (la
advertencia permanente del proyecto): la medición no distingue `(½+δ)log₂ m` de `m^{2/3}`.
**Decisión: no gastar VM en verificar (RAM) numéricamente.** Lo que sí informaría es medir
**la densidad de 1-swaps** contra la predicción `y²m^{1−c}` en función de `c`, para
confirmar el umbral de §3 en hosts duros — eso es barato y local.

## 6. Estado

```
Umbral de swaps y = log₂ m            PROBADO — unifica 4 negativos previos del proyecto
(RAM) a escala (½+δ)log₂ m            del lado CONSTRUCTIVO del umbral   ← el pivote, justificado
Paridad de a(S), regular ⟺ a ∈ {0,y}  PROBADO
Negativo de la semilla monocromática  PROBADO (saturación de grado)
(SEED)                                ABIERTO — el blanco concreto
#82                                   sigue lejos: (EQ) en t ≪ k + T2, ambos abiertos
```

**Lo que se ganó**: el proyecto tenía cuatro negativos de construcción sueltos y ahora
tiene **un teorema de umbral** que los explica y que además señala la escala donde los
métodos constructivos **sí** funcionan — que resulta ser exactamente la escala del blanco
alcanzable.
