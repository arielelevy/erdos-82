# (SW-2) — estado del ataque (26/08, noche) — ⚠ SUPERSEDED por `vara_sw2_probado_2026-08-27.md`

> **27/08**: el mecanismo de acá quedó probado (caso típico), testeado a `k=20`, y el
> punto de verificación pendiente resuelto en forma de fracción. Leer la nota del 27/08;
> ésta queda como registro del estado intermedio.

> **Qué es esto.** Estado de trabajo del ataque a (SW-2) — el único residuo técnico de (n3)
> según `vara_n3_decorrelacion_2026-08-26.md` §3bis/§4. NO es una prueba: es el mecanismo
> encontrado, el punto de verificación pendiente, y el plan de test. Etiqueta: **Esquema
> (sin escribir, sin testear)**.

## 0. El enunciado a probar

(SW-2) de `vara_n3_decorrelacion` §3bis: en la fibra ventana `𝒲_H`, la clase excepcional
`{G : e(N(v₁),N(v₂)) ≥ (1−δ)|N(v₁)||N(v₂)|}` (vecindades casi-bipartito-completas) tiene
fracción `≤ e^{−c₃k}`.

## 1. El mecanismo encontrado (dos piezas, y cómo se combinan)

Reducción previa: condicionar además en las FILAS de `v₁,v₂` (sub-fibra: `N₁ = N(v₁)`,
`N₂ = N(v₂)` fijos como conjuntos) y probar la rareza uniforme por sub-fibra; promediar.
Con `D = N₁∩N₂`: si `|D| ≥ δ₁k`, casi-bipartito-completo implica casi-clique en `D`
(mismo tipo de enunciado con `Π = pares de D`); si no, tomar `A = N₁∖(D∪S₀∪{v₂})`,
`B = N₂∖(D∪S₀∪{v₁})` disjuntos, `Π = A×B`, `P = |Π| = Θ(k²)`.

**Herramienta**: switching MONÓTONO en `s = e_Π(G)`, con 2-switches que **preservan todos
los grados exactamente** (borrar `xy, uw`; agregar `xu, yw`) ⟹ se queda en la clase ventana
SIN relajarla (mejor que el flip de §3bis, que relaja `±t`), y en la fibra si los cuatro
vértices evitan `{v₁,v₂}` y ningún par tocado es `S₀`-interno.

**Pieza 1 — la inanición del backward (el slack `1/δ`).** Comparando `𝒲_s` con `𝒲_{s−1}`
en el rango excepcional `s ≥ (1−2δ)P`:
- forward (baja `s`): elige un par cruzado ADYACENTE — hay `≈ s ≈ P` — más una segunda arista;
- backward (sube `s`): DEBE elegir un par cruzado NO adyacente — hay `≤ P−s+1 ≤ 2δP`.
⟹ el cociente por paso trae un factor `s/(P−s) ≳ 1/δ` ⟹ cualquier guerra de constantes
`O(1)` en los conteos de obstrucciones se compra eligiendo `δ` chico. Encadenando
`Θ(δP) = Θ(k²)` pasos el déficit es `e^{−Θ(k²)}` (mucho más que el `e^{−ck}` pedido).

**Pieza 2 — el presupuesto de grados mata la obstrucción del forward (SOLO en clase
casi-regular).** La guerra real está en acotar por abajo el conteo forward: el movimiento
natural «borrar cruzada `xy` + cruzada `uw`, agregar `xu ⊂ A`, `yw ⊂ B`» (baja `s` en 2,
no crea cruzadas) exige `x≁u`, `y≁w`, y sus malas elecciones son
`≤ 2e(A,A)|B|² + 2e(B,B)|A|²` contra un total `≈ s²`. En general `e(A,A)/|A|²` puede ser
`Θ(1)` y la cuenta no cierra. **Pero si la ventana es casi-regular** (todas las `γ_u` en una
banda de ancho `O(1)`—`O(w)` alrededor de un `q` común, como en `exacto_w2`: ancho ≤ 2),
el excepcional COME el presupuesto: `e(x,B) ≥ (1−√δ)|B|` con `|B| ≈ γ ≈ q` deja
`e(x, A∪R) ≤ δq + O(1)` ⟹ `e(A,A) ≤ δq|A|` ⟹ fracción mala `≤ O(δ)` — el forward NO se
puede inanicionar. Igual del lado `B`. ⟹ en el régimen casi-regular las dos piezas cierran
el paso `|𝒲_s| ≤ O(δ)·|𝒲_{s−1}|` y (SW-2) sale con `e^{−Θ(k²)}`.

## 2. ⚠ EL PUNTO DE VERIFICACIÓN PENDIENTE (antes de escribir nada como prueba)

**¿La clase ventana de la aplicación (n3) es casi-regular?** En `exacto_w2` (w=2) sí:
`γ_u = q+1−a_u−b_u`, dispersión ≤ 2. Con `w` anclas la dispersión es `≤ w+O(1)`. La
hipótesis escrita en `vara_n3_decorrelacion` §3bis dice sólo «rango MW
(`ε₀k ≤ γ_u ≤ (1−ε₀)k`)» — si en la aplicación real las `γ_u` pueden VARIAR `Θ(k)` entre
sí, la Pieza 2 NO alcanza y hay que sub-case-ar (o la clase excepcional es infactible por
grados — chequear: casi-completo `A→B` exige `γ_x ≥ (1−√δ)|B|` para la mayoría de `A`;
si los `γ` chicos coexisten con `|B|` grande, la fibra excepcional es VACÍA y no hay nada
que probar). **Acción**: releer `vara_1r_tipico` §3–4 y `vara_teorema_ensemble` para fijar
el ancho de ventana real del puente típico; el grep rápido fue inconcluso.

Pendiente también: el caso solape (`|D| ≥ δ₁k`, casi-clique en `D`) con su propio
presupuesto — mismo mecanismo, contabilidad distinta (las aristas que salen de `D`).

## 3. Plan de test (criterios a fijar ANTES de correr)

Exhaustivo `k = 7` sobre el ensemble `exacto_w2` (reusar `vara_sw2_excepcional.py` /
`vara_n3_fibras.py`):
- (T1) el cociente por paso `|𝒲_s|/|𝒲_{s−1}|` en el rango alto de `s` debe ser `≤ O(δ)`
  (testear la forma `≈ (P−s)/s · cte`, no sólo «chico»).
- (T2) el conteo forward del movimiento cruzada+cruzada: fracción de elecciones obstruidas
  `≤ O(δ)` sobre los `G` excepcionales que existan a `k=7` (si no hay, reportar vacío —
  consistente con infactibilidad, no con el lema).

## 4. Estado

```
mecanismo (2 piezas)            IDENTIFICADO, no escrito
hipótesis casi-regular          SIN VERIFICAR en la aplicación  ← primer paso al retomar
caso solape D                   sin contabilidad
tests T1/T2                     sin correr
```

Nada de esto cambia etiquetas del repo: (SW-2) sigue **ENUNCIADO, sin escribir**.
