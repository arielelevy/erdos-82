# El paso `(ρ,θ)` de la retención NO es gratis: su contenido es SELECCIÓN CUADRÁTICA

> **Qué es esto.** El complemento matemático de la reactivación de la reducción por retención
> (restaurada al mapa el 20/08). Tres derivaciones y una medición que dicen **dónde vive
> exactamente** el contenido del paso `(ρ,θ)` con pendiente `p > 1` — y es la misma familia
> cuadrática de todo R1 (steering / (A) / (B)). Las rutas lineales quedan enterradas con
> medición.
>
> Etiquetas: **Derivado (1–3) / Medido (la cancelación del tilt) / el paso sigue ABIERTO;
> los recocidos adversariales a `m = 32, 36` están corriendo.**

---

## 1. El baseline aleatorio da pendiente EXACTAMENTE 1 — no más

`S` uniforme de tamaño `ρm`: `deg_S(u) = ρ·deg(u) ± O(√(m log m))` ⟹
`spread(G[S]) ≤ ρ·s + O(√(m log m))` ⟹ `θ = ρ + O(√(m log m)/s)` ⟹ **`p = 1 − o(1)`** para
`s ≫ √(m log m)`. Consistente con lo que la nota del 07/08 ya decía («la selección aleatoria
da exactamente el umbral»). El paso que resuelve #82 pide `p > 1` **estricto**: hay que
GANARLE al azar multiplicativamente, no aditivamente.

## 2. Spencer/Beck–Fiala tampoco: mejora el término equivocado

La discrepancia clásica sobre el sistema de vecindades baja el aditivo
(`√(m log m) → √m`), pero **no toca el `ρ·s` multiplicativo**. Con targets proporcionales
(`t(u) = ρ·deg(u)`) el mejor caso es `θ = ρ + O(√m/s)`: pendiente `1`, otra vez.

## 3. El tilt lineal se CANCELA a primer orden — Derivado y Medido

Para comprimir el perfil (targets `t(u) = ρd̄ + (ρ−ε)(deg(u)−d̄)`, que sí darían `θ < ρ`),
la selección fraccionaria lineal `x_v = ρ + α(d̄ − deg(v))/s` entrega

```
Σ_{v∈N(u)} x_v = ρ·deg(u) − (α/s)·[D_u − d̄·deg(u)]        D_u = Σ_{v∈N(u)} deg(v)
```

— o sea que la compresión disponible es la **assortatividad** `D_u − d̄·deg(u)`: un funcional
**cuadrático** del grafo (y es exactamente el `D_u` del doble centrado de
`R1_casigem_doble`: la vecindad de `X²`). **Medido a `m = 1024`**:

```
           corr(deg, asort)    β (pendiente)    compresión relativa β/s
gnp             −0,053            −0,85              −0,008
aks             −0,129            −2,03              −0,006
```

**Cero en los dos** — y en `aks`, el enemigo canónico heterogéneo, también (mi especulación
de que su construcción `p_i + p_j` daría assortatividad explotable era falsa: medido,
levemente negativa). ⟹ **ninguna selección lineal de vértices puede dar `p > 1`**; ruta
lineal enterrada con medición.

## 4. ⟹ dónde vive el paso, y por qué esto ordena

El contenido de `(ρ,θ)` con `p > 1` es **selección con objetivo cuadrático**: elegir `S`
usando información de segundo orden (pares, codegrees), no una función de los grados. Eso es:

- la MISMA familia que el steering de bloques (elegir entre nubes de candidatos = selección
  con potencial cuadrático), que ya validó sus insumos;
- la MISMA familia que (A)/(B) del switching (anti-concentración conjunta / conteo local);
- y el género Kwan–Sauermann (Littlewood–Offord **cuadrático**) que el brainstorm original
  ya nombraba como tecnología con dueño.

**La reducción por retención no esquiva la dificultad cuadrática de R1: la re-expresa en la
coordenada del spread** — que la moneda del repo señala como la que gobierna. Su ventaja no
es esquivar, es que (i) el blanco es MUCHO más débil (halvear el spread reteniendo `> ½`,
contra regularidad exacta), y (ii) el margen adversarial medido es enorme (`0,70–0,75`
contra umbral `0,5`).

## 5. ★ Los recocidos adversariales, corridos (20/08): SOBREVIVE con margen

Criterios (R-1)–(R-3) prefijados antes de correr (`< 0,5` mata; `≥ 0,65` sobrevive;
tendencia vs la serie vieja):

```
m                20      24      28      32      36        umbral 0,5 · techo DM 0,707
retención adv.  0,700   0,708   0,750   0,750   0,750      (32/36: corridos hoy, LOCAL)
```

- **(R-1)** ✓ los iniciales certifican. **(R-2)** ✓ `0,75 ≥ 0,65`: **sobrevive con margen
  del 50 % sobre el umbral**. **(R-3)** ✓ la serie es estable/creciente, asentada justo
  encima de `2^{−1/2} = 0,7071` — la triple coincidencia (graphon, core, medición) se
  consolida con dos puntos más.
- ⚠ **Salvedades**: (i) ~~`m = 36` no convergido~~ **RESUELTO el mismo día**: el resume
  (`adversarial_halving_resume.py`, 400 pasos más a temperatura baja desde el mejor grafo)
  no encontró NINGUNA mejora — **`0,7500` es estable a 650 pasos totales** ✓; (ii) el
  recocido no tiene control de poder formal (regla del repo) — sí muestra poder empírico
  (bajó `0,906 → 0,750` y `0,917 → 0,750` establemente); (iii) `m ≤ 36` es chico: la
  lección «`Θ(log m)` y `m^ε` indistinguibles a `m ≤ 40`» aplica — esto NO prueba la
  asintótica, mide que el adversario chico no encuentra el contraejemplo.
- ★ **Y el `0,75` dejó de ser un número misterioso el mismo día**: es la aritmética exacta
  del mecanismo de BORRADO DIRIGIDO sobre el host de dos átomos
  (`seleccion_cuadratica_2026-08-20.md` §2) — el recocido encontró el extremal de ese
  mecanismo. Las dos constantes medidas (`2^{−1/2}` y `0,75`) quedan **derivadas**.

**Siguiente instrumento si se persigue**: el steering de bloques adaptado a SELECCIÓN
(elegir qué borrar, no qué construir) — mismo género, código pariente del pipeline.

## 6. Código

```
(la medición del §3: sesión 20/08, 15 líneas numpy sobre gnp/aks m=1024 — tabla arriba)
codigo/adversarial_halving.py    el recocido certificado (07/08), corriendo a m=32,36
```
