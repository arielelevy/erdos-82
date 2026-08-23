# La DFT en la franja media: `ϱ_eff ≈ 0,088` contra la vara `0,910` — **un orden de magnitud**, con una salvedad numérica

**2026-08-16 (noche).** El experimento que el plan marcaba como decisivo, ejecutado.
Etiqueta: **Medido (modelo DFT)**, con control de validación y **límite de precisión
declarado**. Scripts: `codigo/exacto_w2.jl`, `dft_w2.jl`, `dft_wmedio.jl`.
Estado global: `estado_2026-08-09.md`.

---

## 1. Cómo se validó la extensión a `w ≥ 2`

**Primero el exacto** (`exacto_w2.jl`): enumeración completa con el signo de TD-F′
especializado. Control: en `w = 1` reproduce `p1_puro.jl` **dígito por dígito**
(`0,116279 · 0,064378 · 0,111111 · 0,127038`) ⟹ **la especialización es correcta**.

**Después la DFT** — y acá hubo que corregir mi propio criterio. Exigí que la DFT de `w=2`
reprodujera el exacto a `1e−4`, y **falló**. El diagnóstico: mi función generalizada en
`w = 1` reproduce la DFT de referencia **exacto** (`err = 0,0` a `k = 8,12,16`) pero **no**
la enumeración exacta a `k ≤ 6`. **La DFT es un MODELO**, con la discrepancia que (R1) ya
documentó, y el enlace correcto es *"una discrepancia **acotada** preserva la clase de
decaimiento"* — acotación, no coincidencia.

⚠ **Mi criterio era el cuarto mal diseñado de la serie**: pedí coincidencia donde la propia
referencia no la tiene. Con el control correcto —discrepancia **absoluta**, comparada con
la de `w=1`—:

```
 k    w=2 |dft−exacto|    w=1 |dft−exacto|
 3          0,0509              0,0342
 4          0,0481              0,0533
 5          0,0033              0,0108
 6          0,0050              0,0074
```

**La DFT de `w=2` es tan buena como la de `w=1`, y a `k=5,6` mejor.** El error *relativo*
de `w=2` explota (hasta 950 %) sólo porque el valor verdadero es diminuto — dividir por
casi cero infla cualquier discrepancia absoluta.

## 2. ★ El resultado

```
zona            k=12    k=16    k=24    k=32    k=48    k=60    k=80
w = 1  (regal.)                 0,862   0,889   0,919   0,932   0,945   ← cruza en k≈40
w = 2  (regal.)                 0,636   0,716   0,791   0,823   0,857
w = k/2 (LA QUE
  HAY QUE PROBAR) 0,0873  0,0886  0,0864  0,0898  0,1043  0,1083
```

**En la franja media la tasa es `≈ 0,088`** contra la vara `0,90995` — **un orden de
magnitud por debajo**, exactamente donde `w=1` ya está en `0,86` y cruzando.

⟹ **la patología de `ϱ_eff → 1` es un fenómeno de `w` chico, y `w` chico es la zona
regalable.** En la zona que la prueba necesita, la vara no está ni cerca de tensionarse.

## 3. ⚠ La salvedad numérica, que hay que declarar

La DFT suma términos de orden 1 que se cancelan masivamente. El `ratio` implicado por cada
`tasa` es `tasa^{k−w}`, y contra el `ε` de doble precisión (`~1e−16`):

```
  k    w   tasa     ratio implicado    veredicto
 12    6  0,0873         4,43e−07      CONFIABLE
 16    8  0,0886         3,80e−09      CONFIABLE
 24   12  0,0864         1,73e−13      AL BORDE
 32   16  0,0898         1,79e−17      BASURA NUMÉRICA
 48   24  0,1043         2,75e−24      BASURA NUMÉRICA
 60   30  0,1083         1,09e−29      BASURA NUMÉRICA
```

**Un resultado de `1e−29` no puede salir de doubles.** Sólo `k = 12` y `k = 16` están
limpios; `k = 24` está al borde; **de `k = 32` en adelante son ruido de redondeo** y no hay
que leerlos, por más que la serie parezca suave.

**Lo que queda establecido con los `k` limpios**: en la franja media la tasa es `≈ 0,088`,
un orden de magnitud debajo de la vara. **Lo que NO**: la tendencia a `k` grande en esa
franja. Para eso hace falta **BigFloat** —que el repo ya usa en otros lados (*"binomios
exactos en `BigInt`"*, `CLAUDE.md`)—, y es un cambio mecánico sobre `dft_w2.jl`.

*(Nota: la suavidad aparente de la serie hasta `k=60` es engañosa. Que seis puntos formen
una curva bonita no los vuelve confiables si tres están debajo del epsilon de la máquina.)*

## 3bis. ✔ BigFloat: `k = 24` confirmado, y el rango limpio llega al doble

Re-corrido en `BigFloat` (256 bits) — `codigo/dft_bigfloat.jl`:

```
control   k = 12, 16   BigFloat vs Float64      err.rel = 0,0   (donde F64 es confiable)
nuevo     k = 24       ratio = 1,7308e−13       tasa = 0,0864   ← confirmado
```

**`k = 24` era el punto "al borde" en doble precisión y BigFloat lo confirma dígito por
dígito.** Así que el rango numéricamente limpio va de `k = 12` a `k = 24`, y ahí:

```
k:      12       16       24
tasa: 0,0873   0,0886   0,0864      ← PLANO, sin crecimiento
```

**Al duplicar `k` la tasa no se mueve**, mientras que `w = 1` sobre ese mismo rango sí
crece. Es la comparación que importa, y ahora está certificada numéricamente.

*(Costo: `40 s` a `k=12`, `120 s` a `k=16`, `571 s` a `k=24`. Seguir a `k = 32, 48` en
BigFloat es horas — factible, no inmediato.)*

## 4. Dónde queda la vara

```
w = 1, w = 2      ϱ_eff crece hacia 1, cruza la vara      pero son REGALABLES
w = k/2           ϱ_eff ≈ 0,088, un orden de magnitud
                  debajo de la vara                       ← la zona que importa
alcance           k = 12, 16 limpios; k >= 32 no leer
lo que falta      re-correr en BigFloat para la tendencia
```

⟹ **la presunción cambia de signo.** Antes de esta medición, la extrapolación natural
desde `w=1` era que la vara falla asintóticamente. Ahora hay evidencia directa —en la única
zona que la prueba necesita— de que **la tasa vive un orden de magnitud debajo del umbral**.
No es una prueba, y el rango numéricamente limpio es corto; pero es lo primero que se mide
en la franja media, y apunta en la dirección buena.


---

# Ampliación 2026-08-22: `k = 32` en BigFloat — y el veredicto de «basura numérica» era demasiado conservador ahí

La nota dejaba como pendiente *«re-correr en BigFloat para la tendencia»* y clasificaba
`k ≥ 32` como ruido de redondeo. Corrido (`codigo/dft_bigfloat.jl`, 256 bits, local, Julia):

```
CONTROL   k = 12, 16   BigFloat vs Float64   err.rel = 0,0        (donde F64 es confiable)
 k=12  w=6   ratio = 4,4185e-07   tasa = 0,0873   <= vara    (  43,5 s)
 k=16  w=8   ratio = 3,7954e-09   tasa = 0,0886   <= vara    ( 131,5 s)
 k=24  w=12  ratio = 1,7308e-13   tasa = 0,0864   <= vara    ( 621,4 s)
 k=32  w=16  ratio = 1,7942e-17   tasa = 0,0898   <= vara    (1873,6 s)   <- NUEVO
```

★ **El rango numéricamente limpio se duplica de nuevo: ahora llega a `k = 32`.**

```
k:      12       16       24       32          vara de T1 = 0,90995
tasa: 0,0873   0,0886   0,0864   0,0898        PLANO al cuadruplicar k
```

⚠ **Y una corrección a esta misma nota**: la §3 clasificaba `k = 32` como **«BASURA
NUMÉRICA»** porque el ratio implicado (`1,79e−17`) cae debajo del épsilon de doble
precisión. **BigFloat da `1,7942e−17` — el mismo valor.** O sea el Float64 acertó igual, y
el veredicto era demasiado conservador en ese punto. Lo que sí sigue en pie es que un
resultado de `1e−29` (`k = 60`) no puede salir de doubles: el criterio era correcto en
espíritu y estricto de más en el borde.

⚠⚠ **Y lo que esto NO cambia, dicho de nuevo porque es lo que importa**: la tasa está
**medida** sobre un **modelo DFT**, con discrepancia acotada respecto del objeto verdadero.
`(H_w-cond)` sigue **sin probar** en su forma puntual —la versión **en media** sí está
probada— y por lo tanto **T2 sigue condicional**. Extender `k` fortalece la evidencia; no
la convierte en teorema. Pasar de media a puntual es matemática, no CPU.

`k = 48` corriendo (proyectado ~1,5–2 h por el escalado ~3× por salto).
