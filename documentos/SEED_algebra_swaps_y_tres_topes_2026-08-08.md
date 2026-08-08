# (SEED): el álgebra exacta de los 1-swaps, y tres topes de la literatura verificados

**2026-08-08.** Ataque a (SEED) (`RAM_umbral_swaps_2026-08-08.md` §4). Resultado positivo:
**el conjunto de movimientos genera exactamente el retículo que la paridad permite**
(probado, limpio). Resultados negativos: **tres herramientas conocidas que parecen dar
(RAM) y están capadas**, cada una por una razón distinta y verificada. Etiquetas:
**Probado / Verificado en literatura / Abierto**.

## 1. ★ El álgebra de los 1-swaps (Probado — y es exactamente la que hace falta)

Sea `S` de tamaño `y`, `u ∈ S`, `w ∈ S∖{u}`, y `v ∉ S` tal que las vecindades de `u` y `v`
dentro de `S∖{u}` difieren **exactamente en `w`**. Sea `S' = S − u + v`.

> **Lema (efecto exacto).** Si `v ~ w` y `u ≁ w`, entonces:
> - para todo `x ∈ S∖{u,w}`: `deg_{S'}(x) = deg_S(x)` — **intacto** (pierde `u` ⟺ gana `v`);
> - `deg_{S'}(w) = deg_S(w) + 1`;
> - `deg_{S'}(v) = deg_S(u) + 1` (el recién llegado hereda el grado del que salió, `+1`).
>
> El caso `u ~ w`, `v ≁ w` es el simétrico con `−1`. ∎
>
> **O sea: un 1-swap sube exactamente DOS grados en 1 (el de `w` y el del "cupo" de `u`),
> o baja exactamente dos en 1.** Nada más se mueve.

> **Corolario (el retículo generado es el correcto — Probado).** Los movimientos generan
> `⟨e_i + e_j⟩ = ` el **subretículo de suma par** de `ℤ^y`, que es *exactamente* el permitido
> por `Σ_v deg_S(v) = 2e(G[S])`. **No hay obstrucción de retículo más allá de la paridad**, y
> la granularidad de los movimientos coincide con la paridad — ni sobra ni falta.

Esto es la contracara constructiva de todo lo medido: la degeneración de paridad es la
única (I3, `latice_degeneracion`), y el move-set la satura. Y a diferencia de la familia H
—donde la paridad **obstruía**— acá la paridad **describe** el espacio alcanzable.

> **Abundancia por par prescripto (Probado, host random-like).** Para `u, w` **fijos**, el
> número de `v` válidos es `≈ m·ρ^{y−2}(1−ρ) ≈ m^{1−c}` con `y = c·log₂m`, `ρ = q²+(1−q)²`.
> Para `c < 1` eso diverge: **hay libertad total para elegir cuáles dos grados mover.**

⟹ En hosts random-like, el steering de `S` arbitrario a regular es directo: spread inicial
`O(√(y log y))`, `O(y·√(y log y))` movimientos, cada uno disponible y **sin efectos
colaterales**. (SEED) y (RAM) quedan reducidos a **una sola cosa**: que la abundancia valga
en el peor caso, o sea a la **riqueza de la traza** `tr(S) = \{N(v) ∩ S : v ∉ S\}`.

## 2. Tope 1 — Prömel–Rödl es VACUO para `F` (Probado)

Prömel–Rödl 1999 (*Non-Ramsey graphs are `c log n`-universal*, JCTA 88, 379–384): si
`hom(G) ≤ c₁ log n` entonces `G` es `c₂(c₁) log n`-**universal**, o sea contiene **todo**
grafo de ese orden como inducido. Parece dar (RAM) gratis: un regular de orden `c₂ log n`.

> **No sirve, y por una razón de una línea.** `k`-universalidad incluye a `K_k`, luego
> `hom(G) ≥ k`. Por lo tanto `c₂ ≤ c₁` **siempre**, y
> `F(G) ≥ hom(G) = c₁ log n ≥ c₂ log n`: la cota por universalidad **nunca supera a la
> trivial**. ∎

Es la 14.ª herramienta descartada del catálogo, y la más engañosa: es exactamente el
teorema que uno buscaría.

## 3. Tope 2 — exhibir una forma fija está capado en `hom` (Probado)

En `G(n,½)`, el número esperado de copias inducidas de un grafo **fijo** `H` de orden `y` es
`≈ n^y·2^{−\binom y2}`, positivo sólo si `y ≲ 2log₂ n = hom(G(n,½))`.

> ⟹ Cualquier argumento que exhiba **una forma** (o una familia de tamaño `e^{O(y)}`)
> regular está capado en `≈ hom`: no puede batir a Ramsey. Para (RAM) hace falta la
> **familia completa** de grafos regulares de orden `y` (que tiene
> `2^{\binom y2}·y^{−Θ(y)}` miembros, y ahí el primer momento sí cierra hasta `n^{2/3}`).

Es la versión afilada, a escala `log n`, de la **barrera de formas** que el proyecto ya
tenía (MAPA, Teorema 5.1). Consecuencia práctica: matchings inducidos, `C_y`, `K_{a,a}` y
cualquier semilla explícita **no pueden** dar (RAM). La semilla tiene que salir de un
conteo.

## 4. Tope 3 — la ruta VC es demasiado débil, cuantificada (Verificado)

La dicotomía natural para la riqueza de la traza es la **VC dimension**: si `S` está
*shatterado* (`tr(S) = 2^S`), la disponibilidad de swaps es **perfecta** (todo patrón
existe). Y la Erdős–Hajnal para VC acotada es teorema: Nguyen–Scott–Seymour probaron la
conjetura de Fox–Pach–Suk — VC dim `≤ d` ⟹ `hom ≥ n^{η_d}` con `η_d ≥ (Cd)^{−d}`.

> **Cuenta del tope.** `hom(G) ≤ (½+δ)log₂ m` con `hom ≥ m^{η_d}` fuerza
> `η_d·\log m ≤ \log\log m + O(1)`, y con `η_d ≥ (Cd)^{−d}`:
> ```
> (Cd)^d ≥ log m / log log m   ⟹   d ≳ log log m / log log log m.
> ```
> O sea: la hipótesis Ramsey sólo garantiza conjuntos shatterados de tamaño
> `≈ log log m` — **exponencialmente por debajo** de `y ≈ ½log₂ m`. ∎

⟹ La ruta VC/shattering **no** entrega la riqueza de traza a la escala que (RAM) necesita.
(El culpable es que `η_d` decae super-exponencialmente en `d`: una VC dimension chiquita ya
fuerza conjuntos homogéneos polinomiales, así que `hom` logarítmico casi no exige VC.)

## 5. Lo que sí da el pigeonhole sobre la traza (Probado, con su límite)

> **Proposición (clases de `S`-gemelos — Probada).** Para **todo** `G` y **todo** `S` de
> tamaño `y = c log₂ m`, la traza vive en `2^S` (`= m^c` puntos) y tiene `m − y` elementos,
> luego alguna clase `Z` de vértices con **vecindad idéntica sobre `S`** cumple
> `|Z| ≥ (m−y)/m^c ≈ m^{1−c}`.
>
> Y esas clases dan estructura: sea `A` la vecindad común y `H ⊆ Z` homogéneo
> (`|H| ≥ ½(1−c)log₂ m` por Ramsey en `Z`). Si `H` es clique, `H ∪ (`clique de `A)` es
> clique; si es independiente, `H ∪ (`independiente de `S∖A)` es independiente. ∎

**Su límite, dicho de frente**: el término principal `½(1−c)log₂ m` es **menor** que el
trivial `½log₂ m`, y la ganancia depende de `hom` dentro de `A` (`|A| ≈ y/2`), que sólo da
`O(log log m)`. Luego el mecanismo es correcto y **no alcanza** para cerrar la dicotomía a
`c = ½+δ`; cerraría si el término fuera `½(1−c) > c`, o sea `c < 1/3`.

## 6. Estado de (SEED)/(RAM), honesto

```
Álgebra de 1-swaps                     PROBADA — genera el retículo de suma par (= paridad)
Abundancia por par (random-like)       PROBADA + MEDIDA (medir_swaps.py, error ≤7% en c≤1.25)
⟹ (RAM) ⟸ riqueza de traza en peor caso     la reducción está limpia
Prömel–Rödl                            VACUO (universalidad ≤ hom)                    ← 14.ª descartada
Formas fijas (matching, C_y, K_{a,a})  CAPADAS en hom (barrera de formas a escala log)
VC / shattering                        DEMASIADO DÉBIL: sólo garantiza d ≈ loglog m
Pigeonhole de S-gemelos                PROBADO, cierra sólo para c < 1/3, no para ½+δ
```

**Lo que queda, y es un enunciado único otra vez:**

> **(TRAZA)** Existe `δ > 0` tal que: si `hom(G) ≤ (½+δ)log₂ m`, entonces para algún `S` de
> tamaño `y = (½+δ)log₂ m` la traza `tr(S)` contiene, para suficientes pares `(u,w) ∈ S²`,
> un patrón a distancia de Hamming 1 del de `u` en `S∖\{u\}`.

Con (TRAZA) + el álgebra de §1 sale (RAM). Y (TRAZA) es un enunciado **combinatorio
elemental** sobre trazas de grafos Ramsey — sin CLT local, sin retículos, sin RLCD. Es lo
más cerca del piso técnico que este proyecto llegó a poner un blanco.

⚠ Advertencia de calibración: los tres topes de §2–§4 dicen que (RAM) no sale de la
literatura existente, y el §5 dice que el pigeonhole elemental se queda en `c < 1/3`. O sea
(RAM) es un problema abierto genuino, no un ejercicio — pero con el blanco reducido a
(TRAZA), que es del tamaño de un lema y no de un teorema.
