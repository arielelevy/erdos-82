# El calco de GNNW: el Lema 11 es local, y la dicotomía por capas cierra SIN gap (solapamiento [0.14, 0.25])

**2026-08-09 (noche).** Lectura dirigida de GNNW (arXiv 2407.19026) con la pregunta de
`BOOST_ES_2026-08-09.md` §3.1. Resultado en cuatro pasos, con dos autocorrecciones de
la misma pasada registradas: (i) el **Lema 11 es local** — importa directo; (ii) la
dicotomía de UNA escala falla (tensión de exponentes — registrada); (iii) la conversión
sesgo→densidad es `½+t/2` (un factor 2 mejor que el primer cálculo); (iv) `K(p)`
computado con su propia región: **la dicotomía por capas cierra con solapamiento** —
sin gap — y el `δ` estructural alcanzable es `≈ 0.02–0.045`. Etiquetas: **Verificado
(lectura) / Probado / Cuenta (verificable) / Falla registrada**.

## 1. El Lema 11 de GNNW, verbatim — y la localidad — **Verificado**

> *"Let X,Y be two non-empty disjoint subsets of vertices of a complete graph with
> edges colored red and blue. We say that (X,Y) is a candidate."*
> *"(X,Y) is (k,ℓ,t)-good if X∪Y contains a red K_k or X contains a blue K_t or Y
> contains a blue K_ℓ."*
>
> **Lemma 11 (GNNW).** *"For all `0<μ₀,x₀,y₀,p<1` such that `x₀<p^{1/(1−μ₀)}(1−μ₀)`
> and `(x₀,y₀)∈ℛ*` there exists `L₀` such that for all positive integers `k,ℓ,t` with
> `ℓ≥L₀` the following holds. Let `(X,Y)` be a candidate such that `d(X,Y)≥p` and
> `|X||Y| ≥ x₀^{−k}y₀^{−ℓ}μ₀^{−t}` then `(X,Y)` is `(k,ℓ,t)`-good."*

`ℛ` = clausura de los `(x,y)` con `R(k,ℓ) ≤ x^{−k}y^{−ℓ}` asintótico (su Obs. 9);
`ℛ*` su interior — **bootstrapeable con su propio Teorema 1**
(`R(k,ℓ) ≤ e^{G(λ)k+o(k)}·C(k+ℓ,ℓ)`, `G(λ) = (−0.25λ+0.03λ²+0.08λ³)e^{−λ}`).

**Localidad ✓**: la hipótesis es sobre el PAR, no sobre el grafo. Con `k = ℓ = t = K`,
cualquiera de las tres ramas da `hom ≥ K`, presupuesto
`K ≤ (2−C)·log m / log(1/(x₀y₀μ₀))`.

## 2. La conversión sesgo → candidato — **Probado (dos líneas, ⚠ corregido ×2)**

Falla a escala `t` en `j = 2`: par `(u₀,v)` con `β̃ = t` ⟺ `D(u₀,v) = (½−t/2)m` (lado
cercano; complemento simétrico). Pivote `u₀`: sus `≥ m^{1−C}` compañeros forman `B`;
`z = fila(u₀)`, `Z = N(u₀)` (`|Z| ≈ m/2`, host casi-regular). Para `v ∈ B`:
`acuerdo(v,z) = m − D = (½+t/2)m`, y como `|N(v)| = |Z| = m/2(1±ε₀)`:
`acuerdo = 2·|N(v)∩Z|` ⟹ **densidad(v→Z) = ½ + t/2** por fila (⚠ el primer cálculo
decía `½+t/4`: factor 2 perdido, corregido con la identidad exacta
`|N(v)∩Z| = acuerdo/2`). El candidato `(B, Z)` tiene `d ≥ ½+t/2` y
`|B||Z| ≥ m^{2−C}/2`.

## 3. `K(p)` con densidad GARANTIZADA — **Cuenta (verificable numéricamente)**

Su 0.5192 diagonal **incluye el costo del caso `d < p`** (que un grafo arbitrario no
promete). Nosotros entregamos la densidad como hipótesis ⟹ optimizar
`max x₀y₀μ₀` sujeto a `x₀ < p^{1/(1−μ₀)}(1−μ₀)` y `(x₀,y₀) ∈ ℛ` (vía su `G`):

⚠ **TABLA PRE-FIX — MUERTA** (se conserva para trazabilidad; el bug era `λ > 1 ⟹
usar `λ·G(1/λ)`, no `G(λ)` — ver `perfil_capas` §5):

```
p          0.50    0.55    0.57    0.588   0.60    0.625   0.65    0.70
K(p)/log₂m 0.4929  0.5137  0.5220  0.5294  0.5344  0.5448  0.5552  0.5763     ✗ MUERTA
```

**Tabla vigente (post-fix, `K_p_gnnw.py` re-corrida 2026-08-09; reproducida en frío por
`integrar_constantes.py` con malla 10× más fina):**

```
p          0.50    0.55    0.567   0.588   0.60    0.625   0.65    0.70
K(p)/log₂m 0.5048  0.5279  0.5357  0.5453  0.5509  0.5624  0.5739  0.5971
```

Cruce con la vara `0.51929` en **`p ≈ 0.531`** ⟹ **zona boost: `t ≥ t_boost = 0.0626`**
a la vara (`p = ½+t/2`), y `t_boost = 0.0871` en el punto de trabajo `δ* = 0.0249`
(γ = 0.01), `0.1102` a `δ* = 0.0302` (γ = 0.005). ⚠ **El `t_b ≈ 0.134` de la versión
pre-fix está muerto**; ver `consistencia_post_centrado_2026-08-09.md` §4 para cuál de
los dos valores post-fix va en cada lugar. Sanity: `K(0.5) = 0.505 < 0.5193` —
consistente: su 0.5192 paga la dicotomía de densidad que nuestro candidato no paga.
Afinar el borde `ℛ*`/`L₀` es molienda declarada.

## 4. La dicotomía por capas: cierra SIN gap — **Cuenta + Falla registrada**

- **Zona libre del layer-cake (sin hipótesis)**: la capa de sesgo `t` contribuye
  `≤ t^ℓ` con `ℓ ≥ y/2` ⟹ exponente `(c/2)·log₂(1/t) ≥ c ⟺ t ≤ ¼` — para TODO `c`.
- **Zona boost (GNNW local)**: `t ≥ t_boost = 0.063` (a la vara) / `0.087` (en el punto
  de trabajo) con masa `> m^{−C(t)}`: `hom ≥ (1−C(t)/2)·K(½+t/2) > (½+δ)·log₂m`.
  *(⚠ corregido: decía `0.14`, tabla `K` pre-fix.)*
- **Solapamiento `[0.087, 0.225]`** (post-fix; era `[0.14, 0.25]`) — sin gap.
  (⚠ Registrada la falla del intento de una
  sola escala: momentos piden `C ≈ 0.8`, la extracción pivote pierde `(1−C/2)` — un
  umbral único no sirve a los dos lados; es la versión GNNW de la lección de la
  dicotomía métrica de T1.)
- **El `δ` de (RAM) queda capado por la rama estructural**: en la frontera
  `t₁ ≈ 0.22`: `K(0.61) ≈ 0.54` ⟹ `δ ≈ 0.02` (justo sobre la vara GNNW 0.0192 —
  fino); con `t₁ = 0.25` y presupuesto casi pleno, hasta `δ ≈ 0.045`. La ventana
  final de (RAM) incondicional: `δ ∈ (0.02, ~0.04)` — **más angosta que la
  condicional (0.131) pero positiva y publicable**.

## 5. Qué queda (todo molienda o lectura dirigida, cero ideas nuevas)

1. Afinar `K(p)` (óptimo exacto de `(x₀,y₀,μ₀)`; chequear `ℛ*` interior y `ℓ ≥ L₀`
   en el rango usado) — computable con 30 líneas de código sobre su `G`.
2. El caso `j ≥ 4` (DIC-C/desdoblamiento a `j = 2`) y el lado anticorrelacionado
   (color azul — el Lema 11 ya es bicolor).
3. Reemplazar (H̄-final) por el **perfil de capas** `F(t)` en H-cola y en el enunciado
   del Teorema (RAM); la cuenta del solapamiento con constantes (el margen del cake en
   `t₁`: `(c/2)log₂(1/t₁) − c` contra las constantes de Ψ).
4. La pérdida `o(k)` de GNNW y el `t` del Lema 11 (`ℓ ≥ L₀`): impactan sólo el `−O(1)`
   del enunciado final.

```
Lema 11 local                       VERIFICADO   verbatim, sin hipótesis global
Sesgo t ⟹ candidato d = ½+t/2       PROBADO      dos líneas (corregido ×2 en la pasada)
K(p) con densidad garantizada       CUENTA       post-fix: cruce en p ≈ 0.531;
                                                 K(0.625) = 0.5624
Zona libre del cake t ≤ ¼           PROBADO      (c/2)log₂(1/t) ≥ c, sin hipótesis
Dicotomía por capas                 CIERRA       solapamiento [0.087, 0.225];
                                                 δ ∈ (0.02, ~0.03) (conjunta corrida)
Molienda §5                         PENDIENTE    afinado numérico + j≥4 + constantes
```

**La foto**: (H̄-final) **deja de ser una hipótesis** — se disuelve en una dicotomía
con las dos ramas demostrables: sesgos chicos los mata el layer-cake solo, sesgos
grandes los convierte el Lema 11 de GNNW (local, citado) en `hom > (½+δ)log₂m` vía el
pivote. **(RAM) incondicional queda a molienda declarada de distancia** — por primera
vez sin ninguna hipótesis con nombre.

> ⚠ **Corrección de la misma noche (`perfil_capas_2026-08-09.md`)**: el "sin gap" de
> arriba vale en la frontera baja; la cobertura en la cola alta (`t ∈ [0.5, 1)`) y el
> `δ*` final dependen de la potencia por nivel del cake (`ℓ = y−w`): la conjunta
> `(w,t)` — computable, criterio prefijado — decide entre `δ* ≈ 0.03` (publicable) y
> `≈ 0.017` (subsumido). Ver esa nota antes de citar la ventana.
