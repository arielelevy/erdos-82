# (EQ) y T2 después del flujo: el cuarto acceso y la dicotomía contraer-o-contar

**2026-08-08 (noche, apertura de la línea #82).** Pregunta: ¿el trabajo de hoy (flujo de
switching, umbral, Lema E) muerde en las dos piezas del tamaño de #82 — (EQ) en `t ≪ k` y
T2? Respuesta: sí en las dos, y las dos convergen al **mismo núcleo**. Etiquetas:
**Reducción / Esquema / Abierto** — acá no hay nada Probado todavía; es el mapa de ataque.

## 1. (EQ): por qué el flujo es un CUARTO acceso, distinto de los tres muertos

Recordatorio ((EQ), síntesis §2–4): ronda 2 debe realizar `Σ_{u∈R} χ_u = target ∈ Z^k`,
con `χ_u ∈ {0,1}^k` las columnas del pool `P` (`|P| = M = m^{1−o(1)}`), `|R| = t = Θ(log m)`
forzado, `k ≈ y = g(m)` con `g = ω(log)` (la vara baja). Los tres accesos murieron por el
régimen `t ≪ k`: arcos menores (`η ≳ k/t` imposible), inclinación (deja el CLT local en
dim `k`), greedy (condicionamiento secuencial: `(1−q)^{−z}`, `z → k`).

**El flujo sobre `Z^k`**: niveles `‖δ‖₁` (déficit respecto del target), movimientos =
`j`-swaps de `R` (cambiar `j` vértices), identidad de doble conteo idéntica a la de (RAM).

- **Grueso (Esquema, fácil)**: con `‖δ‖₁` grande, los déficits por coordenada son `±Θ(√t)`
  y una diferencia de columnas genérica desciende con probabilidad `≈ ½` y paso `Θ(√k)`:
  la mitad de los 1-swaps bajan. Sin fosos posibles lejos del fondo.
- **El fondo, y el dial `j` (la novedad)**: cerca de `δ = 0` los movimientos deben ser
  **diferencias ralas**, y pares de columnas Hamming-cercanos exigen birthday
  `M² ≳ 2^k` — falla para `k = ω(log m)`. Pero un `j`-swap dispone de `M^{2j}` combinaciones
  contra `2^k`: factible sii
  ```
  2j·log₂ M > k    ⟺    j > g(m)/(2 log₂ m) .
  ```
  Con la **vara baja** `g(m) = log m·loglog m`: `j* ≈ (loglog m)/2` — movimientos de tamaño
  `loglog m` sobre un `R` de tamaño `log m`: **locales**. La identidad del flujo funciona
  con cualquier move-set; el greedy no tenía este dial (secuencial, `j = 1` y condicionado)
  y los accesos analíticos tampoco (globales, sin noción de move).

> **Reducción (la forma del cuarto acceso).** (EQ) con `g ≤ t·log m` queda reducida a:
> **abundancia de `j*`-movimientos descendentes por nivel**, en promedio sobre el nivel —
> un conteo birthday de combinaciones de `2j*` columnas contra patrones ralos prescritos,
> sobre el pool del host determinista. El presupuesto de entropía cierra exactamente en
> `g = O(log² m)`, y la vara baja pide apenas `ω(log)`: **hay un factor `log/loglog` de
> holgura**.

**Abierto (el núcleo)**: ese conteo birthday sobre un host determinista es — otra vez —
no-degeneración/anticoncentración de patrones de columnas, en versión **cociente por
nivel** (lo que el switching necesita), no absoluta. La misma familia que M2-min.

⚠ Cauteloso con dos cosas: (i) el conteo interno de `R` (familia tripartita E1) tiene que
convivir con los `j`-swaps — verificar que el move-set preserve la estructura `C⊔M⊔I` o
generalizar E1; (ii) `t ≥ 2s+2` del Teorema 1 fija `t = Θ(√(y log y))`… revisar: en la
síntesis `s = √((y/2)ln 4y)` ⟹ `t = Θ(√(y log y))`, **no** `Θ(log m)` — para `y = log·loglog`
da `t ≈ log^{1/2+o(1)} m`: el presupuesto `2j log M > k` con ese `t` sigue cerrando
(`j* ≈ k/log m` y `j* ≤ t` ⟺ `g ≤ t log m = log^{3/2+o(1)} m` ✓). Los exponentes exactos
van en la pasada formal.

## 2. T2: la dicotomía contraer-o-contar (Reducción propuesta)

T2 pedía: todo host de spread `> 1` admite un paso `(ρ,θ)` de pendiente `p > 1`. La
selección aleatoria da `p = 1` clavado; batirla exige **sesgo de codegrees** (elegir qué
pelar mirando a quién le baja el grado). El caso duro: hosts **codegree-balanceados**,
donde no hay sesgo que minar — y ahí "no hay teorema jumbled ⟹ F grande" (cerrado en MAPA §4).

**Pero hoy tenemos el modelo del determinante** (§4octies): el conteo de conjuntos
regulares está gobernado por `σ² − ρ` con `ρ` = covarianza de codegrees. La observación:

> **El parámetro que mata el peeling sesgado es el mismo que habilita el conteo.**
> Codegree-balance ⟹ `ρ` degenerada/plana ⟹ la fórmula `(*)` del determinante corre sin
> degeneración ⟹ el conteo directo de regulares en ESE host da `F` grande sin contraer.

> **Dicotomía contraer-o-contar (por host, no universal).** O bien el host tiene
> desbalance de codegrees explotable (⟹ paso de contracción con `p ≥ 1+ε`, T2-para-este-
> host), o bien es codegree-balanceado (⟹ `(*)` aplica y `F ≥` el conteo CLT, sin
> necesitar T2). La arquitectura de dos fases no necesita que T2 valga siempre —
> necesita que **cada host pierda por una de las dos ramas**.

Esto reformula T2 de "teorema universal de contracción" (evaluado como comparable a #82) a
un **trade-off cuantitativo**: definir el parámetro de balance `B(G)` (la anisotropía de la
matriz de codegrees), probar "B grande ⟹ pendiente `1+ε(B)`" (peeling dirigido, N9) y
"B chico ⟹ `(*)` sin degeneración" (el núcleo de nuevo). **Abierto**: la zona media de `B`,
y la formalización de ambos extremos.

## 3. ★ La convergencia: un solo núcleo para todo

```
(RAM)  M2-min:      cocientes de familias ventana-1        ← no-degeneración (débil)
T1:    escalera:    ventana k → k−1 iterada                ← no-degeneración (media)
(EQ):  cuarto acceso: birthday de j*-columnas por nivel    ← no-degeneración (cociente)
T2:    rama contar:  (*) sin degeneración en B chico       ← no-degeneración (espectral)
```

**Todas las rutas de #82 que este proyecto tiene vivas terminan en la misma familia de
enunciados**: anticoncentración/no-degeneración de patrones (grados o columnas) sobre
hosts deterministas C-Ramsey, siempre en versión cociente o ventana — nunca la absoluta
que hizo imposible a T1 durante semanas. El ataque es **R2** (degeneración ⟹ relación
modular `M_q` ⟹ coset ⟹ `hom` grande ⟹ contradicción Ramsey), con el arsenal modular del
proyecto (identidad `F = M_{q*}`, Fourier sobre `Z_q`, catálogo negativo) como munición, y
KSSS como el precedente escalar de que esta familia de enunciados ES demostrable.

**Cómo ayudo yo, concretamente, en la sesión que arranca**:
1. **R2 con todo**: es el nodo que desbloquea las cuatro rutas a la vez. Primer objetivo:
   el caso más débil de todos — cociente, ventana 1, dim 1 de degeneración (`q` primo
   chico) — enunciarlo, atacarlo, y medir en los grafos regenerados si alguna degeneración
   `q ≥ 3` aparece siquiera empíricamente (predicción: no; el catálogo dice mod 4 no
   restringe).
2. **La pasada formal del cuarto acceso** (§1): parámetros exactos, E1 vs `j`-swaps.
3. **`B(G)` para T2**: definirlo, y medirlo en los minimizadores (barato, local).
4. Los frentes `[CL]` cuando la máquina se libere, y la Ruta B (N2/N3) en paralelo.
```
