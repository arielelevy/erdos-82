# ⚠⚠⚠ El `⟺` de B8, degradado a `⟸` — y la «razón» (DOS UMBRALES) está REFUTADA: es UNO

> ⚠⚠⚠ **LA CONCLUSIÓN CENTRAL DE ESTA NOTA ES FALSA (22/08 tarde, gate multi-agente).**
> La tesis «son DOS umbrales de densidad, `m^{−1/6}` para `(M4-j3)` y `m^{−1/4}` para el
> blanco, y la ventana entre los dos se ENSANCHA con `m`» **es falsa**. El `m^{−1/6}` es el
> umbral de la **parte matricial sola**, no de `(M4-j3)`. Como `D/m⁵ = m²ε¹² + 3mε⁴` con
> `ε = |1−2q|`, el término `3mε⁴` obliga a `ε = O(m^{−1/4})` **también** del lado de
> `(M4-j3)` ⟹ **los dos lados están clavados en el MISMO umbral `m^{−1/4}` y la ventana es
> VACÍA.**
> Verificado por mí (`codigo/gate_verificar_puente.py` [V-4]): a `ε = m^{−1/5}`, *dentro* de
> la supuesta ventana, la parte matricial se queda acotada (`6,9 → 4,5` de `m=256` a `8192`)
> pero `D/m⁵` **crece** como `3mε⁴ = 3m^{1/5}` (`9,2 → 18,2`). Se caen juntos.
>
> **Sobrevive**: la degradación `⟺ → ⟸` (venía de un contraejemplo medido del gate) y el
> hecho de que hacen falta **las dos** hipótesis —`matricial = O(m⁵)` **y**
> `Σf³ = O(m²polylog)`— para concluir `(M4-j3)`.
> **Se cae**: la «razón en forma cerrada», o sea el §2 de esta nota, y el §5 (la tabla de los
> tres umbrales y el «tercera vez que aparece el mismo umbral»).
> El paper unificado ya está corregido. Detalle: `documentos/gate_unificado_2026-08-22.md`.

> **Qué es esto.** El ítem 2 del plan unificado: degradar el `⟺` de `(M4-j3)` a `⟸` donde
> esté escrito. Al hacerlo salió *por qué* falla, con forma cerrada: los dos lados piden que
> la densidad esté clavada en `½`, **pero con exponentes distintos**, y el contraejemplo del
> gate vive exactamente en la brecha entre los dos.
>
> Etiquetas: **la degradación: hecha y cerrada con grep / la ley de `(M4-j3)`: Derivada +
> verificada (razones 0,91–1,10) / la ley del blanco: Derivada, verificada SÓLO a `eps = 0,4`
> (a `eps ≤ 0,2` el piso de fluctuación la tapa a estos `m`) / la separación de umbrales:
> DERIVADA de las dos leyes, no medida directamente.**

---

## 1. Lo que decía y lo que queda

`R1_dualidad_tensor` §1 y §4 escribían

```
(M4-j3)  ⟺  D = O(m⁵·polylog)  ⟺  Σ_{|W|=4} f_W³ = O(m²·polylog)
```

El gate B (hallazgo B8) tumbó el `⟺`: *«es FALSO en clase, con contraejemplo medido:
`(M4-j3)` vale y el blanco reducido falla — los dos lados piden balance de densidad con
fuerzas distintas»*. ⚠ La nota puso el aviso en su **encabezado** y dejó el `⟺` escrito en el
**cuerpo** (líneas 64 y 135): el modo de falla que el propio repo tiene como regla
(*«una corrección no está hecha hasta que llega a los documentos que se leen»*), esta vez
dentro de una sola nota.

**Cuál de los dos `⟺` falla, con precisión.** El **segundo** es identidad exacta: el Lema C da
`D = 24m³·Σ_{|W|=4} f_W³`, así que `D = O(m⁵polylog) ⟺ Σf³ = O(m²polylog)` **se mantiene**.
El que falla es el **primero**, y tiene que ser ése, porque es el único lugar donde entra algo
más: `ΣT₃⁴ = matricial + D`, y la brecha es la **parte matricial**.

## 2. ★ La razón, en forma cerrada: dos umbrales distintos

Con `eps = 1−2q` y `μ = eps²`, de `R1_matricial_cruda_2026-08-22` §4 y de las leyes que el
propio `codigo/gates/AUDIT_b8_equivalencia.py` predice en su encabezado:

```
el OBJETO   m²·M4  ≈  3 + 18·eps² + 6m·eps⁶     ⟵ (M4-j3) pide que esto sea O(polylog)
el BLANCO   Σf³    ≈  (eps⁴/8)·m³               ⟵ el blanco pide que sea O(m²·polylog)
```

★ Las dos derivaciones son **independientes y coinciden**: mi `3 + 18μ + 6m·μ³` de §6 es, con
`μ = eps²`, exactamente el `3 + 6·eps⁶·m` que el audit predecía, más el subdominante `18eps²`.

Despejando cada condición:

```
(M4-j3)   pide   6m·eps⁶ = O(1)   ⟺   |1−2q| = O(m^{−1/6})
el blanco pide   eps⁴·m  = O(1)   ⟺   |1−2q| = O(m^{−1/4})
```

y `m^{−1/4} ≪ m^{−1/6}`, o sea **el blanco es estrictamente más fuerte**. Por lo tanto:

> **la implicación que sobrevive es `blanco ⟹ (M4-j3)`, o sea `(M4-j3) ⟸ Σf³ = O(m²polylog)`**,
> y en la ventana `|1−2q| ∈ (m^{−1/4}, m^{−1/6})` **vale `(M4-j3)` y falla el blanco** — que es
> el contraejemplo del gate, ahora con fórmula en vez de con un host.

La ventana no es un artefacto chico: se **ensancha** con `m`.

```
m = 10³:  eps ∈ (0,178 , 0,316)    ancho relativo  1,8×
m = 10⁶:  eps ∈ (0,0316, 0,100)                    3,2×
m = 10⁹:  eps ∈ (0,0056, 0,0316)                   5,6×
```

## 3. Lo verificado, y lo que NO se pudo verificar a estos `m`

`codigo/R1_b8_dos_umbrales.py`, enumeración exacta de las `m³` tripletas ordenadas
(`T₃` por `einsum`) y `Σf³` por el residuo del Lema C, `m = 48, 64, 96`:

```
   m     q    eps   S4/m⁵   ley 3+18e²+6me⁶  razón     Σf³      ley e⁴m³/8   razón
  48  0,50   0,00   3,003        3,000        1,001    −2,62         0          —
  64  0,50   0,00   3,044        3,000        1,015   +11,72         0          —
  96  0,50   0,00   2,979        3,000        0,993    +7,25         0          —
  48  0,55   0,10   3,029        3,180        0,953    −5,84       1,38      −4,23
  96  0,55   0,10   3,063        3,181        0,963    +4,37      11,06       0,40
  48  0,60   0,20   3,420        3,738        0,915     2,29      22,12       0,10
  96  0,60   0,20   3,671        3,757        0,977    87,85     176,9        0,50
  48  0,70   0,40   7,570        7,060        1,072    178,4     353,9        0,50
  96  0,70   0,40  11,218        8,239        1,362   1804      2831          0,64
```

- ✅ **La ley del OBJETO ajusta**: razones `0,91–1,10` para `eps ≤ 0,2`, y el control a
  `eps = 0` da `3,00 / 3,04 / 2,98` contra el piso derivado `3` — el baseline que
  `R1_dualidad_tensor` reportaba como número empírico (`2,974`, `2,998`). El `1,362` de
  `q=0,7, m=96` es el término `6m·eps⁶` empezando a dominar, y va en la dirección correcta.
- ⚠⚠ **La ley del BLANCO NO se puede verificar a estos `m`.** `Σf³` tiene un **piso de
  fluctuación** que a `eps = 0` mide `−2,6 / +11,7 / +7,2`, y ese piso **tapa el término de
  densidad** para `eps ≤ 0,2` (a `q=0,55, m=48` la ley predice `1,4` y el medido es `−5,8`).
  Sólo `eps = 0,4` sale del piso, y ahí el escalado en `m` sí acompaña: razones medidas
  `2,55 / 3,97` contra `m³` esperado `2,37 / 3,38` (dentro del 18 %).
  ⟹ **la ley `Σf³ ≈ (eps⁴/8)m³` queda Derivada y verificada sólo en su régimen visible.**
  Verificarla en `eps ≤ 0,2` pide `m` bastante mayor — es cómputo, y va a la cola de la VM.

⟹ con precisión: **la separación de umbrales (`1/4` contra `1/6`) es DERIVADA de las dos
leyes cerradas, no medida directamente.** Una de las dos leyes está verificada; la otra sólo
en su régimen visible. La *dirección* de la implicación (`blanco ⟹ objeto`) sólo necesita que
los exponentes de `m` difieran (`m³eps⁴` contra `m·eps⁶`), que es álgebra, y coincide con el
contraejemplo que el gate ya había medido.

## 4. Dónde quedó escrito el `⟸` (cerrado con grep)

```
documentos/R1_dualidad_tensor_2026-08-19.md   §1 (línea 64) y §4 (línea 135)
documentos/KSSS_s10_2026-08-20.md             §4
documentos/R1_INDICE_2026-08-17.md            §5
paper/r1b/R1B_esqueleto_2026-08-20.md         tabla B8
codigo/R1_dualidad_tensor.py                  docstring
```

Los `⟺` que quedan en el repo son (i) el del Lema C, que **es** identidad, y (ii) los que
enuncian esta corrección.

## 5. Lo que esto le suma al hilo del paper

Es la **tercera vez** que el mismo umbral aparece, y siempre por densidad:

```
§6 (matricial)     matricial = O(m⁵)          ⟺  |1−2q| = O(m^{−1/6})
§6 (el blanco)     Σf³ = O(m²polylog)         ⟺  |1−2q| = O(m^{−1/4})
§7 (la clase)      lo que C-Ramsey ADMITE:       |1−2q| hasta 2^{1−2/C} − 1 = CONSTANTE
```

⚠ **«ADMITE», no «entrega» (corregido 22/08).** El enunciado de §7 es de **achievability**
(existe un `C`-Ramsey que llega a esa constante), y es justo la dirección que hace falta acá:
para mostrar que §6 no se puede aplicar en la clase hay que **exhibir** un miembro con la
densidad lejos de `½`. `documentos/R1_cap_worstcase_2026-08-22.md` §6.

⟹ los dos primeros piden que la densidad se clave a `o(1)` de `½`; el tercero sólo ofrece una
constante, que **crece** con `C`. **La brecha no es un detalle de constantes: es un exponente
contra una constante**, y por eso ninguna elección de `C` la cierra. Refuerza exactamente la
lectura de `R1_matricial_cruda` §5. ⚠⚠ RETIRADO 22/08: ese «§6 y §7 son una obstrucción,
no dos» es justamente lo que el gate refutó (densidad GLOBAL vs de BLOQUE). Son DOS, con el
mismo cap. `documentos/gate_unificado_2026-08-22.md`.

## 6. Código

```
codigo/R1_b8_dos_umbrales.py    (B8-1) escalado en m de las dos leyes · (B8-2) los umbrales ·
                                (B8-3) control a eps=0. Enumeración exacta de m³ tripletas.
```
