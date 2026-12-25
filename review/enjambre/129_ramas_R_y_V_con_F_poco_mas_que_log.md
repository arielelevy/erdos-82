# Encargo 129 · Las ramas R y V cuando `F ≤ ω(m)·log m`

24/12/2026 · frente 129 del enjambre en erdos4 (Claude Opus 5.6), un agente, sin subagentes. **Sin gate.** Papel, más un
control de aritmética de segundos (§7). Las pruebas quedaron pensadas en una primera sesión que se cortó; ésta las escribe.

Notación. `X` es un grafo de orden `m`; `f(n)` es el mínimo de `F` en orden `n` (el `F(n)` del encargo; es no decreciente);
`hom = max(α, ω)` del grafo; `B_θ(x) = {y : |N(x) △ N(y)| ≤ θm}`, que contiene a `x`. `ω = ω(m) ≥ 1` es el factor sobre
`ln m`. «`m` grande» significa `m ≥ m₀` con `m₀` **absoluto**, salvo que se diga otra cosa.

## 0. Respuesta corta

| Pregunta | Respuesta | Etiqueta |
|---|---|---|
| ¿V llega a `ω = (ln m)^c`? | **Sí, para todo `c < 1`**, con radio `θ = e^{−98ω}/256` si `ω ≤ ln m/392`; con gemelos exactos, hasta `ω ≤ ln m/39` | PROBADO (§2) |
| ¿R llega? | **Sí, hasta `ω ≤ ln m/392`**, con otro insumo: se cambia la diversidad citada por V | PROBADO (§3) |
| ¿R con sólo `hom ≤ ω ln m`? | Sí, mientras `ω ln(40ω) ≤ ln m/1800` | PROBADO (§4) |
| ¿Se pasa de `ln m`? | Sí, pero sólo en términos de `f`: hasta `ω ≤ f(⌈m^{1/8}⌉)/35`, que supera a `A ln m` para todo `A` fijo | PROBADO, dado #82 (§2.3, §3) |
| ¿Hay grafos que cumplan `F ≤ ω ln m` en ese rango? | **No se conoce ninguno.** Hace falta `ω ≥ f(m)/ln m`, y sólo se conocen con `ω ≳ √m/ln m` | ABIERTO (§5) |
| ¿Acercan una tasa para `f`? | No | — |

Con `hom` en lugar de `F` la hipótesis sí se cumple (grafos aleatorios, `ω ≥ 3`). Ahí §4 dice algo no vacuo.

## 1. Lema de bloques (E₁ en forma finita)

Es `RAMA_E` §2.1 con umbrales uniformes. Agrego la versión para `hom`.

**Lema 1 · PROBADO.** Existe `M₀` absoluto con lo siguiente. Sean `G`, `G′` grafos sobre los mismos vértices y `W` una unión
de módulos de `G′[W]` de tamaños en `[b, 2b)`; `N = |W|`; `h` la cantidad de pares **entre** módulos en que difieren `G` y `G′`;
`ρ = 2h/N²`. Sean `b ≥ M₀` y `r` entero con `M₀ ≤ r ≤ N/(16b)` y `ρr² ≤ 1`. Entonces:

- **(F)** `F(G[W]) ≥ ⌈t/2⌉ · f(⌈3r/8⌉)`, con `t = ⌊(log₂ b)/4⌋`.
- **(H)** si `hom(G) ≤ H` y `λ = ln(8H/ln b)`, entonces `hom(G) ≥ (ln b/(32λ)) · ½ log₂(3r/4)`.

**Prueba de (F).** `D` es el grafo de conflictos entre módulos; su grado medio es `ρN`. El conjunto `U` de vértices con
`D`-grado `≤ 2ρN` tiene `≥ N/2` elementos. Se eligen `r` bloques de `t` vértices de `U`, en módulos distintos.
1. En un paso, sea `S` la unión de los bloques ya elegidos (con sus vértices marcados), `|S| ≤ rt`. Los módulos usados quitan
   `≤ 2br ≤ N/8` candidatos. Como `Σ_x |N_D(x) ∩ S| ≤ 2ρN·rt`, menos de `N/4` candidatos tienen `|N_D(x) ∩ S| > 8ρrt`.
   Quedan `≥ N/8`, y algún módulo aporta `≥ b/8`, porque hay `≤ N/b` módulos.
2. Con `z = 8ρ ≤ 8/r² < 1`, los patrones `N_D(x) ∩ S` posibles son `≤ z^{−zrt}(1+z)^{rt} ≤ exp(zrt·ln(e/z))`. Como
   `u ln(e/u)` crece en `(0,1)`, el exponente es `≤ t·(8/r)·ln(er²/8) ≤ t/8` si `r ≥ M₀`. (Si `ρ = 0` hay un patrón.)
   Una clase tiene `≥ (b/8)e^{−t/8} ≥ √b ≥ 4^t` candidatos.
3. Por Ramsey hay en la clase `t` vértices homogéneos **en `G`**. Se marca su patrón común en `S`.
4. Al final se borran las marcas: `≤ r·8ρrt = 8ρr²t ≤ 8t` vértices. A lo sumo 16 bloques pierden más de `⌊t/2⌋`, así que
   `≥ 3r/4` bloques conservan `⌈t/2⌉` (si `r ≥ 64`). Entre dos bloques limpios el cruce es el bit de `G′`.
5. `≥ 3r/8` bloques son del mismo tipo (clique o independiente). Recortados a `ℓ = ⌈t/2⌉`, un regular del cociente de orden
   `s` da un regular de `G` de orden `ℓs`. Se toma `s ≥ f(⌈3r/8⌉)`. ∎

**Lema 2 · PROBADO.** Para `M` grande, si un grafo de orden `≥ M` tiene `hom ≤ H` y `μ = ln(4H/ln M)`, entonces su `ω` y su `α`
son ambos `> ln M/(8μ)`.
*Prueba.* Por simetría, sea `s` el número de clique. Erdős–Szekeres da `M < C(s+H, s) ≤ (e(1+H/s))^s`. Como `R(k,k) ≤ 4^k`,
`H ≥ ½log₂M − 1 ≥ 0,7 ln M`, luego `μ ≥ 1,02`. La función `s ln(e(1+H/s))` crece en `s`. Si `s ≤ s₀ = ln M/(8μ)`, entonces
`H/s₀ = 2μe^μ` y el logaritmo es `1 + ln(1+2μe^μ) ≤ 1 + ln 3 + ln μ + μ ≤ 4μ`. Da `ln M < ½ ln M`, absurdo. ∎

**Prueba de (H).** Es la de (F), con otro bloque. Sea `t′ = ⌈ln b/(16λ)⌉`. En el punto 3, la clase tiene `≥ √b` vértices; por el
Lema 2 con `M = √b` (ahí `μ = λ`) contiene una clique `K` y un independiente `I` de orden `t′`. El bloque es `K ∪ I`, de orden
`≤ 2t′ ≤ ln b/8 + 2`, así que el punto 2 sigue dando clases `≥ √b`. Se borran `≤ 16t′` vértices, y a lo sumo 32 bloques pierden
más de `t′/2`. Quedan `≥ 3r/4` bloques (si `r ≥ 128`) donde `K` e `I` conservan `≥ t′/2` cada uno. El cociente de esos
bloques tiene un homogéneo de orden `≥ ½log₂(3r/4)`. Si es clique se usan las `K`; si es independiente, las `I`. La unión es
homogénea en `G`. ∎

## 2. Rama V

**2.1 Teorema V⁺ · PROBADO.** Sean `b ≥ M₀`, `0 ≤ θ < α ≤ 1` y `r = ⌊min{αm/(16b), (α/(8θ))^{1/2}}⌋ ≥ M₀`. Si al menos `αm`
vértices tienen `|B_θ(x)| ≥ b`, entonces

    F(X) ≥ ⌈t/2⌉ · f(⌈3r/8⌉),   t = ⌊(log₂ b)/4⌋;      hom(X) cumple (H) con el mismo r y H = hom(X).

*Prueba.* El empaquetado de `RAMA_V` no usa límites. Da partes `V_i` de tamaño en `[b, 2b)`, `N ≥ αm`, y una plantilla `G′` con
cruces mayoritarios e interiores de `X` tal que `h ≤ 4θmN`. Luego `ρ ≤ 8θm/N ≤ 8θ/α`, y valen `ρr² ≤ 1` y `r ≤ N/(16b)`.
Se aplica el Lema 1. ∎

**2.2 Corolario con `ω` · PROBADO.** Si `F(X) ≤ ω ln m` y `b, r` son como en 2.1 y además grandes en términos absolutos, entonces

    log₂ b · log₂(3r/8) > 20 ω ln m   ⟹   menos de αm vértices tienen |B_θ(x)| ≥ b.                         (V_ω)

Sale de `⌈t/2⌉ ≥ (log₂ b)/10` y `f(u) ≥ ½log₂ u`.

- **Dependencia de `ω`.** Con `b = ⌈m^{1/5}⌉`, `α = ½` y `49ω ≤ ¾ ln m` alcanza `θ = e^{−98ω}/256`: ahí
  `(1/(16θ))^{1/2} = 4e^{49ω}`, luego `r ≥ 3e^{49ω}` (mayor que `M₀`, porque en `r` alcanza `M₀ = 1000`) y `log₂(3r/8) > 49ω/ln 2`, mientras que se necesitan `100 ω ln 2 < 69,4ω`.
  Como `49/ln 2 > 70,6`, cierra. El radio decae exponencialmente en `ω`.
- **Hasta qué `ω` dice algo.** `ln b · ln r ≤ ln b · ln(m/b) ≤ (ln m)²/4`. Entonces (V_ω) exige `ω < ln m/(80 ln²2) < ln m/38`.
  El borde se alcanza
  salvo `o(1)`: con `θ = 0`, `α = ½` y `b = ⌈√m⌉`, vale para `ω ≤ ln m/39` y `m` grande. Cubre `ω = (ln m)^c` para todo `c < 1` y también `ω = c₀ ln m` con `c₀` chico.
- La constante `c` de `RAMA_V` era de una sucesión; acá es explícita y `M₀` es absoluto.

**2.3 Más allá de `ln m` · PROBADO; «todo `A`» depende de #82.** Con `b = ⌈m^{1/5}⌉`, `α = ½` y `θ = m^{−1/4}/256` queda
`r ≥ 3m^{1/8}` y `F(X) ≥ (log₂ m/50)·f(⌈m^{1/8}⌉)`. Por lo tanto, si

    ω < f(⌈m^{1/8}⌉)/35,

menos de `m/2` vértices tienen `m^{1/5}` vecinos a distancia `≤ m^{3/4}/256`. Como `f(u)/ln u → ∞` (`Bounty.target`,
`Part036.lean:261`), esto cubre `ω ≤ A ln m` para todo `A` fijo y `m ≥ m₀(A)`; `m₀(A)` no está calculado.
En particular cubre `ω = ln m`, o sea `F ≤ (ln m)²`. Una potencia `ω = (ln m)^c` con `c > 1` pide `f(u) ≥ C(ln u)^c`, **abierto**.

**2.4 Dónde es falsa la conclusión · PROBADO, dado `f(n) ≤ C√n`** (Dyson–McKay, cita del repo sin releer). Sea `0 < δ < 4/5` y `X`
la unión disjunta de `q = ⌈m^δ⌉` grafos extremales de orden `≈ m/q`. Todo vértice tiene `≥ m^{1/5}` otros a distancia
`≤ 2m^{1−δ}`, y `F(X) ≤ Σ F ≤ 2C m^{(1+δ)/2}`. Entonces «menos de `m/2` centros con `b = m^{1/5}`, `θ = 2m^{−δ}`» falla con
`ω = 2C m^{(1+δ)/2}/ln m`. Entre 2.3 y esto, **ABIERTO**.

## 3. Rama R con `F ≤ ω ln m`

**3.1 Por qué no alcanza la prueba original.** `RAMA_R` toma de Bukh–Sudakov un inducido de orden `8^{−K}m` y separación `1/K`,
con `K = K(C)` (según `GATE_RV`; no releí la fuente). Con `C = ω → ∞` sólo tiene sentido si `K(ω) < ln m/ln 8`, y `K` no está
explicitada. **Es el primer paso que falla.** Se evita usando V en todo `X`, sin pasar a un inducido.

**3.2 Teorema R⁺ · PROBADO.** Existe `m₀` absoluto tal que, si `m ≥ m₀`, `1 ≤ ω ≤ ln m/392` y `F(X) ≤ ω ln m`, vale lo siguiente
con `θ = e^{−98ω}/256`. Hay `G ⊆ V(X)`, `|G| > m/2`, tal que para **todo primo `2 ≤ p ≤ m^{1/16}`**, con
`k = ⌊ln m/(8 ln p)⌋`, y **todo entero `t`** con

    2p²k ln p/θ ≤ t ≤ m^{7/16}/2      (rango no vacío),

al menos una fracción `1 − m^{−1/4}` de las `k`-tuplas ordenadas `S = (x₁,…,x_k)` de puntos distintos de `G` cumple

    ∀z ∈ F_p^k  ∃T ⊆ V(X)∖S,  |T| = t,  |N(x_i) ∩ T| ≡ z_i (mod p) para todo i.

**Prueba.** `G` es el conjunto de `x` con `|B_θ(x)| < b = ⌈m^{1/5}⌉`; por 2.2, `|G| > m/2`. Notar que `2 ≤ k ≤ ln m` y `p^k ≤ m^{1/8}`.

*Genericidad.* `S` es genérica si para todo `λ ∈ F_p^k∖{0}` y `a ∈ F_p` la combinación `Σλ_i a_{x_i}` difiere de `a` en `≥ θm/2`
columnas de `X`. Si no lo es, sea `j` el último índice con `λ_j ≠ 0`: la fila de `x_j` está a menos de `θm/2` de uno de a lo sumo
`p^j ≤ p^k` vectores determinados por `x₁,…,x_{j−1}`. Dos filas a menos de `θm/2` del mismo vector distan menos de `θm`, así
que por vector hay `≤ b` vértices de `G`. Entonces

    Pr[S no genérica] ≤ k·p^k·b/(|G|−k) ≤ k·m^{1/8}·2m^{1/5}/(m/4) = 8k·m^{−27/40} ≤ m^{−1/4}.

*Fourier.* En `Y′ = V(X)∖S`, cada valor falta en `≥ θm/2 − k ≥ θm/4` puntos. Como `cos(2πd/p) ≤ 1 − 8/p²` para `d ≠ 0` (también en
`p = 2`), `|E ω_p^{f_λ}|² ≤ 1 − 2θ/p²` y `|E ω_p^{f_λ}| ≤ e^{−θ/p²}`. Con `t ≥ 2p²k ln p/θ` cada término no trivial es `≤ p^{−2k}`,
y `t` columnas independientes dan los residuos `z` con probabilidad `≥ p^{−k}(1 − p^{−k}) ≥ ¾p^{−k}`, porque `p^k ≥ 4`.

*Sin repetición.* Dos columnas coinciden con probabilidad `≤ t²/(2(m−k)) ≤ t²/m ≤ m^{−1/8}/4 ≤ ¼p^{−k}`. Queda `≥ ½p^{−k} > 0`.

*Rango de `t`.* `1/θ = 256e^{98ω} ≤ 256m^{1/4}` y `p² ≤ m^{1/8}`; el extremo inferior es `≤ 64 m^{3/8} ln m < m^{7/16}/2`. ∎

**3.3 Qué cambia respecto de `RAMA_R`.** `Y` es todo `X`, sólo se restringe de dónde salen las tuplas (`G`). `p` llega a `m^{1/16}`
en vez de `√ln l`, y entra `p = 2`. La dependencia es `t_min ∝ e^{98ω}`: con `ω = (ln m)^c`, `c < 1`, es `m^{o(1)}` por `p²k ln p`.

**3.4 Versión con `f` · PROBADO.** La misma prueba con `θ = m^{−1/4}/256` y 2.3 en lugar de 2.2 vale para `ω < f(⌈m^{1/8}⌉)/35`.

**3.5 Lo que R sigue sin dar.** Controla grados módulo `p`, no grados enteros ni los grados de `T`. No produce un regular ni
acota `F`; tampoco contradice ninguna hipótesis.

## 4. Rama R con sólo `hom ≤ ω ln m`

**4.1 Teorema R_hom · PROBADO.** El Teorema 3.2 vale igual si se reemplaza `F(X) ≤ ω ln m` por `hom(X) ≤ ω ln m`, `ω ≥ 1`, con
`Λ = ω ln(40ω) ≤ ln m/1800` y `θ = e^{−450Λ}/256`.
*Prueba.* Sólo cambia `|G| > m/2`. Si no, 2.1 con `α = ½`, `b = ⌈m^{1/5}⌉` da `r ≥ 3e^{225Λ}` (vale `m/(32b) ≥ 4e^{225Λ}`, pues
`225Λ ≤ ln m/8`). Por (H), con `H = ω ln m` y `λ ≤ ln(40ω)`:
`ω ln m ≥ (ln m/(160 ln 40ω))·½·log₂(9e^{225Λ}/4) > (ln m/(320 ln 40ω))·225Λ/ln 2 > 1,01·ω ln m`. Absurdo. Y `1/θ ≤ 256m^{1/4}`. ∎

**No es vacuo:** `G(m,½)` cumple `hom ≤ 3 ln m` a.a.s. Cubre `ω = (ln m)^c`, `c < 1`, y ahí hay ejemplos (4.2).

**4.2 El radio y el alcance son casi óptimos para la separación de filas · PROBADO, dado Erdős 1947.** Sean `Q` y `H` de órdenes
`q` y `u` con `hom(Q) < 2log₂ q` y `hom(H) < 2log₂ u`, `m = qu`, y `X = Q[H]`. Entonces `hom(X) ≤ hom(Q)hom(H) < 4 log₂ q·log₂ u`, y dos
vértices del mismo bloque distan `≤ u = m/q`: **todos** los vértices tienen `|B_{1/q}(x)| ≥ m/q`.
- Con `ln q = κω`, `κ = (ln²2)/4`, `hom(X) < ω ln m`. Si además `q ≤ m^{4/5}`, la separación con `b = m^{1/5}` falla en radio
  `θ = e^{−κω}`. El radio de 4.1, `e^{−O(ω ln ω)}`, es óptimo salvo el factor `ln(40ω)` y la constante del exponente.
- Con `q ≈ √m` queda `ω = ln m/ln²2 ≈ 2,08·ln m` y falla en radio `m^{−1/2}`. El insumo se pierde entre
  `ln m/ln ln m` y `ln m`.
- Esto refuta la **separación de filas** más allá de ese rango, no la conclusión sobre residuos. Tampoco refuta 2.3: no se conoce `F(Q[H])`.

## 5. Vacuidad: qué `ω` tienen contenido

- **`ω < f(m)/ln m`:** ningún grafo cumple `F ≤ ω ln m`. Con #82 eso abarca todo `ω` acotado, para `m` grande.
- **`f(m)/ln m ≤ ω < f(⌈m^{1/8}⌉)/35`:** V⁺ y R⁺ hablan de grafos que existen. **La ventana no está vacía si y sólo si**
  `f(m) < f(⌈m^{1/8}⌉)·ln m/35`. PROBADO (es la comparación de los extremos):
  - si `f(u) = (ln u)^{a+o(1)}` con `a` fijo, no está vacía para `m` grande: el cociente `f(m)/f(m^{1/8})` es `(ln m)^{o(1)}`;
  - si `f(u) = u^{γ+o(1)}` con `γ > 0`, está vacía: el cociente es `m^{7γ/8+o(1)}`.
- **Consecuencia sin `ω`.** Si `f(m) < f(⌈m^{1/8}⌉)·ln m/35`, todo grafo extremal de orden `m` cumple las conclusiones de 2.3 y 3.4.
- **Ejemplos conocidos** de `F ≤ ω ln m`: sólo con `ω ≥ C√m/ln m`, fuera de los dos alcances (`f(⌈m^{1/8}⌉) = O(m^{1/16})`). No se sabe si
  la ventana de arriba está vacía: depende de una tasa y de un techo para `f` que no hay.
- La tasa candidata de `AGENTS.md` (`log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}`) es lectura, no teorema. Si valiera, el piso de contenido
  sería `ω ≳ (log₄ m)^{1/5}/(log₅ m)^{6/5}`, muy por debajo de `(ln m)^c`.

## 6. Informe en la forma pedida

**Qué queda probado** (un agente, sin gate).
1. V⁺ (2.1), V_ω (2.2) y su extensión por `f` (2.3). 2. R⁺ (3.2, 3.4). 3. R con `hom` (4.1) y la cota contraria (4.2).
4. El límite por copias (2.4), dado Dyson–McKay, y la ventana de contenido (§5).

**Qué no.** Ninguna tasa para `f`. Nada para `ω = (ln m)^c` con `c > 1` sin una cota inferior polilogarítmica de `f`. No sé si la
conclusión de R falla para algún `ω` polilogarítmico. No reclamo novedad y no busqué antecedentes.

**Primer paso que falla o falta.** En R, la diversidad citada, con `K(C)` sin explicitar y tamaño `8^{−K}m`; reparado con V.
En V, con sólo Ramsey en el cociente, el producto `ln b·ln r` no pasa de `(ln m)²/4`; reparado en parte con `f` en el cociente.
Queda sin reparar el factor `t = O(ln b)` por bloque: módulos distintos no comparten más que un homogéneo (ver 06, §5.2).

**Cotejo con el Lean.** `Part000` a `Part036` no contienen R, V, E₁ ni la diversidad: busqué `diversity`, `twin`, `symmDiff`,
`Szemer` y `module`, y los usos de `symmDiff` y `ZModModule` son de otras piezas. **No hay contra qué cotejar línea por línea.** Lo
único que uso de ahí es `Bounty.target`, en 2.3 y §5. Por el criterio del encargo, el estado global es PARCIAL.

**Leído:** `RAMA_R`, `RAMA_V`, `GATE_RV`, `RAMA_E` hasta §3.2, `GATE_P` §3, el informe 06 (§1–§6) y parte del 35.
**Dado por bueno:** Erdős–Szekeres, Erdős 1947, Dyson–McKay y lo que `GATE_RV` dice de Bukh–Sudakov. 06 y 35 dejaban R y V CORTADOS
bajo `F < n^c`; no hay contradicción, porque acá `ω` es a lo sumo del orden de `f(m^{1/8})`.

**Siguiente paso concreto.** Gate de otro agente sobre el Lema 1 (H), el Lema 2 y la cuenta de 3.2. Después, decidir si la conclusión
de R sobrevive en `Q[H]` con `q ≈ √m`: es el caso donde el insumo se pierde y la conclusión podría seguir valiendo.

## 7. Control

Comprueba aritmética: el Lema 2 por la binomial, la contracción (con `p = 2`), el umbral de patrones y las constantes de 2.2, 3.2
y 4.1 en puntos sueltos. No prueba nada asintótico. En `ln m = 100` y `150` el rango de `t` de 3.2 es vacío: `m₀` es enorme.

```python
from math import *
# A: Lema 2. s minimo con C(s+H,s) > M debe cumplir s > ln M/(8 mu), mu = ln(4H/ln M)
n=bad=0
for e in range(8,400,3):
    lM=e*log(2)
    for f in (.72,1,1.5,2,4,8,20,100,1000):
        H=ceil(f*lM); mu=log(4*H/lM); s=1
        while lgamma(s+H+1)-lgamma(s+1)-lgamma(H+1)<=lM: s+=1
        n+=1; bad+=not s>lM/(8*mu)
print("Lema 2: casos",n,"fallas",bad)
print("contraccion",all(1-cos(2*pi*d/p)>=8/p**2-1e-12 for p in (2,3,5,7,11,13,101) for d in range(1,p)))
print("patrones, r>=1000:",all(8/r*(1+2*log(r)-log(8))<=1/8 for r in (1000,2000,10**4,10**6)))
for L in (100,150,200,300,1000):   # 3.2 con omega = L/392, L = ln m
    print("L",L,"genericas",log(8*L)-27*L/40<=-L/4,"rango de t",log(64*L)+3*L/8<=7*L/16-log(2))
print("2.2",all((L/50/log(2))*.5*(log(9/8)+49*w)/log(2)>w*L for L in (400,4000) for w in (1,L/392)))
print("4.1",all(L/(160*log(40*w))*.5*(log(9/4)+225*w*log(40*w))/log(2)>w*L for L in (1e4,1e6) for w in (1,3,50)))
```

Salida:

```
Lema 2: casos 1179 fallas 0
contraccion True
patrones, r>=1000: True
L 100 genericas True rango de t False
L 150 genericas True rango de t False
L 200 genericas True rango de t True
L 300 genericas True rango de t True
L 1000 genericas True rango de t True
2.2 True
4.1 True
```

ESTADO: PARCIAL — R y V re-enunciadas y probadas en papel hasta `ω` del orden de `ln m` (toda potencia `(ln m)^c`, `c < 1`), sin gate, sin contraparte en el Lean y sin saber si algún grafo cumple la hipótesis con `F` en ese rango.
