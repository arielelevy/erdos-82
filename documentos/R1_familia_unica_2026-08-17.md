# La familia única de R1 es la distribución de pesos del código de filas — y tiene un lema uniforme

> **Qué es esto.** Al cerrar las cuatro rutas de `(P-2)` y medir el descenso por `k`-swaps,
> quedó dicho que las tres piezas abiertas de R1 eran «la misma familia». Acá se escribe **qué
> familia es** —y resulta ser un objeto clásico— y se prueba **un lema que la ordena entera**,
> que además recupera el lema central del repo como su caso `j = 2`.
>
> Etiquetas: **Probado / Verificado / Abierto**.

---

## 1. La identidad que junta las tres piezas

El coeficiente de Fourier del perfil de clases de patrón en la dirección `W ⊆ [m]` es, por
definición y sin ninguna cuenta:

```
Σ_{v∈[m]} (−1)^{⊕_{i∈W} A_{iv}}  =  m − 2·wt( ⊕_{i∈W} r_i )
```

con `r_i ∈ F₂^m` la fila `i`. Y las tres piezas abiertas son evaluaciones de eso:

```
ARCOS de (P-2)          el arco de orden w es la DFT del perfil de clases de orden w
                        (R1_p2_instrumento §4: el arco |W|=1 da |E_S[i^{deg_S(v)}]|)
(P-3) cuantitativo      la identidad de códigos, ya en el repo y verificada a 1e-16:
                        g(T) = 1 − 2·w_{fuera de T}(Σ_{i∈T} r_{v_i})/(m−t)
DISPONIBILIDAD k-swaps  sumas de k vectores de patrón (R1_disponibilidad_kswaps §1)
```

⟹ **todo lo abierto de R1 es la distribución de pesos del código `F₂` generado por las filas
de `A`**, y el enunciado único es:

> **(LOW-W)** Para todo `G` `C`-Ramsey,
> `#{ W : |W| = j, wt(⊕_{i∈W} r_i) ≤ m/y } = O(m·polylog)`.
>
> ⚠⚠ **REFUTADA a `j ≥ 4` el mismo día** — `R1_j4_refuta_2026-08-17.md`. Hay un grafo `C`-Ramsey **certificado**
> con `Θ(m²)` codewords a `j=4` (`42089` a `m=128`, `171747` a `m=256`, exponente `2,03`), y una
> ley cerrada: el extremo en clase a nivel `j` vale `≈64·m^{j−2}/j!`, o sea **un factor `m` peor
> por nivel**. Sobreviven `j=1` (probado), `j=2` y `j=3` (extremo `Θ(m)`). La identidad de §1
> no se toca; lo que se cae es la FORMA del enunciado: hay que **pesar los niveles**.
> ```
> j = 1   = #{u : deg(u) ≤ m/y  o  ≥ m − m/y}      ← Lema 2 (Turán)   ★ PROBADO
> j = 2   = (CASI-GEMELOS)                          ← Abierto
> j ≥ 3   = el hueco w ≥ 3                          ← Abierto
> ```

## 2. ★ El lema que ordena la jerarquía — **Probado**, y es elemental

> **Lema (paridad inducida).** Si `⊕_{i∈W} r_i = 0` entonces **`G[W]` es un grafo PAR**: todos
> sus grados son pares.

*Demostración.* Evaluando el codeword en una posición `u ∈ W`: `⊕_{i∈W} A_{iu} = 0`. Como
`A_{uu} = 0`, eso es `⊕_{i∈W∖u} A_{iu} = 0`, o sea que `deg_W(u) = |N(u) ∩ W|` es par. ∎

Y los casos chicos **no son casos nuevos: son cosas que el repo ya tenía**:

```
j = 2   r_a = r_b  ⟹  A_{ab} = 0  ⟹  los gemelos son NO ADYACENTES
        = exactamente el Lema 3 del repo (N(u) ⊆ N(v) ⟹ u ≁ v), recuperado como j=2
j = 3   grados pares en tres vértices ⟹ 0 o 2 ⟹ TRIÁNGULO o terna VACÍA
        (equivalentemente A_{ab} = A_{ac} = A_{bc}, que sale de la simetría)
j ≥ 4   G[W] par
```

**Verificado** (`m = 10,12,14`, con tripletes plantados a mano respetando la simetría): los
codewords de peso `0` a `j = 3` son exactamente los plantados, **todos** triángulo o terna
vacía, y `G[W]` par en todos los `j`.

⟹ **la jerarquía no son tres argumentos distintos: es un lema con `j` como parámetro.**

## 3. ⚠ Y el lema dice también POR QUÉ `j = 2` sale gratis y `j ≥ 3` no

Esto es lo que más importa, porque explica el hueco en vez de sólo nombrarlo:

```
j = 2   «gemelos no adyacentes» + los gemelos son una RELACIÓN DE EQUIVALENCIA
        ⟹ una clase de gemelos es un INDEPENDIENTE ⟹ hom la acota  ⟹ GRATIS
j = 3   «triángulo o terna vacía» NO es homogeneidad, y «r_c = r_a ⊕ r_b» NO es una
        relación de equivalencia ⟹ no hay clase, no hay independiente, y hom no acota nada
```

⟹ **el mecanismo que hace gratis a `j = 2` no existe en `j = 3`**, y no por falta de esfuerzo:
un grafo puede tener muchísimos triángulos sin que `hom` crezca. El hueco `w ≥ 3` es
**cualitativo**, no una constante que falte ajustar.

## 4. Medido: los controles, y qué separan

`codigo/R1_codigo_pesos.py`, `m = 128`, `y = 15`, umbrales `m/y = 8`, `m/log m = 18`, `m/4 = 32`:

```
     host  j     #W     wt_min   ≤m/y   ≤m/log m   ≤m/4
      gnp  1     128       49       0        0        0
      gnp  2    8128       43       0        0        0
      gnp  3  341376       40       0        0        0
      aks  3  341376       35       0        0        0
   umbral  1     128        0      10       20       34
   umbral  2    8128        0     878     2043     3506
   umbral  3  341376        1    4405    20040    57105
explotado  2    8128        0      64       64       64     ← = m/2 EXACTO
explotado  3  341376       34       0        0        0
```

- **(L-1) VERDAD ✓**: `gnp` y `aks` dan **`0` en todos los `j` y todos los umbrales**, con pesos
  mínimos `35–49` contra `m/2 = 64`. El código de un host sano no tiene pesos bajos.
- **(L-2) DIENTES ✓**: el host `explotado` (`m/2` pares de gemelos exactos plantados) da
  **exactamente `64 = m/2`** en `j = 2`, todos de peso `0`, y **`0` en `j = 3`**. El contador
  mide lo que dice, y la construcción que sabemos que sobrevive a `C`-Ramsey aporta `O(m)`
  — justo en el borde de lo que `(LOW-W)` admite. ✓ consistente.
- `umbral` (anidado, `hom = m/2`, **fuera** de la clase) explota en todos los `j` (`10 → 878 →
  4405`), que es el comportamiento degenerado esperado.

⚠ **Lo que estos controles NO separan**: los sanos dan `0` y los degenerados están fuera de la
clase, así que **no dicen si `j = 3` es peor que `j = 2` DENTRO de la clase**. Para eso hace
falta un adversario en la clase que maximice el conteo a `j = 3` — y ahora el objetivo es
**exacto y barato** (contar pesos, sin CP-SAT; el `hom` sí hay que certificarlo).

## 5. ⚠ Una ruta que parecía obvia y es VACÍA: el rango `F₂`

`rango F₂ = d` ⟹ a lo sumo `2^d` filas distintas ⟹ alguna clase de gemelos tiene `≥ m/2^d`
vértices ⟹ (por el §2 con `j=2`, que da independiente) **`hom ≥ m/2^d`**. O sea

```
hom ≤ C·log m  ⟹  rango F₂(A) ≥ log₂m − log₂log₂m − O(1)
```

Es correcto y elemental. **Y es vacío**: medido, los hosts tienen rango **casi pleno**
(`126/128`, `254/256`; siempre **par**, porque una matriz de adyacencia con diagonal nula es
alternante), así que `m/2^{rango} ≈ 0` y la cota no dice nada. Y al revés: `umbral` tiene rango
`126` y `α = 65 = m/2`, o sea que **rango alto no impide `hom` grande**. **No reabrir por acá.**

## 6. Estado de la familia

```
(LOW-W) j = 1     ★ PROBADO — es el Lema 2 (Turán)
(LOW-W) j = 2     Abierto = (CASI-GEMELOS). Verificado adversarialmente (ley Q(hom)).
                  El mecanismo gratis (clase de gemelos ⟹ independiente) es §2 con j=2.
(LOW-W) j ≥ 3     Abierto, y §3 dice que es CUALITATIVAMENTE distinto: no hay relación de
                  equivalencia, no hay clase, hom no acota. Handle disponible: G[W] par.
```

⟹ **lo accionable**: un adversario **dentro de la clase** que maximice el conteo de `(LOW-W)` a
`j = 3` con `hom` certificado por CP-SAT. Si lo puede hacer grande, `(LOW-W)` es falsa a `j ≥ 3`
y R1 pierde su familia; si no puede, es la primera evidencia de que la familia entera se sostiene
y `(CASI-GEMELOS)` es representativa.

## 7. Código

```
codigo/R1_codigo_pesos.py   el conteo de pesos bajos por j, con los controles (L-1)…(L-4)
```
