# Revisión independiente: hipótesis (i) y Problema (P) del paper A

25/12/2026. La escribió la sesión `teorema-revision-paperA` (Claude Code, modelo Opus 5.6, `claude-opus-5-6`), sola y sin
subagentes. Es la revisión de un agente, no un gate multiagente.

## 0. Respuesta corta

1. **La hipótesis (i) es falsa**, para todo par `(ρ,θ) ∈ (0,1)²`, tenga o no pendiente mayor que 1. **El Problema (P)
   tiene respuesta negativa**, y para verlo alcanza un grafo de 8 vértices.
2. **El argumento A es correcto y alcanza solo.** El B también llega, con un detalle menor a precisar. Su primer caso es
   una prueba distinta de A, elemental y explícita. Su segundo caso es la misma idea que A.
3. **El Teorema 2.2, el Corolario 2.4 y el techo son implicaciones válidas, pero vacías.** Siguen en pie la banda de
   tipos, el resultado sobre tipos (condicional, como ya estaba), la selección balanceada, los límites de primer orden
   y el Problema (Q).
4. **Hallazgo aparte: la lectura `r* = 3/4` de los experimentos es falsa.** En los siete órdenes de la tabla (20 a 44)
   hay un grafo explícito con retención exactamente `1/2`. La búsqueda no lo encontró.
5. `paper/unificado/main.tex` repite el enunciado palabra por palabra y tiene los mismos problemas.

## 1. ¿Es falsa la hipótesis (i)?

La negación de (i) es: para cada par `(ρ,θ)` con `p > 1` hay **un** grafo de spread mayor que 1 sin paso `(ρ,θ)`. Como
`p > 1` equivale a `θ < ρ`, los pares que importan son `0 < θ < ρ < 1`.

| Pares | Testigo | Desde qué orden | De dónde sale |
|---|---|---|---|
| `ρ > ½`, `θ < ⅔` | `H_2(K_1)`: 8 vértices, spread 3 | un solo grafo, orden 8 | caso 1 de B con `n = 1` |
| `½ ≤ θ < ρ` | `H_r(K_1)`: `4r` vértices, spread `2r−1` | `r ≥ 2`, `r > (1−θ)/(2(ρ−θ))` | caso 1 de B con `n = 1` |
| todo `(ρ,θ) ∈ (0,1)²` | grafo aleatorio de grados prescritos, spread 2 | todo `m ≥ m₀(ρ)`, sin valor explícito | A |

Las dos primeras filas cubren todo `ρ > ½`. Para `θ < ρ ≤ ½` hace falta un testigo del tipo de la tercera.

**Problema (P)** (`θ = ½`, `ρ > ½`): `H_2(K_1)` lo refuta para **todos** los `ρ > ½` a la vez. Más todavía: por A, con
`θ = ½` no sirve ningún `ρ > 0`, ni siquiera por debajo de `½`.

### 1.1 El testigo de 8 vértices, comprobable a mano

`H_r(K_1)` es un camino de cuatro bloques `A–B–C–D` de `r` vértices cada uno. `A` y `D` son independientes, `B` y `C` son
cliques, y los bloques consecutivos están unidos por completo. Los grados son `r` en las puntas y `3r−1` en los centros,
así que el spread es `2r−1`.

Sea `S` un inducido con `a, b, c, d` vértices en cada bloque y spread `≤ D`:

- Si `a, b > 0`, un vértice de `B` tiene grado `a+b+c−1` y uno de `A` tiene grado `b`. Luego `a+c ≤ D+1`.
- Si `c, d > 0`, por simetría `b+d ≤ D+1`.
- Con los cuatro bloques presentes, `|S| ≤ 2D+2`.
- Si falta una punta (digamos la cuarta), `a+c ≤ D+1` y `b ≤ r`, así que `|S| ≤ r+D+1`.
- Si falta un centro (digamos el segundo), los vértices de la primera punta tienen grado 0 y los del otro centro,
  `c+d−1`. Luego `c+d ≤ D+1` y `a ≤ r`: otra vez `|S| ≤ r+D+1`.
- Con dos bloques o menos, `|S| ≤ 2r`.
- `r+D+1` es el promedio de `2r` y `2D+2`. Por lo tanto `|S| ≤ max(2r, 2D+2)`.

Para reducir a la mitad, `D = ⌊(2r−1)/2⌋ = r−1` y `|S| ≤ 2r`: **exactamente la mitad de los `4r` vértices**. La mitad se
alcanza con `B ∪ C`. Con `r = 2` son 4 de 8.

### 1.2 Argumento A: correcto

Rehíce cada paso desde la definición. No encontré ninguno que falle.

- **Uso.** Con `s = 2`, `spr(H) ≤ 2θ < 2` obliga a `spr(H) ≤ 1`, porque el spread es entero. Correcto.
- **Caso A.** Las `b_v` son independientes entre sí y de `X[S]`. Cada valor de `b` cae en a lo sumo `w+1` de las `s+1`
  ventanas, y de ahí sale `Σ_j q_j ≤ w+1`. El cociente de prefactores cumple `(m/k)^{k/2} ≤ e^{t/2}`. El exponente final
  `3T₀/2+1` es correcto. El caso `t = 0` queda incluido, y ahí la probabilidad es 0.
- **Caso B.** `C(j,⌊j/2⌋)2^{−j} ≤ 1/√(j+1)` vale para todo `j ≥ 0`. Los tres grupos de aristas se pueden exponer en ese
  orden. `m^{m/2}k^{−k/2}t^{−t/2} ≤ 2^{m/2}` es la cota de entropía. La constante `K = 2(w+1)√(2e)/κ` es la que sale, y
  con `T₀ = (2K)^{2/ρ}` queda `C·m·2^{−m}`.

Dos precisiones menores, que no afectan la conclusión:

- **El insumo está enunciado de más.** La cota inferior no puede valer para todo `k`: con `k = 1`, `e = (2)` y `B = 2` la
  probabilidad es 0. Hay que pedir `k ≥ k₀(B)`. En la prueba sólo se usa con `k ≥ ρm → ∞`.
- **`m₀` no es explícito**, porque depende de `C_B`. El argumento prueba existencia, sin tamaño.

**Insumo externo.** El original de McKay–Wormald 1990 no lo leí: no está en las carpetas de PDF que revisé.
Rehíce la deducción desde la fórmula transcripta en `vara_8b_cita_2026-08-26.md` §1: con desvíos `≤ B`, la densidad es
`½+O(1/k)`, el producto de binomiales da `(κ/√k)^k` a constante, y la corrección es `O(1)`. El mismo insumo sale de
McKay 2011 (arXiv:1002.3018), Teorema 3, p. 4, con `X = 0`: ese enunciado sí lo leí en el PDF del repo, y sus hipótesis
se cumplen acá. La p. 3 atribuye el caso `X = 0` a McKay y Wormald. Conviene citar los dos. El teorema queda **citado, no
reprobado**.

### 1.3 Argumento B

**Caso 1 (`H_r`): correcto.** Rehíce la cota para `G` arbitrario. Con `N = rn`, orden `4N` y `s = 2N − n + spr(G)`:

    max{|S| : spr ≤ D} ≤ max(2N, N+D+n, 2D+2n).

Usa que las degeneraciones de `G` y de su complemento suman a lo sumo `n−1`, y eso también lo comprobé. Al dividir por `4N`
sale `θ + (1−θ)/(2r) + θκ_G/(2r)` cuando `θ ≥ ½`. La condición `r > 1/(2(ρ−θ))` alcanza y sobra. Tres precisiones:

- La `N` de la afirmación transcripta tiene que ser el orden total `4rn`. En el informe C2, `N` es `rn`.
- «Exacto» vale en términos del entero `D`. En términos de `θ`, sólo cuando `θ·spr` es entero.
- El caso 1 cubre más de lo que dice. Con `θ < ½` y `ρ > ½` también refuta, porque ahí la cota es `½`.

**Caso 2 (`θ < ½`): la deducción es correcta, con un detalle a precisar.** Hay que elegir una secuencia de spread
**exactamente 2**. El Teorema A admite «spread ≤ 2, no constante», y con spread 1 la hipótesis (i) no dice nada.
El arreglo es inmediato: por ejemplo, grados en `{d, d+2}`.

No rehíce los lemas A3 a A7 del Teorema A; los leí y no los certifico. **No hacen falta acá.** Alcanza con
`F(G) < ρm`, que es la Afirmación A con `s = 2`, `w = 0`, y ésa sí la rehíce.

## 2. ¿Son dos pruebas independientes?

| | Insumo externo | Pares `θ < ρ` que cubre | ¿Alcanza sola? |
|---|---|---|---|
| A | McKay–Wormald 1990 (o McKay 2011 Thm 3, `X = 0`) | todos | sí, para (i) y para (P) |
| B, caso 1 | ninguno | todo `ρ > ½` | para (P) sí; para (i) no, le falta `ρ ≤ ½` |
| B, caso 2 | Teorema A del repo, que usa McKay 2011 Thm 3 | todo `θ < ½` | no, le falta `θ ≥ ½` |
| B entero | el del caso 2 | todos | sí, si se acepta el Teorema A |

- **A y B caso 1 son independientes.** Uno es probabilístico y de spread 2. El otro es determinista, con spread cercano
  a la mitad del orden.
- **A y B caso 2 son la misma idea:** grafo uniforme de grados prescritos con spread 2, primer momento y enumeración de
  McKay–Wormald. Cambian los lemas, no el mecanismo. No cuentan como dos confirmaciones.
- **En consecuencia**, la falsedad de (P) y de (i) para `ρ > ½` tiene dos pruebas independientes, una elemental. Para
  `θ < ρ ≤ ½` hay una sola idea, y depende de un teorema externo del que leí el enunciado (McKay 2011, Thm 3), no la prueba.

**Recomendación para el texto:** poner primero `H_r(K_1)`, que cabe en media página, y después A para el resto.

## 3. Qué pasa con cada resultado del paper A

Las líneas son de `paper/retencion/main.tex`.

| Lugar | Contenido | Situación |
|---|---|---|
| Def. `def:step` (174) | paso y pendiente | No depende. |
| Teor. `thm:reduction` (181) | reducción en dos fases | La implicación es válida; **queda vacía**. Reenunciar. |
| Obs. `rem:uniform` (193) | la uniformidad es esencial | El primer punto vale. Lo de (Q) débil como «el problema localizado» pierde apoyo. Reenunciar. |
| Cor. `cor:weak` (224) | localización débil | Implicación válida; **queda vacía**. |
| Teor. `thm:ceiling` (238) y tabla (257) | techo `r ≤ 2^{−1+1/(2γ)}` | Cuenta correcta; **queda vacío**: no existe ningún `r > 0` que cumpla la hipótesis. |
| Obs. sobre `γ` (267) | `γ` desconocido | No depende. |
| Problema `prob:P` (277) | paso uniforme | **Resuelto: no.** Deja de ser un problema abierto. |
| Problema `prob:Q` (284) | spread ≤ 1 | No depende y sigue abierto. Pierde la consecuencia de la línea 289. |
| Prop. `prop:firstorder` (301) | selección aleatoria y afín | No depende. Cambia el sentido: ninguna selección da el paso uniforme, no sólo las de primer orden. |
| Obs. `rem:rankband` (340) y párrafo 352 | bandas de rango | No depende. Hay que sacar las menciones a (P) como meta. |
| Teor. `thm:band` (370) | banda de tipos, pendiente 2 | No depende: es sobre una familia concreta. |
| Mecanismo atómico (412) | borrado, retención `¾` | La cuenta vale para ese host. **No es una cota general.** |
| Lema `lem:sel` (424) | selección balanceada | No depende. |
| Lemas `lem:window`, `lem:windowlower` (463, 472) | enumeración supuesta | No dependen. |
| Teor. `thm:types` (494), Obs. `rem:tight` (519) | `F ≥ m^{2/5−o(1)}` en tipos | No dependen: usan un solo paso de banda. Siguen condicionales a esos lemas. |
| §5.1 (538), Figura 1, límites (629) | retención `0,70`–`0,775` | **La lectura es falsa.** Ver §3.1. |
| §5.2 (593) | `F` baja con el spread | No depende. |
| §5.3 (611) | separación de pendiente 2 | No depende. |
| §5.4 (640) | exponente `γ` | Los datos no dependen. La última frase, que alimenta el Teor. 2.2, sí. |
| Trabajo relacionado (652) | comparación con AKS y KSSS | La comparación con AKS no depende. «El contenido de (P)» y «el ataque natural a (P)» se reescriben. |
| Discusión (686) | coordenada, protocolo, puente | Reenunciar: lo que «(P) necesita» no existe. El protocolo pide una advertencia por §3.1. |
| Problemas abiertos (712) | (P), (Q), `r* = ¾` | Sacar (P) y `r* = ¾`. El resto queda. |
| Resumen (37), aportes 1, 2 y 6 (100), 139 a 147, Tabla 1 (151) | presentación | Reescribir: hoy presentan (i) como hipótesis plausible y (P) como abierto. |

No revisé las demostraciones de lo que «no depende»: verifiqué que no usa (i), no que sea correcto.

### 3.1 Los experimentos

El criterio de la sección es `max{|S| : spr ≤ ⌊spr(G)/2⌋}/m`. Los siete órdenes son múltiplos de 4, así que en todos
existe `H_{m/4}(K_1)`, con retención exactamente `½`:

| `m` | 20 | 24 | 28 | 32 | 36 | 40 | 44 |
|---|---|---|---|---|---|---|---|
| mejor de la búsqueda | 14 | 17 | 20 | 24 | 27 | 31 | 33 |
| `H_{m/4}(K_1)` | 10 | 12 | 14 | 16 | 18 | 20 | 22 |

- **Los valores de la tabla siguen siendo cotas superiores válidas**, pero quedan lejos del mínimo.
- **Es falso «hence in particular `r* ≥ 0.70`»** (líneas 635 y 636). Además contradice la línea 557, que dice que no se
  afirma cota inferior.
- **Cae «What the data support is `r* = 3/4`»** (588 a 591), igual que su explicación por el borrado.
- **Con el testigo de A no hay constante positiva:** el ínfimo de la retención sobre todos los grafos de spread mayor
  que 1 es 0.
- **La búsqueda no tuvo control de poder:** no reencuentra un testigo explícito. Conviene decirlo si la serie se conserva.

### 3.2 `paper/unificado/`

Las líneas 270 a 387 son idénticas a las 174 a 291 del paper A (`diff` sin diferencias). Todo lo anterior se traslada.
Además:

- La misma tabla y la misma lectura `r* = ¾` están en 1549 a 1602 y en 1644 a 1657. Este texto es más prudente: dice que
  nada excluye `r* < ½`. Aun así conserva «what the data support is `r* = 3/4`».
- El marco Ramsey (654 a 664) y «Back to the coordinate» (1285 a 1290) se motivan en (P). Los resultados de esas secciones
  no usan (i) como hipótesis en lo que leí, pero hay que reescribir la motivación.
- También hay que tocar el resumen (44 a 61 y 95), 133 a 141, 163 a 170, 196 a 204, la Tabla 1, la discusión (1748 a 1756)
  y los problemas abiertos (1825).

No leí el unificado entero: leí esos tramos y busqué todas las referencias a (P), al teorema, al corolario y al techo.

## 4. Qué reenunciados sirven y cuáles no

- **No sirve subir el umbral de spread a una constante.** Por A, para cada `s ≥ 2` hay grafos de spread `s` sin paso:
  basta `w = ⌊θs⌋ < s`.
- **No sirve permitir aterrizar en spread ≤ 1** (`max(1, θ·spr)`). A con `s = 2`, `w = 1` lo refuta igual.
- **No sirve bajar la pendiente.** A refuta también los pares con `p ≤ 1`.
- **No sirve pedir sólo spread grande si `ρ > ½`.** `H_r` tiene spread de casi la mitad del orden.
- **Queda sin decidir acá:** el paso con `θ < ρ ≤ ½`, exigido sólo a grafos con `spr(G) > |G|^β`, `0 < β < 1`. La misma
  prueba de la fase 1 daría orden `≥ ρ·n^{1−(1−β)/(p−β)}`, y (ii) tendría que valer para spread `≤ m^β`, que es más
  fuerte que (Q). Es una sugerencia con la cuenta hecha a mano, no un resultado.
- **Lo que sí se puede afirmar hoy** es el resultado negativo: no hay paso de contracción uniforme en la coordenada
  spread. Es un teorema corto, y ordena lo positivo (la banda de tipos) como algo propio de una familia.

## 5. Qué hice y qué no

**Leí:** el encargo; `paper/retencion/main.tex` entero; los tramos indicados de `paper/unificado/main.tex`; el informe C2
del 11/11; `CIERRE.md` del 11/11 hasta la línea 90; `vara_8b_cita_2026-08-26.md`; el informe A del 13/11; y del PDF de
McKay 2011, partes de las páginas 2 a 5, con el Teorema 3.

**Rehíce a mano:** el argumento A completo, salvo la fórmula externa; la cota de `H_r(G)` para todo `G` y su exactitud
para `G` vacío; las pruebas del Teorema 2.2, el Corolario 2.4 y el techo; y la cuenta del mecanismo atómico.

**Control en Python** (biblioteca estándar, menos de un segundo; el script quedó fuera del repo):

- Fuerza bruta sobre todos los subconjuntos en 6 grafos `H_r(I_n)` de orden 8 a 16, para todo `D`. Coincide con la fórmula.
- Enumeración exacta de los perfiles `(a,b,c,d)` para `n = 1` en los órdenes 20 a 44. La retención es `0,5` en los siete.

**No hice:** leer el original de McKay–Wormald 1990; rehacer los lemas A3 a A7 del Teorema A; revisar las pruebas de los
resultados que no dependen de (i); buscar en la literatura si el resultado negativo ya se conoce.

**Límites de la independencia.**

- `AGENTS.md` se cargó solo. Dice que dos informes concluyeron que (i) es falsa, y menciona de dónde lo deduce uno. No
  usé esa conclusión, pero la vi antes de empezar.
- El informe C2 y `CIERRE.md` ya registran que `H_2(K_1)` tiene retención ½ en 8 vértices. Lo que agrego es la conexión
  con (P) y con la tabla de experimentos; no sé si otro informe ya la hizo.
- No abrí ninguno de los archivos vedados. Dos búsquedas de texto recorrieron carpetas de `paper/`, y ninguno está ahí.

No toqué manuscritos ni otros archivos del repo, y no hice commit ni push.

ESTADO: COMPLETO. La hipótesis (i) es falsa para todo `(ρ,θ) ∈ (0,1)²` (para `ρ ≤ ½`, dado el teorema de enumeración citado de McKay–Wormald / McKay 2011) y el Problema (P) tiene respuesta negativa con un testigo de 8 vértices; revisión de un agente, sin gate multiagente.
