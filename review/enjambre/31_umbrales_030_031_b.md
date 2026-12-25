# Encargo 31 (lector b) · Umbrales de Part030 y Part031

24/12/2026. Autor: frente 31-b del enjambre (`claude-opus-5-6`), un agente, sin subagentes. **Sin gate.**
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura). Todo es lectura: nada de esto es un teorema.
No abrí ningún informe `2x_…` ni otro `3x_…`.

## Primero lo malo

- **Filas `> exp₄`: ninguna.**
- **Filas en `exp₄`: ninguna.**
- **Filas SIN DECIDIR: ninguna**, con la salvedad de escalas mínimas de §1.4.
- **Un punto ciego del conteo:** `grep "∀ᶠ"` no ve los umbrales escondidos en `Tiny` y `Small`, que son
  definiciones de la forma `∀ a > 0, ∀ᶠ x, 0 ≤ f x ≤ x^a` (Part028:1507 y 1616). En Part030 hay cinco lemas así, sin
  ningún `∀ᶠ` a la vista. Los agrego en §3; tampoco pasan de `exp₃`.

**Conteo:** `grep -c "∀ᶠ"` da 28 en Part030 y 0 en Part031. Coincide con lo esperado. Contando apariciones y no
líneas (`grep -o`) también son 28: no hay dos en un mismo renglón. El total del proyecto da 249.

| Altura en `n` | Filas | Cuántas |
|---|---|---|
| `exp₄` o más | — | 0 |
| `exp₃` | 66, 188, 201, 313, 404, 445, 582, 627 | 8 |
| `≤ exp₂` | 64, 65, 174, 176, 186, 199, 203, 310, 311, 402, 403, 414, 418, 423, 426, 443, 444, 624, 625 | 19 |
| no es un umbral | 626 | 1 |

22 filas están en el camino a `target`; 6 no (64, 65, 66, 310, 311, 313).

## 1. De dónde salen los parámetros

Part030 pertenece a la rama `SplitLemma` (`direct_trials`), no a `Post.parameters`. **Ningún enunciado de Part030 recibe
`ξ`, `m`, `δ`, `g`, `T`, `η`, `u` ni `d`** de la tabla del informe 16. El `ρ` de acá es el de `Rich.scales`
(`1/ρ ≍ C² log C`), **no** el `ρ = σ_f/M` de aquella tabla.

### 1.1 Cadena hasta el teorema final (leída)

`pretrial_eventually` (Part030:622) → `direct_for_types` (Part035:1700) → `direct_strong` (1952) → `trials_of_single`
(2021) → `direct_trials` (Part036:253) → `target` (Part036:262). `Flat03`:578 usa el mismo `direct_trials`.

- `polynomial_le` → `budget_eventually` → `mark_budget_eventually` → `pretrial_eventually` (línea 640): en el camino.
- `explicit_choices` → `explicit_prepared` → `pretrial_eventually` (638): en el camino.
- `probability_budget` → `pretrial_eventually` (642): en el camino.
- `prepared_eventually` (61) y `choices_eventually` (308): `grep` en todo el proyecto sólo encuentra su definición. **Sin uso.**

### 1.2 Qué valores entran (leídos)

| Parámetro | Valor en la llamada | Dónde | Altura |
|---|---|---|---|
| `A` | `4(2C+1)` | Part001:1380 ss. pasa `2C`; Part014:1148 | potencia de `C` |
| `ρ`, `σ` | `1/ρ ≍ C² log C`; el `σ` que entra es `σ/4`, con `1/σ ≍ C log C` | Part001:1288–1305; Part014:1148 | potencia de `C` |
| `C` (puntaje) | `4`, absoluto | Part035:2021 | — |
| `M`, exponente de `τ` | `M+2 = 1102`; `τ = (log L)^{−87}` o `τ = σ/2048` | `exclude` fija 1100 y 83; Part015:69–70; `Flat03`:355–356 | absolutos |
| `d_q`, `q ≤ Q` primo; `Q ≍ C log C` | `log d_q ≍ q³·log C`, por `d^{α_q/2} ≥ c(q)·A·log d` y `d^{−α_q/2} ≤ σ`, con `1/α_q ≍ q³` | Part033:513, 577; Part034:100–119; `Q`: Part035:1753–1754 | `d_q ≤ exp₁(O(C³ log⁴ C))` |
| `P := divisor = ∏_{q≤Q}(2d_q)!` | `log P ≤ Q·2d_max·log(2d_max)` | Part034:481; Part035:1775 | `P ≤ exp₂(O(C³ log⁴ C))`: **altura 2** |
| `b(L) = ⌈b₀·τ^{−2/α₂}⌉` | `2/α₂ ≈ 7,1·10⁶`, absoluto; `b₀ ≥ d_q` para todo `q` | Part033:390; Part035:1846–1849 | altura 1, por `(log L)^{O(1)}` |
| `H(L) = (4b+2s)·P·b⁵` | `s = #FixedKind Q ≤ Q` | Part029 (`length`); Part034:690 | **altura 2**, por `(log L)^{O(1)}` |
| `W(L)` | `B − log u + (2b+1)(log 2 − log ρ) + 1`; `−log u ≤ 1/τ + (log L)^{1102} + 16384(P'+1)`, `P' = rankRate` | Part029:452; Part034:156; Part035:1883–1887 | altura 1, por `(log L)^{O(1)}`; **no contiene `P`** |
| `J = ⌈4(A+1)·4096τ⁻¹·H·(W+1)⌉` | `blockCount` | Part030:379 | altura 2, por `(log L)^{O(1)}` |
| `1/ε = 10⁵·J/ρ` | `tolerance (ρ/100) J` | Part028:1758 | ídem |
| `Q_tag ≍ (H+H³)·H²(H+1)/ε³` | `tagNumber` | Part030:383; Part029:752, 789 | ídem |
| `D(L) = 2·densityCap(H,ε)^H` | `log D = log 2 + H[(H+1)(2+100/ε)+(H+1)²]` | Part035:1689; Part030:693–710 | `log D` como `J·H²`: altura 2 |

### 1.3 Por qué ninguna fila sube de `exp₃`

Toda cantidad de esta tabla es `≤ K₀·P^a·(log L)^c`, donde `K₀` tiene altura a lo sumo 1 y `a`, `c` son absolutos.
Toda condición de Part030 es de una de estas formas:

- `cantidad ≤ L^θ` o `≤ k^θ`, con `θ > 0` absoluto (`1/128`, `1/3`, `1/100`, …) y `A·L ≤ k ≤ (A+1)·L`;
- `log(cantidad) ≤ L/(4096·τ⁻¹)`, que es más débil.

Basta `L ≥ (K₀·P)^{O(1)}` más un umbral absoluto. Queda `L ≥ exp₂(O(C³ log⁴ C))`, es decir `n ≥ exp₃(O(C³ log⁴ C))`.
El argumento es menor que el `O(X)` de los cuellos.

**Lo que podía romperlo y no lo rompe.** Las pruebas arman los umbrales con `Tiny.mul`, `Tiny.add` y `Tiny.pow`, que
parten el exponente en mitades (Part028:1534–1556). Si la profundidad de ese árbol creciera con `C`, el umbral sería
`P^{2^{prof(C)}}` y habría que rehacer la cuenta. No crece:

- los `pow` usan exponentes numéricos (2, 3, 5);
- los `rpow` usan `2/α₂`, 87 y 1102;
- `s = #FixedKind Q` entra como **constante** (`Tiny.const`, Part029:492), no como cantidad de factores;
- el producto sobre `q` ya está dentro de `P`, que también es un `Tiny.const`.

Un exponente absoluto `K` se absorbe: `exp₂(y)^K = exp₂(y + log K)`.

**`exp₃` se alcanza; no es sólo una cota superior.** `Scheduled.bank_small` (Part029:636) exige
`3f ≤ k^{1/128}`. Las fórmulas de `bank`, `correction`, `tailCycles`, `tagCount` y `blocks` dan `f ≥ H⁹J⁷ ≥ P^{16}`,
porque `J ≥ H ≥ P`. Por eso el `Choices` de la línea 407 pide `(A+1)·L ≥ P^{2048}`. Con las escalas mínimas, eso es
`exp₃` en `n`.

### 1.4 Salvedades

- **Escalas mínimas.** Part035:1733, 1753 y 1846 sacan `d_q`, `d₁` y `b₀` con `.exists` de un `∀ᶠ`. El término compilado
  no acota esos valores. Las alturas valen para la elección mínima, como en `L_contraste.md`.
- **Con los recortes 02 y 03.** En `Flat03`, `τ = σ/2048` es constante. En el código original `τ` depende del `α` de
  `get_smalls`, con `1/τ` hasta altura 2 según `L_contraste.md` (no lo rehíce): `H` seguiría en altura 2 y las filas en `exp₃`.
- **Umbral absoluto enorme.** Con `τ = (log L)^{−87}`, `f` contiene `(log L)^{5,9·10¹⁰}`. La condición `3f ≤ k^{1/128}`
  pide entonces `log L ≳ 2,5·10¹⁴`, o sea `n ≥ exp₂(2,5·10¹⁴)`, aun con todas las demás constantes en 1. No cambia la
  altura en `C`, pero sí manda en `n₀` cuando `C` es chico. Es una cuenta de exponentes (script al final), no una cota probada.

## 2. Tabla de las 28 filas

El filtro corre sobre `L` cuando dice `L`; en todas las llamadas `L = log n`. «Hip.» es una hipótesis del lema: el umbral es
el que aporta quien lo llama. «Camino» es el camino a `target`. Todas las líneas son de Part030; Part031 no tiene ninguna.

| Línea | Lema | Filtro | Condición garantizada | De qué depende el umbral | Tipo | Altura en `n` y motivo | Camino |
|---|---|---|---|---|---|---|---|
| 64 | `prepared_eventually`, hip. `ht` | `L` | `0 < τ(L) ≤ σ` | `σ` y exponente 87 | hip. | `≤ exp₂`: `log L ≥ (4/σ)^{1/87}` (`tau_extension`) | no: lema sin uso |
| 65 | ídem, hip. `hm` | `L` | `ρ·H(L) ≥ 10⁴` | `ρ`, `b₀` | hip. | `≤ exp₂`: `H ≥ b₀³` cuando `τ ≤ 1`, y `b₀` se elige para esto | no |
| 66 | ídem, conclusión | `n` | existen `Choices` y `Prepared` | `P, b₀, A, ρ, σ, τ, W` | derivado: `choices` (Part029:833), 64, `Tiny.original_le`, `control_power`, `n > 0` | `exp₃`: `bank_small` pide `L ≥ P^{O(1)}` | no |
| 174 | `polynomial_le`, hip. `hr'` | `L` | `r(L) > 0` | `r = 4096/τ` | hip. | `≤ exp₂`: sale de 203 | sí |
| 176 | ídem, conclusión | `L` | `c·L^m ≤ exp(L/r(L))` | `τ`, `c`; se usa con `(m,c) = (0,16)` y `(1,A+1)` | **primitivo**, vía `tiny_cost` (Part028:2129) | `≤ exp₂`: `L ≥ (4096/τ)(log c + m·log L)`; polinomial en `1/σ` y `log A`, o absoluto si `τ = (log L)^{−87}` | sí |
| 186 | `budget_eventually`, hip. `hr'` | `L` | `r(L) > 0` | como 174 | hip. | `≤ exp₂` | sí |
| 188 | ídem, conclusión | `L` | `ReplayBudget`: `16 ≤ Z`, `k ≤ Z`, `D ≤ Z`, con `Z = exp(L/r)` | `τ, A`, y `log D` (altura 2) | derivado: 176 dos veces, `original_bounds`, `tiny_cost hd` | `exp₃`: `L ≥ (4096/τ)·log D`, con `log D ≥ P³` | sí |
| 199 | `mark_budget_eventually`, hip. `ht'` | `L` | `τ(L) > 0` | `σ`, 87 | hip. | `≤ exp₂`: viene de 624 | sí |
| 201 | ídem, conclusión | `L` | 188 con `Z = exp(τL/4096)` | como 188 | derivado: 188 y 203 | `exp₃`: igual a 188 | sí |
| 203 | ídem, paso `hr'` | `L` | `4096/τ(L) > 0` | como 199 | derivado: 199 | `≤ exp₂` | sí |
| 310 | `choices_eventually`, hip. `ht` | `L` | `τ(L) > 0` | `σ`, 87 | hip. | `≤ exp₂` | no: lema sin uso |
| 311 | ídem, hip. `hm` | `L` | `ρ·H(L) ≥ 10⁴` | como 65 | hip. | `≤ exp₂` | no |
| 313 | ídem, conclusión | `n` | `ReplayBudget` y existen `Choices` | como 66 y 188 | derivado: 201 y `choices` (Part029:833) | `exp₃` | no |
| 402 | `explicit_choices`, hip. `ht` | `L` | `τ(L) > 0` | `σ`, 87 | hip. | `≤ exp₂`: viene de 443 | sí |
| 403 | ídem, hip. `hm` | `L` | `ρ·H(L) ≥ 10⁴` | como 65 | hip. | `≤ exp₂`: viene de 444 | sí |
| 404 | ídem, conclusión | `L` | con `J, Q_tag` explícitos, existen `R, T, E, f` con `Choices` | `P, b₀, A, ρ, τ, W` | derivado: `scheduled_eventually` (Part029), 414, 418, 423, 426, `L ≥ 1` | `exp₃`, **y se alcanza**: `(A+1)L ≥ P^{2048}` (§1.3) | sí |
| 414 | ídem, paso `hz'` | `L` | `Z(L) = 4096/τ > 0` | como 402 | derivado: 402 | `≤ exp₂` | sí |
| 418 | ídem, paso `hH` | `L` | `H(L) > 0` | como 403 | derivado: 403 | `≤ exp₂` | sí |
| 423 | ídem, paso `hd` | `L` | `denominator = Z·H·(W+1) > 0` | `τ, H` y `W` | derivado: 414, 418 y `hw 1` | `≤ exp₂`: `hw 1` trae además `W ≤ L`; `W` tiene altura 1 y no contiene `P` | sí |
| 426 | ídem, paso `hj` | `L` | `J(L) > 0` | como 423 | derivado: 423 y `L ≥ 1` | `≤ exp₂` | sí |
| 443 | `explicit_prepared`, hip. `ht` | `L` | `0 < τ(L) ≤ σ` | `σ`, 87 | hip. | `≤ exp₂`: viene de 624 | sí |
| 444 | ídem, hip. `hm` | `L` | `ρ·H(L) ≥ 10⁴` | como 65 | hip. | `≤ exp₂`: viene de 625 | sí |
| 445 | ídem, conclusión | `n` | `Choices` explícitas y `Prepared` | 404, y `1/τ, 2/ρ, 1/σ ≤ k^{1/128}`, `k^{80/128} ≤ L` | derivado: 404, 443, `Tiny.original_le`, `control_power` (Part028:1653), `n > 0` | `exp₃`, por 404; lo demás es polinomial en `C`, `≤ exp₂` | sí |
| 582 | `probability_budget`, conclusión | `L` | para todo `n` con `log n = L`: los dos costos de probabilidad dejan `≥ 1/2` | `A` y `log D` | **primitivo**: `L ≥ 1/A`, `log D ≤ L`, `log 32 + 2 log k + log D ≤ k^{1/3}`, `2k^{1/3} ≤ k^{15/16}`, `2(A+1)k^{1/3} ≤ k` | `exp₃`: `A·L ≥ (log D)³`, con `log D` de altura 2; las otras son polinomiales en `A` | sí |
| 624 | `pretrial_eventually`, hip. `ht` | `L` | `0 < τ(L) ≤ σ` | `σ`, 87 | hip. | `≤ exp₂`: la da `tau_extension` (Part034:11), `log L ≥ (4/σ)^{1/87}` | sí |
| 625 | ídem, hip. `hm` | `L` | `ρ·H(L) ≥ 10⁴` | como 65 | hip. | `≤ exp₂`: la da `hsize` de `choose_types` (Part035:1897) | sí |
| 626 | ídem, hip. `hd'` | `L` | `D(L) ≥ 0` | nada | hip. | **no es un umbral**: se prueba con `Eventually.of_forall` (Part035:1694) | sí |
| 627 | ídem, conclusión | `n` | `Choices` explícitas y `Pretrial` | todo lo anterior | derivado: 445, 201, 624, 582, 626, `n > 1` | `exp₃`: máximo de 445, 201 y 582 | sí |

## 3. Umbrales de Part030 que `grep "∀ᶠ"` no cuenta

Los cinco son derivados y están en el camino. La altura es la de usarlos con un exponente absoluto.

| Línea | Lema | Qué dice | Altura en `n` |
|---|---|---|---|
| 389 | `blockCount_small` | `J(L) ≤ L^a` | `exp₃` (por `P`) |
| 395 | `tagNumber_small` | `Q_tag(L) ≤ L^a` | `exp₃` |
| 532 | `budget_logs` | `log k ≤ L^a` | `≤ exp₂` (`L` polinomial en `log A`) |
| 701 | `densityCap_tiny` | `log(2·densityCap^H) ≤ L^a` | `exp₃` |
| 185, 198, 308, 581, 622 | hipótesis `Tiny`/`Small` de los lemas de §2 | `1/τ, W ≤ L^a`; `H, log D ≤ L^a` | `≤ exp₂` las dos primeras; `exp₃` las otras |

En Part031, `Small` (línea 730) es otra definición, un `structure` sobre errores de redondeo sin filtro. No hay `atTop`,
`Eventually` ni `eventually_` en ese archivo.

## Qué queda probado

Nada sube a PROBADO: es una lectura. Dentro de eso, leí en la fuente las 28 filas con sus pruebas, las definiciones y
pruebas de Part028:1501–1745 y 1956–2137, Part029:336–880, Part033:250–640 (las que dan `α`, `lengthScale`,
`packet_scale`, `prefix_packet`), Part034:1–350 y 650–790, y Part035:1655–2040.

## Qué no

- **PARCIAL:** las alturas, por el supuesto de escalas mínimas (§1.4).
- **Tomado de otros sin rehacer:** `Q ≍ C log C` y el tamaño de `1/σ` y `1/ρ`, de `L_contraste.md`. Leí las definiciones
  (Part001:1216–1305, Part035:1753), no repetí la asintótica fina. Para la altura alcanza con que sean polinomiales en `C`.
- **No leído:** el `∀ᶠ n` interno de `eventual_fixed_bound` y de `eventual_binary_bound`. Es de Part033–034, fuera de mi rango.
- No calculé constantes ni compilé nada.

## Primer paso que falla o falta

No falla ningún paso en este rango. Falta que la tabla general cuente los umbrales escondidos en `Tiny`, `Small` y en
definiciones con un `∀ᶠ` adentro (`FixedTest`, Part035:1719, por ejemplo). Las 249 líneas no los listan por separado,
así que «ningún `∀ᶠ` supera `exp₄`» no se cierra sólo con ese conteo.

## Siguiente paso concreto

1. Comparar esta tabla con la del lector a, fila por fila. Si hay desacuerdo, lo más probable es que esté en 423, 188 o 582.
2. Buscar en todo el proyecto lemas cuya conclusión sea `Tiny` o `Small` del filtro (`grep -nE "Tiny|Small"`, Part028–035)
   y sumarlos al listado.

## Script del control de §1.4

Cuenta de exponentes, de menos de un segundo. No prueba ninguna asintótica.

```python
from math import log,log2
C=512;M=100*(C+1);eps=1/(100*M);al=-log2(1-eps)   # Part005:603-606, Part033:250
RJ=(1,2); E=(2,2); Q=(6,3)                        # grados en (H,J) de R*J, E y Q_tag
f=tuple(E[i]+Q[i]+RJ[i] for i in (0,1))           # (9,7): f ~ H^9 J^7, y J >= H
deg=87*(2/al)*6*sum(f)+f[1]*(1102+87)+4           # H ~ P*b^6; J ~ H*W/tau; (log L)^4 de R
y=1e10
for _ in range(200): y=128*deg*log(y)
print(2/al,f,deg,y)   # 7111689.38  (9, 7)  5.94e10  2.52e14
```

ESTADO: PARCIAL — 28 filas en Part030 y 0 en Part031: ninguna supera `exp₄`, 0 quedaron en `exp₄`, 8 en `exp₃`, 19 en `≤ exp₂`, 1 no es un umbral y 0 SIN DECIDIR; lectura con escalas mínimas, sin gate.
