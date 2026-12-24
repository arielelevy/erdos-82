# 18 · Gate del frente 13: techo bajo `√n` y la nota N″

24/12/2026. Encargo 18 del enjambre en erdos4. Revisor: una sesión de `claude-fable-5-2`, sola, sin subagentes.
**Gate de un agente, por lectura**, más dos controles de segundos. No abrí ningún `GATE*.md`. No usé `~/howe82`
(existe; el informe 13 no depende de la prueba formal).

**Veredicto en una línea.** Los enunciados del informe 13 se sostienen con las etiquetas que el informe les pone. No
hay ninguna construcción con `F = o(√n)`: hay una barrera para una familia de modelos, condicionada a N.

| Punto | Resultado |
|---|---|
| 1. Qué afirma y con qué etiqueta | pasa (las etiquetas son las correctas; tres salvedades de redacción, §1) |
| 2. Uso de `\|Σ_u η⁰_u\| ≤ C` y si puede ser `Θ(√y)` | pasa (cuenta rehecha y control numérico, §2) |
| 3. N″ bien planteada; H, I, K sólo usan (OSC) | pasa por lectura, con el alcance de §3 |
| 4. ¿Construcción o barrera? | barrera para una familia, no construcción; el informe lo dice bien (§4) |
| 5. Controles numéricos | el Lema P queda controlado; la parte de B2 **no controla la fórmula del texto** (§5) |

---

## 1. Qué afirma el informe 13

Enunciados con cuantificadores, la etiqueta del informe y mi resultado.

| # | Enunciado | Etiqueta en 13 | Gate |
|---|---|---|---|
| U | Para toda familia de aristas independientes con `p_e ∈ [p₀,1−p₀]`, todo `k`, todo `U` con `\|U\| = k`, todo `t` y todo `δ ∈ (0,1)`: `P(G[U] t-regular) ≤ (π/(8v₀δk))^{⌊(1−δ)k⌋/2}` | PROBADO | pasa, cuenta rehecha |
| U′ | En ese modelo, para todo `ε ∈ (0,1/3]`: `P(F(G) ≥ n^{2/3+ε}) → 0` | PROBADO | pasa, cuenta rehecha |
| P | Si `U_i` induce `d_i`-regular en `G_i`, `U₁×U₂` induce regular en los productos cartesiano, tensorial, fuerte y lexicográfico; `F(G₁∗G₂) ≥ F(G₁)F(G₂)` | PROBADO | pasa |
| N″ | Existe `y₀(p₀)`: para todo `y ≥ y₀`, todo modelo de aristas independientes con `p_e ∈ [p₀,1−p₀]` y todo `B` con `\|B\| ≥ Ay^{3/2}` y (OSC) `\|p_uv − p_u'v\| ≤ ωy^{−1/2}`: `P(G[B] tiene inducido regular de orden y) ≥ 1/K'`; `A, ω, K'` dependen sólo de `p₀` | PROBADO por lectura de N | pasa por lectura; hereda el estado de N |
| B | `m` bloques disjuntos como en N″ ⟹ `P(F < y) ≤ (1−1/K')^m` | PROBADO módulo N″ | pasa |
| B1/B2 | `W` simétrico en `[0,R]^D`, Lipschitz `L` en `‖·‖_∞`, valores en `[p₀,1−p₀]`, tipos **arbitrarios**: con `y = ⌈c_B n^{2/(D+3)}⌉`, `P(F < y) ≤ exp(−n^{D/(D+3)}/(4K'A(2c_B)^{3/2}))` para `n` grande en términos de `p₀, D, LR` | PROBADO módulo N″ | pasa, álgebra rehecha |
| H | Orden heurístico con `D ≥ 2` | heurística | no es enunciado; no se gatea |
| O | Ruido sobre `H` fijo: B no lo cubre | ABIERTO | correcto: B ahí da sólo `(log n)^{2/3}` |

**Cuentas rehechas.**
- *U.* `|E e^{iθΣξ}| ≤ e^{−v₀m(1−cos θ)}`, `1−cos θ ≥ 2θ²/π²`, y `(1/2π)∫e^{−2v₀mθ²/π²}dθ = √(π/(8v₀m))`. La exposición
  por vértices da `⌊(1−δ)k⌋` factores, cada uno con `k−i ≥ δk` Bernoulli frescas. Correcto.
- *U′.* `(3/2−ε/2)(2/3+ε) = 1 + 7ε/6 − ε²/2`, y `7ε/6 − ε²/2 ≥ ε` para `ε ≤ 1/3`. Correcto.
- *P.* Los cuatro grados son `d₁+d₂`, `d₁d₂`, `(d₁+1)(d₂+1)−1` y `d₂+d₁|U₂|`. Correcto. Vale para esos cuatro
  productos; «ningún producto» en el resumen debe leerse así.
- *B2.* Cociente entre el número de cubos y el de bloques: `2A(2LR/ω)^D(2c_B)^{(D+3)/2} = 1/2` con la `c_B` del texto.
  Correcto. Las condiciones de «`n` grande» son `y ≥ y₀(p₀)` y `√y ≥ ω/(LR)`.

**Salvedades (no bajan etiquetas).**
1. La fila B1 del resumen dice `F ≥ c(p₀)√(n/(LR))` sin restricción sobre `LR`. El corolario formal pide `n` grande en
   términos de `LR`. Con `LR → 0` la fila sería falsa (contradice U′ si `LR ≤ n^{−1/3−ε}`): falla `√y ≥ ω/(LR)`. Vale con
   `LR` fijo, o con `LR ≥ ω/√y`. La lectura «`L = n^a` da `n^{(1−a)/2}`» sí sale, porque ahí las dos condiciones se cumplen.
2. «Cubre Dyson–McKay» supone aptitudes en un intervalo acotado y `p_e ∈ [p₀,1−p₀]`. El informe no releyó DM, y yo
   tampoco: `FILTRO_2.md` l. 153 sólo da `p_ij = σ(x_i+x_j)`. Queda **sin decidir** si el modelo de DM cumple eso.
3. §5 llama «primer paso que falla» al de la Prop. cor, pero la Prop. llt (Jensen, `Θ(y²)`) va antes en la prueba y
   tampoco tiene reemplazo escrito. Son dos huecos, no uno; el informe lista los dos.

## 2. La cota `|Σ_u η⁰_u| ≤ C`

**Cómo la usa N.** Leído en `v3_propuesta.tex` l. 731–763, en K §4 (l. 228–229) y en I («`Ση⁰ = O(1)`»). En los grados
intermedios, `Λ_t(η_t) ≤ Λ_{t⁰}(η⁰) + Δ̃Σ_uη⁰_u − Δ̃²`; con `|Ση⁰| ≤ C` sale `P(A_{S,t}) ≤ e^{−Δ̃²+C|Δ̃|+C}P(A_{S,t⁰})`,
sumable. El informe 13 lo cita igual. **Pasa.**

**La cuenta de N, rehecha.** Sumando las ecuaciones de grado, `2Σ_e(p_e−p̃_e) = y(μ̄−t⁰)`, de módulo `≤ y`. Valor medio:
`p_e−p̃_e = v̂_e(η_u+η_v)`. `Σ_e(η_u+η_v) = (y−1)Ση`. Si `|v̂_e−v̄| ≤ CR` y `‖η⁰‖_∞ ≤ CR`,
`(y−1)v̄|Ση⁰| ≤ y/2 + Cy²R²`, o sea `|Ση⁰| ≤ C(1+L²yw²)`. Correcto, y el único lugar donde entra «todas las `p_e` a
`2Lw`» es `|v̂_e−v̄| ≤ CR`.

**¿Puede ser `Θ(√y)` con `p_e` variables?** Sí. Linealizando, `Qη = g` con `g_u = μ_u−t⁰` y `Q = Σ_e v_e z_ez_eᵀ`, y
`Ση = aᵀg` con `a = Q^{−1}𝟙`. Como `Q𝟙 = 2D` (`D_u = Σ_v v_uv`), si `D` es constante `a = 𝟙/(2D)` y `Ση = Σg/(2D) = O(1)`.
Si las `p_e` varían `Θ(1)`, `a_u = Θ(1/y)` con variación relativa `Θ(1)`, y `Σ_u(a_u−ā)g_u` llega a
`y·(1/y)·√y = Θ(√y)` cuando `g_u = Θ(√y)` está correlacionado con `a_u`. La fórmula `Σ g_u/D_u` del informe es esa
linealización salvo un factor constante.

**Control** (dos clases de tamaños `y/3` y `2y/3`, `p_AA, p_BB, p_AB = 0,1; 0,4; 0,7`, que balancean los grados medios;
con `s = 1` se desbalancean en `1,5√y`; Newton exacto en `(η_A, η_B)`; script en §6):

| `y` | `Ση⁰`, `p_e` variables, `s=0` | `Ση⁰`, variables, `s=1` | `Ση⁰`, homogéneo `0,4`, `s=1` |
|---|---|---|---|
| 300 | −0,63 | 2,99 | −1,32 |
| 4800 | −0,63 | 30,4 | −1,60 |
| 76800 | −0,63 | 150,9 (`0,54√y`) | −1,68 |

Comprueba el mecanismo en una familia de dos clases. No prueba ningún orden.

**Dos precisiones que el informe no trae.**
- Con balance **exacto** (`g` constante, `|g| ≤ 1`) `Ση⁰ = O(1)` aunque las `p_e` varíen (columna `s=0`). El `Θ(√y)`
  necesita desbalance de orden `√y` **correlacionado** con `Q^{−1}𝟙`.
- En el ejemplo del círculo de §3.1 del informe, `D_u` es constante sobre el círculo por simetría de rotación y varía
  `O(y^{−1/2})` relativo en una capa de espesor `y^{−1/2}`. Ahí la cuenta de arriba da `Ση⁰ = O(1)`: la obstrucción 2
  de §5 probablemente **no aparece** en el propio ejemplo que el informe propone, y sí la 1 (Prop. llt). Cuenta mía,
  linealizada, sin escribir: ABIERTO.

## 3. N″

**Planteo.** Bien planteada. Verifiqué:
- (OSC) implica `|p_e−p_e'| ≤ 2Lw` para pares dentro de `B` (dos pasos, usando la simetría) y `eq:drift`
  (`|μ_u(S)−μ_v(S)| ≤ (y−2)Lw`).
- `M` entra sólo en `μ̃ = y²/(M−2y) ≤ 4c²√y/ω` y en `M ≥ 3y` (Lema `lem:hyp` de la v2). Con `M ≥ Ay^{3/2}`,
  `A = ω/(2c²)`, las dos valen para `y` grande. Los cuatro rangos de `κ` usan `μ̃` y no `n`.
- Cauchy–Schwarz pide sólo `P(A_S) > 0`; la Prop. 4.5 no interviene, como dice el informe.
- Con `L = 1`, `ω`, `c₀`, `C₂`, `c`, `K'` e `y₀` dependen sólo de `p₀`.

**Uso de los tipos en H, I y K.** Leí los originales (`H_hipotesis_4_1.md` entero; I, enunciado, pasos 1–2 y `Ση⁰`;
K, §1 enunciado, §3 inclinaciones y §4) y el apéndice de la v3 (l. 363–470 y 560–773). Los tipos entran en:

| Lugar | Qué usa |
|---|---|
| H / Prop. llt | `\|q−p_e\| ≤ 2Lw + 2/(y−1)` (`eq:qdev`) |
| K3 / primera inclinación | `\|μ_u−μ̄\| ≤ yLw` (`eq:drift`) ⟹ `R_j` |
| Lema de aristas comunes | `‖η_j‖_∞ ≤ CR_j`, es decir, lo anterior |
| K §4, `Ση⁰` | `\|v̂_e−v̄\| ≤ CR` |
| K1, K2 (`lem:xi`), K3 (`lem:tilt`) | nada: enunciados para `p_e` **arbitrarias** en `[δ,1−δ]` |
| Lemas 4.8 y 4.9 de la v2 | nada: independencia de aristas y `p_e ∈ [p₀,1−p₀]`; hipergeométrica |

Todo sale de (OSC) y de `p_e ∈ [p₀,1−p₀]`. **Pasa.**

**Alcance de este «pasa».** No leí los pasos 3–4 de la prueba de K1 (v3 l. 470–560). No hace falta para este punto:
K1 no menciona tipos en su enunciado. Sí hace falta para la corrección de N, que no es lo que se gatea acá. N″ queda
con el estado de N: gate de un agente, sin multiagente.

## 4. ¿Construcción o barrera?

**No hay construcción.** El informe no exhibe ningún grafo ni modelo con `F = o(√n)`, y lo dice («Qué no», §5, y la
línea de ESTADO). Lo que hay:
- una **barrera condicional** (B1, módulo N″): en modelos de aristas independientes con `p_e ∈ [p₀,1−p₀]` y núcleo
  Lipschitz sobre una etiqueta escalar acotada, `F ≥ c√(n/(LR))` con alta probabilidad, para toda elección de etiquetas;
- fuera de esa familia no se prueba nada en ninguna dirección: `D ≥ 2` (sólo `n^{2/(D+3)}`), ruido sobre `H` fijo,
  aristas dependientes, grafos deterministas.

La barrera es sobre modelos aleatorios, uno por vez. No dice nada de `f(n)` ni que `o(√n)` sea imposible. El techo
`O(√n)` de `f(n)` no cambia.

## 5. Controles del informe

Corrí el script pegado en §7 del informe, extraído tal cual: `python3 -I ctl.py`, 0,24 s. Salida:
`casos 240 fallas 0 control negativo (debe ser >0): 10` y nueve filas con `True`. Coincide con lo declarado.

- **Lema P:** 240 productos de grafos al azar con factores de 2 a 4 vértices, `F` por fuerza bruta. Controla la
  desigualdad en tamaños mínimos; el control negativo muerde. La prueba es la de §3.2, no esto.
- **Palomar de B2: no controla la fórmula del texto.** El script usa `c = ½(ω^D/(2A))^{2/(D+3)}`, cuenta de cubos
  `(√y/ω)^D` y cota `n^{D/(D+3)}/(2Ac^{3/2})`. El texto usa `c_B = ½((ω/(2LR))^D/(4A))^{2/(D+3)}`, cubos
  `(2LR/ω)^D y^{D/2}`, bloques `n/(2Ay^{3/2})` y cota `n^{D/(D+3)}/(4A(2c_B)^{3/2})`. Además compara contra `cota − 1`,
  y con sus constantes `bloques ≈ 1,75·cota` siempre: no puede fallar. Es una versión anterior de la cuenta. La
  fórmula del texto la verifiqué a mano (§1): es correcta. **Falla como control, sin efecto sobre el enunciado.**
- Ninguno de los dos toca N″, U ni la afirmación sobre `Ση⁰`.

## 6. Script del control de §2

```python
import math
def sig(x): return 1/(1+math.exp(-x))
def logit(p): return math.log(p/(1-p))
def run(y,p1,p2,p3,s):
    nA=y//3; nB=y-nA
    e1=s/math.sqrt(y)*y/nA          # sube mu_A en ~ s*sqrt(y)
    e2=s/math.sqrt(y)*y*nA/nB/nB    # baja mu_B para que la media no cambie
    q1,q2,q3=p1+e1,p2-e2,p3
    muA=(nA-1)*q1+nB*q3; muB=(nB-1)*q2+nA*q3
    mubar=(nA*muA+nB*muB)/y
    t0=round(mubar)
    if (t0*y)%2: t0+=1 if mubar>t0 else -1
    a=b=0.0
    for _ in range(200):  # Newton en (eta_A, eta_B)
        t1=sig(logit(q1)-2*a); t2=sig(logit(q2)-2*b); t3=sig(logit(q3)-a-b)
        fA=(nA-1)*t1+nB*t3-t0; fB=(nB-1)*t2+nA*t3-t0
        v1,v2,v3=t1*(1-t1),t2*(1-t2),t3*(1-t3)
        J=[[-2*(nA-1)*v1-nB*v3, -nB*v3],[-nA*v3, -2*(nB-1)*v2-nA*v3]]
        det=J[0][0]*J[1][1]-J[0][1]*J[1][0]
        da=(-fA*J[1][1]+fB*J[0][1])/det; db=(-fB*J[0][0]+fA*J[1][0])/det
        a+=da; b+=db
        if abs(da)+abs(db)<1e-15: break
    return muA-muB, nA*a+nB*b
for name,(p1,p2,p3) in [('variable',(0.1,0.4,0.7)),('homogeneo',(0.4,0.4,0.4))]:
    for s in (0.0,1.0):
        for y in (300,1200,4800,19200,76800):
            d,S=run(y,p1,p2,p3,s)
            print(name,s,y,'muA-muB=%.2f'%d,'sum eta0=%.3f'%S,'/sqrt(y)=%.4f'%(S/math.sqrt(y)))
```

## 7. Cierre

**Qué queda probado (por este gate, de un agente).** U, U′, P y el álgebra de B/B1/B2 se sostienen. N″ es una lectura
correcta de N: en la v3 y en H, I, K los tipos entran sólo por (OSC). El uso de `|Ση⁰| ≤ C` está bien citado y la suma
puede ser `Θ(√y)` con `p_e` variables.

**Qué no.** Que exista una construcción con `F = o(√n)`. La corrección de N en sí (no releí K1 por dentro). Que el
modelo de DM caiga dentro de B1.

**Primer paso que falla o falta.** En el informe, ninguno de los etiquetados PROBADO. Faltas: el control numérico de
B2 no corresponde a la fórmula del texto, y la fila B1 del resumen omite la condición sobre `LR`.

**Siguiente paso concreto.**
1. Corregir en 13 la fila B1 (`LR` fijo o `LR ≥ ω/√y`) y rehacer el control de B2 con la `c_B` del texto.
2. Leer en DM v3 §3 el rango de las aptitudes, para sostener o retirar «cubre Dyson–McKay».
3. Antes de recentrar en `t*` (paso 2 del informe), calcular `Q^{−1}𝟙` en la capa del círculo: si es constante a
   `O(y^{−1/2})`, el único hueco para ese núcleo es la Prop. llt.

ESTADO: PROBADO — los enunciados del informe 13 se sostienen con sus etiquetas (B, B1 y B2 siguen siendo «módulo N», con gate de un agente); no hay construcción con `F = o(√n)`, sólo una barrera para etiquetas escalares Lipschitz, y el control numérico de B2 no verifica la fórmula del texto.
