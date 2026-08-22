# ★ El perfil de `F` por grado: todo lo que el repo probó es una herramienta de grado EXTREMO, y el problema vive en el MEDIO — con una consecuencia que reabre media línea enterrada

> **Qué es esto.** Un brainstorming en frío sobre el estado consolidado (paper unificado,
> las ocho ramas, R2/R5 cerradas, (RAM) cerrada), **anclado en una medición nueva** en vez de
> en impresiones.
>
> La medición: descomponer `F = max_d F_d` grado por grado, cosa que el repo nunca hizo — mide
> siempre el máximo y nunca de dónde sale.
>
> Resultado: **en el grafo típico el máximo vive en el medio y aporta `1,7–2,1×` sobre los
> extremos; en los MINIMIZADORES el medio no aporta casi nada (`R ≈ 1,2`, plano en cuatro
> órdenes).** Y de ahí sale una reformulación de #82 que el corpus no tiene, más una lectura
> nueva de un entierro propio.
>
> Etiquetas: **la medición: `F_d` exacto por CP-SAT con testigo verificado, 10 hosts, 0 sin
> cerrar / la reformulación: Derivada / la relectura del entierro: HIPÓTESIS, sin testear.**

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
gnp          R = 1,67  1,83  2,00  1,75  2,12  1,75      -> SOSTIENE (H-perfil), 6/6
minimizador  R = 1,25  1,11  1,20  1,20                  -> lo REFUTA, 0/4, y PLANO
```

**(H-1) VERDAD ✓** 0/10 hosts con algún grado sin cerrar; cada `F_d` con testigo verificado
a mano y su tope por infactibilidad.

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

⚠ Alcance: `m ≤ 40`, y los «minimizadores» lo son **dentro de la familia de la grilla**, no
globales. La forma del perfil se lee; el exponente no.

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
