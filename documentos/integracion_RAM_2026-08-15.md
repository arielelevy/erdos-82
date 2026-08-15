# Pase en limpio de (RAM), primera pasada: un hallazgo REAL (el piso de β_c) — el rebanado baja a Esquema fuerte, con reparación L² de plantilla

**2026-08-15.** Primera pasada del pase en limpio de integración (el checklist
enunciado-por-enunciado que el estado venía pidiendo). Resultado: **la interfaz más
cargada de la cadena tiene un defecto real** — la forma por-instancia
`β_c ≤ β₂^{|c|/2}` que `TRANS_rebanado` §0 declara como hipótesis es **insatisfacible a
orden ≥ 3 para todo host** (el piso CLT no decae con el orden; medido, PL1) — y una
**delimitación precisa**: nada de la maquinaria nueva (SMOOTH, E.2, H-cola, H̄) la
consume; sólo el rebanado (y sus herederos directos) necesita re-redactarse en L², con
instrumentos ya probados. Etiquetas: **Medido (PL1) / CORRECCIÓN de etiqueta
(TRANS_rebanado: Probado-condicional → Esquema fuerte) / Esquema fuerte (la reparación
L²)**. Verificación: `pase_limpio_floor.jl`. Estado global: `estado_2026-08-09.md`.

## 1. El hallazgo (PL1, criterio prefijado) — **Medido**

`β_c(H) = (1/m)|Σ_{u∉c} Π_{v∈c} z_v(u)|` es una suma de `m` términos `±O(1)`: su valor
típico es `Θ(m^{−1/2})` **en todo orden** — el piso CLT, el mismo que la media probada
ya mostraba (`Hw_cuantificada` §1: `E[β_w] ≤ m^{−1/2} + poly·(1−2ε₀)^{w/2}`). Medido
(gnp 2048, 2000 muestras/orden):

```
 w    mediana/piso   max/piso    lo que exige β₂^{w/2} (β₂ = m^{−1/2})
 2      0,66           3,8         1,0     ✓ compatible
 3      0,68           4,6         0,15    ✗ la mediana la viola 4,5×
 4      0,65           3,2         0,022   ✗ 30×
 5      0,66           3,3         0,003   ✗ 200×
 6      0,69           3,7         0,0005  ✗ 1400×
```

⟹ **la hipótesis `β_c ≤ β₂^{|c|/2}` para todo `c` (TRANS_rebanado §0) es falsa a orden
≥ 3 en cualquier host** — no es una hipótesis fuerte: es vacía. El lema del rebanado es
válido como implicación, pero su condición no la cumple nadie. (La regla del repo sobre
etiquetas obliga a esta corrección: condicional-a-vacío no es Probado-condicional útil.)

## 2. Delimitación: qué consume esa forma y qué NO

**NO afectados** (consumen promedios de ensamble o la cola, que son objetos distintos):

- **(SMOOTH) entero, el ensamble y E.2**: `bias_T`, `corr_T` son **U-estadísticas**
  (promedios sobre placements) — su decaimiento por orden es real (`m^{−s/2}`-género,
  mejor que el `β₂^{s/2}` que se les pide) y el centrado por tipo de slot es exacto.
- **H-cola/`Hcola_induccion`**: entrega umbral PLANO `m^{−γ′}` con `γ′ < ½` —
  floor-compatible por diseño (por eso es plano). Los momentos usan `β̃_J` estático con
  Krawtchouk, no la forma por-instancia.
- **(H̄) espectral (B.1/B.2)**: Frobenius y Krawtchouk, sin forma por-instancia.
- La capa 2 (gap de gemelos, para TODO par): orden 2, donde el piso es compatible. ✓

**AFECTADOS** (usan la forma por-conjunto-fijo a orden alto, con desigualdad triangular
término a término):

- **`TRANS_rebanado` (i)–(iii)**: las series `Σ_s C(L,s)(1,1·β₂^{1/2})^s` suman valores
  absolutos por conjunto `S ⊆ L`; con el piso real, `Σ_s C(L,s)·1,1^s·m^{−1/2} ≈
  m^{1,07c−1/2}` — **diverge para `c > 0,467`** (la cadena vive en `c ∈ [0,52, 0,556]`).
- Por herencia: **colapso-instancia**, y los consumos de `EB_Psi` §4 escritos en esa
  forma. (E.2 los cita como "el (iii) del rebanado" para su expansión externa: heredará
  la versión reparada; su parte espectral no se toca.)

## 3. La reparación: la cancelación sobre `S` es un Parseval de sublático — **Esquema fuerte**

El error de la serie es el triángulo: los `C(L,s)` términos de orden `s` tienen SIGNOS,
y su suma señalada concentra a `√(C(L,s))·piso`, no `C(L,s)·piso`. La forma correcta:

```
R = Σ_{S≠∅} w_S·T_S ,   |R| ≤ √(Σ_S w_S²) · √(Σ_{S⊆L} T_S²)          (Cauchy–Schwarz)
Σ_{S⊆L} T_S² = 2^{|L|}·Σ_{clases de traza de L} (suma de clase)²      (Parseval del
                                                                       sublático — el
                                                                       instrumento
                                                                       auto-similar de
                                                                       S2 §3, EXACTO)
```

- `Σ_S w_S² ≤ Σ_s C(L,s)(1,1/2)^{2s}·(Πμ)² = (1+0,3)^L(Πμ)²` — geométrico chico.
- Las sumas de clase son desviaciones centradas por clase (`~√(tamaño de clase)` con
  clases `~m·2^{−L}`) ⟹ `2^L·Σ_cl(·/m)² = O(2^L·2^{−L}·m^{−1}·polylog)`-escala ⟹
  `|R|/(mΠμ) = O(1,15^L·m^{−(1−c)/2}·polylog) = m^{−(1−c)/2+0,1c+o(1)} → 0` para
  `c < 0,78` — **converge donde la cadena vive**, con margen.
- Las consecuencias (i)/(ii)/(iii) del rebanado se re-derivan con `f ≡ 1`, `f = ε′_v`,
  `f = Z_c` igual que ahora, cambiando sólo el paso de la serie. La estructura
  determinista ("sin unión", §2(iv)) se conserva: C-S y el Parseval son deterministas.
- La hipótesis corregida del stack: **`β_c ≤ β₂^{|c|/2} + m^{−1/2+γ″}` (con piso)** para
  las formas por-instancia, más la concentración de clases que el Parseval usa (misma
  familia que (S2)/(H-cola), ya probada en media y cola).

**Todos los instrumentos existen y están probados** (C-S, Parseval de sublático exacto
= S2 §3, concentración de clases = el rebanado-(i) reparado se usa a sí mismo por
inducción en `|L|` — la auto-similaridad de siempre, ahora en L²). Es redacción con
plantilla, no idea nueva — pero es EXACTAMENTE el género de redacción donde la moneda
apareció cinco veces: **se escribe adversarial, y se re-verifica la identidad del
sublático en código antes de creerla.**

## 4. Tablero corregido (las etiquetas que cambian)

```
TRANS_rebanado (i)–(iii)      Probado-cond. → ESQUEMA FUERTE (reparación L², §3)
colapso-instancia             hereda: Esquema fuerte hasta la reparación
(EB-cond) vía rebanado        ídem (la reducción en sí no cambia)
E.2 (parte "rebanado-(iii)")  hereda la versión reparada; parte espectral intacta
Todo lo demás de la jornada   SIN CAMBIO (SMOOTH, ensamble, H-cola, B.1/B.2, S3b)
```

**Lo que queda por probar en (RAM), actualizado y en orden**:
1. **La reparación L² del rebanado** (§3) — el ítem nuevo #1, con plantilla.
2. El resto del pase en limpio (quedan por auditar: RATIO_EQ→SMOOTH, la interfaz
   (S3)→(RATIO-EQ), TRANS-compatible/JT-2, y la arquitectura de consumo de (H̄)).
3. El frente de clase (AKS/dicotomía ⟹ `B_spec`, gemelos, normalización).
4. Gatear la cuenta incondicional de la Rama D; menores (DIC-P, `K(p→1)`).

El estado global vive en `estado_2026-08-09.md`.
