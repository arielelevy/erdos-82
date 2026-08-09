# (RAM) v2 bajo fuego: tres pasadas adversariales — una costura real, dos citas a blindar, y varios acarreos

**2026-08-09 (última hora).** Pedido: adversarial ×3 sobre la cadena completa de
(RAM) v2 antes de tratarla como paper. Metodología: cada pasada con una lente
distinta (lógica de la dicotomía / la rama GNNW / los eslabones viejos bajo el peso
nuevo). Resultado: **la arquitectura sobrevive las pasadas 1 y 2 con hallazgos
menores; la pasada 3 encuentra UNA costura genuina** que pasa a ser el ítem #1 de la
lista. Etiquetas: **HALLAZGO (crítico/menor) / PASA / ACARREO**.

## Pasada 1 — la lógica de la dicotomía

- **A1 (HALLAZGO menor, arreglable): el cuantificador de sub-hosts.** El perfil `F(t)`
  se necesita no sólo para el host: la maquinaria (Q) corre sobre sub-hosts `H_ac`.
  **Arreglo limpio**: `hom` es monótono bajo inducidos y `|H_ac| ≥ m/3` ⟹ si algún
  sub-host viola el perfil, GNNW corre en el sub-host y `hom(H) ≥ hom(H_ac) ≥
  (½+δ)(log₂m − O(1))` ✓. Pero el enunciado v2 debe **cuantificar el perfil sobre la
  familia polinomial de sub-hosts usados** — hoy no lo dice.
- **A2 (PASA)**: el doble uso de `δ` (en `y = c log₂m` y en la vara del boost) es
  consistente; AKS lineal ⟹ `log₂m = log₂n − O(1)` ✓.
- **A3 (PASA, y simplifica)**: la dicotomía no necesita C-Ramsey en ningún lado —
  `F ≥ hom` siempre; la rama GNNW concluye directo.
- **A4 (ACARREO)**: el margen estricto del paso (iii) del layercake pide
  `C_cake(t) += ε_margen`; la conjunta lo absorbe (`δ*` baja ~`ε/4`, sigue > 0.0192
  para `ε ≤ 0.02`). Llevarlo explícito.
- **A5 (PASA con cita)**: la potencia `t^ℓ` con `ℓ = w* ≥ y/2` — LA constante de la
  conjunta — está respaldada por el Lema W1 ya probado (`K_ℓ(D)/C(m,ℓ) =
  (1−2D/m)^ℓ(1+O(ℓ²/m))`, `ℓ = O(log m) ≪ √m` ✓). Citarla con ese error explícito.

## Pasada 2 — la rama GNNW

- **B1 (PASA)**: capa `[t,2t)` con fracción `> m^{−C}` ⟹ `m^{2−C}` pares ⟹ pivote ✓.
- **B2 (HALLAZGO — cita a blindar)**: uso **asimétrico** del Lema 11
  (`|X| = m^{1−C} ≪ |Y|`): tal como está citado, la hipótesis es sólo sobre el
  **producto** `|X||Y|` — plausible (la región `ℛ*` hace el trabajo), pero el verbatim
  salió de un fetch del HTML: **re-leer el PDF y verificar que no haya condición
  omitida sobre `|X|` o sobre el split** antes de que el paper dependa de esto.
  Ídem `L₀` y el `o(k)`.
- **B3/B4 (PASA)**: región interior + asintótica — sólo pueden mejorar.

## Pasada 3 — los eslabones viejos bajo el peso nuevo

- **C1 (★ HALLAZGO CRÍTICO — la costura (TD)×perfil).** La conjunta comparó
  `C_boost` contra las necesidades del **layercake/Ψ** — pero **(TD) tiene su propia
  demanda de energía** (`Σ_{|J|=w} S_J² ≤ C(m,w)·O(m)`), y el perfil que la conjunta
  tolera permite masa sesgada (p.ej. fracción `m^{−0.7}` a escala constante) que
  **rompe esa cota de energía** (`F₀·t²m² ≫ m`) sin ser pivotable
  (`m^{1−0.7} = m^{0.3}` compañeros: presupuesto GNNW insuficiente, `K·0.65 ≪ ½`).
  Zona expuesta: masa entre `m^{−1}` y `m^{−C_boost} ≈ m^{−0.5}` a escalas constantes.
  **Defensas candidatas (por orden)**: (i) el descarte de plantillas del ensamblaje —
  cada `J'` sesgada afecta sólo a las plantillas `(a,c)` con `J = J'Δ{a,c}` en su
  ventana, y la contribución individual es `t·m^{c−1−w_J}` ≪ 1: la suma sobre la masa
  sesgada tiene pesos `m^{−w_J}` que mis dos intentos rápidos de cerrar oscilan entre
  "absorbida" y "necesita `C' ≈ 1`" — **derivación fresca obligatoria, con los
  índices por escrito**; (ii) si no cierra: perfil de dos parámetros (escala × orden)
  con la demanda de (TD) como capa extra de la dicotomía, y ver si la rama
  estructural a masa `m^{−0.7}` da algo más débil que hom pero suficiente
  (¿(TD)-restringida a plantillas limpias?). **Hasta resolver C1, la v2 se etiqueta
  "arquitectura completa CON UNA COSTURA ABIERTA", no "molienda solamente".**
  > **► C1 RESUELTA (mismo día, `C1_energia_TD_2026-08-09.md`)**: la derivación
  > fresca muestra que la zona `m^{−1}…m^{−0.5}` rompía el *piso*, no la cadena —
  > el telescopio sólo pide `yε = o(1)` y hay holgura `m^{½}` (ε extra
  > `= t^{w/2}m^{−ρ/2}`, sin descarte de plantillas). La energía colapsa al perfil
  > de orden 2 (En-K) y el **Lema C1-E** (`16B̂²/m² − 1/m ≤ μ₂ ≤ 4B̂_spec/m`,
  > verificado 0 fallas) deja como residuo sólo masa **constante** a escala
  > `< 0.134` = la rama `B_spec`-grande YA declarada, ahora cuantificada
  > (rank `O(1)` por traza) con plantilla de cierre (estratificación + Mod-2),
  > compartida con C2.
- **C2 (ACARREO, mismo género)**: la uniformidad de `|𝒲(a,b)|` sobre plantillas — ya
  listada; resolver junto con C1 (comparten el mecanismo de descarte).

## Pasada extra (Ariel) — framing

- **F1 (HALLAZGO de framing, resuelto en el acto)**: "si la rama de `t` grandes se
  apoya en GNNW, ¿en qué sentido el mecanismo es no-Ramsey?" — la respuesta tiene que
  estar escrita en §0, no improvisada. **Hecho**: `teorema_RAM` §0.15 (tres capas: el
  número — supera lo que toda herencia de Ramsey puede dar; la herramienta vs el
  teorema — Lema 11 local con densidad garantizada, régimen por el que la cota global
  paga; y dónde vive la dureza — los hosts duros medidos son balanceados y caen en la
  rama de conteo). Fraseo blindado para el abstract incluido.

## Veredicto

```
Pasada 1 (dicotomía)        4 PASA · 1 menor (A1: cuantificar sub-hosts) · 1 acarreo
Pasada 2 (GNNW)             3 PASA · 1 cita a blindar (B2: Lema 11 asimétrico, PDF)
Pasada 3 (eslabones viejos) 1 CRÍTICO (C1: energía de (TD) vs perfil) · 1 acarreo
```

**¿Es un paper?** Sí — y probablemente dos: (1) **el teorema (RAM) v2** cuando C1
cierre y la molienda pase (el resultado principal: primera cota no-Ramsey,
incondicional, `δ ∈ (0.02, 0.03)`); (2) ya hoy, **la maquinaria es publicable por
partes** (umbral de swaps + Lema S1 + switching-(TD) + la dicotomía con GNNW como
motor estructural — el uso "local" del Lema 11 es un truco citable en sí mismo). Pero
la regla del proyecto manda: **C1 primero** — es exactamente el tipo de costura que
un referee encuentra, y la encontramos nosotros.
