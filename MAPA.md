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

**(RAM) CERRADA como línea.** Los dos teoremas, como quedan:

- **T1**: `F(G) ≥ (½+δ)·log₂n` para todo `δ < δ* = 0,0356` — condicional a **gap de
  gemelos** (única hipótesis de host) + **la vara** (único Medido load-bearing: P1-puro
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

1. **Cerrar T2**: la redacción DIC-B1/B2 está HECHA (`DIC_B1B2_2026-08-15.md`: marco
   sólo-gemelos, tricotomía (a)/(b1) Probados, **Lema DIC-B3.1 probado** — el ½ del
   crossover por composición off-diagonal — y la cuenta `δ′(δ,t)` con los controles del
   gate). Quedan DOS pruebas por hacer: **(b2)-MX** — de los tres consumidores, L2.2/ε₂
   y cake ya TOLERAN el matching (Probado, split §2bis; y B.1 verificado: el matching
   no infla `B_spec`); falta sólo MX, cuya serie `C(n_c,s)` amplifica el aditivo —
   salida señalizada: exclusión de socios por dentro de la expansión del ensamble
   (≤ 1 socio por vértice ⟹ costo `1+O(s²/m)`, género Lema M) — y la **nota de
   re-entrada de la pila** (costo de re-normalizar por escala; F.4 por-host).
   El enunciado queda en 0,521; la mejora a 0,534 (marco sólo-gemelos) está GATEADA
   para después.
2. **Manuscrito** con el plano fijado (`RAM_simplificacion` §5: cuerpo / Apéndices
   A bancos, B vara, C ruta espectral) → **gate adversarial** (checklist
   enunciado-por-enunciado contra estado + crítica hostil) → envío.
3. **Campaña VM de la vara** (fortalecer el único Medido: P1-puro a `k ≥ 9`, curva
   `Σ^{1/k}` a `k = 7`/m grande, más hosts y twin control) — criterios prefijados ANTES
   de correr; diseño pendiente. La etiqueta sigue Medido: gemelos NO se decide por
   cómputo (hipótesis sobre hosts arbitrarios).
4. Pendientes chicos de `RAM_simplificacion` §6: FR3 en forma borrado · tabla
   Lema-E-vs-originales · split de gemelos de L2.2 contra twin · notación LM1–LM4.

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
