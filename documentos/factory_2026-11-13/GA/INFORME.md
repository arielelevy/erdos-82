# Frente GA (ola 5) — gate de la ola 4 (P, G, S) con instrumento propio

**Procedencia:** frente GA, ola 5 de la factory de #82 (objetivo `ab6c5cbfba82a725448b33f3`), Claude Code
(claude-opus-5-5), 13/11/2026. **Gate de UN agente con instrumento propio, no multiagente.** No importa
ni ejecuta código de los autores (`G_familias.jl`, `D2_lib.jl`, `T_certifica.py`, `S_busca.jl`,
`S_verifica.py`): sólo lee sus **datos** (grafos en hex) y sus informes. Todo el cómputo corrió en la VM
`erdos3` (SSH directo, ≤ 24 hilos); en local sólo cuentas aritméticas de segundos y la PRUEBA de §7.
**#82, Q y TC-2 siguen abiertos.** Etiquetas: las del repo.

## 0. Veredicto en una tabla

| Enunciado | Etiqueta del autor | Veredicto GA | Hallazgo |
|---|---|---|---|
| P1 | Probado | **queda corregido** (menor) | (i) número correcto, justificación mal dicha (M1) |
| P2 | Probado | **queda** | — |
| P3 | Probado | **queda** | citas AKS Thm 1.2/1.4 verificadas en el PDF |
| P4 | Probado | **queda** | — |
| P5 | Reducción | **queda** | — |
| P6 | Probado | **queda** | — |
| P7 | Probado | **queda** | — |
| P8 | Probado | **queda corregido** (menor) | «`hom = O(log m)`» no se sigue; es «`hom = m^{o(1)}`» (M2) |
| P9 | Condicional a (LOC) | **cae como está escrito; queda corregido** con hipótesis nueva | **B1** (bloqueante) y **G1** (grave) |
| P10 | Condicional a (LOC) | **queda corregido** | hereda G1 (rango de LOC) |
| P11 | Probado / Abierto | **queda corregido** (menor) | falta «`h₁ ≥ m₀`» (M3) |
| G0 (§0, ítems 1–7) | Medido | **queda corregido** | ítem 4 y §3: la lectura «el primer momento recién empieza a morder» es falsa (**G2**) |
| G1 | Condicional (LOC) | **queda corregido** | hereda G1 del frente P |
| G2 (leyes §2.2) | Medido | **queda** (números) / **queda corregido** (lectura) | pendientes reproducidas; ver G2, M4, M5 |
| G3 (`pal1`) | Medido, descarte | **queda** | F de `q = 13, 17, 29, 37` reproducido exacto |
| G §2.1 (tabla F) | Medido, certificado | **queda** | 48/48 instancias `m ≤ 32` exactas por fuerza bruta propia, ver §4 para `m = 40` |
| G §2.3 (tabla h₁ de `ds2`) | Medido, certificado | **queda** (m ≤ 32; `m = 40` ver §4) | |
| G «todas primas» | — | **queda** | 101/101 instancias de G primas (chequeo propio) |
| G «familia sin ambigüedad» | — | **queda corregido** (menor) | `rm1`: el tamaño del matching borrado varía de 1 a 17 aristas (M6) |
| S §0 / §2 (control de poder) | Medido | **queda** (lectura correcta) | M7 sobre el control `Fs1` |
| S §3 tabla | Medido, cota superior | **queda** | `h₁ = 15` (8/8), `17` (2/8), `F = 10` en los 16 testigos `Fs2`/`Fs1`, spreads exactos: todo reproducido |
| S lecturas de §3 | Medido | **queda corregido** (menor) | «F lineal en el rango» con dos órdenes (M8) |

Resumen: **1 bloqueante** (P9 como está escrito), **2 graves** (rango de (LOC) en P9/P10/G1; cuenta del
primer momento de G §3), **8 menores**. Ningún número medido de G ni de S cae.

---

## 1. Instrumento

1. **`GA_prep.py`** (Python, VM): parser propio del formato hex (chequea simetría, sin lazos, bits fuera de
   rango), secuencia de grados, spread, y **primalidad propia**: para cada par `{u,v}` clausura por
   separadores (`z ∉ M` con `∅ ≠ N(z)∩M ≠ M` se agrega a `M`); primo ⟺ toda clausura de par es `V`.
   Deduplica por id (0 conflictos: los `ds1_m48_s1` repetidos entre archivos son el mismo grafo).
   Salida: `codigo/factory_2026-11-13/GA/out/GA_prep.tsv` (133 grafos: 101 de G, 32 de S).
2. **`GA_bruto.jl`** (Julia, VM, 22–24 hilos): **fuerza bruta exhaustiva sobre los `2^n` subconjuntos**,
   máscaras de 64 bits, grados inducidos por `popcount(adj[v] & S)`, corte en cuanto `máx − mín > 1`.
   Devuelve a la vez `F` (spread 0) y `h₁` (spread ≤ 1) con testigo reverificado. Es exacto por
   construcción (no hay poda heurística: sólo se saltean máscaras de cardinal ≤ al mejor regular ya
   hallado, que no pueden mejorar ninguna de las dos cantidades). Tiempos: `n = 32` en 1,4 s; `n = 40` en
   ≈ 6 min por grafo.
3. **`GA_prueba.py`** (Python + CP-SAT, local): otra formulación, distinta de la del autor (que fija el
   grado base `c` y usa `OnlyEnforceIf`): **un solo modelo** con `c` entero libre y restricciones big-M
   lineales `d_S(v) − c − M x_v ≥ −M`, `d_S(v) − c + M x_v ≤ D + M`, `Σx ≥ k`. Modo decisión: SAT en `k`
   con testigo reverificado, UNSAT en `k+1` (que cubre todo tamaño `≥ k+1`).
4. **`GA_testigo_P9.py`** (Python, VM): construye grafos con la secuencia del testigo B1 por
   Havel–Hakimi + 2-swaps y verifica los dos casos de la prueba.
5. **`GA_cuentas.py`** (Python, local, segundos): pendientes log-log, primer momento de `G(m,½)` con la
   asintótica de McKay–Wormald, cruce de P9.
6. Lectura directa de los PDF: AKS (`P/aks_0710.2106v2.pdf`, pp. 1–6, 8–12, 14; sha256 `82584ccf…b792df1`
   coincide) y McKay 2011 (`paper/publicados/mckay2011_subgraphs_dense_1002.3018.pdf`, pp. 2–7).

---

## 2. Frente P

### 2.1 Citas de AKS contra el PDF

Verificadas página por página, texto y número de página: Definition 1 y notación (p. 1); Thm 1.2, 1.3, 1.4
y Prop 1.5 (p. 2); Prop 2.1 y su prueba (p. 3); Remark 1, Prop 2.2, la frase «For large K … `n^{1−Θ(1/K)}`»,
el encabezado erróneo «Proof of Proposition 2.1» y la cuenta `|E(G_i)|/(Kd_i/2) = n_i/K` (p. 4); Lema 2.3
(p. 5); Lema 2.5 (p. 6); Remark 2 (p. 8); Prop 3.1 y Lema 3.2 con `n(c₁/k)^{k/2}` (p. 9); construcción de
Prop 1.5 en §3.2 (p. 11); §4 (pp. 11–12); ref. [4] Erdős–Simonovits 1970 (p. 14). **Todas coinciden.**
McKay 2011 Thm 7 (p. 7): «Assume the conditions of Theorem 3 and in addition that `m = O(n^{1/2+ε})`»,
con `ε = ε(a,b)` de Thm 3 (p. 4). **El rango que P atribuye a Thm 7 es correcto.**

### 2.2 Hallazgos

**B1 — BLOQUEANTE (P9 como está escrito).** P9 enuncia (LOC) «para una secuencia `𝐝` en `{d,d+1,d+2}`»
**arbitraria** y concluye `h₁(G) ≤ m^{4/5+o(1)}` w.h.p. Testigo: la secuencia con **un** vértice `a` de
grado `d+2`, **un** vértice `b` de grado `d` y el resto `d+1` (spread 2, `d ∈ [m/3, 2m/3]`). Para **todo**
grafo con esa secuencia, `h₁ ≥ m − 1`:
- si `a ≁ b`: en `V∖{a}` los vecinos de `a` (todos de grado `d+1`) bajan a `d`, el resto queda en `d+1`
  y `b` queda en `d` ⟹ spread ≤ 1;
- si `a ∼ b`: en `V∖{b}`, `a` baja a `d+1`, los otros vecinos de `b` bajan a `d`, el resto queda ⟹ spread ≤ 1.

Verificado por `GA_testigo_P9.py` en 35 grafos (`m = 12..400`, 5 por orden) y por fuerza bruta en los de
`m ≤ 24` (§4). Como (LOC) sólo se pide para `k ≤ m^{0,85}` (rango donde es plausible también para esta
secuencia), la implicación «(LOC) ⟹ `h₁ ≤ m^{4/5+o(1)}`» es falsa tal como está escrita.

**G1 — GRAVE (rango de (LOC); P9, P10 y G1 de G).** Ni «spread ≤ 1» ni «regular» son propiedades
hereditarias: que no haya `S` de spread ≤ 1 con `|S| = m^{4/5+δ}` no excluye uno con `|S| = m/2`. El primer
momento tiene que sumar sobre **todo** `k ∈ [m^{4/5+δ}, m]`, y (LOC) está enunciada sólo para
`k ≤ m^{0,85}`. Además, con exponente uniforme `¼ k ln k`, (LOC) **no puede** valer cerca de `k = m`
(cuenta heurística, secuencia balanceada con `m/3` de cada grado y `S = V∖{w}`: basta que `N(w)` contenga a
los de grado `d+2` y evite a los de grado `d`, probabilidad `≈ 2^{−(2/3)m} ≫ e^{−¼ m ln m}`). La frase de
P §7.1 «(LOC) se usa en `k = m^{4/5+o(1)}` (por eso está escrito con `k ≤ m^{0,85}`)» es justamente el
error. **Enunciado corregido (Condicional):** sea `𝐝` balanceada (`Θ(m)` vértices en cada valor extremo) y
supóngase (LOC\*): `P(spr(G[S]) ≤ 1) ≤ exp(−k ln(em/k) − 3 ln m)` para todo `S` con `|S| = k` y todo
`k ∈ [m^β, m]`. Entonces `h₁ ≤ m^β` w.h.p. (unión trivial). Para `k ≤ m^{0,85}` (LOC\*) se sigue de la (LOC)
de P con `β > 4/5`; para `k > m^{0,85}` es una hipótesis nueva, y para `k ≥ m/2` es esencialmente la
afirmación misma. El «en particular `h₁ ≥ m/2` es falso para `m` grande» queda **condicional a (LOC\*) en
`k ≥ m/2`**, no a (LOC). Lo mismo para P10 y G1 de G (con «regular» en vez de «spread ≤ 1»; para `ds1`,
`S = V∖{w}` nunca es regular, así que el contraejemplo de `k = m−1` no aplica, pero el rango sí falta).

**M1 — menor (P1 (i)).** «los vértices de grado `≥ K d_i/2` son a lo sumo `n_i/K` por Markov sobre los
grados»: Markov sobre grados da `2n_i/K`. El `n_i/K` de AKS (p. 4) sale de contar **aristas borradas**
(cada vértice borrado se lleva `≥ Kd_i/2` aristas al momento de borrarlo; total `≤ |E| = n_i d_i/2`). El
enunciado queda; la justificación se corrige.

**M2 — menor (P8).** De «la clase no tiene `hom ≥ |H|^c`» no se sigue «tiene miembros con
`hom = O(log m)`»: se sigue `hom = m^{o(1)}` en una subsucesión (p. ej. `hom = log² m` es posible). Corregido:
«una forma (b) que no sea corolario de Erdős–Hajnal debe valer en una clase con miembros de `hom = m^{o(1)}`».

**M3 — menor (P11).** «Si vale Q con exponente `γ`, `F(H) ≥ h₁(H)^γ`»: Q da `F ≥ m^γ` sólo para
`m ≥ m₀` (o `F ≥ c·m^γ`). Corregido: «`F(H) ≥ c·h₁(H)^γ`» o «si `h₁(H) ≥ m₀`».

**P2, P3, P4, P5, P6, P7: sin hallazgos.** Releídas línea por línea: P3(ii) usa Thm 1.2 con `p = ½` y
`c(ε) = 0,5(ε/6)^{(144/ε²) ln 2}` (correcto: `ln(1/p) = ln 2`); el paso «`Q_lin(γ,ε) ⟹ Q_mult(γ,ε)`»
es correcto porque la clase `(1+ε)`-nearly regular está contenida en `spr ≤ ε|H|`. P6(i): `|N(v)| < R(ω,t)`
y `Δ + 1 ≤ R(ω,t) ≤ (ω+t)^{t−1}`, bien. P6(ii): mínimo de `max(x, m/(x+1))` en `x = (√(4m+1)−1)/2`, bien.
P7: el multigrafo `Γ` no tiene lazos porque dentro de una clique todo par es arista de `R`; la cola de una
arista de `M` está cubierta y no es cabeza de esa arista ⟹ `S` es `M`-independiente; `t/(d+1) ≥ 1/3`
(igualdad en `d = 2`). Busqué contraejemplos chicos a P6/P7 a mano (estrellas, `K_{1,t}`-libres con
`ω = 1`, `d = 1, 2`) y no hay.

### 2.3 La cuenta de primer momento de P9

Con la hipótesis tal cual: exponente `k[(1−β) ln m + 1 − (β/4) ln m]`, negativo sii `β > 4/5`; con
exponente `½`, `β > 2/3`. Correcto. Cruce a `k = m/2`: `(1/8) ln(m/2) > ln 2` ⟺ `m > 512` (exacto,
`GA_cuentas.py`). Correcto **como aritmética**; su valor depende de (LOC\*) en `k = m/2`, ver G1.

---

## 3. Frente G

### 3.1 Reproducción (fuerza bruta exhaustiva propia, `GA_bruto.jl`)

`F` y `h₁` exactos de **todas** las instancias de `m ≤ 32` (16 por familia `ds1`, `rm1`, `ds2`, `gnp` a
`m = 16, 24, 32`, más `pal1` a `q = 13, 17, 29`): **coinciden 51/51 con la tabla de G** (§2.1, §2.3, `pal1`).
Detalle en `codigo/factory_2026-11-13/GA/out/bruto_chicas.tsv`. `m = 40` y `pal1` a `q = 37, 41`: §4.

### 3.2 Hallazgos

**G2 — GRAVE (cuenta de G §3, «`m > 32c`, con `c` de orden 1–2 ⟹ cruce en `m ≈ 30–60`»).** La aritmética
`2^m(2c/m)^{m/4} < 1 ⟺ m > 32c` es correcta, pero `c` no es «de orden 1–2»: AKS Lema 3.2 es una **cota
superior** con `c₁` sin valor, y no sirve como `≈`. Con la asintótica de McKay–Wormald para `G(k,½)`
(sumada sobre `d`) la constante efectiva es `c ≈ 0,79 / 0,71 / 0,67` a `k = 10 / 20 / 40`, o sea
`32c ≈ 21–25`, y el primer momento **ya** prohíbe regulares de orden `m/2` desde `m ≈ 20`
(`log₁₀ E = −0,25` a `m = 20`, `−3,4` a `m = 40`). Más aún, el `k` máximo con `E ≥ 1` en `G(m,½)` es
`8, 10, 13, 16, 18` a `m = 16, 24, 32, 40, 48`, contra `F` medido de `gnp` (medianas) `8; 11,5; 14; 16` y
`18` (s1, `m = 48`): **el primer momento explica la referencia cuantitativamente en todo el rango**, y su
pendiente log-log entre `m = 16` y `40` es `0,76`, la misma que G midió. Consecuencia: la lectura de G0.4/G2
(«las curvas todavía están en la zona donde el primer momento recién empieza a morder… la ley sublineal no
se puede leer a estos órdenes») queda **corregida**: a estos órdenes el primer momento ya muerde y la
pendiente `≈ 0,76` es lo que predice para `G(m,½)`; lo que no se puede leer es la **asíntota**
(el exponente límite), no el régimen. La conclusión de G («no se separa de la referencia») queda.

**M4 — menor (G §2.2, sensibilidad de la pendiente).** Las pendientes `0,70 / 0,71 / 0,77 / 0,76` se
reproducen exactas (`0,698 / 0,706 / 0,768 / 0,759`) **con medianas**, como fija `CRITERIO.md`. Con los 16
puntos por familia la regresión da `0,620 / 0,697 / 0,812 / 0,842`: `ds2` pasaría a «no decide»
(`> 0,80`). La clasificación de `ds2` como «candidata» depende del estimador.

**M5 — menor (G §0.4 y §2.2 en `m = 48`).** «A `m = 48` la diferencia se mantiene: `ds1 ≥ 0,42`… contra
`gnp = 0,375`» compara con **una** instancia de `gnp`; la otra (`gnp_m48_s2`) tiene `F ≥ 20 = 0,417·m`,
igual que `ds1`. A `m = 48` no hay diferencia demostrada.

**M6 — menor (definición de `rm1`).** «`d`-regular menos un matching sobre una mitad al azar» no fija el
tamaño del matching. En las instancias el número de vértices de grado `d−1` va de 2 (`rm1_m24_s3`: 1
arista borrada) a 34 de 40 (`rm1_m40_s2`, 17 aristas). La familia está bien definida **por el código**, no
por el texto; G1 (Condicional) asume una secuencia balanceada que `rm1` no garantiza.

**«Todas primas»: queda.** 101/101 grafos de G (incluidos `m = 48..64` y `pal1`) primos por el chequeo
propio. Spreads y secuencias: `ds1` = `{⌊m/2⌋−1, ⌊m/2⌋}` mitad y mitad; `ds2` = `{d, d+2}` mitad y mitad;
`pal1` spread 1; todo como se declara.

---

## 4. Frente G, `m = 40` (fuerza bruta exhaustiva, `2^40` subconjuntos por grafo)

Corrida en la VM (24 hilos, 19:18–20:11 UTC, ≈ 5 min por grafo de `m = 40`). Elegí primero las que G dejó
**sin** certificado CP-SAT, después `ds2` (para `h₁`), una `gnp` y `pal1`. Resultado: **11/11 coinciden.**

| instancia | estado en G | autor (`F`, `h₁`) | GA exacto (`F`, `h₁`) |
|---|---|---|---|
| `rm1_m40_s1` | sólo B&B | 18 | **18** (h₁ = 40, spread 1) |
| `rm1_m40_s2` | sólo B&B | 17 | **17** |
| `rm1_m40_s4` | sólo B&B | 18 | **18** |
| `ds1_m40_s3` | B&B; CP-SAT UNKNOWN en 19 | 18 | **18** |
| `ds2_m40_s1..s4` | certificado | F 17, 18, 20, 18; h₁ 28, 29, 28, 28 | **17, 18, 20, 18; 28, 29, 28, 28** |
| `gnp_m40_s1` | certificado | 16 | **16** (h₁ = 23) |
| `pal1` `q = 37` | sólo B&B | 19 | **19** |
| `pal1` `q = 41` | sólo B&B | 20 | **20** |

Con esto los tres `rm1_m40` y el `ds1_m40_s3` que G dejó sin certificado quedan **exactos** por un
instrumento independiente del B&B y de CP-SAT, y `rm1` cumple «4 órdenes certificados» del criterio.
`pal1` a `q = 37, 41` también queda exacto. **No corridos** (no son valores): `ds1_m40_s1,s2,s4`,
`rm1_m40_s3`, `gnp_m40_s2..s4` (ya certificados por G), y todo `m ≥ 48` (fuera del alcance de la fuerza
bruta; tampoco recertifiqué el `gnp_m48_s1 = 18` ni el `h₁ = 32` de `ds2_m48_s1`).

Testigo B1 por fuerza bruta: los 20 grafos de la secuencia «uno en `d+2`, uno en `d`, resto `d+1`» a
`m = 12, 16, 20, 24` tienen **`h₁ = m − 1` exacto** en los 20 (`out/bruto_P9cx.tsv`).

---

## 5. Frente S

### 5.1 Reproducción

Fuerza bruta exhaustiva propia sobre los 34 grafos de S (`n = 24, 28`):

| objeto | autor | GA | |
|---|---|---|---|
| `h1s2` n = 24, 8 semillas | `h₁` = 15 ×8 | 15 ×8 (spread exacto 2 en las 8) | coincide |
| testigo `h1s2` n = 24 (`seed40619_gnp`) | `h₁ = 15`, `F = 12` | `h₁ = 15`, `F = 12` | coincide |
| `h1s2` n = 28, 8 semillas | 17 ×2, 18 ×6 | 17 (`gnp_seed40623`, `rc_seed32704`), 18 ×6 | coincide |
| testigo `h1s2` n = 28 (`seed40623_gnp`) | `h₁ = 17`, `F = 13` | `h₁ = 17`, `F = 13` | coincide |
| `Fs2` n = 24, 8 testigos | `F = 10` ×8, spread 2 | `F = 10` ×8, spread **exacto 2** ×8 | coincide |
| `Fs1` n = 24, 8 testigos | `F = 10` ×8, spread 1 | `F = 10` ×8, spread **exacto 1** ×8 (`h₁ = 24`) | coincide |
| primalidad de los 34 | primos | 34/34 primos | coincide |

Los `F = 10` de `Fs2`/`Fs1`, que S dejó **sin certificado CP-SAT** («cortado»), quedan ahora **exactos**
por un instrumento independiente.

### 5.2 Control de poder

La lectura de S es correcta: el control `h` (`Q_t`, `n = 16, 20`) no pasa, y S informa todo §3 como cota
superior de búsqueda, como manda su `CRITERIO.md`. Contrasté los objetivos: `h1s2` 6/7 y `Fs2` 4/5 a
`n = 10/11` son los de T (`T/INFORME.md` l. 27 y l. 105–109); `Fs1` 5 a `n = 10` es el mínimo de la
`tabla_n10.csv` de D sobre spread ≤ 1 (spread 0 tiene `F = 10`).

**M7 — menor.** «censo exacto D (`tabla_n10.csv`, 736 grafos)»: 736 no es el tamaño del censo sino el
número de **minimizadores** (`F = 5`) entre las 19.278 clases de spread exactamente 1 (3,8 %). El control
`Fs1` es un pajar con muchas agujas, mucho más fácil que el de `h1s2` (6 de 440.376); su «pasa 7/8» dice
poco sobre poder.

**M8 — menor (S §3, lecturas).** «Sigue el patrón de T: `F` lineal en el rango y el producto acotado»
se apoya en dos órdenes (`n = 24, 28`) con un testigo cada uno; es una descripción del rango, no una ley.
El resto de las lecturas de S está dentro de lo medido (se declaran cotas superiores; `Fs2 = 10 > 9` se
atribuye al instrumento, no al objeto).

---

## 6. Qué reproduje (autor contra GA)

| bloque | autor | GA | instrumento GA |
|---|---|---|---|
| G §2.1 `F`, `m = 16, 24, 32` (48 grafos) | tabla | 48/48 iguales | fuerza bruta `2^m` |
| G §2.3 `h₁` de `ds2`, `m = 16, 24, 32` (12) | tabla | 12/12 iguales | fuerza bruta |
| G `m = 40` (9 grafos, incl. 4 sin certificado CP-SAT) | tabla | 9/9 iguales (`F` y `h₁`) | fuerza bruta `2^40` |
| G `pal1` `q = 13, 17, 29, 37, 41` | 7, 11, 14, 19, 20 | 7, 11, 14, 19, 20 | fuerza bruta |
| G pendientes (medianas) | 0,70 / 0,71 / 0,77 / 0,76 | 0,698 / 0,706 / 0,768 / 0,759 | `GA_cuentas.py` |
| G «todas primas» | sí | 101/101 | `GA_prep.py` |
| G §3 «`m > 32c`» | aritmética | correcta; el valor de `c` no (G2) | `GA_cuentas.py` |
| S `h1s2` n = 24 / 28 (16 grafos) | 15 ×8 / 17 ×2 + 18 ×6 | igual | fuerza bruta `2^24`, `2^28` |
| S testigos `h₁`, `F` | 15, 12 / 17, 13 | igual | fuerza bruta + CP-SAT big-M |
| S `Fs2`, `Fs1` n = 24 (16 grafos) | `F = 10` (sin certificado) | `F = 10` exacto, spread exacto 2 / 1 | fuerza bruta |
| P9 cruce | `m ≈ 512` | 512,0 | aritmética |

Archivos: `codigo/factory_2026-11-13/GA/` (`GA_bruto.jl`, `GA_prep.py`, `GA_prueba.py`,
`GA_testigo_P9.py`, `GA_cuentas.py`) y `GA/out/` (`GA_prep.tsv`, `bruto_chicas.tsv`, `bruto_m40.tsv`,
`bruto_P9cx.tsv`, listas de entrada). Columnas de `bruto_*.tsv`: id, n, spread, δ, Δ, `F`, `h₁`, testigo de
`F` (hex), testigo de `h₁` (hex), segundos. Procesos en la VM: uno (PID 3107, terminado 20:11 UTC) más
corridas cortas en primer plano; verificado con `ps` al cerrar, nada mío vivo. La VM no se tocó.

---

## 7. PRUEBA re-ejecutable

Comando (local, sin shell, no escribe archivos; ≈ 4 s):

    C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe D:\Apps\Teorema\codigo\factory_2026-11-13\GA\GA_prueba.py

Recertifica el testigo de S a `n = 24` con la formulación CP-SAT propia (§1.3). Salida obtenida al
probarlo (13/11, 4,4 s):

    instancia med_h1s2_24_seed40619_gnp n = 24 spread host = 2
    h1: >= 15 SAT (|S| = 15, spread(H[S]) = 1) ; >= 16 UNSAT  ->  h1 = 15 CERTIFICADO
    F: >= 12 SAT (|S| = 12, spread(H[S]) = 0) ; >= 13 UNSAT  ->  F = 12 CERTIFICADO
    RESULTADO: OK
