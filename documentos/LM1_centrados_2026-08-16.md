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
**(b) Con centrado por pares rompe** por 12 órdenes de magnitud ⟹ **`RAM_simplificacion`
§2 tiene razón** y **FR1b verificó otro objeto** (hay que ir a ver cuál antes de citarlo).
**(c) ⚠ Y la reconciliación que `RAM_simplificacion` §2 propone —"por clases de
modulación"— TAMPOCO funciona**: con 4 clases el error es del mismo orden que sin
partición (`2,3e−3`–`9,3e−3`), y no mejora al crecer `m`. Eso es nuevo: la propia salida
señalizada en la fuente no cierra tal como está escrita.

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
F_recentrado §3 (FR1b)        ⚠ IR A VER qué verificó exactamente: no puede ser LM1 con
                              q_uv (medido: rompe por 1e−3). Renombrar o acotar el claim.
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
