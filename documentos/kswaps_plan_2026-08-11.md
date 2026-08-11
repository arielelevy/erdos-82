# Línea `k`-swaps: plan de ataque a #82, con los criterios fijados antes de tocar nada

**2026-08-11.** Se abre como **línea principal** después de que tres rutas independientes
del día mostraran que (TD) no admite abaratamiento por re-derivación (`TD_leyk` §6,
`CVc_ataque` §6, R1). El objetivo del proyecto es **#82**, y ésta es la única línea del
arsenal cuyo techo *es* #82 y no (RAM). Etiquetas: **Probado / Medido / Cuenta /
Conjetura / Abierto**. Estado global: `estado_2026-08-09.md`.

## 0. Por qué esta línea y no seguir en (TD)

```
la cadena de (TD) pide   y·ε = o(1)   con   ε ≈ polylog · m^{c−½} · (Σ/2^k)
sin cancelación          Σ = 2^k  ⟹  hace falta c < ½  ⟺  δ < 0
la vara Σ ≤ 1.947^k      aporta exactamente m^{−δ},  y  c = ½ + δ por definición
```

> **`δ` y la cancelación son la misma moneda, uno a uno: el teorema *es* la cancelación.**
> Por eso las tres rutas de hoy (C-S del lado `J`; energía del lado `v`; agregación antes
> de C-S) aterrizan en `m^{c−½}`. Ninguna técnica puede regalar `δ`.

En cambio, la línea `k`-swaps ataca **la única pared dura de la arquitectura** —el umbral
`c = 1` del movimiento local— y esa pared **es un parámetro**
(`tecnicas_exportables` Parte II): `c_k = k/log₂(1/p_k) ≈ 2k/log₂(πk) → ∞`, con
`p_k = C(2k,k)/4^k`, y `c_1 = 1.000` reproduciendo **exacto** el teorema ya probado.

## 1. Lo que ya está, y no hay que rehacer

```
Ley de conteo #k-swaps ≈ m^{k − c·log₂(1/p_k)}     MEDIDO   K1 45/45, obs/pred [0.65,1.38]
                                                            k=1,2,3, certificados y G(m,½)
Disponibilidad crece con k                          MEDIDO   K2: a m=40,y=10 → 5.8 / 109 / 1435
Los k recién llegados no heredan grado: y^{−k/2}    CUENTA   polilog ⟹ el umbral sobrevive
Álgebra/paridad/retículo se heredan sin tocar       PROBADO  granularidad 1 ⟹ ±(e_w+e_slot)
GNNW topa en 2log₂n a esta escala                   PROBADO  Erdős 1947; la rama estructural
                                                            debe ir por A1/A2, no por books
```

## 2. ★ Bloque 1 — la clausura para `k`-testigos, y una ambigüedad que hay que resolver PRIMERO

**Toda la escalera cuelga de `c*_k`.** El techo alcanzable es `c*_k`, no `c_k`, y hoy
`c*_k` **está conjeturado, no derivado**.

Para `k = 1` la constante está probada y su origen es explícito
(`consolidacion_RAM` §0): con `x* = 1 − 2^{−1/c*}` y el peso por testigo
`(1−x*)^y = m^{−c/c*}`, los **Lemas P y E** exigen `2(1−x*) < x*`, o sea

```
3·2^{−1/c*} < 1   ⟺   2^{1/c*} > 3   ⟺   c* < 1/log₂3 = 0.63093 .
```

⚠ **La ambigüedad.** `tecnicas_exportables` conjetura `c*_k ≈ 0.63·c_k` (escalando el
techo de `k=1` por `c_k`). Pero el `k`-análogo directo de la cuenta de arriba —testigo =
`k`-set, `m^k` opciones ⟹ `2^{k/c*_k} > 3`— da `c*_k = k/log₂3`. Los dos difieren, y
**la conclusión de la línea depende de cuál valga**:

```
k                    1      2      4      6      8
c*_k = 0.63·c_k    0.63   0.89   1.35   1.76   2.15     ← la escalera publicada
c*_k = k/log₂3     0.63   1.26   2.52   3.79   5.05     ← el k-análogo directo
techo Ramsey (2·log₂n en unidades de c)              2.00
```

Con la primera, el primer `k` que supera **toda** ruta Ramsey es `k ≈ 8`; con la segunda,
es `k ≈ 4`. **Bloque 1 = derivar `c*_k` de verdad**, leyendo los Lemas P y E y rehaciendo
la cuenta con testigo `k`-set. Es derivación pura, sin cómputo.

> **Criterio prefijado C1.** El bloque cierra si (a) queda escrita la desigualdad análoga
> a `2(1−x*) < x*` para `k`-testigos, con su origen identificado en los Lemas P/E, y
> (b) el `c*_k` resultante reproduce **exacto** `c*_1 = 1/log₂3` al poner `k = 1`.
> Sin (b) la derivación está mal, no importa qué dé para `k ≥ 2`.
>
> **Criterio prefijado C2 (falsificador).** Si `c*_k` resulta **acotado** en `k` (no
> creciente), la línea muere: sin escalera no hay `k = ω(1)` y el techo se queda donde
> está. Se reporta como refutación, no se busca otra parametrización.

## 3. Bloque 2 — la rama estructural a escala `ω(log)`, por A1/A2

A escala `y = ω(log m)` la dicotomía **no puede** cerrarse por books: GNNW concluye por
`hom = max(ω,α)` y ninguna ruta Ramsey pasa de `2log₂n` (Erdős 1947). Hay que re-armarla
sobre **A1/A2** (clases de gemelos ⟹ `F ≥ τ`, con `τ` potencialmente polinomial).

> **Criterio prefijado C3.** El bloque cierra si la negación del perfil a escala
> `y = ω(log m)` produce un `τ` **creciente en `y`** (no constante). Si `τ` queda `O(1)`,
> la rama estructural no paga y hay que rediseñar la dicotomía, no ajustar constantes.

## 4. Bloque 3 — el test dinámico que quedó pendiente (barato)

`tecnicas_exportables` deja registrado el test correcto sin correr: **greedy sobre
`k`-swaps de granularidad 1 enumerados** (no intercambios `k`-a-`k` muestreados, que es lo
que midió K3′ y que mide *buscabilidad*, no disponibilidad). `contar_kswaps` ya los
enumera (109 para `k=2`, 1435 para `k=3` a `m=40, y=10`).

> **Criterio prefijado C4.** Con enumeración completa, la fracción de conjuntos desde los
> que existe una bajada debe **crecer con `k`** a `c` fija en la escala dura (`y = 12`),
> y `k=1` debe reproducir el `0–4 %` de `medir_steering`. Si `k=1` no reproduce, el script
> no es comparable con el teorema probado y no se lee nada más.
> ⚠ Y no se lee ningún número de `k ≥ 3` si la enumeración no es completa: la falla
> registrada de K3′ (cobertura 0.8 % / 0.06 %) fue la sexta barra mal calibrada del
> proyecto.

## 5. Orden, y qué decide qué

```
Bloque 1 (c*_k)      → derivación, sin cómputo   → DECIDE la línea entera (C2 la mata)
Bloque 3 (dinámica)  → cómputo barato, local     → confirma disponibilidad, no la prueba
Bloque 2 (A1/A2)     → el trabajo largo          → sólo tiene sentido si Bloque 1 cierra
```

**Bloque 1 primero, y solo.** Es la única pieza que puede matar la línea en una tarde, y
mientras no esté, cualquier trabajo en los otros dos es a cuenta de una conjetura.

## 6. Lo que queda de (RAM)/(TD), en paralelo y sin idea

Un solo número: **`Φ ≤ 1.377`**, medido plano en `1.29` con control que lo rompe
(`1.46–1.57`). Es molienda de constantes y sirve igual para el manuscrito, condicional o
no. Las celdas `k = 5,6,7` de `Σ^{1/k}` sobre la curva están corriendo, con la predicción
ya commiteada (`prediccion_sigma_2026-08-11.md`).
