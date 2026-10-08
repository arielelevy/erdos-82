# Para el que siga con Erdős #82 — lo que las líneas dejan, y por qué lo más útil son los entierros

> **Filtro nuevo, 06/09; prioridad vigente en CLAUDE.md y el plan:** RAM congelada.
> El ensamblaje por interfaces regulares tiene costo producto `Theta(s log s)`,
> pero NO cubre todos los regulares: `C3 union C_(2^h-3)` y su complemento conexo
> pierden exactamente un factor dos en el máximo inducido jerárquico.
> `documentos/ensamblaje_biseccion_2026-09-06.md`: argumentos y controles exactos,
> **sin gate independiente**. No extrapolar este negativo a disponibilidad bajo
> F chico: los testigos tienen F lineal. No repetir el conteo esperando que resuelva
> por sí solo esa disponibilidad.

> ⚠⚠ **ACTUALIZADO EL 2026-08-21.** El documento original cerraba (RAM) el 16/08 y decía que
> la única puerta no capeada era `k`-swaps. Eso quedó **superado por cinco días de trabajo**:
> apareció una segunda puerta no capeada (la **reducción por spread**, que se volvió el
> paper A), R1 se desarrolló y se auditó, y tres afirmaciones de este documento cambiaron.
> **Lo nuevo, en cinco líneas:**
>
> ```
> paper A          LISTO y gateado dos veces: paper/retencion/ + RESUMEN_envio_2026-08-21.md
>                  la reducción bifase por SPREAD (no capeada; conclusión POLINOMIAL)
> paper B (R1)     SUSPENDIDO por su gate: 17 bloqueantes, falla el marco
> plan vigente     paper/PLAN_unificado_2026-08-22.md  (A+B en uno)
> frente activo    el Lema L2.2-ventana. ⚠ su «paso 1 PROBADO el 21/08» es FALSO
>                  (aritmética: k²w² = kL², no L²) ⟹ cuesta e^{O(kL²)}, por vértice.
>                  Llega al Lema 4.6, NO al 4.5 ⟹ el Thm 4.8 sigue condicional en pleno.
>                  El paper NO está afectado: siempre dijo «per-vertex». Detalle:
>                  documentos/L22ventana_paso1_2026-08-21.md
> lo que cambió    (a) «B_spec global es falsa en clase» RETIRADA (bug + fuera de clase);
>                  (b) `(ND-w)` de TAMAÑO resuelto por richness de KSSS §4.1 y el Lema 2
>                  (Turán) DOMINADO; (c) el WLOG C-Ramsey tiene cap potencial en C
> ```
>
> **Orden de lectura hoy**: `CLAUDE.md` → `paper/PLAN_unificado_2026-08-22.md` → `MAPA.md`
> → este documento (para los entierros, que siguen siendo lo más valioso).
> Lo que sigue es el documento del 16/08, con sus enunciados intactos salvo las correcciones
> marcadas.


**Cierre: 2026-08-16.** La línea (RAM) se cierra acá. Este documento es **lo que hay que
leer primero** si se vuelve a #82 por otro camino — incluido yo mismo dentro de seis meses.
No es un resumen del resultado: es **el mapa de lo que está cerrado y por qué**, que es lo
que ahorra tiempo. El resultado técnico vive en `paper/`; el estado detallado en
`documentos/estado_2026-08-09.md`.

---

## 0. La frase que hay que leer antes que ninguna otra

> **Ninguna ruta de Ramsey puede resolver #82.**
> `hom = max(ω,α)` no pasa de `2·log₂n` (Erdős 1947). Toda cota inferior que herede de
> Ramsey está capeada por **una constante** por `log n`, así que `f(n)/log n` queda
> **acotado** por construcción.

Esta línea llegó a `0,5224·log₂n`. Aunque alguien llegara a `2`, **el problema seguiría
abierto**. Por eso el trabajo de acá no es un paso hacia la conjetura: es un resultado
dentro de una familia que **está probado que no la alcanza**.

⟹ **si el objetivo es #82, hay que empezar por salir de la familia Ramsey.** Todo lo demás
de este documento es para que esa salida no repita caminos ya cerrados.

## 1. Lo que esta línea probó, con su etiqueta exacta

```
T2 = 0,5224·log₂n   condicional a la VARA (Medido, no Probado)
T1 = 0,5356·log₂n   condicional a la VARA + (H1) gap de gemelos
piso heredado       g = 0,51929 (GNNW 2024)   ⟹ excedente +0,0031
```

**Ninguno está Probado.** Y **T1 no puede ser incondicional**: quitar (H1) cuesta `δ`, y lo
que queda tras pagarlo **es T2** — no son dos resultados, son el mismo con y sin peaje.

El techo `δ* = 0,0356` es **externo**: envolvente de Ramsey off-diagonal en `λ ∈ [2,3]`,
mínimo plano, cinco confirmaciones. Subirlo pide `R(k, 2,56k) ≤ 7,106^k`.

Detalle canónico: `documentos/ESTATUS_teoremas_2026-08-16.md`.

## 2. ★ Los entierros con certificado — **lo más valioso que queda**

Esto es lo que ahorra meses. Cada uno tiene prueba o refutación medida, no impresión:

**Herramientas descartadas: dieciséis, en cinco categorías**
(`nota_structural_intractability_draft_v0.md`). Contenedores, pseudoaleatoriedad rala,
métodos aditivos, entropía, graphons, DRC, Malliaris–Shelah, polinomios lorentzianos, TDA…
⚠ **Y la razón que dábamos era falsa**: decíamos que la construcción extremal es
heterogénea *"en su perfil de probabilidades, no en sus grados"*, y AKS §3.1 usa
`p_i = 1/4 + i/(2n)`, o sea que **los grados esperados varían por factor 3**. La razón
correcta hay que darla técnica por técnica.

**Cuatro obstrucciones con adversario explícito** (`paper/RAM_esqueleto` §4): incremento de
densidad · cancelación de signos (entierro **parcial**: sólo niveles pares y bajo
`t^ℓ > 2ℓ²/(m−ℓ)`) · pivotes+increment · quitar (H1) conservando `δ`.

**Prömel–Rödl, enterrado sin depender de su constante**: `hom ≤ c₁log n ⟹ c₂log n`-universal
incluye `K_N`, luego `hom ≥ c₂log n`; con la hipótesis de rama queda **`c₂ ≤ c₁`**. La ruta
**nunca certifica más que su propio umbral de activación**.

**La vara geométrica por vértice, muerta**: la DFT hasta `k=80` mostró cola **polinomial**
`~k^{−0,9}` ⟹ la tasa **→ 1** y cruza en `k ≈ 80`. La extrapolación geométrica previa
(`ρ∞ ≈ 0,90`, "margen 28 %") quedó **retirada**. Sobrevive la formulación **agregada**
(P1-frac: barra constante sobre un promedio, margen que **crece** con `k`).

## 3. Los mecanismos, que sí son reutilizables fuera de esta línea

Escritos para leerse sueltos en `paper/RAM_esqueleto_2026-08-16.md` §1:

- **Identidad de Parseval para trazas** — traduce energía de sesgos de Fourier en un χ² de
  equidistribución por celdas. Exacta, `≤ 6e−14`.
- **El principio de no expandir** — expandir en una base y acotar término a término puede
  dar una cota que **crece cuando el objeto decrece** (medido: cota `×8` arriba, objeto
  `×6–12` abajo).
- **Matar una suma sobre patrones condicionando** — baja una dependencia exponencial a
  polinomial.
- **Los pisos de fluctuación** — cuatro veces una cota resultó insatisfacible por estar
  debajo de un piso (CLT plano en el orden; diagonal `(2^ℓ−1)/n`), y **una de esas veces el
  defecto estaba dentro del lema escrito para reparar la anterior**.
- **Re-centrado por pares con perfil estimado** — saca estructura espectral sin costo en
  bits; el estimado iguala al oráculo.
- **Both-sides** y **composición off-diagonal**, del lado combinatorio.

## 4. La puerta que queda abierta — y está lista para usarse

**`k`-swaps / A1–A2 a escala `ω(log m)`.** Es la **única línea viva que no está capeada**,
porque abandona la dicotomía por books —que a esa escala **no puede** cerrarse— y se re-arma
sobre A1/A2, donde `τ` es **potencialmente polinomial** (`n^c`, no `log n`).

**Y lo mejor: los criterios están fijados de antemano y sin correr.** Eso es lo caro de
hacer bien y ya está hecho:

> **C4 (barato, primero).** Greedy sobre `k`-swaps de granularidad 1 **enumerados** — no
> muestreados: el muestreo mide *buscabilidad*, no *disponibilidad*. La fracción de
> conjuntos con bajada debe **crecer con `k`** a `c` fija en `y = 12`.
> **Control de validez incorporado**: `k=1` debe reproducir el `0–4 %` de `medir_steering`;
> si no lo hace, el script no es comparable y **no se lee nada más**.
> `contar_kswaps` ya los enumera (109 para `k=2`, 1435 para `k=3` a `m=40, y=10`).

> ⚠⚠ **C3 YA SE CORRIÓ (11/08) Y FALLÓ** — `kswaps_B2_A1A2` §2: `A1` no está disponible
> (refutado con certificado) y `A2` sola da `τ = Ω(2/(1−t)) = O(1)` (`≈18`, sin crecer con `m`)
> ⟹ la consecuencia que C3 prescribía —«rediseñar la dicotomía, no ajustar constantes»— **ya
> está disparada**. Lo que sigue vale como enunciado del criterio, no como tarea pendiente.
> Detalle y separación C3/C4: `documentos/R1_C3_ya_estaba_decidido_2026-08-17.md`.
>
> **C3 (el decisivo, binario).** La negación del perfil a `y = ω(log m)` debe producir un
> `τ` **creciente en `y`**. **Si `τ` queda `O(1)`, la rama estructural no paga y hay que
> rediseñar la dicotomía, no ajustar constantes.**

⚠ **Estado honesto**: hueco conocido de `log m` — la rama estructural da `O(1)` donde el
boost necesita `Θ(log m)`. No es una línea lista para cobrar; es una línea **con la pregunta
bien planteada**. Plan: `kswaps_plan_2026-08-11.md`.

## 5. Las reglas de método que costaron caro

Valen para cualquier ruta, no sólo para ésta:

1. **Fijar el criterio de corte ANTES de medir.** Salvó la lectura de `m=64` tres veces.
   Y su contracara: **cuatro criterios mal diseñados** en esta línea, incluido pedir
   coincidencia contra una referencia que no la tiene.
2. **Correr todo criterio nuevo primero sobre el caso ya probado.** Si la verdad no lo pasa,
   el criterio está mal.
3. **Un objeto medido y uno teórico con el mismo nombre no son el mismo objeto.**
4. **Una corrección no está hecha hasta que llega a los documentos que se leen primero.**
   Apareció cuatro veces en un solo día.
5. **Nada sale con etiqueta superior a su estado interno.** La v1 del paper type-based
   enunció como Teoremas lo que el mapa tenía Abierto, y una crítica externa lo desarmó.
6. **Verificar si el mecanismo se USA antes de responder sobre el mecanismo.** Dos veces
   perdí tiempo resolviendo un problema que no existía.

## 6. Dónde está cada cosa

```
paper/RAM_esqueleto_2026-08-16.md   el manuscrito (§1 mecanismos · §4 límites · §5 relacionado)
paper/validaciones/                 scripts y logs de TODAS las mediciones citadas
                                    publicado: https://gist.github.com/arielelevy/fb3bf43fa8f6afeb22c0ea5b9298a06f
paper/GATE3_2026-08-16.md           los 32 hallazgos del último gate y su disposición
documentos/ESTATUS_teoremas_*.md    la tabla canónica de estatus
documentos/SUBIR_la_cota_*.md       por qué la constante está capeada y qué no lo está
documentos/kswaps_plan_*.md         la puerta abierta, con C3/C4
documentos/estado_2026-08-09.md     el registro completo, fechado
codigo/pasada_en_frio.py            detector de afirmaciones superadas — correr antes de entregar
```
