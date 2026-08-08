# R2: el motor de Gauss-rango, y el obstáculo real (frecuencias localizadas)

**2026-08-08 (noche, sesión #82).** Arranque del ataque R2 — el nodo único donde convergen
las cuatro rutas (`EQ_T2_cuarto_acceso` §3). Resultado de la primera pasada: para `q = 2`
existe un **motor completo** (sumas de Gauss + rango + gemelos) cuya semilla ya estaba en
el arsenal (Lema 7.2), y el obstáculo genuino queda aislado en un solo fenómeno:
**frecuencias de soporte localizado en el régimen ralo** (`|S| = y ≪ m`).
Etiquetas: **Probado / Identificado / Abierto / Medido**.

## 1. La identidad de partida (Probado — dos líneas)

Para `θ ∈ (q^{-1}Z)^m`, la función característica del vector de grados es la de una
**forma cuadrática** en el indicador de `S`:

```
Σ_{v∈S} θ_v·deg_S(v)  =  Σ_{uv ∈ E(G[S])} (θ_u + θ_v)   =:  Q_θ(S) .
```

KSSS controla exactamente el caso `θ = t·𝟙` (el estadístico escalar `e(G[S])`); R2 es el
resto de las frecuencias. Una degeneración mod `q` = `Q_θ` concentrada mod 1 con `θ` de
denominador `q`.

## 2. El motor para `q = 2` (Identificado, con semilla propia)

Con `a ∈ F₂^m` (`θ = a/2`): `Q(S) = e(A₀∩S, A₁∩S) mod 2` — las aristas cruzantes de la
bipartición `{a_v = 0} ⊔ {a_v = 1}`. Sobre `x` **uniforme** en `F₂^m`, la suma de Gauss da
`|E[(−1)^{Q}]| = 2^{−rank_{F₂}(B)/2}` con `B` = bloque bipartito de `A` entre `A₀` y `A₁`:

> **concentración ⟺ rango F₂ chico ⟺ pocas filas distintas del bloque ⟺ clases grandes
> de gemelos-entre-clases ⟹ Lema A1 ⟹ `F` lineal.**
>
> ⚠ **El último eslabón quedó REFUTADO con certificado (2026-08-08 noche)**: A1 exige
> gemelos de fila **completa** y los de entre-clases no lo son. Contraejemplo: bloque
> `K_{A₀,Y}` + `G(·,½)` dentro de clases ⟹ sesgo `+0.50` constante con `F = 10,10,11`
> **certificado** a `m=24` (escala Ramsey). La reparación: las frecuencias degeneradas se
> absorben en el conteo como la paridad (factor constante), no vía F. Ver
> **`R2_G1_dicotomia_slice_2026-08-08.md`** — que además prueba el lado spread (Lema G1).

La cadena "degeneración ⟹ estructura ⟹ A1" **existe entera para `q = 2`, uniforme**. Y la
semilla es el **Lema 7.2 del proyecto** ("rango vía sumas de Gauss F₂", probado para
núcleos fijados, MAPA §1): el arsenal modular contenía el motor de R2 desde julio.
Para `q` primo: formas sobre `F_q`, misma estructura; `q` compuesto: reducir a primos.

## 3. El obstáculo real, aislado (Abierto — y es UNO)

La concentración que importa es sobre `S` **ralo** (`|S| = y = polylog`), no sobre `x`
uniforme. Ahí el rango no decide: una forma `B` de rango alto pero **soportada en un
conjunto `K` chico** (p.ej. `|K| = √m`) casi nunca es tocada por `S` ⟹ `Q ≈ 0` casi
siempre ⟹ concentrada **sin** gemelos. El rango global es ciego al soporte.

**El plan de dicotomía (spread vs localizada):**
- **Frecuencia spread** (masa de `B` repartida): la versión-slice de la suma de Gauss
  debería dar decaimiento (el análogo ralo del rango; a probar — es la pieza técnica
  central de R2).
- **Frecuencia localizada** (masa en `K` chico): no obstruye el conteo — el funcional sólo
  restringe `S∩K`, y el conteo de ventana-1 **marginaliza** sobre los patrones de `S∩K`
  (condicionar en `S∩K = ∅`, que pasa con probabilidad `(1−|K|/m)^y = 1−o(1)`, y correr el
  CLT en el resto). A formalizar, pero el mecanismo es claro.

Es la misma forma de dicotomía que los buckets de KSSS — con la ventaja de que nuestras
necesidades son **cocientes en ventana 1** (M2-min), no el absoluto.

## 4. Medido: no hay degeneraciones reales fuera de la paridad

`medir_degeneracion.py`, 35 grafos certificados (`m = 36, 40`), `y ∈ {8,10}`,
`q ∈ {2,3,4,5}`, 11 funcionales por celda, 8.000 muestras, baseline `G(m,½)`:

- **1.ª corrida — D1 FALLA como se escribió**, y la autopsia clasifica el 100 % de las
  celdas altas como **sombras de la paridad** (`a ≡ c·𝟙 mod 2` con `q` par: `2e mod q`
  hereda el soporte par; TV = 0.5 exacta). El criterio excluía sólo `(𝟙, q=2)`: mal
  escrito, se registra.
- **2.ª corrida — D1′ CUMPLE**: `max(TV_grafo − TV_baseline) = +0.018` = piso de ruido.
  **Ninguna degeneración no-paridad en ~3.000 celdas** de minimizadores reales.

Como con la clausura (Lema E) y los fosos: el enemigo de R2 es puramente adversarial.
Coherente con el catálogo viejo ("mod 4 sola no restringe `F`": 196 grafos).

## 5. Trabajo concreto (orden)

1. **La suma de Gauss en el slice** (`q = 2`, `S` ralo): probar
   `|E_{|S|=y}[(−1)^{Q_B(S)}]| ≤ decaimiento(masa spread de B)` — la pieza central.
   Punto de partida: expandir sobre pares, `Q_B(S) = Σ_{uv∈B} 1_u 1_v`, y usar el segundo
   momento de hipergrafos ralos / el truco de exposición por vértice del Lema 7.2.
2. **La marginalización de frecuencias localizadas** en el conteo ventana-1 (M2-min):
   formalizar "condicionar en `S∩K = ∅` cuesta `1−o(1)`".
3. **Iterar a `q` primo chico** (3, 5): formas sobre `F_q` con el mismo esquema.
4. Con 1+2: **M2-min para hosts sin gemelos** ⟹ Teorema (RAM) módulo M1 + banda rala.

**La foto**: R2 tiene motor (Gauss-rango-gemelos-A1), semilla propia (Lema 7.2), evidencia
empírica limpia (D1′), y UN obstáculo técnico nombrado (el slice ralo). Es el mismo patrón
que tuvo la clausura antes del Lema E — un cómputo que falta, no una idea que falta.
