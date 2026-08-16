# El recorrido de simplificación pre-manuscrito: ε₂ ≡ Q (el hallazgo mayor), dos lemas maestros, y la cadena en 6 lemas con UNA hipótesis de host

**2026-08-15.** Síntesis de las tres ramas de simplificación (A: SMOOTH/ensamble;
B: H-cola/rebanado/árbol; C: espectral/dicotomía) + los chequeos de no-pérdida del
padre. Resultado: **el camino crítico probabilístico de (RAM) baja de ~11 lemas con 2
hipótesis nombradas a 6 lemas con 1 hipótesis de host (gap de gemelos)** — sin pérdida
de fuerza en ningún enunciado, con cada fusión chequeada y tres "simplificaciones"
tentadoras ENTERRADAS con contraejemplo. Es el plano del manuscrito.

## 1. ★★★ EL HALLAZGO MAYOR (rama B): `ε₂(F) ≡ Q(F)` — verificado, adoptado

La energía de (EB-Ψ) **es** el χ² de trazas con `L = F`:
`ε₂(F) = Σ_π N_π²/(M²μ_π) − 1 = Q(F)` — álgebra de dos líneas (`ΣN = M`, `Σμ = 1`)
que nadie había nombrado, doblemente verificada por separado (E3 caracteres 1,6e−15;
PL2 celdas 1e−14) y ahora **cruzada en el mismo (host, F): dif. rel. 1e−15 en ℓ = 6 y 8,
con las convenciones reales** (chequeo (i) ✓). Consecuencias:

- **El enunciado por-nivel de (EB-Ψ) sale en UN paso**: `E_F[Q] ≤ (2(1−ε₀))^ℓ/m·polylog`
  (L2.2-apretado) + Markov ⟹ "`ε₂(F) ≤ 2·2^ℓ/m_j` para todos salvo `m^{−δ}`". Y la
  versión condicionada del árbol es directamente A.1 (Frobenius restringido) + Markov.
- **Salen del camino crítico**: el Teorema H-cola completo (ronda única, side-swap,
  capa por niveles), el colapso-instancia, y **toda la hebra (H̄)/B.2/descarga
  espectral** — su único consumidor era la capa por niveles. Van a apéndice como
  redundancia y registro (chequeo (ii): grep sin consumidores residuales ✓;
  chequeo (iii): convenciones de `q_v` coinciden ✓).
- **Repara un hueco heredado**: `EB_Psi` §4 probaba `ε₂ ≤ 2·2^ℓ/m` vía la forma
  `β_w ≤ β₂^{w/2}` — la insatisfacible de PL1. La ruta `Q` lo re-prueba sin ella.
- Los frentes de los bancos (T2) quedan sólo: gemelos + `B_spec`.

## 1bis. ⚠⚠ REVISIÓN POR EL GATE ADVERSARIAL (15/08 noche) — leer con §1 y §2

**Lo que se confirma y se refuerza**: `ε₂(F) ≡ Q(F)` es **correcta y más fuerte de lo
declarado** — no es "álgebra de dos líneas" sino **`β_c = T_c/n` coeficiente a
coeficiente** (un renombre, `1e−16`).

**Lo que hay que corregir de §1**:
- ⚠ **"sale en UN paso" es falso**: el cuantificador por-nivel pide **DOS Markov** (sobre
  `F` y en masa sobre celdas).
- ⚠ **El enunciado por-nivel está sobre-declarado**: `ε₂ ≤ 2·2^ℓ/m_j` sale limpio **sólo
  en el nivel 0**; en el árbol la ruta pasa por A.1 y entrega **`m^{0,091}·2^ℓ/m_j`**. El
  consumidor lo tolera (`0,5356 + 0,0914 < 1`), pero el enunciado publicado es **más
  fuerte que la ruta**.
- ⚠ **Falta un puente**: la identidad exacta `Q(L∪F)` por celda que hace usable `ε₂ = Q`
  en el árbol **no está escrita en ningún documento** (verificada a `0,00e+00`).
- ⚠ **"repara un hueco heredado" → lo MUEVE, no lo elimina**: el hueco de `EB_Psi` §4 y el
  de PL1 son **el mismo hueco sobre el mismo objeto**.
- ⚠ **La derivación del bullet cita el apretón REFUTADO** esa misma noche. Reescribir.
- ⚠⚠ **Sacar H-cola del camino crítico NO es legítimo como está escrito**: `δ*` se calcula
  con el `γ` del layer-cake (`conjunta.jl:99` usa `cake(s,t,c,gam) + 4gam`), y `δ*` se
  mueve **2,5×** entre `γ=0,02` y `γ→0`. El **teorema** H-cola puede irse; el
  **bookkeeping del layer-cake no** — o va al cuerpo, o `δ*` se re-deriva sin él.
  ⟹ **borrar "grep sin consumidores residuales ✓"**: falla en tres lugares (Lema D, el
  layer-cake, y B.1 vía la reparación de E.2).

## 2. Los lemas maestros (ramas A y C, unificados)

> **★ LA CADENA BAJA DE 6 A 5 LEMAS MAESTROS** (gate 15/08, adoptado):
> **LM2 (recurrencia de Krawtchouk / BK-K.1) sale**: el **Lema M** (acoplamiento
> con/sin reemplazo, 3 líneas) **lo subsume**, con **mejor constante** (`s(s−1)M^s/n` vs
> `2s²M^s/n`) y **sin** la condición `2(w−1)² ≤ n` — 10.320 casos exactos, 0 fallas.
> Desaparecen la recurrencia de tres términos y **HE3**.
> **Arquitectura final**: *una identidad graduada (**LM1**) + una transferencia
> grado-`s` ← grado-1 (**Lema M**) + un input de host (energía de grado 2 = Frobenius =
> `B_spec`) + Markov (**LM4**)*. HE2 **es** LM1 con ±1, así que el Apéndice C deja de
> necesitar identidad propia.
> ⚠ **Límite de la unificación**: **BK-K.2 (Schur/λ_max) NO se toca** — matarlo con la
> identidad de grado 2 **pierde un factor `√m`** (medido `‖H‖_F/λ_max = √m/3` en cuatro
> escalas). La unificación cubre identidades y energías `ℓ²`, **nunca** formas cuadráticas
> dirigidas.
> **También salen**: `L2.2′` como entrada propia (es LM1 + transferencia sobre `ζ_v/2`),
> el **Lema W-max** (corolario de `ζ_v = θ_v z_v`), `ζ_v`/`γ_T` como nombres, y
> **W1-central** (sin consumidor **y** dominado por el **Lema W1** del 08/08 para todo
> `ℓ ≥ 2`, cociente 0,86 → 0,0012). **Entra**: el Lema W1 de R2 (hoy no está en el
> checklist), con su condición `Y ≤ M/8`.
> **Y R′(iii) sale**: es **el mismo enunciado que A.1** y estrictamente **peor** (paga
> `m^{2δ}`, no `m^{o(1)}` como está escrito) ⟹ el árbol se escribe con A.1 + Markov una
> sola vez.

- **LM1 — Parseval de trazas ponderado** (la identidad maestra, 4 ropajes):
  `Σ_{S⊆L}T_S(f)² = Σ_τ(Σ_{celda}f)²/p_τ`. Corolarios de una línea: `Q`/ε₂/R′(i)
  (`f ≡ 1`), R′(ii)(iii) (`f = ε′_v, Z_c`), S2.1/Parseval y el auto-similar de S2 §3
  (`q ≡ ½, f = ξ`). ⚠ Precisión obligatoria: la anulación exige `q` uniforme en `u`
  dentro de la población sumada (puede depender de `v`) — el caso por-pares se enuncia
  **por clases de modulación** (como FRV1 lo computó); por-par sin partición es falso.
- **LM2 — la recurrencia de Krawtchouk** (1 lema, 2 corolarios: BK-K.1 y W1-central)
  + **Lema M adyacente** (el análogo acotado; NO se unifica — Newton no colapsa para
  variables generales, chequeado).
- **LM3 — el Lema E de energía espectral** (rama C, 4 incisos: Frobenius-operador /
  potencias con techo / conteo de pares / conteo de espectro): subsume B.1, la cuenta
  de L2.2, A.1-restringido y F.1 — cinco pruebas dispersas, una desigualdad. (B.2 ya
  no está en el camino; queda como corolario en el apéndice espectral.)
- **LM4 — Markov masa-típico** (el motor del cuantificador "todos salvo `m^{−δ}`",
  enunciado una vez).
- **Motor Gram** (BK-K.2/3: PSD + Schur + `ξ⊥1`): se enuncia una vez, se consume en
  S2b-media y en la clase bilateral de E.2. ⚠ **Schur es insustituible** en
  `2 ≤ w ≪ log m` (rama A lo intentó matar con Frobenius puro: pierde los órdenes
  intermedios — enterrado).

## 3. Hipótesis: dónde muerde cada una (la tabla del manuscrito)

```
Identidades (LM1, LM2, M, S1.1)     NINGUNA — álgebra exacta
B_spec                              lo ENTREGA el corte de (F-recentrado) (F.4)
Gap de GEMELOS (la única de host)   muerde en TRES lugares: max|w̄| de L2.2-apretado ·
                                    el colapso por-vértice de MX · la constante γ₀ del
                                    cake (el load-bearing cuantitativo de δ*)
Banda / normalización               esquinas (1,09/1,2) + la entrega AKS (probada)
```

⚠ Enterrados (rama C, con chequeo): quitar gemelos de T1 vía bancos (capea `δ` en
`δ′ < δ*` — T1 sería falso); borrar clusters de casi-gemelos por energía
(`Σk² ≤ m·polylog` no impide `Σk ≈ m`); y (rama B) aplicar el apretón de gemelos a A.1
(el Gram restringido a la celda puede concentrar acuerdo — la esquina cruda `1,2` de
A.1 se queda, absorbida por el margen 0,07 vs 0,22).

## 4. Mejoras adoptadas a (F-recentrado)

- **F.2 en forma BORRADO** (rama C): en vez de tipicidad para los localizados,
  eliminar la unión de soportes (`o(m)` vértices; `log₂` se preserva) y re-centrar sólo
  el spread — enunciado más limpio, sin interacción con presupuestos. La forma
  tipicidad (`F2_interpolacion`) queda como probada; la forma borrado es la del
  manuscrito (bookkeeping: iterar borrado/re-espectro converge por Frobenius; re-check
  FR3-borrado pendiente, menor).
- La caja "residual fuera de banda en masa chica" se elimina del flowchart: la come
  B.1-sobre-residual + la zona gratis (`t ≤ 0,22`).
- Orden del manuscrito: **re-centrado PRIMERO** ⟹ la hipótesis de clase de BK-K.3a
  desaparece de los enunciados (es "por construcción").

## 5. El corte manuscrito / apéndice / fuera (rama C, adoptado)

- **Cuerpo** (~6 lemas + 3 pruebas largas): preliminares exactos (LM1/LM2/M) · Lema E ·
  Preparación (tricotomía con borrado) · el conteo global (`E_L[Q]`) · `ε₂ ≡ Q` y el
  rebanado (R′ i–iii) · el árbol · (SMOOTH) (S1.1 + ensamble-masa-cancelada + E.2 + PZ)
  · RATIO-EQ dim-1 + F.3c · la conjunta/δ* paramétrica · T1 y T2.
  Pruebas largas irreducibles: **S1.1, el ensamble, E.2**.
- **Apéndice A**: bancos (DIC-B1/B2 — para T2). **Apéndice B**: la vara (formato
  arquitectura+evidencia: puro exacto k≤8, curva 3×, twin). **Apéndice C**: la ruta
  espectral histórica ((H̄)/B.2/H-cola ronda única) como redundancia verificada.
- **Sólo cita**: Lema 11-3I, auto-cluster, "techo externo por cinco vías".
- **Fuera**: DIC_techo (nota al pie), adversarios/entierros, criterios fallados
  (quedan en el repo), historia (TD)/k-swaps.
- **Tabla de versiones limpias** (qué citar sin arrastre): rama C §5 — adoptada tal
  cual; en particular H-cola se cita CON la corrección BK-K.1-en-capas integrada, el
  rebanado por `TRANS_rebanado_L2` + redacciones (`c+o(1)`), y FRV1 el run splitmix.

## 6. Lo que este recorrido deja pendiente (chico)

1. FR3 re-corrido en forma borrado (menor, para F.2-borrado).
2. La tabla Lema-E-vs-originales constante por constante en código (una corrida).
3. ~~El split-de-gemelos de L2.2 contra el host twin~~ **HECHO (15/08 noche)**: es el
   control CC5 de `l22_reparacion_vm.py` — el twin discrimina por **28×** en `C_R(ℓ=12)`
   (plano en ~1 vs decayendo a 0,032) y por `Q/piso` (1,56–1,95 vs <1). ⚠ Con dos
   correcciones que salieron de ahí: el objeto que hay que mirar es `Δ` (la parte
   off-diagonal), **no `Q`** (que tiene piso), y el discriminante es la **monotonía en
   `ℓ`**, no un umbral absoluto. Ver `L22_ventana_2026-08-15.md` §2.
4. Unificar notación LM1–LM4 antes de escribir (este doc fija los nombres).
   ⚠ **Nombres nuevos a integrar**: `L2.2′` (piso + fluctuación), `ε_D`/`Δ` (las dos
   partes de `Q`), `ζ_v := z_v²−1` y `γ_T` (sus correlaciones); Lemas `W-max`,
   `DIC-B1/B3.1/B4/B5`.

⚠ **Corrección a §2 de este documento (15/08 noche)**: LM3 (el Lema E) subsume "la
cuenta de L2.2" — pero esa cuenta cambió: ahora L2.2′ tiene **dos** términos y sólo el
off-diagonal (`Δ`) es del género Lema E; el piso lo paga la expansión `ζ_v` con el
orden 1 anulándose exacto. Reflejarlo al enunciar LM3.

**La cadena final: ~~6~~ → 5 lemas maestros + 3 pruebas largas + 1 hipótesis de host + 1
Medido** *(el gate del 15/08 bajó LM2 al apéndice vía el Lema M; ver §1bis y §2)*.
⚠ Pero el mismo gate encontró que **dos de las tres "pruebas largas" no están donde el
checklist las pone**: E.2 y el ensamble bajan a **Esquema** (la composición de E.2 §2(b)
da `m^{0,855}`, y sus cotas usan MX — falso en orden alto — y la exención del piso PL1,
falsa por `m³`). El plan de corrección completo:
`PLAN_correcciones_gate_2026-08-15.md`. El estado global vive en `estado_2026-08-09.md`.
