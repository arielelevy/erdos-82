# Encargo 128 · B₂, E₁ y (P) cuando `F ≤ ω(n)·log n`

24/12/2026 · enjambre en `erdos4`, objetivo `17442acd` · un agente (Claude Fable 5.2), sin subagentes, **sin gate**.
Sólo papel, más un control numérico de segundos (§6). La sesión se cortó una vez por límite de uso y se retomó.

**Resumen.** Los tres corolarios se re-enuncian sin perder nada de la prueba: cada uno sale de despejar la
desigualdad cuantitativa que ya estaba escrita. Con `F ≤ ω·ln n`:

| | conclusión | deja de decir algo cuando |
|---|---|---|
| B₂ | `h ≥ N²/(2Cω·ln(eCω))`, `C = 10240` | `ω ≳ N/(2C ln N)` (`F` casi lineal); pero Turán la supera desde `ω ≈ n^{1/(4C)}` (§1) |
| E₁ | `h ≥ (n²/8)·exp(−2ω/(cδ))` | `ω ≥ cδ²·ln n` (o sea `F ≳ δ² ln² n`) |
| (P) | `p ≥ n·exp(−√(ω ln n/c₀))`; robusta: `h ≥ n²·exp(−ω/(c₀δ))` | `ω ≥ c₀·ln n` (resp. `c₀δ² ln n`) |

B₂ pierde un factor polinomial en `ω`; E₁ y (P) pierden un factor **exponencial** en `ω` y mueren en `F ≍ ln² n`.
En E₁ y (P) toda la ventana útil cae donde no se sabe si la hipótesis la cumple algún grafo (§5).

## 0. Qué leí y qué doy por bueno

**Leído en este repo:** `review/2026-12-14/caminos/RAMA_B2_refutacion.md` §3 (enunciado (1) y prueba),
`RAMA_B2_prueba.md`, `RAMA_E.md` §§2.1–2.2 y 3.2–3.4, `RAMA_P.md` (camino P de la ola 4, §2), y de
`GATE_B2_E1.md` el tramo de B₂ (constante 10240, umbral `N ≥ 2^20`) y los veredictos de las líneas 126–190.
De `GATE_P.md` sólo los títulos de sección («Correcto»).

**Doy por bueno, sin rehacerlo:** las tres desigualdades de partida, tal como están enunciadas en esas notas:
(1) de B₂, (E) de E₁ y (P). Cada una tiene gate de **un agente** del mismo modelo que la autora (cabecera de
`AGENTS.md`). No re-derivé sus pruebas; revisé sólo de dónde sale cada cuantificador que uso.

**Lean de Howe:** `~/howe82` existe. No contiene enunciados de B₂, E₁ ni (P), que son resultados en papel de este
repo: lo único que entra del Lean es `F(n)/log n → ∞`, que es lo que vuelve vacuas las versiones con `K` fijo.
(Un `grep` de «modular» dio Part020, Part021 y Part032; no los abrí, así que «no contiene» es por nombre de los
resultados y no por lectura completa.) **El cotejo línea por línea contra el Lean que pide el criterio de PROBADO
no tiene objeto acá**, y por eso el estado es PARCIAL aunque las cuentas de §§1–3 estén completas.

Notación: `φ(x) = x·ln(e/x)`, creciente en `(0,1]`, `φ(1) = 1`. Logaritmos naturales salvo indicación.

**Lema de inversión (PROBADO, dos líneas).** Si `0 < y ≤ 1`, `0 < ρ ≤ 1` y `φ(ρ) ≥ y`, entonces
`ρ ≥ y/(2·ln(e/y))`. Prueba: sea `ρ₁ = y/(2u)` con `u = ln(e/y) ≥ 1`. Entonces
`φ(ρ₁) = y·(u + ln 2 + ln u)/(2u) ≤ y`, porque `ln(2u) ≤ u` para `u ≥ 1` (`u − ln u ≥ 1 > ln 2`). Como `φ` crece,
`ρ ≥ ρ₁`. El factor 2 no se puede quitar: con `ρ₀ = y/u` da `φ(ρ₀) = y(u + ln u)/u > y`.

## 1. B₂ (caso simétrico)

**Partida (leída).** `RAMA_B2_refutacion.md` §3, con la constante del gate: para `N ≥ 2^20`,
`M ≥ ln N/(C·ρ·ln(e/ρ))`, `C = 10240` (16384 según la autora, «para `N` suficientemente grande»),
`ρ = min{1, max{ε, 1/N}}`, `ε = h/N²`, `N ≥ (n−1)/2`, y `F(R_B − v) ≥ 2M` para `B` simétrica.

**Corolario B₂-ω (PROBADO módulo (1); cuenta completa).** Sea `B` simétrica, `N ≥ 2^20`, `n ≥ 6`, y
`F(R_B − v) ≤ ω·ln n` con `ω ≥ 1/C` cualquiera (no hace falta que tienda a nada). Entonces

    ρ ≥ 1/(2Cω·ln(eCω)).

Si además `2Cω·ln(eCω) < N`, el piso `1/N` no interviene, `ρ = ε` y

    h ≥ N²/(2Cω·ln(eCω)) ≥ (n−1)²/(8Cω·ln(eCω)).

*Cuenta.* `2·ln N/(C·φ(ρ)) ≤ 2M ≤ ω ln n`. Para `n ≥ 6`, `ln N ≥ ln((n−1)/2) ≥ (ln n)/2`. Luego
`φ(ρ) ≥ 1/(Cω) =: y ≤ 1`, y el lema de inversión da `ρ ≥ 1/(2Cω·ln(eCω))`. Si esa cota supera `1/N`, entonces
`ρ ≠ 1/N`, y `ρ ∈ {ε, 1}`; en los dos casos `ε ≥` la cota (si `ρ = 1` es `ε ≥ 1`). ∎

- **Dependencia de `ω`:** `h = Ω(n²/(ω ln ω))`. Con `ω = n^{o(1)}` queda `h ≥ n^{2−o(1)}`; con `ω = n^θ`,
  `h ≳ n^{2−θ}/ln n`.
- **Hasta dónde no es trivial:** mientras `2Cω ln(eCω) < N`, o sea `ω ≲ N/(2C ln N)`, que es `F` hasta
  `≈ n/(4C)`. Pasado eso (1) sólo da `M ≳ N/C` con `ρ = 1/N` y no se despeja nada sobre `h`.
- **ABIERTO:** si la cota es del orden correcto. `RAMA_B2_refutacion.md` §3.3 ya declara abierto quitar el
  `ln(e/ρ)`; acá es el `ln(eCω)`.
- **ABIERTO:** para qué `ω` existe alguna `B` simétrica con `F(R_B − v) ≤ ω ln n`. No lo sé ni para
  `ω ln n ≍ √n`: el techo `O(√n)` es de grafos generales, no de la familia `R_B − v`.
- **Comparación con Turán (PARCIAL; tomado de `35_gate_regimen_F_chico.md` §3.5, que lo da sin gate, y de
  `CRUCE.md` hipótesis (T)).** Un independiente del grafo de soporte da `M ≥ N/(ρN+1)`, sin el `ln N`. Con
  `F ≤ ω ln n` eso da `ρ ≥ 2/(ω ln n) − 1/N`. Gana a B₂-ω cuando `4C·ln(eCω) > ln n`, o sea para
  `ω > n^{1/(4C)}/(eC)`: **B₂-ω sólo aporta sobre Turán para `ω` por debajo de una potencia muy chica de `n`**
  (`1/(4C) = 1/40960`), que es justo el régimen «poco más que log» del encargo. No rehice la cuenta de Turán.
- Alcance sin cambio: quedan fuera `B` asimétrica (B₀ refutado), TR y #82.

## 2. E₁ (lejanía modular, masa repartida)

**Partida (leída).** `RAMA_E.md` §2.1, desigualdad (E): con `W` unión de módulos de `G′`, `N = |W|`, tamaños de
módulo entre `b` y `B`, `ρ = 2h_W/N²` (ediciones **entre** módulos de `W`), y `b → ∞`, `B = o(N)`, `ρ → 0`,
vale `F(G[W]) ≥ c·ln b·ln r` con `r = ⌊min{N/(8B), ρ^{−1/2}}⌋`, `c > 0` absoluta **sin calcular**, «para `N`
suficientemente grande en la sucesión». Es un enunciado sobre sucesiones.

**Corolario E₁-ω (PROBADO módulo (E), en forma de sucesiones).** Fijar `0 < δ ≤ 1/2` y `ω(n) → ∞`. Para toda
sucesión de pares `(G, G′)` sobre `n → ∞` vértices, con `G′` partido en módulos de tamaños entre `n^δ` y
`n^{1−δ}`, `F(G) ≤ ω ln n` y

    ω(n) < cδ·(δ ln n − ln 16),

se tiene, para `n` grande en la sucesión,

    h ≥ h_cruzado ≥ (n²/8)·exp(−2ω/(cδ)).

*Cuenta.* Supongamos que falla en una subsucesión. Como `ω → ∞`, ahí `ρ ≤ ¼e^{−2ω/(cδ)} → 0`, y se aplica (E) con
`W = V`, `b ≥ n^δ`, `N/(8B) ≥ n^δ/8`. Para `x ≥ 1`, `⌊x⌋ ≥ x/2`, así que
`ln r ≥ min{δ ln n − ln 8, ½ln(1/ρ)} − ln 2`. De `cδ ln n·ln r ≤ F ≤ ω ln n` sale
`min{δ ln n − ln 16, ½ln(1/ρ) − ln 2} ≤ ω/(cδ)`. Por la hipótesis sobre `ω` el mínimo no es el primer término,
luego `ln(1/ρ) ≤ 2ω/(cδ) + ln 4`, o sea `ρ ≥ ¼e^{−2ω/(cδ)}`: contradicción. `h_cruzado = ρn²/2`. ∎

- **Dependencia de `ω`:** `h ≥ n^{2 − 2ω/(cδ ln n)}/8`. Con `ω = o(ln n)` es `n^{2−o(1)}`; con `ω = θ ln n`,
  `θ < cδ²`, es `n^{2−2θ/(cδ)}/8`, con exponente `> 2 − 2δ`.
- **Hasta dónde:** `ω < cδ² ln n` (a menos de `O(1)`), o sea `F < cδ² ln² n`. No es defecto de la cuenta: (E) es
  producto de dos logaritmos de Ramsey y su máximo posible es `cδ² ln² n`.
- La versión con `W` de tamaño `≥ αn` (RAMA_E §2.2) pasa igual, con `n²` reemplazado por `(αn)²` y `ln 16` por
  una constante que depende de `α`. No la escribí.
- **PARCIAL — umbral `n₀`.** Lo anterior da, por el argumento de subsucesiones, un `n₀(ω, δ)` **no explícito**.
  Una forma con umbrales explícitos pide (E) uniforme para `ρ ≤ ρ₀`, `b ≥ b₀` absolutos. Leyendo la prueba,
  alcanzaría con `√ρ·ln(e/(8ρ)) ≤ 1/12` y `b ≳ 8^{3,9}` para el palomar, y `√ρ ≤ 1/64` para el borrado; es una
  estimación mía hecha de una pasada, **no verificada**, y el gate usa otros parámetros (`4ρN`, `λ = 32√ρ`).
- **CORTADO — la vía cualitativa de RAMA_E §3.2 no pasa a `ω → ∞`.** Usa Bukh–Sudakov (vía NST, Teor. 2.2) para
  grafos `C`-Ramsey con `C` **fijo**, con `c = c(C, η)` sin forma explícita en lo citado. Con `hom ≤ ω ln n` y
  `ω → ∞` el grafo no es `C`-Ramsey para ningún `C` fijo. Hace falta la dependencia de `c` en `C`, que no leí en
  la fuente. Para `ω → ∞` sólo queda la vía de (E).

## 3. (P): cociente primo grande, robusto a ediciones

**Partida (leída).** `RAMA_E.md` §3.3: si todo nodo primo del árbol modular de `G′` tiene `≤ p` hijos, `p = o(n)`,
`h = |E(G) △ E(G′)| = o(n²)`, entonces `F(G) ≥ c₀·L·min{L, D}` con `L = ln(n/p)`, `D = ln(n²/h)` (`D = ∞` si
`h = 0`), `c₀ > 0` absoluta sin calcular, `n` grande en la sucesión.

**Corolario (P)-ω (PROBADO módulo (P), en forma de sucesiones).** Sea `ω(n) → ∞` y `F(G) ≤ ω ln n`.

1. (`h = 0`.) El mayor orden `p` de un cociente primo de `G` cumple, para `n` grande,

       p ≥ n·exp(−√(ω ln n/c₀)).

2. (Robusta.) Para `0 < δ < 1` fijo y `ω < c₀δ² ln n`: todo `G′` cuyos nodos primos tienen `≤ n^{1−δ}` hijos
   dista de `G`

       h ≥ n²·exp(−ω/(c₀δ)).

   En general, para `λ(n)` con `√(ω ln n/c₀) < λ ≤ ln n`: si los primos de `G′` tienen `≤ n·e^{−λ}` hijos, entonces
   `h ≥ n²·exp(−ω ln n/(c₀λ))`.

*Cuenta.* (1) Si falla en una subsucesión, ahí `p/n < exp(−√(ω ln n/c₀)) → 0`, se aplica (P) con `D = ∞` y da
`c₀L² ≤ ω ln n`: contradicción. (2) Si falla en una subsucesión, ahí `h/n² → 0` y `p ≤ n e^{−λ} = o(n)` (porque
`λ → ∞`), se aplica (P): `c₀L·min{L, D} ≤ ω ln n` con `L ≥ λ > √(ω ln n/c₀)`, así que el mínimo es `D` y
`D ≤ ω ln n/(c₀λ)`: contradicción. Con `λ = δ ln n` sale la primera forma. ∎

- **Dependencia de `ω`:** el «primo de orden `n^{1−o(1)}`» de la cabecera sigue valiendo **si y sólo si esta cota
  lo da**, o sea para `ω = o(ln n)`. Con `ω = θ ln n`, `θ < c₀`, queda `p ≥ n^{1−√(θ/c₀)}`.
- **Hasta dónde:** (1) dice algo mientras `ω < c₀ ln n` (`F < c₀ ln² n`); (2), mientras `ω < c₀δ² ln n`.
- La lectura de RAMA_E §3.4, `ln(n/p) = O_K(√ln n)`, pasa a `ln(n/p) ≤ √(ω ln n/c₀)`.
- Mismo `n₀` no explícito y misma salvedad de la vía por diversidad que en §2.
- Límite sin cambio (RAMA_E §3.2): para `G′ ≠ G` no se transfiere `F` chico al cociente.

**Camino P de la ola 4** (`RAMA_P.md` §2.4, otro objeto con el mismo nombre; **PROBADO módulo su lema**, que es
explícito para `N ≥ 16`). De `M ≥ ln b/(2048·ρ·ln(e/ρ))`, `2M ≤ F(Q) ≤ ω ln m` y `N ≥ m^γ`:

    ln b ≤ (1024·ω/γ)·ρ·ln(e/ρ)·ln N.

Como `b ≤ N/8`, restringe sólo si `φ(ρ) < γ/(1024ω)`; por el lema de inversión alcanza con
`ρ < γ/(2048·ω·ln(1024eω/γ))`. Es decir: la densidad de conflictos tiene que bajar como `1/(ω ln ω)`.

## 4. Qué queda probado / qué no

**Probado (cada uno módulo la desigualdad de partida, con gate de un agente):** el lema de inversión; B₂-ω con
constantes explícitas; E₁-ω y (P)-ω en forma de sucesiones; la variante del camino P de la ola 4.

**No probado:**
- umbrales `n₀` explícitos en E₁-ω y (P)-ω, y el valor de `c`, `c₀` (PARCIAL);
- que alguna de las tres cotas sea del orden correcto en `ω` (ABIERTO);
- que la hipótesis `F ≤ ω ln n` sea satisfacible en la ventana útil (ABIERTO, §5);
- la vía por diversidad para `ω → ∞` (CORTADO: falta `c(C, η)`).

## 5. ¿Siguen siendo vacuos?

- Por Howe et al., la hipótesis exige `ω(n) → ∞` a lo largo de cualquier sucesión de grafos que la cumpla. Si la
  lectura candidata de la cabecera valiera (**no es teorema**), haría falta `ω ≥ c·(log₇ n)^{1/5}/(log₈ n)^{6/5}`.
- La hipótesis se sabe satisfacible sólo desde `ω ln n ≥ C√n` (techo de Dyson–McKay), y sólo para grafos generales.
- **E₁-ω y (P)-ω dicen algo sólo para `ω < c·ln n`, o sea `F < c ln² n`. En toda esa ventana no se sabe si existe
  un grafo con ese `F`:** que exista es `f(n) < c ln² n`, abierto. Así que los dos corolarios dejaron de ser
  vacuos por teorema, pero **pueden serlo igual**; lo son si y sólo si `f(n) ≥ c ln² n` para `n` grande.
- B₂-ω llega hasta `F` casi lineal, así que cubre `ω ln n ≍ √n`; ahí daría `h ≳ n^{3/2}/ln n`. Falta saber si
  alguna `R_B − v` simétrica tiene `F` de ese orden.
- Coherente con el frente 06 y su gate (`35_gate_regimen_F_chico.md`, filas 2.2 y 2.3): en el régimen `F < n^c`
  los corolarios de E₁ y (P) son **falsos** para `c` grande, con testigo. Acá se ve el mismo corte desde abajo:
  las desigualdades (E) y (P) no pueden decir nada pasado `F ≍ ln² n`. No cotejé ese testigo.
- Ninguno de los tres acerca una tasa para `F(n)`: todos suponen `F` chico y concluyen sobre la estructura de `G`.

## 6. Control numérico (segundos; no prueba nada asintótico)

Verifica el lema de inversión en una grilla y `ln((n−1)/2) ≥ (ln n)/2` desde `n = 6`. Salida:
`fallas inversion: 0 phi creciente: True` y `primer n ...: 6`.

```python
import math
phi=lambda x:x*math.log(math.e/x)
bad=0
for k in range(1,4000):
    y=math.exp(-k/100.0)            # y en (e^-40,1)
    r1=y/(2*math.log(math.e/y))     # afirmado: phi(r1)<=y
    if phi(r1)>y*(1+1e-12): bad+=1
xs=[i/10000 for i in range(1,10001)]
mono=all(phi(a)<phi(b) for a,b in zip(xs,xs[1:]))
print("fallas inversion:",bad,"phi creciente:",mono)
print("primer n con ln((n-1)/2)>=ln(n)/2:",next(n for n in range(3,100) if math.log((n-1)/2)>=math.log(n)/2))
```

## 7. Primer paso que falla o falta

Para subir a PROBADO en el sentido del encargo falta algo que no existe: un enunciado en Lean de (1), (E) o (P).
Dentro del papel, lo primero que falta es **(E) con umbrales explícitos** (`ρ₀`, `b₀`, `c`): de ahí cuelgan los
`n₀` de E₁-ω y (P)-ω, y (P) hereda además las constantes del recorte del árbol (RAMA_E §3.3, paso 1).

## 8. Siguiente paso concreto

1. Reescribir (E) como desigualdad no asintótica — `∀ ρ ≤ ρ₀, b ≥ b₀` — siguiendo la versión del gate
   (`GATE_B2_E1.md` §2.2) y sacar `c`. Con eso E₁-ω y (P)-ω quedan con `n₀` explícito.
2. Leer en la fuente (NST, arXiv:1609.01705, Teor. 2.2, y Bukh–Sudakov) la dependencia de `c(C, η)` en `C`, para
   decidir si la vía por diversidad da algo con `C = ω`.
3. Gate de otro modelo sobre §§1–3 de este informe: son despejes cortos.

ESTADO: PARCIAL — los tres corolarios quedan re-enunciados con su dependencia de `ω` y su rango útil (B₂ hasta `F` casi lineal; E₁ y (P) hasta `F ≍ ln² n`), con cuenta completa módulo las desigualdades de partida (gate de un agente cada una), pero no hay nada que cotejar en el Lean, los umbrales de E₁ y (P) no son explícitos y no se sabe si la hipótesis es satisfacible en la ventana útil.
