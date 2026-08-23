# Para cerrar (RAM): la cadena completa, qué está probado y qué falta exactamente

> **Qué es esto.** El estado de la vara —lo único de lo que T2 = `0,5224` depende— después
> de la jornada del 23/08, escrito para que sea **terminable**. Cada paso lleva su etiqueta
> y su script. Lo que falta son **dos enunciados**, los dos nombrados.
>
> ⚠ **Nada acá está por encima de su estado interno.** Los pasos marcados PROBADO tienen
> demostración; los marcados MEDIDO son mediciones y se dice el alcance.

---

## 1. Qué es la vara, y por qué esta cadena la ataca

`T2 = f(n) ≥ 0,5224 log₂n` es **condicional a la vara y a nada más**
(`ESTATUS_teoremas_2026-08-16.md`). La vara es
`Σ = Σ_w C(k,w)·√Λ_w ≤ VARA^k` con `VARA = 2^{1−δ′/(½+δ′)} = 1,94143`, y por la identidad
del binomio (`vara_enunciado_minimo`) se reduce **exactamente** a

```
        √Λ_w ≤ ε^{k−w}        con        ε ≤ VARA − 1 = 0,94143
```

★ **El enlace, verificado en la fuente** (`verificar_TD_lambda.py`):
`Λ_w = E_ν[ρ^{2(k−w)}]` con `ρ = (|C_J|/C_J^tri)^{1/(k−w)}`, y `s := |C_J|/C_J^tri` es
exactamente el `ratio = |T|/Σ|η|` que `exacto_w2.jl` computa. Luego

```
        Λ_w = E[s²]    ⟹    √Λ_w ≤ sup s
```

⟹ **basta una cota PUNTUAL sobre `s`.**

## 2. La cadena, paso por paso

| # | enunciado | estado | script |
|---|---|---|---|
| 1 | el signo de TD-F′ es `(−1)^{e(J₀,J₀ᶜ)}`, la **paridad del corte** | **PROBADO** + exhaustivo (168.146 casos) | `vara_signo_cruce.py` |
| 2 | en un `d`-regular exacto eso es constante ⟹ **cero cancelación**: toda la cancelación viene de la ventana | **PROBADO** (2 líneas) | — |
| 3 | con `S = {grado alto}`, el carácter es `(−1)^{|J₀∩S|}` | **PROBADO** | `vara_krawtchouk.py` |
| 4 | en el ensemble completo factoriza: `(−1)^{wq}·(−1)^{|J₀∩S|}·(−1)^{sa+sb}` | **PROBADO** + exhaustivo (46.402, 0 fallas) | `vara_factorizacion.py` |
| 5 | condicionando en `(a,b,q)` el carácter extra sale con valor absoluto, **sin suponer nada** | **PROBADO** | `vara_cota_condicional.py` |
| 6 | `c_i ∈ {q−2,q−1,q}` ⟹ 3 clases ⟹ `Σ_S (−1)^{\|J₀∩S\|}N_S = Σ_n N(n)Π_j K_{n_j}^{(M_j)}(m_j)` | **PROBADO** + exacto en enteros (16/16) | `vara_tres_krawtchouk.py` |
| 7 | **Lema**: `\|K_n^{(M)}(m)\| ≤ (2^M/π)·B((m+1)/2,(M−m+1)/2)`, **uniforme en `n`** | **PROBADO** (3 líneas) + verificado (domina 15/15, ajustado en el centro) | `vara_lema_riguroso.py` |
| 8·i1 | `P(J₀ = unión de clases) ≈ 2^{1−k}`, tasa `≈ 0,28` | **PROBADO** (cerrado) + MC | `vara_cierre_paso8.py` |
| 8·i2 | `E_p[\|κ\|] ≤ (s+1)²Π_jB_j/C(k,s)`, **sin problema de esquinas** (el lema es uniforme en `n`) | **PROBADO para `k ≥ 11`** | `vara_cierre_paso8.py` |
| 8·fin | el chequeo finito `k ≤ 10`, **exacto y sobre todas las configuraciones** | **HECHO** | `vara_exacto_ab.py` |

**Y el número que sale**, exacto, sin muestreo, promediando sobre todos los `(a,b)` con su
peso (`vara_exacto_ab.py`):

```
    k     8      10      12      14      16      20
  tasa 0,6195  0,5952  0,5888  0,5741  0,5698  0,5571      contra la vara 0,94143
```

decreciente, con margen, y **tendiendo a `1/2`** — que es exactamente lo que el Lema del
paso 7 predice en forma cerrada.

## 3. ★ Lo que falta: DOS enunciados

### (A) `8b` — CERRADO salvo cita: el mecanismo está identificado y verificado

> **(8b)** `N_max/N_min ≤ k^{O(1)}` sobre la rebanada `{d = c + 1_S : |S| = s}`.

★ **Sale de McKay–Wormald más una observación de dos líneas.** La fórmula asintótica da

```
log N(d) = f(Σd)  −  Σ_i (d_i − d̄)² / (2λ(1−λ)k)  +  …
```

y en la rebanada **`Σd` está FIJO** (vale `Σc + s`). Además `d_i = c_i + 1_{i∈S}` con
`c_i ∈ {q−2,q−1,q}`, así que `|d_i − d̄| ≤ 4` y **`Σ(d_i−d̄)² ≤ 16k`**. Luego la variación
de `log N` sobre la rebanada es

```
        ≤  16k / (2λ(1−λ)k)  =  8/(λ(1−λ))  =  O(1)        ⇒   N_max/N_min = O(1)
```

**independiente de `k`** — y `O(1)` es mucho más fuerte que el `k^{O(1)}` que hacía falta.

**Verificado cuantitativamente** (`vara_paso8b.py`):

```
   k    clases     λ      max Σ(d−d̄)²   cota MW   log(N_max/N_min) MEDIDO
   8  [2, 2, 4]  0,607        13,5         3,54            3,58
   9  [3, 3, 3]  0,556        14,2         3,20            2,93
  10  [3, 3, 4]  0,600        16,4         3,42            3,11
  11  [3, 3, 5]  0,527        18,2         3,32            3,07
  12  [4, 4, 4]  0,591        19,0         3,27            2,86
```

★ **La cota y la medición coinciden dentro de ~10 %**, y las dos son **constantes en `k`**.
El mecanismo no es una conjetura: está identificado y verificado.

⚠ **Lo que falta para que sea prueba**: MW es asintótico y a `k = 8` el medido (`3,58`)
supera la cota de líder (`3,54`) por un 1 % — los términos de orden menor. Un enunciado
riguroso pide **citar el teorema de McKay–Wormald con sus términos de error** (o
Liebenau–Wormald para el rango completo), que es exactamente la tecnología de la que ya
dependen los dos lemas ventana del paper unificado. **No es matemática nueva.**

### (A-bis) el enunciado original de `8b`, para el registro

Todo lo anterior usa `N = 1`. La cota rigurosa cruda es
`tasa_conN ≤ tasa_sinN · (N_max/N_min)^{1/(k−w)}`, así que **basta**:

> **(8b)** `N_max/N_min ≤ k^{O(1)}` sobre la rebanada `{d = c + 1_S : |S| = s}`.

**Polinomial alcanza**, porque `k^{2C/k} → 1`. **Medido** (`vara_paso8b.py`):

```
   k      8      9     10     11     12
 razon  35,80  18,67  22,33  21,45  17,42        NO CRECE
```

y el efecto **real** sobre la tasa es **< 1 %**. ⚠ Cinco puntos; el DP no pasa de `k = 12`
(146 s ahí, horas en 13–14). **Es una estimación estándar de enumeración de grafos
casi-regulares; hay que probarla o citarla.**

### (B) `(1r)` — del ensemble puro al host real

★ **Lo estructural ya está**: de TD-F′, para un host **fijo**,
`T = Σ_F η_F·Π_{u∈F∖J₀} ε_u` con `ε_u = (−1)^{|N(u)∩J'|}` **fijo por vértice** —verificado,
0 fallas sobre todos los `F` en 60 hosts (`vara_1r_puntual.py`)—. O sea el objeto por host
tiene la **misma estructura de carácter producto**, con la aleatoriedad en `F` y parámetro
`p = #{u ∉ J₀ : |N(u)∩J'| impar}`.

> **(1r)** Si `η_F` dependiera sólo de `|F|`, la suma interna sería el simétrico elemental
> `e_j(ε)`, o sea `[z^j](1+z)^{M−p}(1−z)^p`: **otro Krawtchouk, con parámetro `p`**, y el
> Lema del paso 7 cerraría (1r). **`η_F` no depende sólo de `|F|`** (depende de los grados
> vía `(p_a,p_b,q,t_i)`), así que hay que controlarlo.

⚠ **Mi test cuantitativo de esto fue mal diseñado** y no se lee: puse `η ≡ 1`, y entonces
`Σ_F Πε_u = Π(1+ε_u) = 0` en cuanto un solo `ε_u = −1`. Degenerado por construcción.
Medirlo de verdad pide el `η_F` real de `sigma_celda.jl`.

## 4. Y lo que falta que NO es matemática

`ESTATUS_teoremas_2026-08-16.md` §6 lista, además, **seis ítems de escritura**: `(H2)` por
construcción en la Def. 3.1 · `F.3c′` en banda ancha · la tercera rama de la tricotomía · la
nota de re-entrada · re-etiquetar `B.2` · el LaTeX de los dos lemas centrales.
⚠ El repo los marca «sin ideas nuevas» — **y esa etiqueta es de las que hay que testear**.

## 5. Lo que ya es publicable, con o sin la vara

**El Lema del paso 7** es autónomo: cota uniforme en `n` para el Krawtchouk binario,
demostración de tres líneas (Cauchy sobre `|z|=1` + integral Beta), **ajustada** en el caso
central. No depende de nada de (RAM).

## 6. Nota de método sobre esta jornada

Fallaron **seis instrumentos** míos: el descenso en la corrida de la VM · el modelo con `d`
variable · el contador de `N` por grados ordenados · la asintótica ingenua `(1−2η)^m` · el
criterio de esquinas · y el test con `η = 1`. **Los seis los cazó un criterio prefijado.**
Lo que hace confiable la cadena de siete pasos no es que yo acertara: es que los errores se
detectaron solos.
