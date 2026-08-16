# LM1 sólo vale con centrado por COLUMNA — la contradicción entre dos fuentes, resuelta (y la reconciliación propuesta tampoco funciona)

**2026-08-16.** El gate del manuscrito encontró **dos fuentes internas en desacuerdo** y
lo dejó como ítem a resolver antes de escribir. Resuelto por medición.
Código: `codigo/lm1_centrados.py`. Estado global: `estado_2026-08-09.md`.

## 1. La contradicción

```
F_recentrado §3 (FR1b):   "la identidad χ² por-par (L2.1 con q_uv) verificada exacta (1e−9)"
RAM_simplificacion §2:    "la anulación exige q uniforme en u dentro de la población
                           sumada (puede depender de v) … por-par sin partición es FALSO"
```

No pueden ser ciertas a la vez para el mismo objeto. El motor de LM1 es la anulación
`1 + z_v(1)·z_v(0) = 0`, que exige que `z_v(u)` tome **dos valores** (adyacente / no
adyacente) — o sea `q_v` **uniforme en `u`**.

## 2. Medido — **la identidad rompe con centrado por pares, y también por clases**

Error relativo de LM1, hosts con perfil por pares, `|L| = 6`:

```
   m    η      (a) COLUMNA     (b) PARES       (c) CLASES (4)
  256  0,05    1,354e−15       6,308e−03       3,803e−03
  256  0,15    1,857e−16       6,512e−03       9,340e−03
  512  0,05    4,050e−16       1,522e−03       2,458e−03
  512  0,15    1,966e−16       2,205e−03       2,329e−03
```

**(a) Con centrado por columna la identidad es exacta** (`1e−15`–`1e−16`) ⟹ es la
condición correcta.
**(b) Con centrado por pares rompe** (⚠ pero ver §2bis: este test estaba mal planteado; la magnitud correcta es O(1), no 1e−3) ⟹ **`RAM_simplificacion`
§2 tiene razón** y **FR1b verificó otro objeto** (hay que ir a ver cuál antes de citarlo).
**(c) ⚠ Y la reconciliación que `RAM_simplificacion` §2 propone —"por clases de
modulación"— TAMPOCO funciona**: con 4 clases el error es del mismo orden que sin
partición (`2,3e−3`–`9,3e−3`), y no mejora al crecer `m`. Eso es nuevo: la propia salida
señalizada en la fuente no cierra tal como está escrita.

## 2bis. ⚠ El test de §2 estaba MAL PLANTEADO — el limpio es sobre el MOTOR

El test de §2 compara un lado izquierdo calculado **por pares** contra un lado derecho
calculado **por columna**: los dos lados no son consistentes, así que su discrepancia no
refuta la identidad — sólo mide esa inconsistencia. **Registrado como defecto propio.**

El test correcto va directo al **motor** de LM1: la anulación
`1 + z_v(u)·z_v(u′) = 0` cuando `u` y `u′` **difieren** en la coordenada `v`.

```
   m     η      COLUMNA (max / mediana)      PARES (max / mediana)
  256   0,05    0,00e+00 / 0,00e+00          1,94e−01 / 4,91e−02
  512   0,05    0,00e+00 / 0,00e+00          1,96e−01 / 5,54e−02
  512   0,15    1,11e−16 / 1,11e−16          5,72e−01 / 1,33e−01
 1024   0,15    1,11e−16 / 1,11e−16          5,41e−01 / 1,49e−01
```

**Con centrado por columna la anulación es exacta a cero de máquina.** Con centrado por
pares el residuo es **O(1)** — mediana `0,05`–`0,15`, máximo hasta `0,57` ⟹ **el motor no
cancela**, y por lo tanto **ninguna definición del lado derecho puede salvar la
identidad**: el problema es estructural, no de bookkeeping. *(Código: `lm1_motor.py`.)*

⟹ La conclusión de §2 se sostiene, **ahora con el test correcto**. Y el residuo `O(1)`
—no `1e−3`— dice que el efecto es grande, no una perturbación.

## 3. Por qué esto NO afecta a la cadena — **el orden ya estaba resuelto**

`L22_ventana` §2quinquies ya había fijado el punto: **el re-centrado por pares y el
centrado por columna no operan al mismo nivel**.

- **Re-centrado por pares** = preprocesamiento del **HOST** (entrega `B_spec` chico).
- **Centrado por columna** = definición del **ESTADÍSTICO**, sobre el host que sea.

El pipeline correcto es: (F-recentrado) produce un host `Ā`; **sobre `Ā`** se definen los
`z_v` con `q_v` = densidad empírica de columna sobre `V∖L`; y ahí LM1 vale — porque
`Σ_u z_v(u) = 0` y `Σ_u z_v(u)² = n` son **identidades algebraicas de la media empírica**,
válidas sobre cualquier host.

⟹ **La cadena nunca necesitó que LM1 valiera con centrado por pares.** La contradicción
era entre dos documentos, no dentro de la cadena.

## 4. Qué corregir

```
F_recentrado §3 (FR1b)        ⚠ RESUELTO PARCIAL: FR1b afirma DOS cosas —
                              (i) "Q/esc = 1,00, repara EXACTO" ✓ consistente con HG12;
                              (ii) "la identidad χ² por-par (L2.1 con q_uv) verificada
                              exacta (1e−9)" ✗ IMPOSIBLE: el motor no cancela (O(1)).
                              Lo más probable es que (ii) haya medido una TAUTOLOGÍA de
                              conteo (calcular Σ N²/p igual de los dos lados da exacto
                              trivialmente), no LM1. ⚠ Verificar en f_recentrado_test.jl
                              antes de volver a citar (ii).
RAM_simplificacion §2         la advertencia es CORRECTA; pero su salida propuesta
                              ("por clases de modulación") NO cierra — medido (c)
El pipeline (lo que vale)     re-centrado por pares en el HOST → centrado por columna
                              para el ESTADÍSTICO → LM1 exacta. Escribirlo así en §3.1
                              del manuscrito, como Definición y no como comentario.
```

**Lección**: la contradicción se detectó porque un agente hostil cruzó dos documentos que
nadie había leído juntos. Y al medirla, además de resolverla, apareció que **la salida que
uno de los dos proponía tampoco funciona** — o sea el desacuerdo escondía un segundo
error, en el documento que tenía razón.
