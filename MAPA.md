# MAPA — Erdős #82 (mapa de decisión, SÓLO VIGENTE)

**Interno: orienta el trabajo.** Acá vive únicamente el estado vigente y las decisiones
abiertas. El registro histórico está en README (documentación completa), en las notas
fechadas de `documentos/` y en `historia/` — en particular
`historia/mapa_archivo_2026-08-15.md` (el MAPA completo previo a esta compactación,
verbatim) y `historia/mapa_secciones_4bis_4septies.md`. **Este archivo se REESCRIBE
cuando cambia el estado; no se apila.** Ninguna afirmación nueva nace acá: todo apunta
a su nota, y el estado global manda en `documentos/estado_2026-08-09.md`.

**Orden de lectura**: `documentos/estado_2026-08-09.md` (manda) → esto →
`documentos/RAM_cierre_2026-08-15.md` (checklist maestro) →
`documentos/RAM_simplificacion_2026-08-15.md` (plano del manuscrito).

---

## 1. Dónde está el proyecto (2026-08-15)

**(RAM) CERRADA como línea.** *(2026-08-15 noche: la pasada de la ventana refutó el
apretón de L2.2 y el **Lema L2.2′** lo reparó el mismo día — §2.0; el cuantificador de
(E2) queda recuperado.)* Los dos teoremas, como quedan:

- **T1**: `F(G) ≥ (½+δ)·log₂n` para todo `δ < δ* = 0,0356` — condicional a **DOS**
  hipótesis de host (gap de gemelos **y** clase espectral `B_spec`; el gate 16/08 refutó
  que fuera una sola: hay hosts con gap holgado que violan la clase) + **la vara** (único Medido load-bearing: P1-puro
  exacto `k ≤ 8`, curva `Σ^{1/k}` margen 3×, twin discrimina).
- **T2**: `f(n) ≥ 0,521·log₂n` — **incondicional en host** (bancos de books comen las
  fallas); comparte la vara con T1; falta sólo **DIC-B1/B2 por escrito**.
- La cadena: **6 lemas maestros + 3 pruebas largas (S1.1, ensamble, E.2) + 1 hipótesis
  de host + 1 Medido**. `ε₂(F) ≡ Q(F)` sacó del camino crítico H-cola, el
  colapso-instancia y la hebra (H̄)/B.2 (van a apéndice).
- **(F-recentrado) COMPLETO** ⟹ `B_spec` lo entrega el corte (F.4) por construcción.
- El techo `δ*` es **EXTERNO** (envolvente `h(λ)` en `λ ∈ [2,3]`; pedido
  `R(k, 2,56k) ≤ 7,106^k`; confirmado por cinco vías). Los bancos suben el piso
  incondicional hacia `δ*`, nunca el techo (min-max, `ramaD_gate` §3).
- Piso heredado: **0,5192** (GNNW 2024). Vida útil: ventana 8,2 % sobre el piso.

## 2. En curso AHORA (en orden)

> ✔ **JORNADA DE REPARACIÓN 16/08 (VM `erdos`, Julia, 16 cores)** — de los **5 bloques
> matemáticos** que dejó el gate, **4 CERRADOS y 1 avanzado**:
> **(2) orden de centrado** ✔ la incompatibilidad era aparente (`q_v` empírico local es
> algebraico, vale sobre cualquier host — HG5: 2,4e−12);
> **(3) clase por escala** ✔ el re-centrado **por pares** con perfil **estimado** cae al
> nivel gnp (75,78 → 3,99, **19×**), no crece con `m`, y cuesta **0 bits** (HG12);
> **(4) peel** ✔ reparado por construcción (acumular y cortar en `εM`, salida por (a));
> **(5) Lema D + T2** ✔ al cuerpo, y T2 con su enunciado y sus condiciones.
> **(1) MX/E.2/ensamble**: MX′ probado y **dos de sus tres consumidores desaparecieron**;
> E.2 pasó de "hace falta una idea" a **reducción al Lema D** (el objeto real DECRECE con
> `k` mientras la cota crecía). Falta la correlación de 2 bloques para hosts de la clase.
> Más: **el puente del árbol EXISTE y es exacto** (HG7, 2e−15 — hueco 2.3 cerrado).
> Notas: `huecos_medidos_2026-08-16.md`, `E2_reparacion`, `E2_acople`, `MX_prima`.
>
> ⚠⚠ **GATE ADVERSARIAL 15/08 (12 agentes, 67 veredictos: 55 confirmados)**: el material
> del 15/08 **no sobrevivió intacto**. **El plan de correcciones manda:
> [`PLAN_correcciones_gate_2026-08-15.md`](PLAN_correcciones_gate_2026-08-15.md)** — seis
> bloques ordenados por dependencia. Titulares: seis nodos con etiqueta superior a su
> estado real (MX, E.2, el ensamble, L2.2′ paso 2, DIC-B5, E2T); **T2 pasa de 0,521 a
> 0,5224** (con `q⁺ = 0,570`; con la ventana publicada `0,521` era **inalcanzable**);
> la cadena baja a **5 lemas maestros**; y **el manuscrito NO sale** hasta cerrar los
> Bloques 0–2.

0. ✔ **RESUELTO (15/08 noche) — el apretón de L2.2 y el cuantificador de R′(iii)/ε₂**
   (`L22_ventana_2026-08-15.md`): el apretón aplicado a `Q` es **falso** (piso diagonal
   `2^ℓ/n`, álgebra exacta + medido a todas las cifras), pero el **Lema L2.2′** lo repara:
   **el piso es DETERMINISTA** (`ε_D = O(ℓη√β₂) = o(1)`, con el orden `|T|=1` anulándose
   exacto — lo paga el stack, sin Markov) y **Markov va sólo sobre `Δ`** (pares `u≠u′`,
   donde el gap de gemelos SÍ aplica y el apretón vale) ⟹ `Q ≤ 2·2^ℓ/n` salvo `m^{−δ}`:
   **el cuantificador de (E2), recuperado**. Verificado en VM (16 cores, 80 celdas,
   `m ≤ 16384`): CC1–CC4 OK; `C_R` decae 0,88 → 0,032 mientras `C_Q` crece 0,28 → 1,86.
   **Queda su redacción** (2 hipótesis explícitas: post-re-centrado, stack para `γ_T`).
   *(También resuelto: `|w̄| ≤ 1−2ε₀` necesita "post-re-centrado" — el orden del
   manuscrito ya lo entrega.)*

1. ✔ **T2 CERRADO EN MECANISMO** (`DIC_B1B2_2026-08-15.md`, 15/08): marco sólo-gemelos;
   tricotomía (a)/(b1) probadas; **DIC-B3.1** (el ½ del crossover = composición
   off-diagonal con `ℛ`); **DIC-B4** (both-sides: los DOS lados comunes de un par
   casi-gemelo son `≥ (q⁻−2ε₀)M` ⟹ bancado a 0,845 bits/vértice; BS1 200/200); y
   **DIC-B5** — la normalización por escala es **gratis** (dicotomía de ventana: o se
   borran `< M/log²M` vértices, o `K(0,60) = 0,5509` gana sola con boost máximo) ⟹
   **el ciclo AKS se disuelve**: AKS se paga UNA vez, no por escala, y la obstrucción
   `μ > 0,5131` desaparece. Balance verificado: **piso `0,5212 > 0,5193`** (DB1/DB2/DB3).
   ⚠ Al escribir: **hay DOS ventanas** — la de bancado puede ser ancha `[0,4, 0,6]`
   (ahí no corre la cadena), la de las escalas buenas es la angosta post-re-centrado que
   L2.2′ necesita. **Queda sólo redacción**; el enunciado sigue en 0,521 (la mejora a
   0,534 del marco sólo-gemelos, GATEADA para después).
2. **Manuscrito** con el plano fijado (`RAM_simplificacion` §5: cuerpo / Apéndices
   A bancos, B vara, C ruta espectral) → **gate adversarial** (checklist
   enunciado-por-enunciado contra estado + crítica hostil) → envío.
3. **Campaña VM de la vara** (fortalecer el único Medido: P1-puro a `k ≥ 9`, curva
   `Σ^{1/k}` a `k = 7`/m grande, más hosts y twin control) — criterios prefijados ANTES
   de correr; diseño pendiente. La etiqueta sigue Medido: gemelos NO se decide por
   cómputo (hipótesis sobre hosts arbitrarios).
4. Pendientes chicos de `RAM_simplificacion` §6: FR3 en forma borrado · tabla
   Lema-E-vs-originales · ~~split de gemelos de L2.2 contra twin~~ **HECHO** (control CC5,
   discrimina 28×) · notación LM1–LM4 (integrar los nombres nuevos: L2.2′, `ε_D`/`Δ`,
   `ζ_v`/`γ_T`, W-max, DIC-B1/B3.1/B4/B5).

## 3. Otras líneas vivas (fuera de (RAM))

- **Paper type-based v2**: submitted (`7951719`); correspondencia D–M en curso
  (`correspondencia_DM_2026-08.md`). Post-anuncio: pedido suave de nota
  "independently announced" (evidencia de fechas en esa nota).
- **Línea (LLT)** — retomable, NO OLVIDAR: ruta perturbativa de (LLT) sobre
  McKay–Wormald/Liebenau–Wormald (ventana casi homogénea); pariente directo de (TRANS).
  Detalle: estado §0quater y archivo del MAPA §4terdecies.
- **k-swaps**: viva, prioridad BAJA (el hueco es `log m` en la única rama estructural a
  escala `ω(log m)`). `kswaps_plan_2026-08-11.md`.
- **(BOOT′ v2) / T1-RLCD**: retomables si (RAM) se traba. `F ≥ 2,34√m` en la ventana
  estrecha (serie `F/m^{2/3}` plana 1,25–1,53, `m ≤ 64`); T1 ⟸ RLCD vía determinante de
  codegrees (sd 0,160). Archivo del MAPA §4octies/§5.

## 4. Cerrado — NO REABRIR (línea y dónde está su prueba)

- **Del proyecto viejo**: cruce modular (techo `ρ ≈ 1`) · `N_{≥7} ≥ 31` (método de D–M,
  pide ≫10⁸ testigos) · Fourier L1 sobre `Z₄` (vacío) · lift de Gallai · (H)/`⌊m/2⌋`
  (refutadas con certificado) · dicotomía métrica de T1 · ruta algorítmica (testigos
  genéricos) · **13+2 herramientas clásicas**
  (`nota_structural_intractability_draft_v0.md`, `sintesis_RAM` §7).
- **De (RAM)**: DRC e incremento de densidad (adversario explícito, `ramas_Hfinal`) ·
  cancelación de signos (lema de mismo signo) · pivotes+increment como palanca de techo
  (inclusión en GNNW, `pivotes_increment`) · bancos para subir `δ*` (min-max) · quitar
  gemelos de T1 vía bancos (capea `δ` — T1 sería falso) · matar a Schur (pierde
  `2 ≤ w ≪ log m`) · subir `ℓ/y` (no alcanzable) · Chuffed (no sobrevive a CP-SAT
  paralelo) · re-derivación barata de (TD) (tres rutas → `m^{c−½}`: "δ y la cancelación
  son la misma moneda").
- La mejora de la diagonal de Ramsey **no abre nada** (+17,9 % de holgura en el binding;
  y sube el piso heredado: juega en contra). `delta_star_gamma_2026-08-13.md`.

## 5. Reglas de este archivo

- Sólo lo vigente; se reescribe al cambiar el estado, no se apila narrativa.
- Cada afirmación apunta a la nota donde vive su prueba/medición.
- El estado global es `documentos/estado_2026-08-09.md`; las jornadas van a `historia/`.
