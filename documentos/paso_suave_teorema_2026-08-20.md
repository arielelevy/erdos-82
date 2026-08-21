# El paso suave, con teorema: banda + selección balanceada (Banaszczyk/LSV con masa fija)

> ⚠ **ETIQUETA ÚNICA (21/08)**: este documento contiene un **ESQUEMA**, no un teorema. El
> §2 ya lo dice; la cabecera y el §4 que hablan de «Teorema» o «Probado condicional» quedan
> corregidos por esto. El **Lema SEL** del §1 sí es *Probado módulo Banaszczyk + LSV*.

> **Qué es esto.** El ítem 1 de la cola: formalizar la Fase 1 de la retención para el caso
> suave. Dos piezas: el **Lema SEL** (selección con discrepancia vectorial y masa fija — la
> aplicación de Banaszczyk+LSV, escrita con el paso de masa explícito) y el **Teorema del
> paso suave** (caso aditivo/rank-1, que es la familia del enemigo AKS/DM). Más la medición:
> un proxy greedy del balanceo ya sube la pendiente de `2,12` a `2,46` en `aks`.
>
> Etiquetas: **Probado módulo dos teoremas clásicos citados (SEL) / Probado condicional a
> `σ_max(X) ≤ σ` para el caso aditivo / Reducción para rank-r / Medido (el proxy).**

---

## 1. Lema SEL (selección balanceada con masa fija)

> **Lema** *(enunciado corregido por el gate 20/08)*. Sea `X ∈ R^{m×m}` con
> `σ_max(X) ≤ σ` y **entradas `|X_uv| ≤ 1`** (hipótesis necesaria para el paso de masa,
> antes implícita), `B ⊆ [m]`, `ρ ∈ (0,1)`. Existe `S ⊆ B` con `||S| − ρ|B|| ≤ D` y, para
> **todo** `u ∈ [m]`, `|Σ_{v∈S} X_uv − ρ·Σ_{v∈B} X_uv| ≤ D`, donde
> **`D = C₀·max(σ, 1)·√(log m)`** — el `max(σ,1)` porque la fila de masa `1ᵀ` sube la
> norma de columna a `√(σ²+1)` (con `σ` chico el enunciado original era falso:
> `X = 0` daría `D = 0` y masa exacta imposible). En el régimen de uso (`σ ≍ √m ≫ 1`)
> el `max` es inocuo.

*Prueba (esquema con los pasos no triviales explícitos).*
(i) Las columnas de `X[·,B]` tienen `‖X_{·,v}‖₂ = ‖Xe_v‖₂ ≤ σ`.
(ii) **Banaszczyk (1998)**: vectores de norma `≤ σ` admiten signos `ε ∈ {±1}^B` con
`‖Σ ε_v X_{·,v}‖_∞ ≤ C·σ·√(log m)` (el cuerpo es el cubo de medida gaussiana ½).
(iii) **LSV (Lovász–Spencer–Vesztergombi)**: `lindisc ≤ 2·herdisc`, y `herdisc` está acotada
por (ii) porque toda restricción de columnas mantiene la norma `≤ σ` ⟹ el punto fraccionario
`z* = ρ·1_B` se redondea a `z ∈ {0,1}^B` con todas las `m` formas dentro de `2C·σ√(log m)`.
(iv) **La masa**: agregar la fila `1ᵀ` como forma extra (las columnas aumentadas tienen norma
`≤ √(σ²+1)`) ⟹ `||S| − ρ|B|| ≤ D` también; si se quiere masa EXACTA, mover `≤ D` vértices
arbitrarios cambia cada forma en `≤ max_v |X_uv|·D ≤ σ·D`... ⚠ **no**: cada vértice movido
cambia la forma `u` en `|X_uv| ≤ ‖X_{·,v}‖_∞ ≤ σ` ⟹ el costo del ajuste exacto es `≤ D·max|X_uv|`,
que con entradas `O(1)` (nuestro caso: `X` es residuo de adyacencia, entradas en `[−1,1]`)
es `≤ D`. Total `O(σ√(log m))`. ∎

⚠ No constructivo tal cual (Banaszczyk); la versión algorítmica es Lovett–Meka/Bansal (pierde
constantes, no el orden). ⚠ El paso (iv) con entradas acotadas es donde la masa fija se paga:
declarado, y es `O(D)`.

## 2. ~~Teorema~~ **ESQUEMA** (paso suave, caso aditivo) — degradado por el gate 20/08

> ⚠⚠ **La prueba de cuatro líneas NO entrega el error `O(σ√log m)`** — omite dos términos
> que bajo `σ_max(X) ≤ σ` sola son `Θ(σ√m)` (un factor `√(m/log m)` peor): (i) la
> conversión banda-en-`deg` → rango-en-`g` (la coordenada de `(X𝟙)_u` puede valer `σ√m`);
> (ii) el rango sobre `u ∈ S` de `ρ·f_u(B)` (las sumas parciales de fila de `X` sobre
> `B`), que el Lema SEL no toca. En la demo del gate ambos términos se CANCELAN — señal de
> que la contabilidad aditiva no es la correcta, pero la cancelación general no está
> probada. **Reparaciones identificadas**: (a) definir `M` como el AJUSTE ADITIVO por
> grados (mínimos cuadrados) ⟹ `X𝟙 = 0` exacto ⟹ el término (i) desaparece; (b) el
> término (ii) pide deslocalización de sumas parciales de fila — el género `R1_deloc`.
> Hasta cerrarlas: **Esquema**, no Teorema. Y ⚠ la banda con pendiente 2 para GRAPHONS
> Lipschitz ya estaba probada en `teorema_pendiente_2026-08-07.md` §3.1 (Lema 2) — esta
> nota la re-derivó sin citarla; lo nuevo de acá es el intento no-graphon vía `σ_max`,
> que es justo lo que quedó en Esquema.

> **Teorema.** Sea `A = M + X` con `M_{uv} = g(u) + g(v)` (aditivo; la familia AKS/DM),
> perfil `β`-suave (la banda central de masa `β` de `d(u)` tiene ancho `≤ β·s`), y
> `σ_max(X) ≤ σ`. Entonces para todo `ρ ∈ (0,1)` existe `S` con `|S| ≥ ρβm − O(σ√log m)` y
>
> `spread(G[S]) ≤ ρβ²·s·(1+o(1)) + O(σ·√(log m))`
>
> En particular, con `s ≥ σ·√(log m)/η`: un paso `(ρβ, ρβ²(1+O(η)))` con pendiente
> `p = log(1/ρβ²)/log(1/ρβ)`. ⚠ *(gate 20/08)*: **`p < 2` ESTRICTO para todo
> `ρ ∈ (0,1)`** (`p = (a+2b)/(a+b)` con `a,b > 0`; barrido numérico: máx `1,9998`) —
> se alcanza `2` sólo en el límite `ρ → 1`. El «(y `> 2` eligiendo `ρ`)» original era
> FALSO. Consecuencia: el proxy de §3 (`p = 2,46` en `aks`) rinde POR ENCIMA de lo que
> banda+SEL garantiza — explota algo más que este mecanismo.

*Prueba.* Banda central `B` (retención `β`, ancho estructural `βs`); dentro de `B`, Lema SEL
con las formas `f_u(S) = Σ_{v∈S}X_uv` ⟹ fluctuación `≤ D` uniforme; la parte aditiva:
`Σ_{v∈S}M_uv = |S|·g(u) + Σ_{v∈S}g(v)` — el segundo término es constante en `u` y el primero
tiene rango `|S|·range_B(g) ≤ ρβm·(βs/m·c') = ρβ²s`-escala. Componer. ∎

- **Condicional a**: `σ_max(X) ≤ σ` — el género `B_spec-defl` (Medida). Y el caso **rank-r
  general** queda como **Reducción** (banda por celda del perfil `r`-dimensional; `r = O(polylog)`
  celdas, la retención paga `1/2^{r}` en el peor caso salvo suavidad por celda — el punto fino).
- **El enemigo atómico NO pasa por acá**: va por borrado dirigido (`seleccion_cuadratica` §2),
  cuyo teorema análogo necesita la ventana de densidad (hipótesis, `ventana_Kq_alreves`).

## 3. Medido: el proxy greedy del balanceo

Greedy de discrepancia (ventana de 60 candidatos, sin Banaszczyk) sobre la banda, `m = 1024`:

```
                banda sola (ret 0,71)    banda + balance (ret 0,64)    pendiente efectiva
aks                 θ = 0,484                  θ = 0,334                2,12 → 2,46
dm12                θ = 0,495                  θ = 0,392                2,10 → 2,10
```

El ingrediente de discrepancia **compra pendiente real por encima de la banda pura** ya con
un proxy barato — el teorema formaliza por qué y hasta dónde (`O(σ√log m)`).

## 4. Qué falta para «Probado» sin condicional

(1) `σ_max(X) ≤ σ` sobre C-Ramsey = `B_spec-defl` (Medida, no Probada — el condicional
compartido de toda la línea); (2) el caso rank-r (banda por celda, el punto fino de retención);
(3) el caso atómico (ventana de densidad, pared con nombre). El caso aditivo con residuo
espectral acotado — **la familia extremal conocida** — queda Probado condicional.
