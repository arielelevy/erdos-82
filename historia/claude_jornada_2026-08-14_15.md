# Jornada 2026-08-14 (noche) / 2026-08-15 — el cierre de (RAM): de "pura redacción" a UNA condición externa

Registro narrativo. El estado técnico vive en `documentos/estado_2026-08-09.md`
(§0quinquies, bloques del 14/15); acá el arco y las lecciones.

## El arco

La jornada arrancó con (SMOOTH) declarado "pura redacción" (BK-K, BK-W, S3b + cola Hw)
y terminó con **toda la condicionalidad de (RAM) comprimida en un único enunciado
externo, (F-recentrado)** — pasando por: dos hipótesis con nombre eliminadas, un lema
histórico degradado y reparado, cuatro mecanismos nuevos (uno principal, tres de
reserva), y cinco entierros con prueba.

1. **Las redacciones que no eran trámite.** BK-K salió con dos correcciones (constante
   `4·B_spec`; el spike de densidad es real y lo mata el centrado). BK-W salió
   ABARATADO (la cota trivial basta; el decaimiento central pasó a margen). El ensamble
   de (S2b-cond) encontró que la base `p=½` del esquema divergía — la base sesgada la
   arregla y la masa de ventana se cancela algebraicamente (la moneda, excluida por
   álgebra). E.2 se cerró con dos regímenes y el término plano PREDICHO y clavado por
   la medición (`0,052–0,062` vs `2^{−k} = 0,0625`). La inducción de H-cola se escribió
   con un lema nuevo (W1-central) probado con la misma recurrencia de BK-K.1.

2. **(H̄-final): del gap al teorema.** El techo de la dicotomía (DIC_techo) mostró un
   gap real en sesgos moderados — "falta una idea". Cuatro ramas paralelas la buscaron:
   la Rama B la encontró (descarga espectral: `tr(X⁴) ≤ λ²m²` ⟹ (H̄) se DEDUCE de
   `B_spec`), la C corrigió el `3^ℓ` de la inducción (la dicotomía cerraba sola en la
   vara), la A enterró DRC con adversario y dejó el Lema 11-3I, la D construyó los
   bancos de books (que además comen los gemelos). B.2 se probó el mismo día
   (`e_j` de ±1 ES Krawtchouk — sin gemelos).

3. **El pase en limpio cazó lo que tenía que cazar.** La hipótesis por-instancia del
   rebanado (`β_c ≤ β₂^{|c|/2}`) resultó INSATISFACIBLE a orden ≥ 3 (el piso CLT es
   plano — medido). TRANS_rebanado bajó a Esquema y se reparó en L²: el Parseval del
   sublático ES el χ² de trazas (identidad exacta), su promedio lo paga el Frobenius de
   B.2, y la conclusión sale con el cuantificador de (E2). El "sin unión" se perdió y
   la tipicidad condicional lo reemplazó (el χ² corre sobre el host entero; el
   Frobenius restringido sólo decrece) — el "Plancherel conjunto en el árbol" de
   EB_Psi §4 quedó estructurado. La pata compatible se auditó consistente, con
   simplificación (sólo el movimiento-`a` necesita anti-concentración).

4. **Los gates dijeron la verdad.** La Rama D pasó el gate mecánico pero el "δ′
   incondicional" estaba sobrevendido: el spike espectral difuso pasa toda la dicotomía
   sin dar bancos y rompe la cadena por `B_spec` — y en él los ENUNCIADOS fallan
   (cosh), no sólo las pruebas. El frente espectral quedó delimitado con el Lema F.1
   (el espectro dañino es SIEMPRE de rank polylog — Frobenius) y la ruta viva
   (re-centrado por pares; las identidades del stack son locales y sobreviven).
   Pivotes+increment quedó enterrado por inclusión en GNNW (quinta confirmación del
   cuello externo), dejando el auto-cluster `t > ½` que redujo el residuo de la ruta C
   a `t ∈ [0,4, 0,5]`.

5. **Cierre**: suite del día corrida a escala en la VM (m = 2048–8192, k = 6): todo
   pasa y las constantes clavan (`Q·m/2^ℓ ≈ 0,9`; celda/uniforme 1,02; piso plano
   0,66; BW2 con margen creciente 19–23×; E2T(ii) pasa en el exacto de m = 96).

## El tablero al cierre

```
(RAM) (½+δ)log₂n, δ ≤ 0,0356   ⟸  (F-recentrado)   [rank polylog, identidades locales ✓]
companion δ′ ≈ 0,021 incond.    ⟸  el MISMO enunciado
resto: redacciones ~1 página (R′(ii)(iii), nota árbol, momento sin-reemplazo, media mixta)
techo δ*: EXTERNO (envolvente h(λ), λ∈[2,3]) — nada de la jornada lo mueve, y cinco
mecanismos distintos lo confirmaron
```

## Lecciones (para el método, no para el mapa)

- **"Pura redacción" nunca lo es**: las siete redacciones de la jornada produjeron dos
  correcciones de constantes, una base que divergía, una hipótesis insatisfacible y un
  término plano nuevo — todos cazados porque cada redacción se re-verificó con criterio
  prefijado ANTES de creerla.
- **Las constantes medidas ≈ 1**: cinco veces distintas (PL3, PL5, HB1, BW2-escala,
  E2T) la cota nueva dio constante ~1 contra la medición — la señal de que el objeto
  es el correcto.
- **Los criterios prefijados fallados** (E2T(ii), RD1, RD1′) fueron todos defectos de
  calibración que la teoría explicó — y dos de ellos CONFIRMARON cuantitativamente la
  prueba que supuestamente fallaban.
- **El patrón de la semana**: cada hipótesis nombrada murió convertida en un conteo de
  Frobenius. El programa terminó con un solo parámetro de host (B_spec) y un solo
  enunciado externo — la compresión es la medida del avance.
