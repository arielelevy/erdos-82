# GATE A de `iteracion_MW_2026-09-03.md` — Lema A, Teorema B, Teorema C, los `R^𝒫` y el requisito de la vara

> **Qué es esto (04/09).** Gate adversarial de la nota de la iteración host → ensemble
> (`documentos/iteracion_MW_2026-09-03.md`), leída entera, contra
> `lema_agregado_Hinf_2026-09-03.md` (§1–§3, §8), `GATE_lema_agregado_G2_2026-09-03.md`
> (forma (DIR), CS con peso `μ̄`, por qué fallaba condicionar anclas), la definición literal
> `compat_slice` de `codigo/gate_lema_agregado_g2.py`, y corridas propias del DP
> `codigo/iteracion_mw_producto.jl`.
>
> **Veredicto: 2 BLOQUEANTES + 9 GRAVES + 12 MENORES.** Los dos bloqueantes son de
> MEDICIÓN-vs-ENUNCIADO, no de mecánica: (A) el DP mide un modelo **sin `J₀`** (arranca en el
> conjunto vacío y promedia), mientras Teoremas B y C arrancan en el `J₀` REAL con un solo
> `T` — y el término `ℓ = w₀` de la suma de Teorema B es exactamente el cociente de UN estado,
> que el DP nunca calcula; medido, el peor `J₀` admisible **viola el requisito de la vara** a
> `k = 13` para `w₀` en la parte alta de la franja media, y **refuta «el tope domina en todo el
> árbol»**. (B) los nodos `d = 2..4` de la torre **suben en todos los `k` medidos y en las dos
> variantes del modelo**, sin ningún punto de aplanamiento: «si saturan en ≈ 0,81–0,82» es la
> lectura del último punto, no una extrapolación, y con la ley de convergencia que el propio
> proyecto midió (gap `~ k^{−0,7}`) cualquier extrapolación monótona pone el límite por encima
> de 0,82, sin cota superior conocida.
>
> La mecánica (identidad (DIR) con peso, doble Cauchy–Schwarz, telescopio, cierre del árbol
> bajo los tres términos, inducción) **sobrevive**, con dos correcciones de constante/hipótesis
> y una justificación auto-refutante que hay que reescribir.
>
> Corridas propias: `codigo/probe_j0_gateA.jl` (nuevo, para el bloqueante 1),
> `julia iteracion_mw_producto.jl {8,13,15} … --sinfamilia`, `--validar` a `k = 5`, y relectura
> de `codigo/resultados_funsearch/iteracion_mw/{arbol_k12,torre_k16,torre_noab_k18,torre_noab_k20,prod_k10}.log`.

---

## 0. Lo que SÍ pasa (para no re-litigarlo)

- **La identidad (DIR) con peso es correcta.** Cada `R ∈ 𝒯*_{ℓ+1}` se cuenta `|R∖J₀| = ℓ+1−w₀`
  veces ✓; el recíproco `(T, π ∈ Π*_T, x)` ↦ `T∪x` está bien ✓; `w(T,π)` está bien definida
  porque el tipo de `T∪{x}` queda determinado por `(τ(T), π)` ✓. El factor `ℓ+1−w₀` (y no
  `ℓ+1`) es el correcto: las anclas nunca se sacan.
- **La monotonía es correcta**, y es exactamente la pieza que hace que `ρ_{w₀} = E_𝒫[χ | compat]`
  sin sesgo de orden: como TODA supresión de un `x ∈ R∖J₀` preserva la admisibilidad, cada core
  compatible recibe las `(k−w₀)!` ordenaciones, uniformemente. Sin esa uniformidad la cadena de
  primer momento pesaría los cores por su número de ordenaciones admisibles y `ρ_{w₀}` no sería
  una esperanza condicional. **Conviene decirlo explícitamente en la nota: es el corazón del
  Teorema B, y está enterrado en un `>` de tres líneas.**
- **La doble Cauchy–Schwarz es correcta.** Por `T`: `Σ_{π∈Π*_T} μ̄ D w ≤ √(Σ_{Π*}μ̄ w²)·√(Σ_{Π*}μ̄D²)
  ≤ √(b_{w̄}(T))·√(e_T)` — el segundo factor usa `Σ_{Π*} ≤ Σ_{todo π} = e_T` (Parseval exacto) ✓,
  el primero usa `|w| ≤ w̄` ✓. En `T`: `Σ_T √(b_T e_T) ≤ √(ē)Σ_T√(b_T) ≤ √(ē)·√(F(1)F(b))` ✓
  (CS estándar). Es la forma (DIR) que G2 pidió: peso `μ̄` a la primera potencia, sin `γ^s`,
  sin clases, sin cláusula de `L` niveles ✓.
- **Consistencia con G2 en el tope**: con `w = 1_compat`, `ℓ = k−1`, `a = b = μ(Π*_T)` ⟹ error
  `= √(ē F(1)F(μ))/F(μ) = √(ē/⟨μ⟩)` ✓, idéntico al lema de un nivel.
- **El álgebra de `x_w`** `√(ē_ℓ R_w) ≤ √(4/ε)·2^{x_w}·m^{−½+η}` con `2^{x_w} = m^{x_w c/k}` ✓
  (usa `log₂m = k/c`), y el requisito **`max_ℓ x_ℓ/k ≤ (½−η)/c − 0,0871`** es exactamente la
  condición de `lema_masa_admisible` §4 (`((1−(1+κ)c)/(2c)) − η/c > 0,087075`), verificado
  algebraicamente ✓. Los valores T1/T2 (`0,846 − 1,867η`, `0,870 − 1,914η`) y
  `η ≤ 0,5 − 0,8796c` = `0,0405` (T2) / `0,0289` (T1) **son aritméticamente correctos** ✓.
- **`r` está bien leído.** En `vara_teorema_ensemble` §1 la tasa es por `k−w` y en
  `PARA_CERRAR_RAM` §74 la vara es `ε^{k−w}` con `ε ≤ 0,94143`. Como `r = k−w ≤ k` y el objetivo
  **decrece** con `r`, tomar `r = k` es el peor caso ⟹ el requisito de §4 es CONSERVADOR ✓.
  (Ver GRAVE-7 y BLOQUEANTE-1 para el precio de esa conservación.)
- **La condición de paridad de rebanada** `q(k−3)+k−1` par es correcta: `2e(F) = q(k−3)+k−1+2(p_a+p_b)` ✓.
- **`--validar` a `k = 5` corre y da 0 fallas** ✓ (pero ver GRAVE-6: valida una sola cantidad).
- **El árbol ES cerrado bajo los tres términos del paso** (`a_w`, `1_{𝒯*_ℓ}`, `b_w`) ✓, y el
  conteo del error NO necesita un factor por número de nodos: `ε_ℓ` se define como el máximo
  sobre nodos del nivel y la recursión `ε_{ℓ+1} ≤ ε_ℓ + (1+ε_ℓ)max_w u_w` cierra ✓.
- **El signo `η_F` es constante sobre la rebanada de la nota** (necesario para que `par_host`
  sea la suma firmada de la vara): `vara_1r_eta` §1 lo hace función sólo de `(Δ, p_a)`, y
  `Δ = α−β = p_b−p_a` es función de `(q,p_a,p_b)` ✓. La nota no lo verifica; hay que citarlo.

---

## BLOQUEANTE 1 — el DP mide el modelo **sin `J₀`**; el término `ℓ = w₀` de Teorema B es un cociente de UN estado, nunca calculado, y el peor `J₀` viola el requisito

**Cita.** §1: «Se arranca en el `J₀` **REAL** del host (nivel `w₀`, un solo `T`)».
§3: «`ρ_{w₀} = χ_{w₀}(J₀)/M_{w₀}(J₀) = par^𝒫` (**un solo `T`**)».
Teorema B: `|par_host − par^𝒫| ≤ 2·Σ_{ℓ=w₀}^{k−1} √(ē_ℓ·R_ℓ^host)`, `R_ℓ^host := F_ℓ(1)F_ℓ(M2_ℓ)/F_ℓ(M_ℓ)²`.
§4: «Que los cocientes del **modelo producto puro** `R_w^𝒫` — cantidades de `G(k,½)` condicionado
a ventanas de grados, **sin `m`, sin host** — cumplan `x_w/k < (½−η)/c` uniformemente en el árbol».

**El hueco.** En `ℓ = w₀` hay **un solo `T = J₀`**, luego
```
   R_{w₀}^host  =  1 · M2_{w₀}(J₀) / M_{w₀}(J₀)²        (cociente de UN estado, no un promedio)
```
y para `ℓ > w₀` los promedios `⟨·⟩_ℓ` son sobre la distribución de estados **condicionada al
tipo de `J₀`**, no sobre la incondicional. Pero `codigo/iteracion_mw_producto.jl` arranca en
```
   P[1] = Dict(clave(c0, alpha, beta, B) => 1.0)     # c0 = zeros(k+2)  ⟹  T = ∅, nivel ℓ = 0
```
y todo `R_ℓ` que reporta es `⟨M2⟩_{P_ℓ}/⟨M⟩_{P_ℓ}²` con `P_ℓ` **incondicional**. **No hay
parámetro `J₀` en el instrumento.** Consecuencias:

1. Los niveles `ℓ < w₀` que §5.2 tabula **no existen** en la inducción (que empieza en `w₀`).
2. Los niveles `ℓ ≥ w₀` usan la distribución equivocada.
3. El término `ℓ = w₀`, que es el ÚNICO donde `R^host` es exactamente un cociente puntual, no
   está medido en ningún lado.
4. El teorema debe valer **en la peor celda** del host (§4: «en la peor celda»), o sea **peor
   caso sobre tipos de `J₀`**, no en promedio.

**Medición (`codigo/probe_j0_gateA.jl`).** Por nivel `ℓ`, el `x/k` del **peor estado admisible**
(= el peor `J₀` de tamaño `w₀ = ℓ`) contra el agregado que el DP reporta:

| `k` | `ℓ = w₀` | `x_agg/k` (lo que reporta §5) | `x_p90/k` | **`x_max/k` (peor `J₀`)** | requisito conservador `0,870` (η=0) | requisito fino `0,957 − 0,0871(1−w₀/k)` |
|---|---|---|---|---|---|---|
| 13 | 8 | 0,5562 | 0,5563 | 0,7692 | ✓ | ✓ |
| 13 | 9 | 0,6427 | 0,6537 | 0,8462 | ✓ | ✓ |
| 13 | **10** | 0,7245 | 0,7612 | **0,9231** | ✘ | ✓ sólo si `η ≤ 0,0073` |
| 13 | **11** | 0,8048 | 0,8891 | **1,0000** | ✘ | **✘ para todo `η ≥ 0`** (tope 0,9437) |
| 12 | 11 | 0,9544 | 1,0833 | 1,0833 | ✘ | ✘ |
| 8 | 6 | 0,8113 | 0,9375 | 1,0000 | ✘ | ✘ |

(`p90` es el percentil 90 pesado por `P_ℓ`: a `k=13, ℓ=11` ya el 10 % de los `J₀` está en
`≥ 0,889 > 0,870`, o sea **no es una rareza de medida cero**.)

**Y refuta una conclusión estelar.** §5.2: «**El tope domina en todo el árbol**: `x/k` decrece
monótono con la profundidad». Con el arranque en `J₀` real, el término `ℓ = w₀` a `k = 13`,
`w₀ = 11` vale `x/k = 1,000` contra el tope `0,938` ⟹ **el peor nodo NO es el tope**, es la base
de la inducción. Y la franja media de T-ens es `εk ≤ w ≤ (1−ε)k`: con `ε = 0,1`, `w₀ = 11` a
`k = 13` está **adentro** de la franja (no es «`w` chico regalable»).

**Alcance leal.** El requisito de §4 es SUFICIENTE, no necesario: fallar lo estipulado significa
que la prueba no cubre esas celdas, no que la vara sea falsa ahí. Y `ē_{w₀} ≤ (4/ε)2^{w₀+2}m^{−1+2η}`
es la cota peor-caso; un host real puede tener `e(S_{J₀})` menor. Pero tal como está, **el
Teorema C + §5 no entregan la vara para esas celdas**, y la nota no lo dice.

**Arreglo propuesto.**
1. Parametrizar el DP por el **estado inicial** `s(J₀)` (es una línea: `P[1]` en `ℓ = w₀` con el
   `c`, `da`, `db` de `J₀`) y reportar `max_{s adm nivel w₀}` y no sólo el agregado, para cada
   `w₀` de la franja media.
2. Cambiar el requisito de §4 por su forma **dependiente de `w₀`**
   `x_ℓ/k ≤ (½−η)/c − 0,0871·(1 − w₀/k)`, que es la que corresponde a `r = k − w₀` (y es
   más floja donde hace falta).
3. Si el peor `J₀` no cierra, el término `ℓ = w₀` hay que tratarlo aparte: es UN estado, y
   `√(ē_{w₀}R_{w₀}) = √(ē_{w₀}M2(J₀))/M(J₀)` admite una cota directa por `M(J₀) ≥ …` que no pasa
   por el promedio (o bien arrancar la inducción en `ℓ = w₀ + Θ(1)` con un empalme).
4. Y **borrar de §4 el «sin host»**: `R^𝒫_w` depende del host por (a) la rebanada `(q,p_a,p_b)`,
   (b) el tipo de `J₀`, (c) `p̄ ∈ [½, 0,544]`. Sólo (c) está declarado.

---

## BLOQUEANTE 2 — la torre `d = 2..4` **sube en todos los `k` medidos, sin plateau**: «si saturan en ≈ 0,81–0,82» es lectura del último punto, no extrapolación

**Cita.** Encabezado, punto 3: «la torre de cuadrados iterados **no explota** (los cuartos
momentos y siguientes quedan por debajo)». §5.2: «**La torre no explota.** `log₂R_d` de los
cuadrados iterados sube apenas de `d = 1` a `d = 3` (`7,9 → 8,9`) y después baja». Y luego:
«los nodos `d = 2..4` de la torre suben (`0,75 → 0,81`) … **Si saturan en `≈ 0,81–0,82`**,
asintóticamente el peor nodo del árbol NO es el tope sino la torre a `d ≈ 2–4`, con cierre
del `o(1)` en **`c < 0,5/0,82 ≈ 0,61`**».

**Los datos, incluyendo los que la nota no puso** (`x_d/k` de la torre; `ab=true` = el modelo
real, `ab=false` = `--noab`):

| `k` | modelo | tope `d=0` | `d=1` | **`d=2`** | **`d=3`** | `d=4` | `log₂⟨μ⟩/k` |
|---|---|---|---|---|---|---|---|
| 10 | ab | 0,964 | 0,798 | 0,753 | 0,685 | 0,598 | −0,843 |
| 12 | ab | 0,9426 | 0,8040 | 0,7846 | 0,7518 | 0,6884 | — |
| 13 | ab | 0,9378 | 0,8048 | 0,7932 | 0,7630 | 0,6995 | −0,799 |
| 15 | ab | 0,9203 | 0,8052 | **0,8115** | 0,7986 | 0,7533 | −0,774 |
| **16** | **ab** | **0,9099** | 0,8050 | **0,8203** | **0,8182** | 0,7847 | −0,757 |
| 18 | noab | 0,8408 | 0,7693 | 0,7941 | 0,7893 | 0,7548 | −0,626 |
| 20 | noab | 0,8359 | 0,7723 | 0,8086 | 0,8089 | 0,7902 | −0,622 |

(`torre_k16.log`, `gateA_k15_ab.log` (esta corrida), `arbol_k12.log`, `torre_noab_k{18,20}.log`.)

**Tres cosas.**

1. **En el modelo con anclas la serie `d = 2` es `0,753 → 0,785 → 0,793 → 0,8115 → 0,8203` y
   NO aplana en ningún punto**; `d = 3` va `0,685 → 0,752 → 0,763 → 0,799 → 0,8182` y sube
   MÁS RÁPIDO. El «0,81–0,82» del texto es simplemente el último valor de la serie `noab` a
   `k = 20`. **No hay un solo `k` donde la derivada se anule.**
2. **Cualquier extrapolación monótona pone el límite por ENCIMA de 0,82.** El propio proyecto
   midió la ley de convergencia de estas cantidades (`lema_masa_admisible` §4: `−log₂ratio/k =
   0,675, 0,642, 0,620, 0,605` a `k = 20,40,80,160` hacia `0,584962`, o sea gap `~ C·k^{−0,7}`).
   Ajustando `x_2(k) = a − C k^{−0,7}` con los dos puntos `ab` extremos (`k = 13`: 0,7932;
   `k = 16`: 0,8203) sale **`a ≈ 0,993`**; con `k = 12` y `k = 16`, `a ≈ 0,980`. Con la serie
   `noab` (`k = 18, 20`) sale `a ≈ 0,998`. Los tres ajustes dan una asíntota **cerca de 1, no de
   0,82** — y ese es justamente el valor donde el cierre `o(1)` MUERE (`c < 0,5/0,99 = 0,505`,
   con `η = 0` ya **por debajo de T2** `0,5224`, y con `η = 0,04` `c < 0,46/0,99 = 0,465` ⟹
   **T1 y T2 AFUERA**).
   ⚠ No estoy afirmando que el límite sea 0,96: estoy afirmando que **los datos no distinguen
   0,82 de 0,96**, y la nota eligió el extremo favorable sin criterio prefijado.
3. **Es EL número del que cuelga el Teorema C**, no un adorno: Teorema C pide la condición
   `para todo `w ∈ 𝒲``, y la torre es parte de `𝒲`. §6.1 lo reconoce («es EL número que el lema
   asintótico de §6.1 tiene que fijar») pero el encabezado y §5.3 ya lo dan por bueno
   («la torre de cuadrados iterados no explota», «torre dominada por el tope»).

**Arreglo propuesto.** (a) Bajar la etiqueta: de «Medido exacto: la torre no explota» a
«**Medido: la torre sube monótonamente en todo el rango accesible; su límite NO está
determinado por los datos**». (b) Fijar un criterio prefijado (p.ej. ajuste `a − Ck^{−0,7}`
sobre ≥ 4 `k` en el modelo CON anclas) y correr `k = 18, 20, 22` con `ab=true`, no con `--noab`.
(c) Buscar una cota superior estructural para `R_w` de la torre (el mecanismo que la nota
describe — «el peso se vuelve casi indicador, `b ≈ a`, `R ≈ 1/⟨a⟩`» — sugiere `R_w ≤ 1/ν_w`
con `ν_w` la masa del soporte efectivo; eso convertiría el bullet en un lema, y ya hay una
línea `LEMA D (R_w ≤ 2/ν{w ≥ max/2})` en el instrumento que da `x_D/k = 1,29` a `k = 15`, o sea
**demasiado floja**: hoy no hay cota superior utilizable).

---

## GRAVE 1 — Teorema B: la constante es **4**, no 2

**Cita.** «`ρ_{ℓ+1} = [F_ℓ(χ_ℓ) ± E] / [F_ℓ(M_ℓ) ± E] = ρ_ℓ ± 2√(ē_ℓ R_ℓ^host)` (usando
`|F_ℓ(χ_ℓ)| ≤ F_ℓ(M_ℓ)` y `√(ēR) ≤ ½`)».

**Derivación.** Con `A := F_ℓ(χ_ℓ)`, `B := F_ℓ(M_ℓ)`, `|e₁|,|e₂| ≤ E`, `u := E/B = √(ēR^host)`:
```
   (A+e₁)/(B+e₂) − A/B  =  (e₁ − ρ_ℓ e₂)/(B + e₂) ,    |e₁ − ρ_ℓ e₂| ≤ 2E ,   |B+e₂| ≥ B(1−u)
   ⟹  |Δ|  ≤  2u/(1−u) .
```
`2u/(1−u) ≤ 2u` **es falso para todo `u > 0`**. Con la hipótesis `u ≤ ½` que la nota misma
escribe, lo que sale es `|Δ| ≤ 4u`. Para conservar el 3 hay que pedir `u ≤ 1/3`.

**Arreglo.** Teorema B: `≤ 4·Σ_ℓ √(ē_ℓ R_ℓ^host)` con `u ≤ ½`; y el `3 Σ` de Teorema C pasa a
`5 Σ` (o se pide `u ≤ 1/3` y quedan 3 y 4). No cambia ningún exponente (`log₂(5/3) = 0,74` bits,
`o(k)`), **pero está adentro de un enunciado etiquetado PROBADO**.

## GRAVE 2 — «Para todo host (**sin hipótesis**)» es falso

**Cita.** Teorema B: «Para todo host (sin hipótesis)». Y en la prueba: «(usando … y `√(ēR) ≤ ½`)».

`√(ē_ℓ R_ℓ^host) ≤ ½` **es** una hipótesis (equivale a `F_ℓ(M_ℓ) ≥ 2√(ē F_ℓ(1)F_ℓ(M2_ℓ))`), y
sin ella el denominador puede anularse y la cota es falsa, no floja. Además `ē_ℓ` sólo se acota
bajo (H∞), y `par^𝒫` está definido con las densidades `p_i` del host. **Arreglo:** enunciar
«para todo host tal que `max_ℓ √(ē_ℓ R_ℓ^host) ≤ ½`», y decir que bajo Teorema C esa condición
se sigue de la hipótesis del árbol.

## GRAVE 3 — la justificación de «(H∞) sobre `Ω∖T`» es **auto-refutante**

**Cita.** §2: «(H∞) sobre `Ω∖T` sale de Paso 1 de la nota del lema con `η` mayor en `o(1)`:
borrar `ℓ` filas mueve cada sesgo en `≤ k·2,1^{s}/m = m^{1,07c−1} ≪ m^{−1/2}`».

`m^{1,07c−1}` con `c = 0,52` es `m^{−0,4436}`, y **`m^{−0,4436} ≫ m^{−0,5}`**, no `≪`. Tal como
está escrito el argumento **prueba lo contrario de lo que quiere**: el corrimiento sería MAYOR
que la cota de sesgo que (H∞) postula (`m^{−1/2+η}` con `η < 0,04`, o sea `m^{−0,46}`).

**El arreglo existe y es limpio.** El objeto es `|bias̃^U_J − bias̃^V_J| ≤ |bias^V|·O(R/m) +
R·max_u|Π_{i∈J}x̃_{ui}|/(m−R)` con `R = |T∪{a,b}| ≤ k+2`. Y `|x̃_{ui}| ≤ γ := max_i√(max(p_i/q_i,q_i/p_i)) ≤ 1,36`
(`lema_agregado_Hinf` §2), luego `|Π_{i∈J}x̃| ≤ γ^{|J|} ≤ γ^{s} = m^{c log₂1,36} = m^{0,231}` y el
corrimiento es `k·m^{0,231}/m = m^{−0,769+o(1)} ≪ m^{−1/2}` ✓, **con margen de 0,27 en el
exponente**. El `2,1` de la nota es `γ²` (o `1+γ` mal recordado) y no corresponde: `γ²` acota
`x̃²`, no `x̃`. Falta además la línea del re-centrado (`p_i^U` vs `p_i`), que G1 del gate anterior
ya declaró de 2º orden.

## GRAVE 4 — §5.2 mezcla **dos modelos distintos** en una sola tabla y saca la tendencia de la mezcla

**Cita.** La tabla de §5.2 lista `k = 10, 12, 13, 15` y luego «`20 (--noab)`», y concluye:
«El tope baja hacia `0,7925`; los nodos `d = 2..4` de la torre suben … y **a `k = 20` ya casi
lo alcanzan (`0,809` vs `0,836`)**».

`--noab` es el modelo **sin las anclas `a, b`** (`D_u = deg_F(u)`, `#low = q+1`, sin bits
`(π_a,π_b)`): es otro problema combinatorio. Medido:

| | `k=15` ab | `k=16` ab | `k=18` noab | `k=20` noab |
|---|---|---|---|---|
| `log₂⟨μ⟩/k` | −0,774 | −0,757 | −0,626 | −0,622 |
| tope `x/k` | 0,9203 | 0,9099 | 0,8408 | 0,8359 |

El modelo `noab` está **mucho más cerca del asintótico** (`−0,585`) a `k` chico. Presentar
`0,836 (k=20, noab)` como la continuación de la serie `0,964 / 0,943 / 0,930 / 0,915` (todas
`ab`) y leer de ahí «el tope baja hacia 0,7925» es una extrapolación cruzada de modelos: con
anclas, el valor `0,836` no se alcanza hasta `k ≈ 40+`. **Arreglo:** dos tablas separadas, y
todas las conclusiones sobre la tendencia leídas SÓLO de la serie `ab`.

## GRAVE 5 — «`p = 0,544` como control» no lo produce el instrumento

**Cita.** §1: «Para el DP de §5 se toma `p ≡ ½` (**y `p = 0,544` como control**)». §5.1: «Con
`p = 0,544`: `κ = 0,5906` (ídem)».

`codigo/iteracion_mw_producto.jl` tiene **`p ≡ ½` hardcodeado**: `base_w = 1.0/2.0^nbits_edges`
y `w*base_w*0.25` para los dos bits de anclas. No hay parámetro de densidad, ni `--p`, ni
`0.544` en el archivo (verificado por `grep`). El `κ(0,544) = 0,5906` sale de la fórmula cerrada
`κ(p) = log₂(3/(4√(pq)))` del documento hermano, **no del DP**. En una sección titulada «Medido
exacto (DP)» eso es una etiqueta inflada. **Arreglo:** o se agrega el parámetro (es cambiar
`base_w` y `0.25` por `Π p_i^{(π_i)}` en `transiciones`, y entonces `binomial(cd,jj)` deja de
alcanzar: hay que separar por clase de densidad), o se declara «`p = ½` únicamente; el caso
`p = 0,544` sale de la fórmula del hermano».

## GRAVE 6 — la validación exhaustiva cubre **una sola cantidad**, y no las que §5 reporta

**Cita.** Encabezado: «**Medido exacto, DP validado exhaustivo a `k = 5`, `0/19`**». §5:
«`k = 5` exhaustivo (`2^{20}` configuraciones), 19 rebanadas … **0 fallas**».

Corrido: **21 rebanadas**, 0 fallas (no 19). Y lo que compara es
`#cores compatibles == P(compat)·2^{20}` por rebanada — o sea **un escalar por rebanada, el
producto total del forward+backward**. NO se valida contra fuerza bruta ninguna de las
cantidades que §5 reporta: `A_ℓ` (masa admisible por nivel), `⟨M⟩_ℓ`, `⟨M2⟩_ℓ`, `R_ℓ`, la torre,
ni el árbol. En particular no se valida que `P_ℓ(s)` (que el kernel **poda**: `j[0]=0`,
`j[L−1]=c[L−1]`, `dd ≤ Lp−1 || return`) sea la distribución correcta de estados admisibles.
(Analíticamente la poda es correcta — sólo elimina caminos a estados con `M = 0` — pero eso es
un argumento, no un test.) **Arreglo:** validar `A_ℓ`, `⟨M⟩_ℓ` y `R_{k−1}` por enumeración a
`k = 5, 6`, que es barato, y corregir «0/19» → «0/21, sólo `P(compat)`».

## GRAVE 7 — la trampa del `k` chico, no derivada: el requisito **no se cumple en ningún `k` medido**

**Cita.** §5.3, presentado como una cuenta de cierre:
`error del tope m^{0,7925c−½+η} = m^{−0,086+η}` … `debajo de la vara … η ≤ 0,0405`.

`0,7925` es el **límite `k → ∞`**. Los valores medidos del tope (modelo `ab`) son
`1,008 (k=8) · 0,964 (10) · 0,943 (12) · 0,938 (13) · 0,920 (15) · 0,910 (16)`. El requisito de
la vara es `x_top/k ≤ 0,870 − 1,914η`. **En ningún `k` accesible se cumple**, ni con `η = 0`.
Con la ley `gap ≈ C·k^{−0,7}` (calibrada en `k = 16`: `C = 0,818`), el cruce está en
```
   η = 0     ⟹  k ≳ 29    ⟹  log₂ m = k/c ≈ 55    ⟹  m ≈ 5·10^{16}
   η = 0,02  ⟹  k ≳ 76    ⟹  log₂ m ≈ 145         ⟹  m ≈ 4·10^{43}
```
Eso no invalida nada (todo el enunciado es asintótico) pero **la regla del repo pide derivar
dónde estaría el cruce antes de concluir de una curva**, y la nota no lo hace: presenta el box
de §5.3 como si el `−0,086` estuviera medido. **Arreglo:** poner esos dos números en §5.3 y
decir explícitamente «los `k` medidos NO cierran; lo que cierra es el límite».

## GRAVE 8 — «`𝒫` es la ley del core del ensemble de T-ens» sigue siendo una **aserción**, no está en §6, y el criterio usado es el equivocado

**Cita.** §1: «`𝒫` es `G(k,p̄)` condicionado más bits de anclas, con tilt `e^{O(k²m^{−1/4})} =
1 + o(1)`: **`𝒫` es la ley del core del ensemble de T-ens**». §3: «`par^𝒫 := …` (**el del
ensemble**, arrancando en el `J₀` real)». §7: «`par_host = par_ens ± m^{−0,086+η}` CONDICIONAL a
§6.1 (+ `η < 0,04`)».

Es **el mismo bloqueante que G1/G3 marcaron en el gate anterior** («término principal =
ensemble: BLOQUEANTE, afirmado y no probado»), reencarnado un nivel más abajo. La nota lo
resuelve para las sub-cores del host (ése es el mérito real de Teorema C) y después lo
re-asume para el par `𝒫 ↔ T-ens`. **No figura en §6 «Lo que falta»** (que lista sólo el lema
asintótico del árbol, el test host, propagar `η`, y el gate) **ni en §7 como ítem propio**.

Y el criterio es el equivocado, exactamente el error que G2 §5(c) ya cazó: «tilt `= 1+o(1)`»
NO alcanza. Un tilt multiplicativo `(1±δ)` sobre la medida mueve `E[χ]` en `≤ δ` ABSOLUTO, y
`par` es del orden `2^{−0,087r}`: hace falta `δ ≤ m^{−0,0871c} = m^{−0,045}`, no `δ = o(1)`.

**Bueno: sobrevive, y hay un argumento mejor que la nota no usa.** (a) `δ = k²m^{−1/4+η/2} =
m^{−0,25+o(1)} ≪ m^{−0,045}` ✓ con margen 0,20 en el exponente — pero hay que escribirlo así.
(b) Y el tilt homogéneo **cancela exactamente**: sobre la familia compatible el número de
aristas es CONSTANTE (`2e(F) = q(k−3)+k−1+2(p_a+p_b)`, ver §0), luego el peso
`p̄^{e}q̄^{C(k,2)−e}` es el mismo para todos los cores compatibles ⟹ `𝒫|compat` con densidad
uniforme `p̄` es **exactamente uniforme**, y la única desviación es la heterogeneidad
`p_i − p̄ = O(m^{−1/4})` que (H∞) a orden 2 fuerza (G3 del gate anterior). Con eso el punto (a)
se vuelve una línea. **Arreglo:** escribir (a)+(b), y agregar a §6 el ítem «`𝒫|compat` =
ensemble de T-ens (con los pesos `η_F`)» como pieza con su propia etiqueta.

## GRAVE 9 — Teorema C, la frase final sobre pesos con signo es vacía o falsa

**Cita.** «Para `w` con signo (la cadena de `χ`) se usa `w̄` y la misma cota. ∎»

El enunciado de Teorema C es **relativo**: `F_ℓ(w) = F^𝒫_ℓ(w)·(1 ± ε_ℓ)`. Para la cadena
firmada `F^𝒫_ℓ(χ_ℓ)` **puede anularse o ser exponencialmente chico** — es precisamente el objeto
que la vara dice que cancela — así que un enunciado de error RELATIVO ahí es vacío (si es 0) o
falso (el error del paso es absoluto, no proporcional a `F(χ)`).

Lo bueno: **no hace falta**. `𝒲` se define desde `1_compat` y los `1_{𝒯*_ℓ}` — todos no
negativos — y `χ` **no está en `𝒲`**; Teorema B sólo consume `R^host_ℓ`, que es cociente de
cantidades positivas. **Arreglo: borrar la frase.** Si se la quiere conservar, hay que enunciar
la versión ABSOLUTA `|F_ℓ(χ_ℓ) − F^𝒫_ℓ(χ_ℓ)| ≤ ε_ℓ F^𝒫_ℓ(M_ℓ)`, que es otra cosa.

---

## MENORES

**M1 — `m_ℓ` está mal por `w₀`.** §2: «Sea `m_ℓ := m_Ω − ℓ`»; Teorema C: «`|Ω∖T| = m_ℓ`». Pero
`J₀ ⊆ T ⊆ J₀ ∪ Ω` con `J₀ ∩ Ω = ∅` (así lo usa `cores()` de `gate_lema_agregado_g2.py`: `J0` y
`libres` disjuntos) ⟹ `|Ω∖T| = m_Ω − (ℓ − w₀)`. Es una constante idéntica en los dos lados y
cancela en todo cociente ⟹ **inocuo**, pero desmiente el «(exacta en enteros)».

**M2 — §5.2 se contradice a sí misma.** «`x/k` **decrece monótono con la profundidad**» contra,
tres bullets más abajo, «los nodos `d = 2..4` de la torre **suben**». Los datos: a `k ≥ 15`,
`d=2 (0,8115) > d=1 (0,8052)` ⟹ **no es monótono**.

**M3 — `−0,086` no corresponde a `c = 0,52`.** §5.3: «`m^{0,7925c−½+η} = m^{−0,086+η}` (`c = 0,52`)».
`0,7925·0,52 − 0,5 = −0,0879`. El `−0,086` es `c = 0,5224` (T2). Idem el encabezado.

**M4 — las columnas «cierre `c <`» omiten `η`.** §5.1 (`0,631`), §5.2/§6.1 (`0,61`), §5.3
(`c < 0,631`) usan `0,5/(x/k)`. La condición real es `(½−η)/(x/k)`: con `η = 0,04` son `0,580`
y `0,561`. T1/T2 siguen adentro, pero el margen declarado es ~9 % mayor que el real.

**M5 — colisión de notación.** `(q, p_a, p_b)` con `p_a, p_b ∈ {0,1}` (perfiles) contra `p_i`
densidad, en la misma nota y a veces en la misma línea (`§1`, `§5.1`). En una nota cuyo
resultado es un exponente, cuesta.

**M6 — el `(4/ε)` no corresponde.** `ē_ℓ ≤ (4/ε)2^{ℓ+2}m^{−1+2η}`: el `4/ε` viene del Paso 1 del
lema, que es para sub-hosts `D` de densidad `ε` definidos por ≤ 2 filas. Acá el sub-host es
`Ω∖T` (borrar `≤ k` filas de `m`) y la constante correcta es `1 + O(k/m)`. Conservador, no falso.

**M7 — `χ` fuera de compat.** «`|χ_ℓ| ≤ M_ℓ`» requiere `χ ≡ 0` en los tipos de nivel `k` no
compatibles (para que `|χ_k| ≤ M_k = 1_compat`). La nota dice «sobre los cores compatibles»;
hay que escribir `χ·1_compat`.

**M8 — §6.1 enuncia un lema que §5.2 ya declara probablemente falso.** «`x_w/k ≤ x_{k−1}/k +
o(1) = (1+κ(p))/2 + o(1)`» contra «asintóticamente el peor nodo del árbol NO es el tope sino la
torre». Sólo la alternativa («o al menos `max_w x_w/k < (½−η)/c − 0,0871`») es la que hay que
enunciar.

**M9 — nodos degenerados.** Si `a_w ≡ 0` sobre `𝒯*_ℓ` entonces `R_w = ∞`; el instrumento los
saltea (`sa > 0 || return`) pero el enunciado «para todo nodo `w ∈ 𝒲`» no los excluye.

**M10 — tres cotas distintas de `k` en la misma nota.** Encabezado: «exacto para `k ≤ 14`
(`k ≤ 18` corriendo)»; título de §5: «`k ≤ 14`; `k ≤ 22` corriendo»; encabezado punto 3: «Para
`k ≤ 20` el peor nodo del árbol es el tope». Y el `k = 20` es `--noab` (GRAVE-4).

**M11 — la reconciliación con G2 no está verificada al mismo `(k, rebanada)`.** §5.1: «El `0,62`
medido por G2 a `k = 6–8` es el término finito». Pero a `k = 8` G2 midió `log₂⟨μ⟩/k = −0,770/−0,781`
y el DP da `−0,886 … −0,939`: se comparan sólo los AJUSTES asintóticos (`−0,61/−0,65` vs
`−0,585`), no los valores. Parte de la brecha es esperable (G2 promedia sobre `T` de un host
real, el DP sobre el modelo producto — y que se parezcan es justamente lo que Teorema C
pretende probar, a `m ≤ 48` lejos de valer), pero **es un control barato que no se corrió**.

**M12 — la constancia de `η_F` sobre la rebanada no se cita.** Para que `par_host` sea la suma
firmada que la vara consume hace falta que el signo `η_F` sea constante sobre `(q,p_a,p_b)`.
Lo es (`vara_1r_eta` §1: función sólo de `(Δ, p_a)`, y `Δ = p_b − p_a`), pero la nota no lo dice.

---

## Etiquetas: cómo deberían quedar

```
 Lema A (paso con peso, (DIR) + doble CS)        PROBADO   — con GRAVE-3 reescrito y M1/M6/M7
 Teorema B (identidad de la paridad)             PROBADO bajo la hipótesis √(ē R^host) ≤ ½,
                                                 constante 4 (no 2)                    [G1, G2]
 Teorema C (inducción sobre el árbol)            PROBADO módulo el lema asintótico del árbol;
                                                 borrar la frase de pesos con signo         [G9]
 R^𝒫 del árbol                                   MEDIDO EXACTO (p = ½, SIN J₀, k ≤ 16 con anclas)
 «el tope domina en todo el árbol»               REFUTADO en el modelo J₀-condicionado      [B1]
 «la torre no explota / satura en 0,81–0,82»     CUENTA sin sustento: sube en todo el rango  [B2]
 «κ(0,544) = 0,5906 medido por el DP»            RETIRAR: el DP es p ≡ ½                    [G5]
 «DP validado exhaustivo 0/19»                   0/21, y sólo P(compat)                     [G6]
 par_host = par_ens ± m^{−0,086+η}               CONDICIONAL a §6.1 + η<0,04 + «𝒫 = T-ens»,
                                                 que hoy es una ASERCIÓN no listada         [G8]
 vara del lado host                              NO cambia de etiqueta  (ya lo dice la nota) ✓
```

## Qué correr (barato, cierra tres de los hallazgos)

1. **`P[1]` parametrizado por `s(J₀)`** en `iteracion_mw_producto.jl`, y reportar
   `max_{s adm}` por nivel `w₀ ∈ [εk,(1−ε)k]` — cierra B1 (o lo confirma). Es una línea.
2. **`k = 18, 20, 22` con `ab=true`** (no `--noab`), y el ajuste `a − C k^{−0,7}` de la torre
   `d = 2,3` con criterio prefijado — cierra B2.
3. **Validación de `A_ℓ`, `⟨M⟩_ℓ`, `R_{k−1}` por fuerza bruta a `k = 5, 6`** — cierra G6.
