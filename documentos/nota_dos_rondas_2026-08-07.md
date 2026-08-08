# Exposición en dos rondas: la arquitectura para probar B1-débil

**2026-08-07**, promueve P7 del plan (`plan_iteraciones_2026-08-07.md`) a frente activo,
condicional al piso de B1 (medido en `m ≤ 28`; `m = 32, 36` en la VM). Etiquetas:
**Probado / Cuenta (verificada en papel) / Abierto**.

## 0. Por qué dos rondas

El patrón que cerró círculo, Chevalley–Warning y Fourier (MAPA §4sexies): la condición de
regularidad se aplica **a los vértices elegidos** — el factor `x_v` — y eso rompe el
producto. Pero la misma autopsia dice qué SÍ factoriza: contar `R` tales que **vértices
FIJOS** tengan grados prescriptos hacia `R`. La idea: partir `S = T ⊔ R` y mover todas las
condiciones duras a la segunda ronda, donde los objetivos (`v ∈ T`) ya están fijos.

## 1. El esquema

`G` de spread ≤ 1 (grados `{d, d+1}`), `q = d/m`, objetivo `y = |S|`, `t = |R|`.

**Ronda 1** — `T` aleatorio de tamaño `y − t`. Se exponen los `deg_T(v)`, `v ∈ T`, y los
**defectos** `def(v) := r − deg_T(v)` respecto del target `r ≈ (y−1)q`.

**Ronda 2** — buscar `R ⊆ V∖T`, `|R| = t`, con:

- **(a)** `|N(v) ∩ R| = def(v)` para todo `v ∈ T`  — `y−t` condiciones **sobre vértices
  fijos**: sin autorreferencia;
- **(b)** `deg_T(u) + deg_R(u) = r` para todo `u ∈ R` — la autorreferencia, ahora
  confinada a escala `t ≪ y`.

**Identidad de control** (para la verificación numérica): cada `S` regular se cuenta una
vez por cada `T ⊆ S` de tamaño `y−t`, así que

```
Σ_T #{R válidos} = N_y · C(y, t).
```

## 2. La cuenta de parámetros (verificada en papel, `y = polylog`)

**Ronda 1 no falla.** `deg_T(v)` es hipergeométrico con sd `≤ √y/2`; con
`t = C·√(y log y)` y `r` corrido en `+tq`, TODOS los defectos caen en `[0, t]` con
probabilidad `≥ ½` (Hoeffding + unión sobre `y` vértices). Costo: polinomial, invisible.

**Ronda 2, entropía contra costo.** El vector `(|N(v)∩R|)_{v∈T}` tiene `y−t` coordenadas
con varianza efectiva `Θ(t)`; el costo local-CLT de clavar el vector es
`e^{−(y/2)·log t·(1+o(1))}`. La entropía de `R` libre es `C(m−y+t, t) ≈ e^{t·log(m/t)}`.
Balance:

```
t·log(m/t)  ≥  (y/2)·log t
```

- `y = log^{1+ε} m`, `t = √(y log y)`: cociente `≈ 2·log^{(1−ε)/2} m → ∞`. **Cierra con
  margen enorme para todo `ε < 1`.**
- `y = m^{2/3}`: fuerza `t ≍ y` y constantes al límite — reaparece el umbral `2/3`,
  consistente con todo lo medido. Dos rondas no regala el caso fuerte; regala el débil,
  que por la vara baja (`vara_baja_T1_2026-08-07.md`) **es el que resuelve #82**.

## 3. ★ La pieza nueva: (b) se paga con supersaturación de Ramsey

El problema de (b): si se fuerza `deg_R(u) = 0` (`R` independiente) hay que sacar `R` de la
clase de defecto `W_0 = {u ∉ T : deg_T(u) = r}`, y un conjunto independiente en un grafo
denso sólo llega a tamaño `~log m` — y peor, **uno solo garantizado**, con lo cual la
entropía de (a) se muere. La salida:

1. `deg_R(u)` no tiene que ser 0: si `G[R]` es **clique**, `deg_R(u) = t−1` y `R` sale de
   `W_{t−1}`; en general `R` monocromático (clique o independiente) sale de UNA clase de
   defecto. Las clases `W_j = {u : deg_T(u) = r−j}` cerca del centro tienen
   `|W_j| ≈ m/√y = m^{1−o(1)}`.
2. **Supersaturación de Ramsey** (folklore, vía `R(t,t) ≤ 4^t`): todo grafo de orden `M`
   contiene al menos `(M/4^t)^t` conjuntos monocromáticos de tamaño `t`. Con
   `t = δ·log₂ m` y `M = m^{1−o(1)}`:

   ```
   #{R monocromáticos en W_j} ≥ e^{t·(1−2δ−o(1))·log m} = e^{Ω(log² m)}
   ```

   La estructura de (b) **no colapsa la entropía**: la familia estructurada sigue siendo
   superexponencial en `t·log m`, exactamente la escala que (a) necesita.
3. Balance final con `t = δ log m`: entropía `Ω(log² m)` contra costo
   `(y/2)·log t ≈ (y/2)·log log m`. Cierra sii

   ```
   y ≤ c·log² m / log log m      ⟹      T1-débil con g(m) = log^{1+ε} m, ε < 1.  ✓
   ```

   Justo lo que la vara baja pide (cualquier `ε > 0` sirve).

## 4. Qué queda por probar (el enunciado único)

> **(Equidistribución de ronda 2 — Abierto.)** Sea `T` con defectos en rango y `F_j` la
> familia de conjuntos monocromáticos de tamaño `t` en la clase `W_j`. Entonces la
> aplicación `R ↦ (|N(v)∩R|)_{v∈T}` sobre `F_j` tiene masa
> `≥ e^{−(1+o(1))·(y/2)·log t}` en el vector de defectos (corregido por la paridad global,
> que es la única restricción de retículo — medición I3).

Sin autorreferencia (los `v ∈ T` están fijos): es el régimen donde el producto de
McKay–Wormald factoriza, y donde el análogo no inducido es teorema. Los dos riesgos
conocidos, con su estado:

- **degeneración de retículo**: la medición I3 dice que no hay núcleos ralos mod `q` —
  la paridad global es la única corrección esperable;
- **sesgo de la familia estructurada**: los monocromáticos de `W_j` podrían ver a los
  `N(v)` de forma atípica. Es la parte genuinamente nueva. Primer test numérico:
  §5. Si falla para monocromáticos, plan B: `R` de **grado interno constante** (familia
  más rica que clique/independiente: cualquier `G[R]` regular chico, y `F ≥ log` del
  propio Ramsey la puebla).

## 5. Verificación numérica (identidad + rondas por separado)

`codigo/medir_P7.py`: sobre instancias con `N_y` exacto conocido (`m = 20, 24`),
(i) verificar la identidad `Σ_T #R = N_y·C(y,t)` por enumeración completa;
(ii) medir la tasa de éxito de ronda 1 (defectos en rango) y la distribución de `#R`
válidos en ronda 2, libre y restringida a monocromáticos.

**Resultado (`m = 20`, `y = 10`, `t = 4`, enumeración completa, 4 casos):**

| instancia, `r` | identidad | tasa ronda 1 | `Σ_T #R` | `R` reg. interno | `R` mono |
|---|---|---|---|---|---|
| F10_0, r=3 | **OK** (9 = 9) | 0.820 | 1890 | 313 (17 %) | 49 |
| F10_0, r=4 | **OK** (1 = 1) | 0.991 | 210 | 38 (18 %) | 1 |
| F11_1, r=1 | **OK** (1 = 1) | 0.178 | 210 | 90 (43 %) | 80 |
| F11_1, r=2 | **OK** (32 = 32) | 0.749 | 6720 | 1626 (24 %) | 784 |

Lecturas: (a) la identidad clava exacta en los cuatro casos — la descomposición es
correcta; (b) ronda 1 es casi gratis en el target central, como decía la cuenta de §2;
(c) los `R` **internamente regulares** son el 17–43 % de los válidos, contra ~19 % de
fracción base entre 4-subconjuntos cualesquiera: la familia estructurada de §3 (plan B
incluido) **no está penalizada entre los válidos** — el sesgo de familia, que era el
riesgo genuino de §4, no aparece a esta escala.
