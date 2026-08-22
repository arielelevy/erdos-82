# ★★★ La barrera del crecimiento incremental: por qué TODO método incremental está confinado a los homogéneos — y por qué eso explica el techo de Ramsey

> **Qué es esto.** Fui a fondo con la idea 3 de `ideas_ataque_2026-08-22` (el «gadget de
> crecimiento»: la absorción está enterrada como *reparación*, pero los gadgets de
> desplazamiento uniforme son los que *agrandan* un regular, y esa pregunta no se había
> hecho).
>
> **La ruta MUERE**, y muere por el propio cálculo enterrado del repo. Pero al derivar por
> qué salió un enunciado que explica de raíz el fenómeno del día: **el crecimiento de a un
> vértice sólo produce conjuntos homogéneos.** No es difícil llegar al grado medio de a un
> vértice: es **imposible**.
>
> Etiquetas: **(C-1) el Lema del Paso Unitario: PROBADO (dos líneas) y verificado
> EXHAUSTIVAMENTE sobre todos los grafos etiquetados con `n ≤ 6` / (C-2) el cap por bloques:
> DERIVADO por primer momento; su chequeo numérico es sólo de orden de magnitud (ver §3).**

---

## 1. ★ El Lema del Paso Unitario

> **Lema.** Sea `U` un inducido `d`-regular de tamaño `k` en `G`, y `v ∉ U` tal que
> `U ∪ {v}` también es regular inducido. Entonces `U ∪ {v}` es **homogéneo** — un conjunto
> independiente o un clique.

**Prueba.** Al agregar `v`, cada `u ∈ U` pasa a grado `d + A_{uv}`. Para que todos sean
iguales, `A_{uv}` es **constante** sobre `u ∈ U`.
- Constante `0`: entonces `v` tiene `0` vecinos en `U ∪ {v}`, y el grado común es `d`, luego
  `d = 0` ⟹ `U ∪ {v}` es independiente.
- Constante `1`: entonces `v` tiene `k` vecinos, y el grado común es `d + 1 = k`, luego
  `U` era un clique de tamaño `k` ⟹ `U ∪ {v}` es un clique. ∎

No hay tercera opción. Dos líneas.

## 2. Verificación exhaustiva — y la columna que importa

Sobre **todos los grafos etiquetados** en `n` vértices (fuerza bruta sobre `2^C(n,2)`),
enumerando todo par `(U, v)` con `|U| ≥ 2`, `U` regular y `U ∪ {v}` regular:

```
  n   casos (U,v) con los dos regulares   homogeneos   con |U|>=2 y d MEDIO
  3                                    6            6                     0
  4                                  200          200                     0
  5                                 8330         8330                     0
  6                               554892       554892                     0
```

**0 contraejemplos sobre 563.428 casos.** Y **(C-1b) el control de no-vacuidad** pasa: la
hipótesis no es vacía, la cumplen cientos de miles de configuraciones.

★★ **La última columna es el resultado**: en ningún `n` hay un solo caso de crecimiento en
grado medio (`0 < d < k−1`). No es raro; el lema dice que es imposible.

## 3. El cap por bloques: agrandar el paso no salva la ruta

Para crecer en grado medio hay que agregar un **bloque** `W` de tamaño `w ≥ 2` con cada
`u ∈ U` viendo exactamente `σ` vértices de `W` (desplazamiento uniforme). Primer momento,
con `σ = w/2`:

```
E[#bloques buenos] ~ n^w · [C(w,σ) 2^{-w}]^k ~ n^w · (2/(pi w))^{k/2}
⟹  k  <=  2 w log n / log(pi w / 2)
```

⚠⚠ **Y ésa es EXACTAMENTE la fórmula que `R1_no_hay_local_2026-08-17` ya tenía** («las tuplas
de desplazamiento uniforme abundan hasta `y ≲ 2k log m / log(πk/2)»`). El cálculo es el
mismo; lo que cambia es para qué se lo lee.

**El `k` máximo alcanzable, por tamaño de bloque:**

```
   w     n=10^3    n=10^6    n=10^9
   2         24        48        72
   4         30        60        90
   8         44        87       131
  16         69       137       206
  64        192       384       575
 256        590      1180      1769
```

**(C-2b) crece LINEALMENTE en `w`** (dividido por `log w`). Para alcanzar `k = n^{2/3}` hace
falta `w = Θ(k)`: **no es crecimiento incremental, es construir todo de una vez.**

⟹ **la ruta del gadget de crecimiento muere.** Yo tenía razón en que «crecer ≠ reparar»,
y **me equivoqué** en que eso escapara al cap: el mismo primer momento lo alcanza.

⚠ **Honestidad sobre el chequeo numérico de (C-2)**: conté bloques buenos exactamente en
`G(18,½)` y la razón medido/fórmula va de `0,61` a `3,79`. A `k = 8` los conteos son `< 1`,
o sea domina el ruido de muestreo. **La fórmula es una derivación; el chequeo sólo confirma
el orden de magnitud, no la constante.** Lo que sostiene el argumento es el **escalado** de
la tabla, no esos seis números.

## 4. ★★ Por qué esto importa: cierra el diagnóstico del día

`perfil_por_grado_2026-08-22` midió que **toda la ganancia de `F` vive en los grados medios**
(en `G(m,½)` el medio aporta `1,7–2,2×` sobre los extremos) y que **el adversario gana
aplanando el medio**. Faltaba explicar *por qué* ninguna herramienta del repo llega ahí.

**El Lema del Paso Unitario lo explica.** Encadenado:

```
todo metodo INCREMENTAL construye agregando de a un vertice
   ⟹ por (C-1), lo que construye es HOMOGENEO
   ⟹ su tamaño esta capeado por hom <= 2 log2 n   (Erdos 1947)
   ⟹ NO PUEDE tocar el grado medio, que es donde vive toda la ganancia
```

⟹ **no es que Ramsey sea una coincidencia del método: es el techo exacto de toda una
familia de métodos**, y la familia se identifica por una propiedad sintáctica (crecer de a
un vértice), no por su contenido. Eso es una **barrera** en el sentido del §9 del paper, y
del tipo más fuerte: se aplica a métodos que ni siquiera se inventaron.

★ Y da el criterio para juzgar cualquier idea nueva, que es lo más útil que deja:

> **Si un método propuesto construye el conjunto regular agregando de a un vértice, está
> capeado en `2log₂n` antes de empezar. Para pasar de ahí, el paso mínimo tiene que ser un
> bloque de tamaño `Θ(k)` — o sea el método no puede ser incremental en ningún sentido
> útil.**

## 5. Lo que le deja al mapa

```
la idea 3 (gadget de crecimiento)   ⛔ MUERTA, por el mismo primer momento del entierro viejo
(C-1) Lema del Paso Unitario        ★ PROBADO + exhaustivo: entra al §9 del paper como
                                      barrera de familia (explica el techo de Ramsey)
(C-2) cap por bloques               derivado; k <= 2w log n / log(pi w/2)
el criterio de §4                   ★ el filtro barato para descartar ideas nuevas SIN
                                      implementarlas
```

⟹ de las tres ideas de `ideas_ataque`, la §3 muere acá; **sobreviven la §1 (dualidad) y la
§2 (el palíndromo)**, y la §1 sale reforzada: si ningún método incremental sirve, hay que ir
a uno **global**, y la dualidad es la familia global que el repo nunca tocó.

## 6. Código

```
codigo/barrera_crecimiento.py   (C-1a) exhaustivo sobre todos los grafos n <= 6
                                (C-1b) control de no-vacuidad
                                (C-2a) conteo exacto de bloques contra la formula
                                (C-2b) la tabla de escalado
```
