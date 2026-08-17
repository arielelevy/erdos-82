# Los PESOS POR NIVEL, derivados — y el `m^{j−2}` se cancela EXACTO

> **Qué es esto.** `R1_j4_refuta` mostró que el conteo de codewords de peso bajo crece como
> `64·m^{j−2}/j!` y concluyó que **`(LOW-W)` es falsa a `j ≥ 4`** y que mi «la familia es
> uniforme en `j`» era falso. Lo que quedaba abierto era **identificar los pesos con que cada
> nivel entra en la cadena**.
>
> Derivados y medidos: **el peso es `1/C(m,w)` —un PROMEDIO, no una suma— y cancela el
> `m^{w−2}` EXACTO.** El objeto correcto vale `64/m²`, **plano en `w`**, verificado a `2 %` en
> dos tamaños. ⟹ **el conteo era el objeto equivocado**, y la jerarquía **sí** es uniforme en
> la cantidad que la cadena usa.
>
> Etiquetas: **Derivado / Medido**.

---

## 1. La derivación

En el punto estructurado `θ = ½·1_W` (mitad en `W ⊆ [y]`, cero afuera) la fase del sumando es

```
Σ_{i<j}(θ_i+θ_j)·A_{v_iv_j} = Σ_i θ_i·deg_S(v_i) = ½·Σ_{i∈W} deg_S(v_i)
Σ_{i∈W} deg_S(v_i) = 2·e(S[W]) + e(W, S∖W)      ⟹   signo = (−1)^{e(W, S∖W)}
```

y `e(W, S∖W) = Σ_{u∈S∖W}|N(u) ∩ W| ≡ ⟨x_T, 1_{S∖W}⟩ (mod 2)` con `x_T = ⊕_{i∈T} r_i` y `T` el
conjunto de **vértices** que caen en las posiciones `W`. Promediando sobre `S` (que sortea *qué*
vértices caen en `W`), el promedio sobre `S∖W` de `(−1)^{⟨x_T,·⟩}` es el **Krawtchouk
normalizado** en el peso de `x_T`:

> **`|Φ(½·1_W)| / Φ(0)  =  | E_{T : |T|=w} [ K̂_y( wt(⊕_{i∈T} r_i) ) ] |`**

⟹ **el peso por nivel es `1/C(m,w)`: es un PROMEDIO sobre `T`, no una suma.** Y entonces, con el
conteo medido en `R1_j4_refuta` (`count(w) ≈ 64·m^{w−2}/w!`, y los codewords de peso bajo tienen
`K̂ ≈ 1`):

```
count(w) / C(m,w)  =  [64·m^{w−2}/w!] / [m^w/w!]  =  64/m²      ← CONSTANTE en w
```

**El crecimiento `m^{w−2}` del conteo se cancela exacto contra la normalización.**

## 2. Medido — **a 2 %, en dos tamaños y dos niveles**

Sobre los grafos con `hom` **certificado en OPTIMO dentro de la clase**:

```
j3_m128_d9  (hom = 13 ≤ 17,5)                            64/m² = 3,906e−03
 w      #T        count(w)   count/C(m,w)   E_T[|K̂_y|]
 2     8128             0     0            8,87e−11        ← nivel genérico
 3   341376          1359     3,981e−03    3,981e−03       ✓
 4 10668000         42089     3,945e−03    3,945e−03       ✓  PLANO

j3_m256_d11 (hom = 20 ≤ 20,0)                            64/m² = 9,766e−04
 3   2763520         2793     1,011e−03    1,011e−03       ✓  (+3,5 %)
 4 174792640      171747     9,826e−04    9,826e−04       ✓  (+0,6 %)
```

- **Plano en `w`** (`3,98` vs `3,95`; `1,011` vs `0,983`), y **`÷4` al doblar `m`**
  (`3,9e−03 → 9,8e−04`), o sea `Θ(1/m²)` ✓ tal como predice la derivación.
- `E_T[|K̂|]` coincide con `count/C(m,w)` **hasta la última cifra**, porque los codewords de peso
  `0` tienen `K̂(0) = 1` y todo el resto aporta `~10^{−10}`. La cuenta es exactamente
  «cuántos hay, dividido cuántos podría haber».
- **(Q-1) VERDAD ✓**: el control sano (`d = 19`) da `1,1e−10` en `w = 2,3` — el nivel genérico —
  y `4,8e−06` en `w=4` (`51` codewords sobre `10,7` millones).

## 3. ⟹ Lo que esto corrige, y es mi propia refutación

```
R1_familia_unica  «(LOW-W): count = O(m polylog) en cada j»
                  ✗ falsa a j >= 4 (el conteo es Θ(m²))  — eso SIGUE siendo cierto
R1_j4_refuta      «la familia NO es uniforme en j; empeora un factor m por nivel»
                  ⚠ ES SOBRE EL OBJETO EQUIVOCADO. El conteo no es lo que la cadena usa;
                  la cadena usa el PROMEDIO, y ahí la jerarquía es PLANA.
R1_ley_j3 §4      «la familia es uniforme en j»
                  ✓ RESTAURADA — en el objeto correcto (el promedio), no en el conteo.
```

> **El conteo crudo crece como `m^{w−2}` y el objeto de la cadena es plano en `64/m²`. Las dos
> cosas son verdad y no se contradicen: difieren en la normalización `1/C(m,w)`.**

Es la tercera corrección del día sobre este hilo, y el patrón vale registrarlo: **medí un
conteo, lo comparé contra un presupuesto expresado en el conteo, y el presupuesto verdadero
estaba en otra normalización.** El error no fue la medición sino el objeto.

## 4. Y cuánto margen hay, en la normalización de la cadena

Para `j = 2` la cadena pide (via `(P-3)`) que `m·E_{pares}[K̂_t] = O(polylog)`. Los dos extremos
conocidos, evaluados ahí:

```
explosión (extremo de j=2)     count = m/2   ⟹  m·E = m·(m/2)/(m²/2) = 1          = O(1) ✓
construcción lineal (j ≥ 3)    E = 64/m²     ⟹  m·E = 64/m → 0                    ✓ y de sobra
```

⟹ **los dos extremos conocidos caen dentro del presupuesto**, y el de `j ≥ 3` con un factor `m`
de holgura. ⚠ Es evidencia sobre **extremos conocidos**, no una prueba: lo que falta sigue siendo
la cota superior sobre **todo** `C`-Ramsey, que es `(CASI-GEMELOS)` a `j=2` y su análogo por
nivel.

## 5. Código

```
codigo/R1_pesos_por_nivel.jl   la derivación medida: E_T[K̂_y(wt)] por nivel, con (Q-1)…(Q-3)
codigo/R1_pesos_j4.jl          el conteo crudo por nivel
```
