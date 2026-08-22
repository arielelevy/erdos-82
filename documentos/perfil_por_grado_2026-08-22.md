# ★ El perfil de `F` por grado: todo lo que el repo probó es una herramienta de grado EXTREMO, y el problema vive en el MEDIO — con una consecuencia que reabre media línea enterrada

> **Qué es esto.** Un brainstorming en frío sobre el estado consolidado (paper unificado,
> las ocho ramas, R2/R5 cerradas, (RAM) cerrada), **anclado en una medición nueva** en vez de
> en impresiones.
>
> La medición: descomponer `F = max_d F_d` grado por grado, cosa que el repo nunca hizo — mide
> siempre el máximo y nunca de dónde sale.
>
> Resultado: **en el grafo típico el máximo vive en el medio y aporta `1,7–2,1×` sobre los
> extremos; en los MINIMIZADORES aporta mucho menos (`R = 1,11–1,40` contra `1,67–2,25`,
> sin solapamiento en 6/6 órdenes).** Y de ahí sale una reformulación de #82 que el corpus no tiene, más una lectura
> nueva de un entierro propio.
>
> Etiquetas: **la medición: `F_d` por CP-SAT con testigo verificado a mano, 18 hosts, 15 con
> el perfil CERRADO / la pertenencia a clase: CERTIFICADA por infactibilidad en las dos
> direcciones, 8/8 / la reformulación: Derivada / la relectura del entierro: HIPÓTESIS.**

---

## 1. Lo medido

`F_d` = mayor inducido `d`-regular. Criterios (H-1)…(H-5) prefijados;
`R = F / max(F_0, F_1)` = cuánto aporta el medio sobre el extremo.

```
     familia    m  F0=α   F1   F2    F   d*   d*/k      R
         gnp   20     5    6    7   10    5  0,500   1,67
         gnp   24     6    6    8   11    4  0,364   1,83
         gnp   28     6    6    8   12    4  0,333   2,00
         gnp   32     6    8    9   14    6  0,429   1,75
         gnp   36     7    8    9   17    8  0,471   2,12
         gnp   40     8    8   10   14    6  0,429   1,75
 minimizador   28     7    8   10   10    3  0,300   1,25
 minimizador   32     9    8   10   10    4  0,400   1,11
 minimizador   36    10   10   11   12    5  0,417   1,20
 minimizador   40     9   10   12   12    3  0,250   1,20
```

**(H-2), el discriminante prefijado, SEPARA las dos familias:**

```
                m =  20    24    28    32    36    40    44    48
gnp          R = 1,67  1,83  2,00  1,75  2,12  1,75  2,25  2,25   -> SOSTIENE (H-perfil) 8/8
minimizador  R =              1,25  1,11  1,20  1,20  1,40  1,40  -> lo REFUTA 6/6
```

★ **Lo robusto es la SEPARACIÓN, no la planitud.** `R_min < R_gnp` en los 6 órdenes donde
hay las dos familias, sin solapamiento (1,11–1,40 contra 1,67–2,25), factor ~1,6.
⚠ **Corrijo una lectura mía prematura**: con `m = 28..40` escribí «PLANO en cuatro órdenes»;
con `m = 44, 48` sube a `1,40`, así que **«plano» no se sostiene** — hay tendencia leve al
alza. Lo que se sostiene es la separación.
⚠ **(H-1) VERDAD, parcial en la segunda tanda**: 0/6 hosts sin cerrar a `m ≤ 40`, pero
**3/8 a `m = 44, 48`** (`G(44,½)`, `G(48,½)` y `min h=0,4` a `m=48` tienen grados sin
resolver). En esas filas `F` es cota inferior ⟹ **`R` también lo es**, y la subida a 1,40
podría ser real o artefacto de presupuesto. No se decide con esto.

## 2. ★ Lo que eso dice, y es una reformulación de #82 que no está en el corpus

La tabla de los caps del repo, releída por grado:

```
d = 0      conjunto independiente   <= C log n    Ramsey. CAPEADO.
d = 1      matching inducido        ~ log n       G(n,1/2) lo tiene Theta(log n): mismo cap
d = k-1    clique                   <= C log n    Ramsey. CAPEADO.
d ~ k/2    GRADO MEDIO              n^{2/3}       KSW. ES TODO EL SALTO.
```

⟹ **toda herramienta que este repo probó y que quedó capeada es una herramienta de grado
EXTREMO**: homogeneidad, Ramsey, gemelos y anti-gemelos, el palomar sobre clases, la escalera
modular (que arranca en `M₂`, o sea paridad), Prömel–Rödl. Y el §6/§7 del paper prueba que el
segundo momento **no ve** el medio. Las dos cosas juntas explican por qué todo termina en
`log n`: **no es mala suerte, es que nadie tiene una herramienta de grado medio.**

★ Y la medición agrega el giro, que es el que importa: **el adversario gana aplanando el
medio.** En `G(m,½)` el medio aporta el doble; en el minimizador `F ≈ α` (a `m = 32`:
`α = 9`, `F = 10`). O sea el minimizador **no pelea contra `hom`** —no puede, Ramsey se lo
fija— sino contra los grados medios. De ahí:

> **REFORMULACIÓN. #82 es: ¿puede un grafo `C`-Ramsey ser POBRE EN EL MEDIO?**
> Precisamente: ¿existe `C` tal que para infinitos `m` haya un `C`-Ramsey con
> `max_{d} F_d = O(\log m)` — o sea con el perfil aplanado hasta el nivel que Ramsey ya
> garantiza en los extremos?

⚠ Alcance: `m ≤ 48`, y los «minimizadores» lo son **dentro de la familia de la grilla**, no
globales. La forma del perfil se lee; el exponente no.

## 2bis. ★ Y las dos familias ESTÁN EN CLASE, certificado — así que la separación sí habla de `C`-Ramsey

El paso que la primera versión de esta nota se salteó: nunca verifiqué que los hosts pobres en
el medio fueran `C`-Ramsey. Si no lo fueran, la separación no diría nada del problema.
`hom` certificado en modo DECISIÓN, **infactibilidad en las dos direcciones** (criterios
(E-1)…(E-4), `codigo/perfil_en_clase.py`), 8/8 cerrados:

```
     familia    m  hom  C_G = hom/log2 m    F   F/hom   F/(2 log2 m)
         gnp   28    7            1,456    12   1,714         1,248
 minimizador   28    7            1,456    10   1,429         1,040
         gnp   32    7            1,400    14   2,000         1,400
 minimizador   32    9            1,800    10   1,111         1,000
         gnp   36    7            1,354    17   2,429         1,644
 minimizador   36   10            1,934    12   1,200         1,161
         gnp   40    7            1,315    14   2,000         1,315
 minimizador   40    9            1,691    12   1,333         1,127
```

**(E-2) las dos familias son `C`-Ramsey al mismo orden**: `C_G` medio `1,381` contra `1,720`,
razón **1,245 < 1,5** ⇒ la separación `R ≈ 2,0` contra `R ≈ 1,2` **sí habla de `C`-Ramsey**.

**(E-3) y el número que importa**: `F/(2 log_2 m)`, o sea cuánto supera `F` al **piso de
Ramsey**. El gnp da `1,25 / 1,40 / 1,64 / 1,32`; el minimizador **`1,04 / 1,00 / 1,16 /
1,13`** — prácticamente **sentado en el piso**.

⇒ **respuesta parcial a la reformulación: a `m ≤ 40`, SÍ — un `C`-Ramsey certificado puede
ser pobre en el medio, y su `F` se sienta en el piso de Ramsey.**

⚠⚠ **(E-4) Y por qué eso NO decide nada asintótico**, calculado y no supuesto:

```
  m =    48:  2log2 m = 11,2   m^(2/3) =   13,2   razon  1,18   <- INDISTINGUIBLES
  m =   128:  2log2 m = 14,0   m^(2/3) =   25,4   razon  1,81   <- ya se separan
  m =   512:  2log2 m = 18,0   m^(2/3) =   64,0   razon  3,56
  m =  4096:  2log2 m = 24,0   m^(2/3) =  256,0   razon 10,67
```

★ **`m = 128` es el primer orden donde las dos hipótesis se distinguen (1,81×), y la
dirección que hace falta es la BARATA**: «pobre en el medio» dice `F` **chico**, así que un
**testigo verificado** grande la refuta, y los testigos son SAT, no infactibilidad. Es la
misma lección de instrumento que el 22/08 costó cinco días de cola de VM, aplicada al
derecho. `codigo/piso_ramsey_m128.py`.

## 3. ★★ Y una relectura de un entierro propio, que es lo más accionable que salió

`R1_no_hay_local_2026-08-17.md` enterró **absorción / RRS** con este cálculo:

```
P(|N(u) ∩ W| = 1  y  |N(u') ∩ W| = 0 para todo u' != u)  =  k·2^{−ky}   x C(m,k) ≈ m^k
⟹ hace falta y < log2 m,  POR DEBAJO de la banda   ⟹ no hay gadgets aditivos UNITARIOS
```

y agrega: los que **sí** existen —las tuplas de **desplazamiento uniforme**, todas las sumas
de columna iguales a `s`, que **abundan** hasta `y ≲ 2k log m / log(πk/2)`— «preservan el
perfil relativo y no arreglan nada».

★ **Eso es cierto para REPARAR y falso para CRECER.** Un gadget de desplazamiento uniforme
es exactamente lo que hace falta para **agrandar** un conjunto ya regular:

```
U regular de grado d, tamano k.  W adjunto UNIFORMEMENTE (cada u in U ve sigma vertices de W,
cada w in W ve s vertices de U).  Entonces U u W es regular  <=>  deg_W(w) = d + sigma - s
para todo w, y el conteo de aristas cruzadas fuerza  sigma = |W| s / k.
```

⟹ **la absorción está enterrada como reparación; como CRECIMIENTO la pregunta ni se hizo.**
Y es una pregunta de grado medio: los candidatos son `C_s = {v : |N(v) ∩ U| = s}` con `s`
en la moda, que por el TLC local tiene tamaño `≈ m/√k` — o sea **lineal salvo `√k`**, no
exponencialmente raro. Encaja exactamente con §2: el crecimiento vive en el medio.

⚠⚠ **Y la obstrucción, dicha de entrada para no repetir R2**: hay que hallar `W ⊆ C_s` que
sea **a la vez** internamente regular y uniformemente adjunto a `U`. La primera condición
sola es #82 sobre `G[C_s]`, o sea **la recursión podría ser circular como R2**. La diferencia
—y es la razón para mirarlo— es que `C_s` **no es un inducido cualquiera**: está definido por
una condición de grado relativa a `U`, y la segunda condición es un enunciado de
**equidistribución**, que es el tipo de cosa que KSSS sí controlan.

## 4. Lo que se descarta, y por qué — para que no vuelva

- ⛔ **Absorción como REPARACIÓN**: enterrada con certificado (arriba). No se reabre.
- ⛔ **Blow-ups / sustituciones para hacer `F` computable por álgebra lineal.** La idea era
  esquivar el muro de medición: en un blow-up, «regular» es un sistema lineal `Aa = d·1` en
  `n` variables en vez de una búsqueda sobre `nt` vértices. **No sirve: la sustitución
  multiplica el `hom`** (`α(G[H]) ≈ α(G)α(H)`), así que esas familias salen de clase por un
  factor `log`. Verificado antes de proponerlo.
- ⛔ **Matchings inducidos (`d = 1`) como ruta.** Parecía prometedor —`F ≥ 2·(matching
  inducido)`, y no pasa por `hom`— pero `G(n,½)` tiene matching inducido `Θ(log n)`: el
  cálculo de primer momento da `n^{2t}2^{-2t²} = 1` ⟹ `t ≈ log n`. **Mismo cap, misma
  construcción de Erdős.** Y la medición lo confirma: `F_1 ≈ F_0` en 10/10 hosts.

## 5. Lo que sigue, si esto se toma

1. **La medición que decide §3**, y es barata: en hosts EN CLASE, ¿existe `W ⊆ C_s`
   internamente regular y uniformemente adjunto? Criterio a fijar antes: qué fracción de
   `(U, s)` admite un `W` de tamaño `≥ 2`, y si esa fracción **crece o cae** con `m`.
2. **Extender el perfil a los hosts `C`-Ramsey certificados del paper** (no sólo a la grilla),
   que es donde el enunciado de §2 vive de verdad.
3. Si el perfil aplanado se confirma en clase, **`max_d F_d = O(log m)` es un enunciado
   falsable y nuevo**, y su negación es #82.

## 6. Código y datos

```
codigo/perfil_F_por_grado.py                            (H-1)..(H-5) prefijados
codigo/resultados_funsearch/perfil_F_por_grado.json     m = 20..32
codigo/resultados_funsearch/perfil_F_por_grado_b.json   m = 36..48
```

---

# Apéndice: el test a `m = 128` NO se pudo correr — el instrumento no tiene poder, y se declara

`(E-4)` dejó `m = 128` como el primer orden donde el piso de Ramsey (`14`) y la escala de KSW
(`25`) se distinguen. Intenté correrlo. **No sale, y la razón está medida.**

## Por qué la dirección es la barata (y por qué eso igual no alcanzó)

«Pobre en el medio» dice `F` **chico** ⟹ un **testigo verificado** grande la refuta. Los
testigos son SAT, no infactibilidad. Eso hace el test factible **en principio**.

## Tres instrumentos, tres fracasos del control de poder (B-4)

```
v1  CP-SAT «existe inducido d-regular de tamano >= k»    no cerro NI EL PRIMER HOST en 15 min
    ⚠ error mio, el tercero del dia de la misma familia: para la direccion barata NO hace
      falta un solver COMPLETO. CP-SAT gasta su tiempo en poder decir «no existe».
v2  descenso local estricto sobre la varianza            control G(m,1/2): F = 0
v3  recocido sobre la varianza (media flotante)          control: F = 11  (objetivo ~36)
v4  recocido con d FIJO, movimiento dirigido al peor     control: F = 15  (objetivo ~36)
    vertice y filtro de paridad (k*d par)
```

**(B-4) el control de poder disparó las tres veces, y por eso NO SE LEE NINGUNA FILA.**
Los hosts en clase dieron `F ≥ 12, 18, 16`, pero **no significan nada** mientras el mismo
buscador no alcance en el aleatorio lo que ya sabemos que hay.

## Y el objetivo del control está calibrado con dato propio, no con la asintótica

`F` **exacto** de `G(m,½)` en la serie que medí:

```
   m  = 20  24  28  32  36  40  44  48
   F  = 10  11  12  14  17  14  18  18      pendiente log-log = 0,701   (KSW: 2/3 = 0,667)
```

⟹ extrapolado, `F(G(128,½)) ≈ 36`. El buscador llega a **15**: le falta un factor `2,4`.
★ De paso, la serie **valida KSW en el rango medible**: `0,701` contra `0,667`, y es el
primer chequeo del repo de esa constante contra `F` exacto.

## Qué haría falta, dicho para el que siga

- El cuello no es el tamaño del grafo: es que el paisaje de `Σ(g_v − d)²` a `m = 128` tiene
  mínimos locales que un swap simple no cruza. **Vecindad más grande** (swaps dobles,
  tabú, o cadenas de eyección) es lo primero.
- Alternativa que no probé: **construir** en vez de buscar. La prueba de KSW es de segundo
  momento; si tiene una versión constructiva, da el testigo directo.
- ⚠ Y el criterio se queda fijado: **la fila del host en clase sólo se lee cuando el control
  `G(m,½)` llegue a `≥ 1,5×` el piso.** Hoy está en `1,07`.

## Estado de la reformulación, sin adornos

```
¿un C-Ramsey puede ser pobre en el medio?
  a m <= 40    SI, y con certificado: hom cerrado por infactibilidad 8/8, y los
               minimizadores dan F/(2log2 m) = 1,04..1,16 -- sentados en el piso
  a m = 128    NO SE SABE, y hoy no se puede medir: el instrumento llega al 42 % del
               objetivo en el propio control
  asintotico   es la conjetura
```
