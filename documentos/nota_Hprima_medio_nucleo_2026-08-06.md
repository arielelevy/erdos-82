# (H′) como teorema de medio-núcleo: reformulación, por qué 1/2 es especial, y vías de ataque

**Fecha: 2026-08-06.** Estado de cada afirmación etiquetado: **Probado / Medido / Reducción / Abierto**.

## 1. El enunciado y por qué importa

> **(H′)** Todo grafo de orden `m` tiene `S` con `|S| ≥ m/2 − O(1)` y
> `deg_S(v) = ⌊deg(v)/2⌋` para **todo** `v ∈ S`.

- **Medido**: `|S|/m = 0.500` exacto en seis familias (`half_degree_set.py`), única caída
  `G(28,1/2)` con `|S| = 13 = m/2 − 1`, certificada. La versión estricta (H) es **falsa por
  exactamente 1**.
- **Por qué importa**: es el primitivo que reaparece en **tres** lugares independientes del
  proyecto: (i) el mecanismo de los testigos de spread 1 (`t/d = 0.50` exacto, m=20,24,28);
  (ii) las cláusulas peligrosas de la extensión `N_{≥7}` (los `T` de spread inducido ≤ 1);
  (iii) el *transfer* que pide `(BOOT′)`: partir vértices (`v → v₁,v₂` repartiendo `N(v)`)
  lleva conjuntos regulares del grafo partido a conjuntos de medio-grado del original.
  Iterada sobre spread `t`, (H′) daría `F ≥ m/(2t)` (cada nivel divide grados y spread por 2;
  se llega a spread 0 en `⌈log₂ t⌉ + 1` niveles). Probarla sería la primera cota
  **superlogarítmica** de `F` para una clase natural.

## 2. Reformulación algebraica exacta (Probado, álgebra directa)

Sea `z = 2·1_S − 1 ∈ {±1}^V`. Para `v ∈ S`:

```
(Az)_v = deg_S(v) − deg_{V∖S}(v) = 2·deg_S(v) − d_v
```

luego `deg_S(v) = ⌊d_v/2⌋` equivale a

> **(H′±)** Existe `z ∈ {±1}^V` con `#{z = +1} ≥ m/2 − O(1)` tal que
> `(Az)_v = −(d_v mod 2)` para todo `v` del lado `+`.

Para grafos de grados pares: **discrepancia CERO de cada vecindad del lado +** — una
condición de núcleo con signo, `(Az)|_S = 0`, exigida sólo sobre el soporte positivo.

**La versión dos-lados es imposible y eso ubica el enunciado.** Exigir además
`deg_S̄(u) = ⌊d_u/2⌋` para `u ∈ S̄` da `(Az)_v = −(d_v mod 2)·z_v` para **todo** `v`; con grados
pares es `Az = 0` con `z ∈ {±1}^m` — un vector ±1 en el núcleo de `A`. Genéricamente `A` es
no singular (aleatorios: probado en la literatura de singularidad), así que la versión
dos-lados **falla casi siempre**. (H′) es exactamente la relajación no trivial: pedir el
núcleo **sólo sobre las coordenadas positivas**. De ahí el nombre: **teorema de medio-núcleo**.

La autorreferencia (condición sólo sobre los elegidos) es la misma que rompe el círculo,
Chevalley–Warning y Fourier mod 4 — pero acá el objetivo está en el **centro** de la
distribución, no en la cola, así que la barrera de formas (dicotomía `2^{-Θ(t²)} → log n`)
no lo capa. Consistente con que se cumpla a escala `m/2`.

## 3. Por qué 1/2 es especial — y lo prueban nuestros propios certificados

Generalización natural: `deg_S(v) = ⌊β·d_v⌋`. El argumento ingenuo del centro aplicaría a
cualquier `β` (a tamaño `βm` el grado inducido medio es `β·d_v`), prediciendo
`max|S|(β) ≈ βm` para todo `β`. **Eso es falso, y la refutación es un certificado propio**:

- En spread-1 `m=28, d=10` (F = 14 **certificado exacto**): `⌊0.7·10⌋ = ⌊0.7·11⌋ = 7`, así
  que un `S` prescripto con `β = 0.7` sería **7-regular de tamaño ~19 > 14 = F**. Imposible.
  ⟹ `max|S|(0.7) ≤ 14 < 0.7m` en esas instancias. **La curva `max|S|(β)` se quiebra.**
- Primeros datos del escáner (`beta_prescribed_scan.py`, en curso): en `G(20,1/2)` la curva
  no es `βm` — sobra holgura por debajo de 1/2 (`0.45 > 0.30β·m/m`) y colapsa por encima
  (a `β = 0.7` hubo instancia con máximo **0 certificado**: el objetivo `⌊0.7d⌋ > |S|−1`
  impide hasta el singleton).

Lo que distingue a `β = 1/2`: es el **punto fijo de la involución de complemento**.
`deg_S(v) = ⌊d_v/2⌋` para `v ∈ S` ⟺ `deg_{V∖S}(v) = ⌈d_v/2⌉` para `v ∈ S`: el enunciado es
(salvo piso/techo) invariante bajo `S ↔ V∖S`. Ninguna otra `β` tiene esa simetría. Un
enunciado de existencia que (a) es punto fijo de una involución, (b) falla por
exactamente 1 en su versión estricta, y (c) vale con igualdad en el borde en seis familias,
huele a **argumento topológico / de punto fijo** (sabor Borsuk–Ulam / ham-sandwich
combinatorio: "partir el conjunto de vértices de modo que cada vecindad del lado + quede
exactamente bisecada"), no a argumento probabilístico.

## 4. Mapa de la literatura (nuevo para el proyecto — no estaba en el catálogo de 13)

| resultado | forma | relación con (H′) |
|---|---|---|
| **Stiebitz 1996** (conj. de Thomassen): `d(x) ≥ a(x)+b(x)+1` ⟹ partición `(A,B)` con `deg_A(x) ≥ a(x)` en `A`, `deg_B(x) ≥ b(x)` en `B` | desigualdad, dos lados | con `a = ⌊d/2⌋, b = ⌈d/2⌉ − 1` (suma `= d − 1`, justo admisible) da la versión **≥** de (H′) en los dos lados — **sin control de tamaño ni igualdad** |
| **Particiones internas** (DeVos; Ban–Linial 2016, JGT): cada vértice ≥ mitad de su vecindad de su lado | desigualdad, dos lados | **conjetura ABIERTA** para `d`-regular general (probada `d ≤ 6`; `K₄, K₅, K₃,₃` excepciones); = cortes **localmente minimales** no triviales |
| **Anastos–Kwan 2024** (JLMS, "Partitioning problems via random processes") | aproximada | prueban la conjetura interna con `o(n)` vértices excepcionales, por **procesos de recoloreo aleatorio** — la técnica más afín a forzar igualdades vía vértices "indiferentes" |
| **Alianzas defensivas** (Kristiansen–Hedetniemi²) | `deg_S(v) ≥ (d_v−1)/2` | la misma cota con holgura −1, literatura de tamaños **mínimos** (dirección opuesta) |
| **Majority dynamics** (exp., arXiv:2406.07026) | dinámica | los conjuntos de (H′) con `d` par son configuraciones donde todo el lado + está **exactamente indiferente**: mesetas de la dinámica de mayoría |

**Conclusión del barrido**: la versión con **igualdad** y un solo lado no está en la
literatura. La desigualdad (Stiebitz) es teorema; la igualdad aproximada por recoloreo
(Anastos–Kwan) es plausible de adaptar; la igualdad exacta a escala `m/2` es terreno virgen.
Ni siquiera la conjetura ≥ (interna) está resuelta, pero (H′) **no la implica ni la
necesita**: es un solo lado.

## 5. Vías de ataque, en orden

1. **Topológica (punto fijo de la involución)**. Buscar el enunciado continuo cuya
   discretización sea (H′±): "para toda matriz simétrica 0/1 existe `z ∈ {±1}^m` con
   `(Az)_v ∈ {0,−1}` en ≥ m/2 − O(1) coordenadas positivas". El candidato es un argumento
   tipo Hobby–Rice / necklace-splitting sobre el cubo `[−1,1]^m` con la involución `z ↦ −z`.
2. **Recoloreo aleatorio con mesetas (adaptar Anastos–Kwan)**. Su proceso llega a cortes
   localmente minimales con pocos excepcionales; (H′) pide llegar a la **meseta** (todos
   indiferentes en el lado +). El paso nuevo: convertir desigualdades apretadas en
   igualdades intercambiando vértices dentro de la meseta.
3. **Sistema cuadrado / zonotopo**. A `|S| = m/2` el sistema `(Az)|_S = objetivo` tiene
   `m/2` ecuaciones y los `m/2` signos de `S̄` como incógnitas más visibles: cuadrado.
   Existencia de punto ±1 en la preimagen = punto del retículo en un politopo centrado
   (teoremas tipo Olson / Davenport para el grupo `F₂^{S}` ya usados en el proyecto).

## 6. La curva medida: **1/2 es el punto crítico, en las dos familias** (Medido, 2026-08-06)

`beta_prescribed_scan.py`, máximos **certificados** por Gurobi (indicadoras), `m = 20,24,28`,
9 instancias por (familia, β). Media de `max|S|/m − β`:

```
            β=0.30   β=0.40   β=0.50   β=0.60   β=0.70
G(m,1/2)    +0.100   +0.046   +0.003   −0.341   −0.628
spread1     +0.088   +0.033   +0.019   −0.086   −0.700
```

Holgura positiva por debajo de 1/2 que se **anula exactamente en 1/2** y colapsa por encima
(a β = 0.7 hay instancias con máximo **0 certificado**). El quiebre está en 1/2 en **ambas**
familias: (H′) vive exactamente en la **transición de fase** del problema de grados
prescriptos `⌊βd⌋` — subcrítico (holgura) → crítico (igualdad, el enunciado) → supercrítico
(colapso). Eso descarta la lectura "el centro es genérico" y respalda que el 1/2 es especial
por la involución de complemento: **la vía topológica/de punto fijo es la principal**.

## 7. Relación con el resto del proyecto

- Si (H′) cae, la iteración da `F ≥ m/(2t)` en spread `t` (§1) — **independiente** de
  `(BOOT′)` y del resultado del run decisivo de `m=48/64`.
- El paso de redondeo de la Rama 9 y (H′) comparten el patrón "igualdad exacta sobre el
  soporte elegido": cualquier técnica que fuerce igualdades desde desigualdades apretadas
  (vía 2) sirve a los dos.
- La versión dos-lados imposible (`Az = 0`, §2) explica por qué ningún argumento de
  partición global (Gallai, Stiebitz) puede dar (H′) directamente: todos producen
  condiciones en los dos lados, y la de dos lados con igualdad es genéricamente falsa.
  **El enunciado correcto es intrínsecamente unilateral.**
