# KSSS §4.1 leída: `(ND-w)` en su forma de TAMAÑO está resuelto — y eso REORDENA el mapa (sin cerrar el frente)

> **Qué es esto.** El accionable #1 del gate B: leer el *richness lemma* de KSSS §4.1
> (Def. 4.3 + Lema 4.4, sobre Kwan–Sudakov y la *diversity* de Bukh–Sudakov) contra los
> enunciados del repo. Resultado en dos mitades: **el gate acertó** —el Lema 2 del repo
> está dominado y `(ND-w)` para `w` constante con clases `Ω(m)` sale de richness iterado,
> así que sale del mapa como abierto—, **y el gate se pasó**: el frente real de R1 nunca
> fue el tamaño de las clases, y ahí richness **no llega**, con la aritmética exacta de por
> qué. Neto: **un abierto de menos y el frente mejor localizado.**
>
> Etiquetas: **lectura verificada (Def. 4.3 y Lema 4.4 transcritos del PDF con su prueba) /
> la iteración: Derivada + cuantificada / el frente cuantitativo: sigue ABIERTO.**

---

## 1. Los enunciados, textuales

**Definición 4.3 (KSSS).** Un grafo `G` de `m` vértices es `(δ,ρ,α)`-*rich* si para **todo**
`W ⊆ V(G)` con `|W| ≥ δm` hay a lo sumo `m^α` vértices `v` con `|N(v)∩W| ≤ ρ|W|` o
`|W∖N(v)| ≤ ρ|W|` (con `α = 1/5` por defecto).

**Lema 4.4 (KSSS).** Para todo `C, α > 0` existe `ρ = ρ(C,α) ∈ (0,1)` tal que, para `n`
grande y todo `m` con `√n ≤ m ≤ ρn`, todo `C`-Ramsey `G` de `n` vértices **tiene un
inducido de al menos `m` vértices que es `((m/n)ρ, ρ, α)`-rich**. *(Prueba: por
contradicción, construye `K` conjuntos `S_i` de tamaño `⌈m^{α/2}⌉` con densidades entre
ellos casi extremas; su unión `S` tiene `|S| ≥ n^{α/2}` y densidad `≤ 4ρ + 1/K`, lo que
contradice Erdős–Szemerédi porque `G[S]` es `(2C/α)`-Ramsey.)*

## 2. ✅ Lo que el gate acertó: dos afirmaciones del repo caen

**(a) El Lema 2 (Turán) queda dominado en los dos parámetros.** Tomando `W = V` en el
inducido rich: **todos salvo `m^{1/5}` vértices tienen `min(deg, m−1−deg) > ρm`** —
umbral **lineal** contra el `Ω(m/log m)` del repo, y `m^{1/5}` excepciones contra `Θ(m)`.
⟹ el Lema 2 pasa a *observación folklore, dominada*, con cita a KSSS 4.4 / Kwan–Sudakov /
Bukh–Sudakov.

**(b) `(ND-w)` con `w` constante y clases `Ω_C(m)` SALE, por iteración.** En el paso `i`
hay `2^{i−1}` clases de tamaño `≥ ρ^{i−1}m`; aplicar richness a cada una pide
`ρ^{i−1}m ≥ δm = (m/n)ρm`, y la existencia de un `v_i` bueno pide
`2^{i−1}m^α < m`. Con `m = ρn` y `w = O(1)`, ambas se cumplen y las `2^w` clases quedan de
tamaño `ρ^w m = Ω_C(m)`. ⟹ **`(ND-w)` para `w` constante deja de ser abierto**, y con él
el rótulo «el hueco `w ≥ 3`» / «EL frente» que llevaban `R1_lemas`, `R1_INDICE` y `MAPA`.
Y el paso a un inducido lineal es gratis en R1 (`F` es monótona en inducidos; un inducido
de tamaño `αn` de un `C`-Ramsey es `(C/α)`-Ramsey).

## 3. ⚠ Lo que el gate se pasó: hasta dónde llega la iteración, exacto

La restricción que ata es `ρ^{i−2} ≥ m/n`. Cuantificado (calculado; `α = 0,2`):

```
m elegido      w máximo admisible          tamaño final de cada clase
m = ρn (lineal)   w ≈ 2–3                    Ω_C(m)          ← el caso (b) de arriba
m = n^{0,9}       w ≈ 2,6–3,7                m^{0,52–0,76}
m = n^{0,75}      w ≈ 3,5–6,3                m^{0,22–0,51}
m = n^{1/2}       w ≈ 5–10,6                 COLAPSA (< 1)
```

⟹ **`w` y el tamaño de las clases se compran uno al otro**: `w = Θ(log n)` es alcanzable
sólo pagando clases `m^{1−c}`, y `w = ω(log m)` con clases `Ω(m)` —el régimen de R1, donde
`w = y` es el tamaño del conjunto regular— **no sale**: `ρ^w m` se hunde
superpolinomialmente.

**Y el punto de fondo**: lo que R1 necesita **no es tamaño de clases**, es
**anti-concentración conjunta cuantitativa** — que las `2^w` clases estén balanceadas al
orden `√·` correcto (los arcos de orden `w` de `(P-2)`, el `Σ_{|W|=4}f_W³` de `(M4-j3)`,
la familia `(LOW-W)`). Richness da clases **no vacías y grandes**; no dice nada sobre su
**balance**. ⟹ el frente real nunca fue `(ND-w)`-tamaño; era, y sigue siendo, el
cuantitativo.

## 4. Consecuencias para el mapa (a aplicar)

```
Lema 2 (B2)            → folklore DOMINADO; citar KSSS 4.4 en su lugar
(ND-w) tamaño, w=O(1)  → RESUELTO por richness iterado; sale de la lista de abiertos
«el hueco w>=3 es EL frente»  → RETIRADO: el hueco de tamaño no existe; el frente es el
                                 BALANCE (arcos / (M4-j3) / (LOW-W))
Lema 4 (ND-2 bajo (H1))→ innecesario: richness lo da sin (H1)
Lema 5 (E[|C_c|] = Ω(m/log^w m)) → dominado (richness da Ω(m) para w constante)
lo que NO toca         → (P-2) cuantitativo, (M4-j3), B_spec, (A)/(B) del switching,
                          la ventana de densidad, y todo el paper A
```

★ **Y hay un regalo**: el `α` de richness es **libre** (`α ≥ 0,2` en el Remark 4.5, y el
Lema 4.4 vale para todo `α > 0` con `ρ = ρ(C,α)`), así que las excepciones se pueden
bajar a `m^{ε}` pagando `ρ`. Para cualquier argumento del repo que necesitaba «todos salvo
`o(m)` vértices tienen grado en banda», eso ahora es un lema citable con excepciones
**subpolinomiales**.

⚠ **Antes de reescribir nada**: el Lema 4.4 entrega un **inducido** (no el host original)
y con `ρ` dependiente de `C` y `α`. Todo consumidor tiene que aceptar (i) pasar a un
inducido de tamaño `ρn` y (ii) constantes que degradan con `C` — la observación (c) del
gate B sigue en pie.

## 5. Fuente

arXiv:2208.02874 §4.1, pp. 11–12 del PDF (Def. 4.3, Lema 4.4 con prueba completa,
Remarks 4.2 y 4.5), leídas en sesión. Origen: Kwan–Sudakov [67] sobre Bukh–Sudakov [16].
