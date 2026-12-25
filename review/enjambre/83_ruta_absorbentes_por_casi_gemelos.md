# Encargo 83 · Ruta hacia `n^c`: absorbentes hechos de casi gemelos

Autor: un agente (Fable 5.2), sin subagentes, **sin gate**. 24/12/2026. Sesión cortada dos veces por límite de uso;
informe escrito en la tercera, con ~15 minutos. `~/howe82` existe; no se usó (la ruta no toca el Lean).

## 0. Búsqueda previa en el repo

- `grep -i absorb` en `MAPA.md`, `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`, `documentos/`, `review/`: las ocho
  apariciones son «absorber un error» en notas de (RAM); **no hay intento previo de método de absorción**. No es un
  entierro literal.
- Entierros vecinos que la ruta tiene que esquivar (leídos en `AGENTS.md`, no en las notas originales):
  (i) **filtro del injerto** (07/10, C1): todo enunciado *puntual* sensible a gadgets bajo `F` chico se rompe o
  equivale a #82; sólo sirven agregados. «Hay `n^{c'}` pares de casi gemelos» es un enunciado de conteo sensible a
  gadgets (§3, testigos T2 y T3).
  (ii) `review/enjambre/06` §1.3 (PROBADO ahí, sin gate): bajo `F < n^c` las clases de gemelos exactos tienen
  `< n^c` vértices. No da existencia de casi gemelos; da sólo un techo.
  (iii) (L-corr)/twin de la vara (02/09): gemelos = control de energía máxima; es otro objeto (hosts de (RAM)).

## 1. Enunciado preciso del primer lema

Para `U ⊂ V(G)` y `a, b ∉ U`, sea `Δ_U(a,b) = (N(a) Δ N(b)) ∩ U`. El par es **`t`-casi gemelo útil respecto de `U`**
si `1 ≤ |Δ_U(a,b)| ≤ t`. (Con `Δ_U = ∅` el intercambio `a ↔ b` no corrige nada: ver T2.)

> **Lema L1(c, c', c'', t)** (el núcleo de la ruta). Existe `n₀` tal que todo grafo `G` de `n ≥ n₀` vértices con
> `F(G) < n^c` contiene `U`, `|U| ≥ n^{c''}`, y `r ≥ n^{c'}` pares disjuntos `(a_i, b_i)` fuera de `U`, cada uno
> `t`-casi gemelo útil respecto de `U`.

**Exponente que daría.** Con un segundo lema de absorción (L2: «con esos pares, todo `U' ⊂ U` casi regular con
déficit `L¹ ≤ r` se corrige a regular de orden `≥ |U'|`»), saldría `F(G) ≥ n^{c''}`; con `c'' ≥ c` es contradicción y
`F(n) ≥ n^{c}`. El intercambio `a → b` cambia los grados sólo en `Δ_U(a,b)`, a lo sumo `t` unidades de déficit por
par, así que hace falta `r·t ≥` déficit `L¹`; además `a_i, b_i` mismos deben tener el grado común (no tratado).

## 2. Qué queda probado

**2.1 · PROBADO (primer momento, elemental, escrito acá). En `G(n,½)` no hay absorbente de casi gemelos.**
Sea `t ≥ 0`, `r = ⌈2 log₂ n⌉ + 1`, `k₀ = r(t+2) + 1 < n`. A.a.s. en `G(n,½)`: para **todo** `U` con `|U| ≥ k₀` hay
menos de `r` pares disjuntos fuera de `U` con `|Δ_U| ≤ t`.
*Prueba.* Basta `|U| = k₀` (ser `t`-casi gemelo respecto de `U` se hereda a subconjuntos, y pares fuera de `U`
siguen fuera). Fijados `U` y `r` pares disjuntos fuera de `U`, las `2r` trazas sobre `U` son independientes y
uniformes; cada par cumple `|Δ_U| ≤ t` con probabilidad `≤ (k₀+1)^t 2^{−k₀}`, independientemente. La esperanza del
número de configuraciones es
`≤ n^{k₀} · n^{2r} · ((k₀+1)^t 2^{−k₀})^r ≤ exp( ln n · [k₀ + 2r + rt] − r k₀ ln 2 )` (usé `k₀+1 ≤ n`),
y `r k₀ ln 2 ≥ 2 k₀ ln n`, luego el exponente es `≤ −ln n·(k₀ − r(t+2)) = −ln n → −∞`. ∎
Consecuencia: en `G(n,½)`, respecto de cualquier `U` de orden `≥ (t+2)(2log₂n+2)+1`, los intercambios de casi
gemelos corrigen déficit `L¹` total `≤ 2t·log₂ n + O(t)`. No hay `n^{c'}` pares para ningún `c' > 0` mientras
`t ≤ n^{c''}/(5 log₂ n)`.

**2.2 · PROBADO (elemental, escrito acá). `F(G(n,½)) ≤ C n^{4/5}` a.a.s.**
Partir un `k`-conjunto en mitades `X, Y`. Condicionado a `G[X]`, para `d` fijo cada `x ∈ X` necesita
`deg_Y(x) = d − deg_X(x)`: sucesos independientes en `x`, cada uno de probabilidad `≤ C₁/√k`. Luego
`P(G[K] regular) ≤ k (C₁/√k)^{k/2}` y la esperanza de `k`-conjuntos regulares es
`≤ (en/k)^k · k · (C₁/√k)^{k/2} → 0` si `k ≥ C n^{4/5}`. ∎
(Con el conteo fino de regulares, McKay–Wormald, saldría `n^{2/3+o(1)}`; **cita no leída acá**, y `MAPA.md` l.103
dice «el primer momento explica `F(G(m,½))`». No lo uso.)

**2.3 · REFUTADO: L1(c, c', c'', t) para todo `c > 4/5`, `c', c'' > 0`, `t ≤ n^{c''}/(5 log₂ n)`.** Testigo
`G(n,½)`, por 2.1 + 2.2. **Alcance real: chico.** Como `f(n) ≤ C√n`, la meta `F(n) ≥ n^c` es falsa para `c > ½`;
la refutación cae en el rango donde la ruta no apuntaba. Para `c ≤ ½`, `G(n,½)` **no** cumple la hipótesis
(`F(G(n,½))` es polinomial con exponente `≥ ½` según la nota N del repo, no releída) y L1 no queda refutado.

**2.4 · PROBADO (corolario de 2.1; es el corte útil). L1 no se deduce de las consecuencias estructurales
conocidas de `F < n^c`.** `G(n,½)` cumple a.a.s. toda la lista de `06` (según su tabla, l.20: `hom < n^c`,
densidad en `[n^{−c}, 1−n^{−c}]`, clases de gemelos `< n^c`) y además `F < n^{4/5}`, y viola la conclusión de L1.
Luego toda prueba de L1 para `c ≤ ½` tiene que usar `F(G) < n^c` de un modo que distinga `c ≤ ½` de `c = 4/5`:
ninguna herramienta del repo hace eso. En particular el palomar de trazas da gemelos sólo respecto de `|S| ≤ log₂ n`.

**2.5 · PROBADO (elemental). Con gemelos exactos y perfectos, la absorción equivale a una relajación de pesos, no
a un teorema.** Si `H` tiene `N = 2n` vértices partidos en `n` pares de gemelos no adyacentes, entonces
`H = G[I₂]` (blow-up del cociente `G`): si `u, u'` y `v, v'` son gemelos, `u~v ⟺ u'~v ⟺ u'~v'`. Un inducido de `H`
es un peso `w: V(G) → {0,1,2}`, y es `d`-regular sii `Σ_{u ∈ N_G(v)} w_u = d` para todo `v` con `w_v > 0`. Luego
«todo `H` con apareamiento perfecto de gemelos tiene `F(H) ≥ N^{γ}`» ⟺ **(W_γ)**: «todo `G` de `n` vértices admite
`w ∈ {0,1,2}^V` regular en ese sentido con `Σw ≥ (2n)^γ`». (W_γ) se sigue de `F(n) ≥ (2n)^γ` y no se sabe que sea
más fácil: `G` es arbitrario, así que **tener `n` pares de gemelos disjuntos no restringe nada**. Togglear un par
suma `1_{N_G(u)}` al vector de grados: corrección de soporte `≈ n/2`, no local. El absorbente local necesita
`Δ_U` chico y no vacío, que es exactamente lo que 2.1 niega en el caso genérico.

**2.6 · PROBADO (elemental, escrito acá). Lo que un absorbente de casi gemelos puede corregir está acotado por un
rango sobre `F₂`.** Sean `U ⊂ V`, pares `(a_i, b_i)` fuera de `U` con `|Δ_U(a_i,b_i)| ≤ t`, y `M = |⋃_i Δ_U(a_i,b_i)|`
(las coordenadas de `U` cuyo grado algún intercambio puede mover). Entonces
`M ≤ t · dim_{F₂} span{ 1_{N(a)∩U} + 1_{N(b)∩U} : a, b ∉ U } ≤ t · rank_{F₂} A[V∖U, U]`.
*Prueba.* Elegir codiciosamente `Δ_{i_1}, Δ_{i_2}, …`, cada uno con una coordenada que no está en los anteriores;
salen `j ≥ M/t`. Son `F₂`-independientes: en una combinación nula no trivial, el de índice mayor tiene una
coordenada que ningún otro toca. Cada `1_{Δ_i}` es la suma mod 2 de dos filas de `A[V∖U, U]`. ∎
Consecuencia: como toda corrección está soportada en `⋃Δ_i`, el absorbente sólo arregla déficits soportados en
`≤ M` vértices. **Contar pares no alcanza: hace falta cobertura.** El primer lema correcto es

> **L1⁺(c, c', c'', t):** como L1, y además `|⋃_i Δ_U(a_i,b_i)| ≥ n^{c'}` (equivalente, por 2.6 y salvo el factor
> `t`: el espacio de diferencias de trazas sobre `U` contiene `n^{c'}/t` vectores independientes de peso `≤ t`).

Es un enunciado sobre **palabras de peso bajo en el espacio de filas mod 2**: el mismo objeto que la rama B /
(RANK-R) del repo (`AGENTS.md`, 22/08 y «F chico ⟹ poca estructura aditiva de filas en `F₂`», 07/10, que empuja
en contra: bajo `F` chico el repo prueba *poca* estructura aditiva, y L1⁺ pide mucha y de peso bajo). No cotejé
las notas originales; lo dejo como advertencia, no como entierro.

**2.7 · PROBADO (con la definición del host leída en `documentos/COLAe_sintesis_2026-09-02.md` l.26). En el host
«código-ventana», L1 vale con parámetros lineales y la absorción no.** Ahí `|W| = m/2`, y las `s = m/2` filas de
fuera de `W`, restringidas a `W`, son `v₀ + 𝒞` con `𝒞` lineal de dimensión `D = log₂(s/g)`, `g` filas por palabra.
(a) Para `c ∈ 𝒞∖{0}` y `T ⊂ supp c`, `1 ≤ |T| ≤ t`, sea `U = (W ∖ supp c) ∪ T`: los `s/2` pares disjuntos
(palabra `w`, palabra `w + c`) tienen todos `Δ_U = T`. Con `|supp c| ≈ m/4`: `|U| ≈ m/4`, `r = m/4` pares
`t`-casi gemelos útiles. **L1 se cumple con `c' = c'' = 1 − o(1)`.**
(b) Por 2.6, para **todo** `U ⊂ W` y pares fuera de `W`: `M ≤ t·D ≤ t·log₂ m`. El absorbente corrige déficits
soportados en `≤ t log₂ m` vértices: no arregla un casi regular de orden `m^{c''}`.
No cubierto: `U ⊄ W`, o pares con un vértice en `W` (ahí `G[W]` y `G[V∖W]` son gnp y vale el género de 2.1; para
`U ⊂ V∖W` y pares en `W` las trazas son afines en la columna del generador y la misma cota `tD` aplica, **no
escrito en detalle**). `F` del host: sin calcular.

**2.8 · Cotejo con la banda Hamming del 07/10 (leído: `documentos/equipo_2026-10-07/C2_banda_pesos.md`, Lemas 1 y
2; gate de un agente según su cabecera). No corta la ruta, y da la versión «absoluta» del absorbente.**
- Leído: Lema 1, toda bola de filas completas `{v : |r_v + b| ≤ h}` tiene `≤ (h+1)α + hω ≤ (2h+1)F` vértices. Acota
  cuántos casi gemelos *absolutos* tiene un vértice, no cuántos pares disjuntos hay, y no dice nada de trazas
  relativas a `U`. **L1⁺ no choca con él.** (Retiro la conjetura de corte que anoté en una versión previa de §5.)
- PROBADO (acá, con el argumento de conflictos del Lema 2 de esa nota): si `G` tiene `p` pares disjuntos
  `{a_i, b_i}` con `|r_{a_i} + r_{b_i}| ≤ h` (filas completas), entonces `F(G) ≥ 2·f(⌈p/(4h+2)⌉)`.
  *Prueba.* `E_i = supp(r_{a_i}+r_{b_i})` toca `≤ h` pares ajenos; el grafo de conflictos es `2h`-degenerado y hay
  `p' ≥ p/(2h+1)` pares sin conflictos. Entre ellos, todo vértice de un par ve a los dos o a ninguno de cada otro
  par, así que inducen un blow-up `Q[·]` de un grafo cociente `Q` de `p'` vértices, con `K₂` o `I₂` en cada vértice;
  quedarse con el tipo mayoritario (`≥ p'/2`) y levantar un inducido regular de `Q` de orden `f(p'/2)` a su doble. ∎
  **Lectura:** con `p = n^{c'}` casi gemelos absolutos sale `F(G) ≥ 2 f(n^{c'}/(4h+2))`: el problema original en un
  grafo **arbitrario** más chico. Ganancia de exponente: ninguna (`c* ↦ c'·c*`). Es 2.5 con errores: los gemelos
  absolutos, exactos o aproximados, no absorben; sólo cocientan.

## 3. Testigos, uno por uno

| Testigo | ¿Cumple `F < n^c`? | Veredicto para L1 / la ruta |
|---|---|---|
| T1 `G(n,½)` | sólo para `c > 4/5` (2.2; `> 2/3` con cita no leída) | **L1 REFUTADO ahí** (2.3). Para `c ≤ ½` es vacuo, pero mata toda prueba que use sólo `hom`/densidad/gemelos (2.4). PROBADO |
| T2 `G ⊔ Ḡ` | sí si `G` lo cumple (`F ≤ 2F(G)`, del repo, 05/09) | Para `U ⊂ V(G)`, todos los vértices de `Ḡ` son gemelos **exactos** respecto de `U` (traza vacía): `n/2` pares «casi gemelos» sin poder de absorción. Por eso L1 exige `Δ_U ≠ ∅`; el enunciado sin esa cláusula es trivialmente cierto e inútil. PROBADO (una línea) |
| T3 `Q_t[G]` | `F` crece `≤ 2t` (repo, B §11; no releído) | Fabrica módulos y gemelos sin subir `F`. **PARCIAL:** no verifiqué la definición de `Q_t` del repo; el análogo que sí probé es `G[I₂]` (2.5): `n` pares de gemelos exactos y la absorción se reduce a (W_γ) |
| T4 Paley, circulantes primos | no (`F = p`, son regulares) | Hipótesis falsa: vacuos para L1. Sirven al revés: `F` máximo con **cero** casi gemelos (`|N(a)ΔN(b)| = (p±1)/2` en Paley, conteo estándar de SRG conferencia), o sea, casi gemelos no son necesarios para `F` grande. Para `R − v` ver `07` (PARCIAL, sin gate): ahí el regular grande no sale por absorción. Sin cuenta nueva |
| T5 «código-ventana» | **ABIERTO** (`F` sin calcular) | **L1 (conteo) vale con `r, |U| ≈ m/4` y un solo `Δ`; L1⁺ (cobertura) falla: `M ≤ t log₂ m`** para `U ⊂ W`, pares fuera de `W` (2.7). Es el testigo que separa L1 de L1⁺. PROBADO en ese alcance; control en §4 |

## 4. Controles chicos (segundos, un núcleo, Python 3 de biblioteca estándar; no prueban asintótica)

**4.1 `G(n,½)`, semilla 83** (6 s). Pares disjuntos (codicioso) con `1 ≤ |Δ_U| ≤ t`, `U` aleatorio de orden `k`:

| `n` | mín `|N(a)ΔN(b)|` | `k≈2log₂n`: `t=1` / `t=2` | `k≈3log₂n`: `t=1` / `t=2` | `k≈√n+10`: `t=1` / `t=2` |
|---|---|---|---|---|
| 300 | 108 (`n/2 = 150`) | 8 / 58 (`k=16`) | 0 / 0 (`k=24`) | 0 / 0 (`k=27`) |
| 600 | 244 (300) | 12 / 100 (`k=18`) | 0 / 0 (`k=27`) | 0 / 0 (`k=34`) |
| 1000 | 419 (500) | 18 / 127 (`k=19`) | 0 / 1 (`k=29`) | 0 / 0 (`k=41`) |

Coherente con 2.1: hay pares sólo con `|U| = O(log n)`, y desaparecen antes del umbral `k₀` del enunciado
(`k₀ = 55…85` acá; la cota no es ajustada). `U` es aleatorio, no adversario: el control **no** verifica el «para
todo `U`» de 2.1, que descansa en la prueba.

```python
import random, math
random.seed(83)
def run(n):
    rows=[0]*n
    for i in range(n):
        for j in range(i+1,n):
            if random.getrandbits(1): rows[i]|=1<<j; rows[j]|=1<<i
    mn=min(bin(rows[a]^rows[b]).count("1") for a in range(n) for b in range(a+1,n))
    print("n",n,"min|N(a)^N(b)|",mn,"n/2",n//2)
    for k in (int(2*math.log2(n)),int(3*math.log2(n)),int(n**0.5)+10):
        U=random.sample(range(n),k); m=sum(1<<u for u in U); Us=set(U)
        out=[v for v in range(n) if v not in Us]; tr={v:rows[v]&m for v in out}
        for t in (1,2):
            used=set(); useful=0; d0=0
            for i,a in enumerate(out):
                for b in out[i+1:]:
                    h=bin(tr[a]^tr[b]).count("1")
                    if h==0: d0+=1
                    if 1<=h<=t and a not in used and b not in used: used|={a,b}; useful+=1
            print("  k",k,"t",t,"pares dist0",d0,"disjuntos utiles(greedy)",useful)
for n in (300,600,1000): run(n)
```

**4.2 Host código-ventana, semilla 83** (segundos). Sólo el bloque `(V∖W) × W`, que es lo que usa 2.7.

| `m` | `g` | `D` | `|U|` (`t=1`) | pares útiles disjuntos | `Δ` distintos | cota `M ≤ tD`: 900 `U` aleatorios, `t ≤ 3` | `U` adversario (columnas nulas + conj. de información) |
|---|---|---|---|---|---|---|---|
| 128 | 4 | 4 | 37 | 32 (`= m/4`) | 1 | 0 violaciones, máx `M/(tD) = 1,0` | `|U| = 9`, `M = 4 = D` |
| 256 | 8 | 4 | 68 | 64 | 1 | 0 violaciones, máx 1,0 | `|U| = 14`, `M = 4 = D` |
| 512 | 8 | 5 | 116 | 128 | 1 | 0 violaciones, máx 1,0 | `|U| = 8`, `M = 4 ≤ D` |

La cota de 2.6 se alcanza (`M = tD`): es ajustada. Con `t = 2` los números de pares son los mismos.

```python
import random, math
random.seed(83)
def pc(x): return bin(x).count("1")
for (m,g) in ((128,4),(256,8),(512,8)):
    s=m//2; D=int(math.log2(s//g)); Wn=s
    gen=[random.getrandbits(Wn) for _ in range(D)]; v0=random.getrandbits(Wn)
    def word(l):
        w=v0
        for i in range(D):
            if l>>i&1: w^=gen[i]
        return w
    rows=[word(u//g) for u in range(s)]
    c=gen[0]; full=(1<<Wn)-1
    for t in (1,2):
        sup=[i for i in range(Wn) if c>>i&1]; T=sum(1<<i for i in sup[:t])
        U=(full&~c)|T
        used=set(); r=0; deltas=set()
        for a in range(s):
            for b in range(a+1,s):
                d=(rows[a]^rows[b])&U
                if 1<=pc(d)<=t and a not in used and b not in used: used|={a,b}; r+=1; deltas.add(d)
        print("m",m,"g",g,"D",D,"t",t,"|U|",pc(U),"pares",r,"Deltas distintos",len(deltas))
    worst=0
    for trial in range(300):
        k=random.choice((D,2*D,4*D,Wn//4,Wn//2)); U=sum(1<<i for i in random.sample(range(Wn),k))
        for t in (1,2,3):
            cov=0
            for l in range(1,1<<D):
                d=(word(l)^v0)&U
                if 1<=pc(d)<=t: cov|=d
            assert pc(cov)<=t*D; worst=max(worst,pc(cov)/(t*D))
    col=lambda i: tuple(gen[j]>>i&1 for j in range(D))
    zero=[i for i in range(Wn) if not any(col(i))]
    info=[]; seen=set()
    for i in range(Wn):
        cc=col(i)
        if sum(cc)==1 and cc not in seen: seen.add(cc); info.append(i)
    U=sum(1<<i for i in zero+info); cov=0
    for l in range(1,1<<D):
        d=(word(l)^v0)&U
        if pc(d)==1: cov|=d
    print("   max M/(tD)",round(worst,2),"| U adversario: |U|",pc(U),"M",pc(cov),"D",D)
```

## 5. Qué no queda probado · primer paso que falla · siguiente paso

- **Qué no:** L1 para `c ≤ ½` (ABIERTO; si `F(n) ≥ n^c` fuera cierto, L1 es vacuamente cierto y tan difícil como la
  meta). L2 (absorción) no se escribió. Los grados de los propios `a_i, b_i` no se trataron.
- **Primer paso que falla (sublema que falta):** «`F(G) < n^c`, `c ≤ ½` ⟹ existe `U`, `|U| ≥ n^{c''}`, tal que la
  familia de trazas `{N(v) ∩ U}` tiene `n^{c'}` pares disjuntos a distancia de Hamming en `[1, t]`». Por 2.4 no sale
  de nada de lo que el repo sabe deducir de `F` chico; por 2.1 es falso en el caso genérico con `F ≤ n^{4/5}`.
- **Variante mínima que esquiva 2.1:** cambiar pares por **conjuntos**: `A` sale, `B` entra, `|A| = |B|`, con
  `|N(x) ∩ B| − |N(x) ∩ A|` prescrito en `U`. Eso ya no es «casi gemelos»: es el sistema entero original (2.5), sin
  localidad. No veo versión intermedia.
- **L1 no es el primer lema correcto** (2.6, 2.7): hay que pedir cobertura, L1⁺. El sublema que falta se lee
  entonces: «`F(G) < n^c` ⟹ existe `U`, `|U| ≥ n^{c''}`, con `n^{c'}/t` diferencias de filas de `A[V∖U, U]`, mod 2,
  independientes y de peso `≤ t`».
- **Siguiente paso concreto:** (1) `F` exacto del host código-ventana a `m = 64` (CP-SAT, en la VM), para saber si
  T5 cumple la hipótesis `F` chico; (2) decidir L1⁺ en la clase donde el repo sí tiene estructura bajo `F` chico:
  cocientes primos de orden `exp(Ω(log n / log log n))` (cabecera del 07/10). Ahí la pregunta concreta es si un
  grafo primo con `F ≤ n^c` puede tener `rank_{F₂} A[V∖U, U] < |U|/t` para todo `U` de orden `n^{c''}`: si sí, por
  2.6 la ruta queda CORTADA en esa clase. No lo intenté.

ESTADO: PARCIAL — L1 queda refutado sólo para `c > 4/5` (`G(n,½)`) y, donde vale (código-ventana), no da absorción: lo corregible es `≤ t·rank_{F₂}`; falta el sublema de cobertura L1⁺ para `c ≤ ½`, que no sale de `hom`, densidad ni gemelos exactos.
