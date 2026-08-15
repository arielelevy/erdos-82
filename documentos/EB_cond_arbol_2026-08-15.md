# (EB-cond), el árbol: la tipicidad condicional reemplaza al "oblivious" — la inducción por niveles con presupuesto χ², estructurada

**2026-08-15.** El ítem que dejó la reparación L² (`TRANS_rebanado_L2` §4: ¿las
elecciones de pivote de la recursión son oblivious?) y, de paso, el pendiente histórico
de `EB_Psi` §4 ("Plancherel conjunto en el árbol — lo único que queda"). Resolución: la
recursión **no necesita elecciones oblivious** — necesita **tipicidad condicional**
(dado `L_j` limpio, casi todas las extensiones `F` desde la celda viva preservan
limpieza), y ésta sale de los mismos instrumentos por una razón estructural: **el χ²
corre sobre el host entero; sólo el conjunto índice se restringe a la celda, y el
Frobenius con filas restringidas sólo decrece** (`‖Z_↾celda‖ ≤ ‖Z‖`). No hay
degradación de subhost. Etiquetas: **Probado condicional a la clase (Lema A.1, módulo
un momento sin-reemplazo de variables acotadas, género BK-K.1) / Esquema fuerte (la
inducción del árbol) / Verificado (PL5)**. Estado global: `estado_2026-08-09.md`.

## 1. Lema A.1 (extensión condicional) — el paso del árbol

Setting: `L` con `Q(L) ≤ m^{−1+o(1)}·2^{|L|}` (limpio, `TRANS_rebanado_L2`), celda viva
`P = P(L, π*)` con `|P| = (1±o(1))·m·2^{−|L|}·Πμ-adj` (R′(i), inductivo).

> **Lema A.1.** `E_{F ⊂ P, |F| = ℓ}[ Q(L∪F) − (parte S⊆L) ] ≤ C^ℓ·2^{|L|}·polylog/m`
> con `C = 2,2` (el `1,2` de ventana por slot). En consecuencia, para todas salvo
> `m^{−δ}` de las extensiones desde la celda: `Q(L∪F) ≤ m^{−1+δ+o(1)}·(2,2/2)^{Σℓ}·2^{|L∪F|}`
> — **`L∪F` sigue limpio**, con exceso acumulable `(1,1)^{Σℓ_j}`.

**Prueba (esqueleto, todos los pasos con instrumento).** Los términos nuevos de
`Q(L∪F)` tienen `S ∩ F ≠ ∅`: al promediar sobre `F ⊂ P`, los índices nuevos se muestrean
de `P` ⟹ el momento sin-reemplazo (BK-K.1 para variables acotadas por `1,2`) reduce a
`w̄_P(u,u′) = (1/|P|)Σ_{v∈P} z_v(u)z_v(u′)` — la entrada del **Gram con filas
restringidas a `P`**. Frobenius: `Σ_{u,u′}w̄_P² ≤ ‖Z_↾P‖²·m·polylog/|P| ≤
‖Z‖²·m·polylog/|P|` (restringir filas no sube la norma) `= O(B_spec·m²·polylog/|P|)`
⟹ cada capa nueva aporta `≤ 1,2^s·B·polylog·m/|P| /m = 1,2^s·polylog·2^{|L|}/m`
(usando `|P| ≈ m·2^{−|L|}`, el propio R′(i) inductivo). Sumar `Σ_s C(ℓ,s)1,2^s = 2,2^ℓ`
y Markov. ∎ *(Lo que queda de redacción: el momento sin-reemplazo acotado — mismo
movimiento que BK-K.1, una página.)*

**Verificado (PL5, criterio prefijado)**: gnp(1024), `|L| = 4`, 200 extensiones `|F|=2`
**desde la celda** vs uniformes: `E_F[Q]/escala = 0,95` vs `0,98` — **cociente 0,96**:
el condicionamiento a la celda no sesga el χ², constante ≈ 1 otra vez.

## 2. La inducción del árbol — **Esquema fuerte** (el "Plancherel conjunto", estructurado)

Invariante del nivel `j`: `L_j` limpio + celda viva de tamaño típico. Paso: elegir
`F_j ⊂ P_j` que cumpla **las dos** condiciones todos-salvo-tiny (ε₂ buena — EB-L², ya
probado por nivel — y limpieza-preservante — A.1): la intersección de dos conjuntos de
fracción `1 − m^{−δ}` es no vacía (de hecho es casi todo) ⟹ **no hace falta ninguna
hipótesis de obliviousness: el paso ELIGE dentro de la intersección**. La rama (el
`π*` siguiente) se toma con masa típica (R′(i) en `L_{j+1}`). Presupuestos:

- fallas: `Σ_j m^{−δ}` sobre `O(log y)` niveles ⟹ `m^{−δ+o(1)}` total — el
  cuantificador de (E2) sobrevive al árbol;
- exceso multiplicativo: `(1,1)^{Σ_j ℓ_j} = (1,1)^y = m^{0,14c}` ⟹ la conversión final
  χ²→R queda `R ≤ m^{(1,27c−1)/2+o(1)}` — **`o(1)` para `c < 0,79`**, todavía holgado
  (la cadena vive en `c ≤ 0,556`).

⟹ **(EB-cond) queda estructurado como inducción por niveles con presupuesto χ²** — el
"Plancherel conjunto en el árbol" que `EB_Psi` §4 pedía ya no es una correlación nueva
por descubrir: es A.1 + EB-L² + R′(i) encadenados. Falta la redacción fina del
encadenamiento (una nota con los tres invariantes y las constantes), no un mecanismo.

## 3. El estado de la pregunta "oblivious" — cerrada

La forma típica de R′ NO exige aleatorizar ni restringir las elecciones del algoritmo:
el paso inductivo elige `F_j` dentro de una intersección casi-plena, y la limpieza del
`L` extendido queda garantizada por A.1 **condicionalmente a la trayectoria** — la
adaptividad está pagada por la inducción, no prohibida. El requisito señalizado en
`TRANS_rebanado_L2` §4 queda **satisfecho por diseño** en (EB-Ψ); si alguna otra parte
de la cadena rebana con elecciones que no pasan por este patrón (candidato a revisar:
los movimientos de (S1)/(SMOOTH) sobre `F₀`, que promedian en vez de elegir — a
priori inmunes), se audita en la pasada siguiente del pase en limpio.

## 4. Estado propio

```
Lema A.1 (extensión condicional)     PROBADO cond. clase (módulo momento sin-reemplazo
                                     acotado, género BK-K.1 — 1 página; PL5: 0,96)
Inducción del árbol ((EB-cond))      ESQUEMA FUERTE — A.1 + EB-L² + R′(i) encadenados;
                                     presupuestos calculados; c < 0,79
Pregunta oblivious                   CERRADA — tipicidad condicional, sin hipótesis nueva
```

El estado global vive en `estado_2026-08-09.md`.
