# (RAM) Clausura del steering: la dicotomía por pobreza

**2026-08-08 (tarde).** Continúa `TRAZA_v2_distancia_media_2026-08-08.md` §3 (el hueco del
factor ≈3). Aporte: el hueco **no es un factor de conteo uniforme** — se parte en dos casos,
uno que **cierra** y otro que queda reducido a una estructura concreta (el conglomerado como
casi-módulo). Más la medición con criterio prefijado: la pobreza **no ocurre** en
minimizadores reales a escala computable. Etiquetas: **Probado / Abierto / Medido**.

Notación: `y = c·log₂ m`, umbral de cercanía `x* = 1 − 2^{−1/c*}` con `c < c* < 1`
(margen para que el peso por testigo sea `m^{−c/c*} = m^{−1+ν}`),
`γ(a) = #{c : D(a,c) < x*m}/m`, `η` = fracción mínima de dirección
(`min_b min(deg b, m−deg b)/m`, `η = Θ(1)` por la normalización (N1)+(N2)).

## 1. Lema P (pobreza ⟹ bola) — Probado, tres líneas

> Si `a` es `(x*, γ₀)`-pobre (`γ(a) < γ₀`), entonces `W = {c : D(a,c) ≥ x*m}` cumple
> `|W| ≥ (1−γ₀)m − 1` y `W ⊆ B(z_a, (1−x*)m)` con `z_a` = complemento de la fila de `a`.
>
> *Prueba.* `D(c, z_a) = #{j : A_{cj} = A_{aj}} = m − D(a,c) ≤ (1−x*)m`. ∎
>
> (La identidad es exacta con `z_a = 𝟙 − A_a` incluyendo la diagonal.)

## 2. Corolario (cercanía universal dentro de la bola) — Probado

> Para `u, v ∈ W`: `D(u,v) ≤ 2(1−x*)m`. Si `x* > 2/3` — equivalentemente
> **`c* < 1/log₂ 3 ≈ 0.6309`** — entonces `2(1−x*) < x*`: **todo par dentro de `W` es
> cercano en coordenadas completas**. Cada vértice de `W` tiene `≥ |W|−1` testigos cercanos.
>
> ⟹ La ventana cubre todo el objetivo de (RAM): `c = ½+δ` con `δ < 0.13`.

Es la conversión del conglomerado que `TRAZA_v2` pedía: **no** se usa como clase de
casi-gemelos (ahí A2 pierde el factor `s`), se usa como **conjunto donde la riqueza es
automática** — la cercanía es exactamente lo que el peso `(1−x)^{y−2}` necesita.

## 3. La dicotomía de dos niveles — el caso A cierra el hueco original

Correr la dicotomía en el nivel **alto** `γ₀ = 1 − η/2`:

> **Caso A (todos ricos al nivel alto): la clausura CIERRA — Probado.**
> Si todo `a` tiene `γ(a) ≥ 1 − η/2`, entonces para todo par `(a, w)`:
> `|cerca(a) ∩ Dir(w)| ≥ (η/2)m` — abundancia **y** dirección a la vez — y el conjunto rico
> es **todo `V`**, así que cualquier testigo que entra es rico. El cómputo que fallaba
> (`γ₀ + ρ(γ₀) ≤ 0.37 < 1`, Markov sobre el Lema D) queda reemplazado: no hay nada que
> intersecar porque `Rich = V`. Con `≥ (η/2)m` testigos de peso `≥ m^{−1+ν}`,
> `E[Z_{a,w}] ≥ (η/2)·m^{ν} → ∞`.

> **Caso B (existe un pobre al nivel alto) — ABIERTO, reducido a estructura.**
> Hay `a₁` con `γ(a₁) < 1 − η/2` ⟹ (Lema P) un conglomerado `W`, `|W| ≥ (η/2)m`, dentro de
> una bola de radio `(1−x*)m`, con cercanía universal **en coordenadas completas** (§2).
> El problema: el steering con `S ⊆ W` mide distancias **restringidas a coordenadas de `W`**,
> y el ratio restringido puede degradarse hasta `2(1−x*)/(η/2)`, que para `η ≤ 1/2` supera
> el umbral. La cercanía completa NO se transfiere gratis al juego restringido.

## 4. Caso B: la sub-dicotomía spread / concentrado — Abierto, con las dos ramas nombradas

Sea `E_u = N(u) Δ Z` el conjunto de desacuerdos de `u ∈ W` contra el centro (`|E_u| ≤ (1−x*)m`).

- **Spread** (`|E_u ∩ W| ≲ |E_u|·|W|/m`, errores proporcionales): el ratio restringido queda
  `≲ 2(1−x*) < x*` y el steering **restringido a `G[W]` corre**: riqueza universal en la
  métrica correcta, pool de testigos `Θ(m)`, `y = c·log₂|W| ≍ c·log₂ m`. Falta sólo la
  fracción de dirección dentro de `G[W]` (normalizar `G[W]`, y la normalización AKS ahí
  vuelve a degradar el ratio — **éste es el punto técnico abierto**).
- **Concentrado** (errores metidos en `W×W`): entonces las filas de `W` son casi idénticas
  **fuera de `W`** ⟹ `W` es un **módulo aproximado** (clase externa casi-gemela). Con módulo
  exacto: `F(G) ≥ F(G[W])` y se **recursa** en un host de orden `≥ (η/2)m`, perdiendo
  `c·log₂(2/η)` aditivo por nivel. **Abierto**: cota sobre la profundidad de recursión (si
  recursa `ω(1)` veces la pérdida mata la constante), y la versión aproximada del módulo.

**Balance**: el hueco pasó de "el conteo falla por 3× siempre" a "falla sólo si hay un
conglomerado, y el conglomerado es o un host restringido que funciona o un casi-módulo".
Lo abierto es cuantitativo y está localizado; ya no es un muro de conteo puro (el Lema D
ajustado no se toca: los casos lo esquivan).

## 5. Medición con criterio prefijado — la pobreza no ocurre en instancias reales

Instrumento: `codigo/medir_clausura.py`, sobre los **57 grafos certificados** disponibles de
la regeneración (`transicion_heterogeneidad.json --seed 82`, `m = 28…40`, todo el rango de
heterogeneidad `h = 0…0.4`). Criterio escrito **antes** de medir (docstring del script):

```
C1: gamma(a) >= 1/2 para todo vertice, x* = 0.75     CUMPLE  (gamma_min global = 0.903)
C2: fraccion de pares lejanos (x >= 0.75) < 5%        CUMPLE  (media = 0.34%)
vertices pobres encontrados:                          0 en 57 grafos
x medio por grafo:                                    0.455–0.505 (Lema D casi con igualdad)
```

**Lectura.** En minimizadores reales a escala computable **todo vértice es rico** — la
obstrucción de clausura es un fenómeno **adversarial/asintótico**, no algo que las instancias
duras conocidas exhiban. Dos consecuencias: (i) sobre estas instancias la cadena del steering
(abundancia ∩ dirección ∩ clausura) no tiene el hueco — un test end-to-end del steering es
posible ya, sin resolver el Caso B; (ii) el Caso B hay que ganarlo por teoría (la dicotomía),
no esperar guía empírica de estas escalas: el adversario que fabrica pobres necesita
desviaciones `Ω(m)` que a `m ≤ 40` no aparecen.

⚠ Lo de siempre: `m ≤ 40` es el rango donde todas las escalas coinciden; esto **no** es
evidencia de que el Caso B sea vacío asintóticamente. El Lema D con casi-igualdad medida
(`x̄ ≈ 0.5`) confirma que los hosts duros viven donde el lema es ajustado.

## 5bis. El test end-to-end del steering — hecho, y CIERRA (Medido)

Instrumento: `codigo/medir_steering.py` (43 grafos certificados `m = 32…40`, 30 ensayos por
`(grafo, y)`, `y ∈ {4,5,6}`, greedy sobre `Φ` con plateau, tope `6·y^{3/2}` pasos; criterio
E1/E2/CONTROL en el docstring, fijado antes).

**Primera corrida** (potencial ingenuo = distancia a la media): `y = 4` y `6` cierran
~100 %, **`y = 5` cae a 39–41 %** con falla por tope. Diagnóstico: **paridad** — con `y`
impar sólo los targets de `r` par son alcanzables (el subretículo de suma par, probado), y
apuntar a la media es apuntar a un target infactible. **La única degeneración que aparece en
la dinámica es exactamente la de paridad** — la teoría del retículo, confirmada por el modo
de falla, no por diseño.

**Segunda corrida** (potencial = distancia al target constante **factible** más cercano,
que es lo que el b-matching prescribe; corrección posterior a la primera lectura, registrada):

```
 m   y    c    exito   mediana pasos   (tope y^1.5: 8-15)
 32  4  0.80   100.0%        2
 32  5  1.00    99.4%        2
 32  6  1.20    99.8%        4
 36  4  0.77   100.0%        2
 36  5  0.97    99.1%        3
 36  6  1.16   100.0%        3
 40  4  0.75   100.0%        2
 40  5  0.94    99.5%        2
 40  6  1.13   100.0%        3
```

**E1 CUMPLE** (éxito ≥ 99 % en todo `c ≤ 1`), **E2 CUMPLE** (mediana 2–4 ≪ `y^{3/2}`).
⚠ En `c = 1.13–1.20` el éxito sigue ~100 %: a esa `c` los swaps todavía abundan a `m ≤ 40`
(`y² m^{1−c} ≈ 20`); el control hay que buscarlo más arriba.

**Tercera corrida — el CONTROL muerde donde el umbral lo pone** (`y ∈ {8,10}`, 20 ensayos
por (grafo, y), 53 grafos):

```
 m   y    c     exito   fallas dominantes
 32  8  1.60    71.4%   atascado 48, tope 55
 36  8  1.55    84.4%   atascado 35, tope 21
 40  8  1.50    93.8%   atascado 16, tope 5
 32 10  2.00     0.0%   atascado 238, sin_swaps 3
 36 10  1.93     1.1%   atascado 225, sin_swaps 4
 40 10  1.88     3.8%   atascado 190
```

Colapso total en `c ≈ 1.9–2.0` (éxito 0–4 %), transición en `c ≈ 1.5`, y dentro de `y = 8`
el éxito **sube con `m`** (71 → 94 %) exactamente porque `c = y/log₂ m` **baja**
(1.60 → 1.50): el parámetro que gobierna la dinámica es `c`, no `y` ni `m` por separado —
el teorema de umbral, confirmado ahora **en la dinámica**, no sólo en el conteo estático de
`medir_swaps.py`. Las fallas arriba del umbral son por atascamiento y escasez de movimientos,
no por el tope de pasos: el greedy se queda sin swaps útiles, que es el mecanismo predicho.

**Lectura combinada con §5**: sobre instancias reales, la cadena completa de (RAM) —
abundancia, dirección, clausura (§5: vacía) y **realización del b-matching (§5bis: 99–100 %
en 2–4 pasos)** — funciona de punta a punta. El único frente teórico abierto es el Caso B
adversarial (§4).

## 6. Estado

```
Lema P (pobreza ⟹ bola)                    PROBADO   tres líneas, identidad exacta
Cercanía universal en W  (c* < 1/log₂3)     PROBADO   cubre (RAM): c = ½+δ, δ < 0.13
Caso A cierra clausura + dirección          PROBADO   (dado el resto de la maquinaria TRAZA_v2)
Caso B ⟹ conglomerado con dos ramas         ABIERTO   spread: normalización interna degrada ratio
                                                      concentrado: casi-módulo + recursión sin cota
Pobreza en minimizadores reales             MEDIDO    0/57, criterio prefijado C1+C2 cumplido
Steering end-to-end (c <= 1)                MEDIDO    99-100% de exito, mediana 2-4 pasos (E1+E2)
Umbral en la dinamica                       MEDIDO    colapso 0-4% en c~1.9; gobierna c, no y ni m
Paridad como unica degeneracion             MEDIDO    y=5 falla 40% con potencial ciego a paridad,
                                                      99% con el potencial factible
```

**Siguiente paso natural**: el test end-to-end del steering sobre las instancias medidas
(donde la clausura ya se sabe vacía): partir de `S` aleatorio y medir si los 1-swaps llevan
el vector de grados a constante en `O(y^{3/2})` pasos con `c = 0.5–0.6`. Si el b-matching
se realiza en la práctica, (RAM) queda empíricamente completa sobre instancias reales y el
único frente teórico es el Caso B.
