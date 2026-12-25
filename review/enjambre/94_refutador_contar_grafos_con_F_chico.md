# 94 · Refutador de la ruta «contar los grafos con `F` chico»

Autor: Claude Fable 5.2, un agente, sin subagentes. **Sin gate.** 24/12/2026. Sesión retomada tras un corte; esta
versión se escribió entera en la segunda sesión (la primera no dejó archivo). `~/howe82` existe; no se usó: el
encargo no toca la prueba de Howe. No leí el informe 80 (no estaba en mi carpeta).

## 0. El núcleo, con cuantificadores

Sean `𝒜_c(n) = {G etiquetado en [n] : F(G) < n^c}` y `ℛ_c(n) = {G : hom(G) < n^c}`.

- **(N1, conteo)** Para todo `c ∈ (0,1)`: `|𝒜_c(n)| / |ℛ_c(n)| → 0`, «rápido».
- **(N2, estructura)** Existen `c, c' > 0`, una familia explícita `𝓔` y `γ > 0` con `F(H) ≥ |H|^γ` para todo
  `H ∈ 𝓔` (calculable a mano), tales que para todo `n ≥ n₀` y todo `G ∈ 𝒜_c(n)` hay `U`, `|U| ≥ n^{c'}`, con
  `G[U] ∈ 𝓔`.
- **(N3, puente)** N1 ⟹ N2 por una cota de contenedores.

Como `F(G) ≥ hom(G)` (cliques e independientes son regulares), `𝒜_c ⊆ ℛ_c` siempre.

## 1. Qué queda probado

**1.1 (PROBADO, lógica de tres líneas). N2 es equivalente a la meta abierta, no una reducción.**
Para `γ, c, c' > 0`: N2 ⟹ `F(G) ≥ min(n^c, n^{c'γ})` para todo `G`, o sea `F(n) ≥ n^{c₀}` con `c₀ = min(c, c'γ)`
(`F` es monótona bajo inducidos). Recíprocamente, si `F(n) ≥ n^{c₀}` para `n ≥ n₀`, entonces `𝒜_{c₀}(n) = ∅` y N2
vale **vacuamente** con cualquier `𝓔`. Entonces «N2 para algún `c > 0`» ⟺ «`F(n) ≥ n^{c₀}` para algún `c₀ > 0`»,
que la cabecera de `AGENTS.md` da como abierto. No depende de ninguna constante. Mismo fenómeno que el filtro del
injerto (`AGENTS.md`, bloque 07/10, ítem (1): enunciados puntuales bajo `F` chico «se rompen o equivalen a #82»).

**1.2 (PROBADO módulo una cita sin leer acá). N1 es FALSO para `c > 2/3`.**
Cita de memoria, **fuente no leída en esta sesión**: Krivelevich–Sudakov–Wormald, *Regular induced subgraphs of a
random graph* (RSA 2011): a.a.s. `F(G(n,½)) ≤ C·n^{2/3}`. Con eso, para `c > 2/3` casi todo grafo está en `𝒜_c`,
y casi todo grafo está en `ℛ_c` (`hom(G(n,½)) ≈ 2log₂ n`), así que el cociente de N1 tiende a **1**, no a 0.
Coherente con el Teorema A del repo (`documentos/objetivo_2026-11-13/A/INFORME.md`: `F < m^{2/3+δ}` w.h.p. en el
uniforme con spread ≤ 2).

**1.3 (PROBADO, vacuidad). N1 para `c < ½` no se puede decidir sin resolver la meta.**
Si `𝒜_c(n) = ∅` el cociente es 0 exacto y N1 vale, pero eso **es** `F(n) ≥ n^c`. Si `𝒜_c(n) ≠ ∅`, se refutó
`F(n) ≥ n^c`. En los dos casos N1 no aporta información previa a la meta. El único rango donde N1 es un enunciado
con contenido no vacuo y posiblemente cierto es `½ < c ≤ 2/3` (existencia: techo `C√n`, cabecera de `AGENTS.md`), y
ahí no sirve a la meta `n^c` con `c < ½`.

**1.4 (PROBADO, primer momento; el `c > 2/3` usa la cita de 1.2). Ninguna familia «estructurada» sirve de `𝓔`
en el rango donde `𝒜_c` contiene grafos típicos.**
Sea `m = n^{c'}` y `𝓔_m` los miembros etiquetados de `𝓔` de orden `m`. La cantidad esperada de `U`, `|U| = m`,
con `G(n,½)[U] ∈ 𝓔_m` es `C(n,m)·|𝓔_m|·2^{−C(m,2)} ≤ (en/m)^m·|𝓔_m|·2^{−C(m,2)}`. Si
`|𝓔_m| ≤ 2^{C(m,2)}·(m/(en))^m·o(1)`, a.a.s. `G(n,½)` no tiene ningún inducido de orden `m` en `𝓔` (y por
herencia hay que pedirlo para todo orden `≥ m`; la suma sobre `m' ≥ m` no cambia la conclusión si la cota vale con
un factor `2^{−m'}` extra). Como para `c > 2/3` a.a.s. `G(n,½) ∈ 𝒜_c`, N2 con ese `c` **obliga** a
`|𝓔_m| ≥ 2^{C(m,2) − ((1−c')/c')·m·log₂ m·(1+o(1))}`:
`𝓔` tiene que contener una fracción `2^{−O(m log m)}` de **todos** los grafos de orden `m`. Quedan excluidas, con
prueba, todas las familias de entropía `(1−δ)C(m,2)`: cografos, perfectos, grafos de umbral, Paley/circulantes,
Cayley, incidencia, sustituciones `Q_t[·]` con `t → ∞`, toda clase hereditaria propia (velocidad
`2^{(1−1/r+o(1))m²/2}`, Alekseev/Bollobás–Thomason, **no leído acá**). Lo que sobrevive al conteo son familias del
tipo «sucesión de grados prescrita» (los regulares de orden `m` son fracción `2^{−(½+o(1))m log₂ m}`), es decir, el
propio objeto que define `F`: «contiene un inducido en `𝓔`» degenera en «contiene un inducido casi regular», y
calcular `F` ahí es el endgame de spread acotado (abierto (Q) del repo), no una cuenta a mano.

**1.5 (PROBADO, en tres líneas). El conteo no ve la diferencia entre `hom` y `F` por la vía estándar.**
La propiedad «sin inducido regular de orden `≥ k`» es hereditaria, pero sus prohibidos incluyen `K_k` y `Ē_k`, así
que con `k` fijo es finita (`n < R(k,k)`), y la velocidad asintótica de clase hereditaria no existe. El régimen
útil es `k = n^c`, con prohibidos de `n^{2c}` pares: fuera de toda versión de contenedores con uniformidad
acotada o `O(log n)`. (Que ningún teorema de contenedores cubra uniformidad polinomial es **ABIERTO/no verificado
acá**; lo probado es que la versión de velocidad de clases hereditarias no aplica.)

**1.6 (PROBADO dado dos datos de AKS que no leí en la fuente). Versión de 1.4 para `½ < c ≤ 2/3`.**
Datos tomados del repo, no de la fuente: (i) la construcción de AKS §3.1 es un grafo aleatorio de pares
independientes con `p_i = 1/4 + i/(2n)` (`historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` §2), así que toda
probabilidad de par está en `[1/4, 3/4]`; (ii) a.a.s. ese grafo tiene `F = O(n^{1/2} log^{3/4} n)` (AKS Thm 1.4,
cabecera de `AGENTS.md`), o sea está en `𝒜_c` para todo `c > ½`. Con pares independientes y probabilidades en
`[1/4, 3/4]`, `P(G[U] = H) ≤ (3/4)^{C(m,2)}` para todo `H` de orden `m`, y el primer momento da: si
`|𝓔_m| ≤ (4/3)^{C(m,2)}·(m/(en))^m·o(1)`, a.a.s. ese grafo no tiene inducido de orden `m` en `𝓔`. Entonces N2 con
cualquier `c > ½` obliga a `log₂|𝓔_m| ≥ (log₂(4/3) − o(1))·C(m,2) ≈ 0,415·C(m,2)`. Quedan excluidas todas las
familias con `2^{o(m²)}` miembros etiquetados: cografos y grafos de umbral (`2^{O(m log m)}`), Paley, circulantes,
Cayley, incidencia de planos, toda familia «con fórmula». **No** quedan excluidos por esta cuenta los perfectos ni
los bipartitos/split generalizados (`≈ 2^{m²/4}`, 0,5 por par > 0,415): ésos caen por otra razón, `hom ≥ √m`
(1.7).

**1.7 (PROBADO, elemental). `𝓔` no puede tener `hom(H) ≥ |H|^ε` con `ε` fijo si `c'ε > 0` y el host es Ramsey.**
Si todo `H ∈ 𝓔` tiene `hom(H) ≥ |H|^ε`, N2 daría `hom(G) ≥ n^{c'ε}` para todo `G ∈ 𝒜_c`. El grafo de AKS de 1.6
tiene pares independientes con probabilidades en `[1/4,3/4]`, luego a.a.s. `hom ≤ 2log_{4/3} n + 1` (primer
momento: `C(n,k)(3/4)^{C(k,2)} → 0`), y está en `𝒜_c` para `c > ½` (dato (ii)). Entonces para `c > ½` ninguna
`𝓔` de perfectos, cografos, bipartitos, split o cualquier clase con propiedad de Erdős–Hajnal polinomial sirve.
Para `c < ½` el argumento no dice nada (no se conoce ningún miembro de `𝒜_c`).

**Lectura conjunta de 1.4, 1.6 y 1.7.** En el único rango donde `𝒜_c` se sabe no vacía (`c > ½`), una `𝓔` válida
debe tener a la vez entropía `≥ 0,415·C(m,2)` y miembros con `hom = O(log m)`: es una familia de grafos
«casi aleatorios» definida por una restricción de codimensión chica, no una familia donde `F` se calcula a mano.
Eso refuta la **forma** de N2 (familia explícita con `F` a mano) para `c > ½`, y para `c < ½` N2 es la meta (1.1).

## 2. Qué no

- **N3 (ABIERTO como enunciado, sin mecanismo).** No encontré ni construí una cota de contenedores con prohibidos
  de orden `n^c`. Además, aun teniéndola, los contenedores dan estructura a distancia de edición `o(n²)`, y `F` no
  es robusta a eso: el repo ya tiene (P) «primo `n^{1−o(1)}` robusto a `o(n²)` ediciones» y E₁
  (`documentos/caminos_nuevos_2026-12-14.md`), y el filtro de cuatro operaciones (copias, complemento, `G⊔Ḡ`,
  `G⊔(G∨G)`; `AGENTS.md` 07/10) que conserva `F` chico destruyendo todo invariante de densidad global.
- **N1 en `½ < c ≤ 2/3` (ABIERTO).** Cierto en forma cualitativa si vale la cota inferior de KSW
  (`F(G(n,½)) ≥ c·n^{2/3}` a.a.s., **no leída acá**); la tasa no la calculé. No sirve a la meta.
- **1.4 en `½ < c ≤ 2/3` (PARCIAL, con cuenta escrita en §1.6).** Vale una versión más débil, sobre el modelo de AKS.
- **No refuté N2 con `c < ½`**: sería refutar o probar `F(n) ≥ n^c` (1.1).

## 3. Ataques con los candidatos del encargo

| candidato | efecto sobre el núcleo |
|---|---|
| `G(n,½)` | mata N1 para `c > 2/3` (1.2) y fuerza `𝓔` casi-total (1.4) |
| `G ⊔ Ḡ` | `F ≤ 2F(G)`: `𝒜_c` es cerrada (con `n → 2n`); `𝓔` no puede depender de densidad (F-DENS, `AGENTS.md` 05/09) |
| `Q_t[G]` | `F` crece `≤ 2t` (`AGENTS.md` 08/10 B §11): mismo cierre; como candidatas a `𝓔`, entropía `≤ (1−δ)C(m,2)` ⟹ excluidas por 1.4 |
| Paley, circulantes primos, incidencia | como hosts tienen `F` lineal o `≥ √n`: no están en `𝒜_c`, `c < ½`; como `𝓔`: `2^{O(m log m)}` miembros ⟹ excluidas por 1.4 |
| código-ventana | no evaluado: es un host de la clase (H2) de (RAM), con `hom` logarítmico; no se le conoce `F` y no aporta a N1/N2 más que `G(n,½)` |

## 4. Entierros en el repo (leídos en esta sesión)

- **Contenedores, entierro directo:** `documentos/nota_structural_intractability_draft_v0.md` §3.2 (contenedores
  asimétricos de Morris–Samotij–Saxton: enumeran funciones con restricciones *locales* de cardinal acotado;
  «`F(G) ≥ k`» es global y existencial y no factoriza), §6.3 (método de entropía y Saxton–Thomason: «`G[S]`
  regular» acopla grados por aristas compartidas) y §8, ítems 2 y 6 (los contenedores piden `H`-libertad inducida
  para `H` fijo o descomposición submodular; la construcción de AKS «is not `H`-free for any fixed `H`»). Es una
  de las dieciséis herramientas de `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` §2. ⚠ Ese mismo §2 avisa que
  la razón general que se daba era falsa y que «la razón correcta hay que darla técnica por técnica»: para
  contenedores la doy en 1.5 (prohibidos de orden `n^c`, no acotado) y en 1.4/1.6 (entropía de `𝓔`). El entierro
  del repo es un borrador sin gate; lo uso como antecedente, no como prueba.
- `documentos/candidato3_entropia.md` (l. 60–84): misma razón, «containers maneja restricciones locales,
  regularidad es global existencial».
- `AGENTS.md`, bloque 07/10 (1), filtro del injerto: sólo sirven agregados; puntuales ⟺ #82. Cubre 1.1.
- `AGENTS.md`, bloque 05/09: F-DENS para todo `K` equivale a #82 (`F_dens_dilucion_2026-09-05.md`).
- `documentos/objetivo_2026-11-13/B/FILTRO_2.md` §4.2: cita de KSW Thm 1.1 con el enunciado que uso en 1.2
  («cota superior `2n^{2/3}`» en `G(n,½)`, y existencia para `k = o(n^{2/3})`). Es cita del repo; yo no abrí la
  fuente. El gate `review/enjambre/35_gate_regimen_F_chico.md` §2.2 usa el mismo dato con la misma salvedad.
- `review/enjambre/06_potencia_estructura_bajo_F_chico.md` (PARCIAL) y su gate 35 (REFUTADO en §1.8): el régimen
  `F < n^c` ya fue trabajado; el gate 35 encontró que la clase `{F < n^c}` no es estable por injertos de `n^c`
  vértices y que para `2/3 < c < 1` fallan los corolarios de lejanía, por el mismo `G(n,½)` de 1.2. Coincide con
  este informe y no lo contradice. No cotejé 06 línea por línea.
- **No hay «rama B» que rescatar acá:** «estabilidad/containers a `j=3`» (`documentos/R1_RAMAS_2026-08-17.md` B)
  es sobre la clase `C`-Ramsey con prohibidos de tamaño fijo, otro objeto.

## 5. Forma más débil que todavía daría `n^c`

«Existe `c > 0` tal que `𝒜_c(n) = ∅` para `n` grande» es la meta misma (1.1): no hay forma intermedia más débil
que N2 que dé `n^c`. La única versión con contenido de conteo sería: «`|𝒜_c(n)| ≤ 2^{C(n,2) − ω(n^{1+c} log n)}`
implica `𝒜_c(n) = ∅`», que es falsa como implicación general (una cota superior de cardinal nunca da vacío sin un
argumento de cierre: `𝒜_c` es cerrada por permutaciones, así que basta `|𝒜_c| < 1`, y eso es la meta).

## 6. Control chico (no prueba nada asintótico)

Exhaustivo sobre los `2^15` grafos etiquetados de 6 vértices, distribución conjunta `(hom, F)`; menos de 2 s,
un núcleo, `python3 -I`:

```python
import itertools, collections
n=6
pairs=list(itertools.combinations(range(n),2))
subs=[[v for v in range(n) if s>>v&1] for s in range(1,1<<n)]
cnt=collections.Counter()
for g in range(1<<len(pairs)):
    adj=[0]*n
    for i,(a,b) in enumerate(pairs):
        if g>>i&1: adj[a]|=1<<b; adj[b]|=1<<a
    F=hom=1
    for s,U in zip(range(1,1<<n),subs):
        k=len(U)
        if k<=F and k<=hom: continue
        ds={bin(adj[v]&s).count("1") for v in U}
        if len(ds)==1:
            F=max(F,k)
            if ds<={0,k-1}: hom=max(hom,k)
    cnt[(hom,F)]+=1
for k in sorted(cnt): print(k,cnt[k])
```

Salida: `(3,3) 3480 · (3,4) 16890 · (3,5) 1944 · (3,6) 170 · (4,4) 9940 · (5,5) 342 · (6,6) 2` (suma 32768).
Lectura, sólo ilustrativa: a `n = 6`, `|{F ≤ 3}| / |{hom ≤ 3}| = 3480/22484 ≈ 0,155`. Sirve para ver que
`𝒜 ⊊ ℛ` y que el script distingue `F` de `hom`; no dice nada del cociente de N1 con `n → ∞`.

## Primer paso que falla o falta

N3: no existe en la ruta el lema de contenedores con prohibidos de orden `n^c`; y N1, su hipótesis, es falsa para
`c > 2/3` y vacua/equivalente a la meta para `c < ½`.

## Siguiente paso concreto

Abrir KSW (Thm 1.1) y AKS (§3.1 y Thm 1.4) en la fuente para quitar las salvedades de 1.2, 1.6 y 1.7. Cotejar
con el informe 80 cuando exista: si propone una `𝓔` concreta, pasarla por los dos filtros (entropía `≥ 0,415·C(m,2)`
y `hom = O(log m)`).

ESTADO: REFUTADO — N1 es falso para `c > 2/3` (dado KSW, citado del repo) y vacuo para `c < ½`; N2 equivale a la meta `F(n) ≥ n^{c₀}`, y para `c > ½` toda `𝓔` explícita queda excluida por entropía y por `hom` (dado AKS, citado del repo); el puente de contenedores ya estaba enterrado en `nota_structural_intractability` §3.2.
