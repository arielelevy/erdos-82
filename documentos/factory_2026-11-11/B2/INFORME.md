# Frente B2 — COLAPSO (A1): refutado; qué queda en pie

**Frente B2 · claude (claude-fable-5-2) · 2026-11-11 · SIN GATE.**
Procedencia: sesión única del frente B2 de la ola 2 (`../FACTORY.md` §4bis), continuación de
`../E/INFORME.md` (L1, T2, C4, T5, C6 y el candidato A1 de §12). Pruebas escritas en esta nota;
instrumentos propios en `codigo/factory_2026-11-11/B2/`. Ningún enunciado tiene revisión
independiente. #82, EST_σ y P_L siguen **Abiertos**.
Cómputo: el arranque se hizo en local; desde la orden de Ariel de la noche del 11/11 todo corrió
en la VM `erdos3` (≤ 4 hilos). Estado de procesos y de logs: §10.

## 0. Veredicto

**A1 (COLAPSO) está REFUTADO**, para toda constante `C` y para toda forma `spr ≤ g(ε)·s` con
`g(ε) → 0`, mientras la masa pedida sea `≥ (½ − o(1))m`.

- Testigo exacto **T4** (grafón escalonado de 4 partes, racional): `ρ* = ½` exacto y todo
  inducido de masa `≥ 9/20` tiene spread relativo `≥ 17/40` (aritmética racional). En grafos
  finitos (bloques aleatorios): resiste a nivel `ε_m → 0` y todo `Y` con `|Y| ≥ 0,46m` tiene
  `spr(H[Y]) ≥ (17/40 − o(1))·s` (lema de transferencia, §3.3). `s = m/3`: régimen de A1.
- No es un accidente de 4 partes: **Teorema de extensión por anclas** (Probado, §4): si `C`
  resiste exactamente, `Ext_a(C)` resiste exactamente para todo `a ∈ (0,½)`. Iterando, hay
  grafones con `ρ* = ½` exacto y **todas las partes de masa arbitrariamente chica**.
- El mecanismo es el obstáculo que nombró E: el certificado de contraste de C6 está
  **concentrado** (en T4, `π⁺` y `π⁻` son deltas en dos partes de masa `1/10`).
- **Dónde sí vale A1 (alcance probado/medido):** 2 partes (Probado, `C = ½`); grafones aditivos
  (Probado, `C = 1`); rango uno positivo (Probado, constante sin optimizar); 3 partes (Medido:
  no-colapso a masa `½ − η` fuerza `ε ≳ 1,1·η`). **Se rompe exactamente en `K = 4`.**
  (El adversario de E con `K = 4` no lo vio por poder: búsqueda local en Python con LP por
  soporte, del orden de miles de evaluaciones — estimación mía, no medida; acá son ~10⁷ y el
  testigo aparece en segundos.)
- **Lo que queda en pie** (§8): la versión débil **A1′ (CAÍDA DE Ψ)**: existen `μ₀ > 0`, `κ < 1`
  absolutos tales que todo host con `s ≫ √(m ln m)` tiene `Y`, `|Y| ≥ μ₀m`, con
  `Ψ(Y) ≤ κ·Ψ(V)`. Da el mismo fruto que A1 (un paso `(ρ,θ)` con exponente
  `a ≥ ln(1/κ)/ln(1/(κμ₀)) > 0` sin F chico) y contiene al halving con ganancia. **Abierta.**
  Frontera medida, `K ≤ 8`: el adversario no pasa de `κ*(0,45) ≈ 0,975`, `κ*(0,35) ≈ 0,79`,
  `κ*(0,30) ≈ 0,67`, `κ*(0,25) ≈ 0,55`, `κ*(0,20) ≈ 0,41` — o sea, siempre encontró un paso con
  `a ≳ 0,25` a masa `≥ ¼`. ⚠ Pero **`κ*` a `μ₀` fijo CRECE con `K`** en el rango medido
  (`μ₀ = 0,30`: `0,50 → 0,60 → 0,67` a `K = 4, 5, 6`) y el buscador pierde poder en `K = 8`
  (§2): la medición no distingue «satura debajo de 1» de «tiende a 1». Con `K` acotado hay un
  techo trivial (`κ* = 0` en cuanto `μ₀ ≤ 1/K`): **A1′ sólo puede caer con `K → ∞`**; los
  iterados de anclas NO la refutan (sus mitades bajas colapsan parcialmente).

## 1. Modelo, objetos y reducciones

**Grafón escalonado** `(w, Q)`: `K` partes de masas `w_i` (`Σw = 1`), `Q` simétrica real
(densidades, diagonal incluida). Selección `x ∈ [0,w]`; grado fraccional de la parte `i`:
`(Qx)_i`. `d = Qw`, `s = rango(d)`, `ventana(x) = max_{supp x}(Qx) − min_{supp x}(Qx)`.

    ρ*(w,Q)  = max{ Σx : ventana(x) ≤ s/2 }                        (retención del halving)
    χ_μ(w,Q) = min{ ventana(x) : Σx ≥ μ } / s                      (spread relativo mínimo a masa ≥ μ)
    κ*(μ₀)   = min{ ventana(x)/(s·Σx) : Σx ≥ μ₀ } = min_{μ ≥ μ₀} χ_μ/μ    (perfil de Ψ)

Los tres son máximos/mínimos sobre soportes `U` de programas lineales (el de `κ*` es
fraccional lineal). Resistencia a nivel ε: `ρ* ≤ (1+ε)/2`. A1 en este modelo:
`χ_{½−Cε} ≤ Cε`.

**Invariancias (Probado, inmediato).** Sumar una constante a `Q` o multiplicarla por una
constante positiva no cambia `ρ*`, `χ`, `κ*`. Luego el modelo «densidades en `[0,1]`» y el
modelo «`Q` real» son el mismo (`P = ½ + δQ`); el segundo incluye el régimen de spread chico
`s = δ·s_Q` con `δ ≫ √(ln m/m)`. El complemento es `Q ↦ −Q`.

**Hecho (Probado, de C4 de E en versión grafón).** Si `ρ* ≤ (1+ε)/2`, toda `x` con
`Σx ≥ (1+ε)/2` cumple `ventana(x) ≥ s·Σx/(1+ε)` (si no, se reescala a un halving mayor).
Y `ρ* ≥ ½` siempre (`x = w/2`).

**Objeto.** El «spread de una parte» en el grafón es 0: en el grafo finito una parte es un
bloque cuasi-aleatorio de spread `O(√(m ln m)) = o(s)`. Por eso **en `K` partes siempre hay un
inducido de masa `≥ 1/K` y spread relativo ≈ 0**; un adversario de `K` acotado sólo puede
atacar enunciados que pidan masa mayor que la parte más grande. Esto fija qué versión de A1 es
decidible en este modelo (§8).

## 2. Instrumentos y control de poder

- **Núcleo Julia** (`B2_lib.jl`): enumeración de soportes + simplex primal denso propio (todas
  las LP se escriben con origen factible). **Control cruzado contra HiGHS** (`B2_core.py`, LP
  por soporte y MILP con indicadores): 219 instancias `K = 2..8` (incluye degeneradas),
  `max|Julia − HiGHS| = 6,7·10⁻¹⁶` en `ρ*`, `χ_{0,45}`, `χ_{0,30}`; `κ*` contra Charnes–Cooper
  en HiGHS, 125 instancias, `9,1·10⁻¹⁰` (tolerancia de la bisección).
- **Verificación exacta** (`B2_exacto.py`): simplex de Bland en `Fraction`, todos los soportes.
- **Adversario** (`B2_adv.jl`): (1+1)-ES con paso adaptativo y reinicios sobre `(w, Q ∈ [0,1])`,
  minimiza `J = (ρ* − ½) + 3·max(0, c − χ_{½−η})`. `B2_adv_kappa.jl`: maximiza `κ*(μ₀)`;
  arranques al azar o sembrados en iterados de anclas (`mix`).
- **Criterio fijado antes de medir** (heredado de E §12 y precisado): A1 refutado en grafones
  si aparece un punto con `ρ* − ½ ≤ 10⁻⁵` y `χ_{0,45} ≥ 0,05`; la forma lineal sola, si
  `c/ε` no está acotado al bajar `ε`.

**Control de poder (Medido).**

| Control | Qué debe pasar | Resultado |
|---|---|---|
| sin «no colapso», `K = 6`, 40 s | reencontrar resistentes (`ρ* → ½`) | `ρ* = 0,500006` ✓ |
| sin «no colapso», `K = 8`, 200 s, azar | ídem | `ρ* = 0,5056` ✗ |
| sin «no colapso», `K = 8`, 300 s, 8 hilos, azar | ídem | `ρ* = 0,5050` ✗ |
| sin «no colapso», `K = 8`, 120 s, sembrado | ídem | `ρ* = 0,5003` (parcial) |
| sin resistencia, `μ = 0,45`, `K = 4/6/8` | no-colapso (`χ` cerca de 0,45) | `0,437 / 0,416 / 0,398` (decrece con `K`: ✗ en 6, 8) |
| `κ*(0,45)`, `K = 4`, azar | ≥ el de T4 (`17/18 = 0,944`) | `0,931` ✗ |
| `κ*(0,45)`, `K = 4`, `mix` | ídem | `0,975` ✓ |

Lectura: en `K ≤ 6` el buscador reencuentra los resistentes; en `K = 8` con arranque al azar
**no** (el conjunto resistente es una variedad delgada) y sólo llega sembrado. Como un grafón de
`K` partes es uno de `K+1` con una parte gemela, los óptimos son monótonos en `K`: toda caída al
subir `K` es déficit de poder. **Los números de `K = 8` son cotas de búsqueda.** La refutación
no depende del buscador (testigo exacto + teorema).

## 3. Refutación de A1: el testigo T4

### 3.1 Enunciado exacto

**T4** (orden `L1, L2, H1, H2`): `w = (2/5, 1/10, 2/5, 1/10)`, `P = ½ + Q̃/3`,

    Q̃ = [ −3/2   0    0    1 ]        P = [  0   1/2  1/2  5/6 ]
        [   0   −1   −1    0 ]            [ 1/2  1/6  1/6  1/2 ]
        [   0   −1   3/2   0 ]            [ 1/2  1/6   1   1/2 ]
        [   1    0    0    1 ]            [ 5/6  1/2  1/2  5/6 ]

Grados `(1/3, 1/3, 2/3, 2/3)`, `s = 1/3`.

**Proposición R1 (Probado: certificado exacto, `B2_exacto.py`, 15 soportes en racionales).**
`ρ*(T4) = ½` exacto. `χ_{1/2} = 1/2`, `χ_{49/100} = 97/200`, `χ_{9/20} = 17/40`,
`χ_{41/100} = 73/200`, `χ_{2/5} = 0`. Como `χ_μ` es no decreciente en `μ`: **toda selección de
masa `≥ 9/20` tiene ventana `≥ (17/40)·s`**, mientras el host resiste al nivel `ε = 0`.
A1 pediría, con `ε = 0`, una selección de masa `½` y ventana 0. ∎

Valores `LP_U(s/2)` exactos: `½` en `{L1,L2}`, `{H1,H2}`, `{L1,L2,H1}`, `{L1,H1,H2}`, `V`;
`1/3` en `{L1,H1}`; `2/5` en `{L1,L2,H2}`, `{L2,H1,H2}` y en las partes grandes; el resto menor.
Los únicos colapsos son las partes `L1`, `H1` (masa `2/5`, ventana 0). Las mitades `L`, `H`
tienen spread exactamente `s/2`.

### 3.2 Anatomía: el certificado concentrado

`col(H2) − col(L2) = (1, 1, 1, 1)` en `Q̃`: el certificado de C6 para `U = V` es
`π⁺ = δ_{H2}`, `π⁻ = δ_{L2}` — dos partes de masa `1/10`. Todo soporte que contenga a las dos
**anclas** tiene `ventana ≥ deg(H2) − deg(L2) = Σx`, y no hay halving por encima de `½`. El
resto (`L1 ∪ H1`, masa `4/5`) es la estructura resistente de dos mitades **amplificada**
(`Q̃ = diag(−3/2, 3/2)`: ventana `= (3/2)·masa`), y las anclas están pegadas a contrapelo
(`H2` unida a los bajos `L1`, `L2` anti-unida a los altos `H1`), lo que baja el spread total de
`6/5` a `1`. Es exactamente lo que E §12 nombró como obstáculo: C6 controla el contraste en
`L¹` uniforme, y `π±` viven en masa `1/5`. La pregunta de E («elegir `U` según el `μ` óptimo de
`V`») tiene respuesta negativa: en `U = V ∖ supp π±` el certificado es otro (el de dos mitades)
y no hay incompatibilidad.

### 3.3 Traducción a grafos finitos

**Realización.** `G_m`: `V = ⊔V_i`, `|V_i| = w_i m`, aristas independientes con probabilidad
`P_{ij}`. Con probabilidad `1 − o(1)`: (a) `d(v) = m·d_i ± 2√(m ln m)` para `v ∈ V_i`;
(b) discrepancia: para todo `i, j`, `S ⊆ V_i`, `T ⊆ V_j`: `|e(S,T) − P_{ij}|S||T|| ≤ D = 3m^{3/2}`
(Hoeffding + unión sobre `≤ 4^m` pares; `e` cuenta pares ordenados).

**Lema de transferencia (Probado).** Sea `G` con (b), `Y ⊆ V`, `σ = spr(G[Y])`,
`y_i = |Y ∩ V_i|/m`, `γ > 0`, `U = {i : y_i ≥ γ}`, `x = y·1_U`. Entonces
`Σx ≥ |Y|/m − Kγ` y

    ventana_U(Qx)  ≤  σ/m + 2KD/(γm²) + 2Kγ.

*Prueba.* Para `i ∈ U`, el promedio sobre `v ∈ Y ∩ V_i` de `d_Y(v)` es
`Σ_j e(Y_i, Y_j)/|Y_i| = m(Qy)_i ± KD/(γm)`; la diferencia de dos promedios no supera
`max_Y d_Y − min_Y d_Y = σ`; y `|(Qx)_i − (Qy)_i| ≤ Kγ`. ∎

Con `γ = m^{-1/4}` el error es `β_m = 8K·m^{-1/4}`. Consecuencias para `G_m` de T4, con
probabilidad `1 − o(1)`:
1. `h(G_m)/m ≤ ρ*·(1 + O(β_m/s)) + Kγ = ½ + O(m^{-1/4})` (si la ventana permitida crece a
   `W' = W(1+δ)`, el valor de la LP crece a lo sumo en factor `1+δ`, por reescalado). O sea
   `G_m` resiste a nivel `ε_m = O(m^{-1/4}) → 0`.
2. Todo `Y` con `|Y| ≥ 0,46m` tiene `spr(G_m[Y]) ≥ m·s·χ_{9/20} − mβ_m = (17/40 − o(1))·s(G_m)`.
3. `s(G_m) = m/3 ± 4√(m ln m) ≫ √(m ln m)`.

**Teorema R2 (Probado módulo las dos cotas de concentración estándar citadas en (a), (b)).**
Para toda `C` y toda `g` con `g(ε) → 0`: la familia `G_m` viola «resistencia a nivel ε ⟹ existe
`Y`, `|Y| ≥ (½ − g(ε))m`, `spr(H[Y]) ≤ g(ε)·s`» para `m` grande. En particular A1. ∎

**Control de que no cambia el objeto (Medido, `B2_finito.py`, pelado codicioso, 20–26
arranques; son cotas del lado que el lema no cubre).**

| `m` | `s_G/m` | spread de `L` / `s_G` | mayor halving hallado | menor spread con `|Y| = 0,45m` |
|---|---|---|---|---|
| 500 | 0,420 | 0,519 | 0,568 | 0,405 |
| 2000 | 0,390 | 0,505 | 0,549 | 0,407 |
| 6000 | 0,370 | 0,514 | 0,534 | 0,413 |
| grafón | 1/3 | 1/2 | 1/2 | 17/40 = 0,425 |

Las tres columnas convergen al valor del grafón al ritmo del ruido `√(ln m/m)/s`; las partes
`L1`, `H1` tienen spread 0 (son el grafo vacío y el completo). El exceso de `s_G/m` es el ruido
de los extremos.

**Nota sobre F.** T4 con `δ = 1/3` tiene bloques de densidad 0 y 1 (cliques lineales); con `δ`
menor todas las densidades quedan en `(0,1)` y el testigo es el mismo. En cualquier caso los
bloques cuasi-aleatorios tienen `F` polinomial: es un testigo contra A1 (que no usa F chico),
no un host de F chico. La versión con F chico bajo ¬#82 sería `R[G]` con `R` = realización de T4
sobre `t` vértices; no se escribió (**Abierto**: pide el lema de sustitución entera de la
consulta del 10/10 con cociente cuasi-aleatorio).

## 4. Extensión por anclas (teorema) y la familia «doble de un núcleo»

**Definición.** Núcleo **bimodal** `C = (w, Q̃, tipo)`: cada parte es baja (grado `−½`) o alta
(grado `+½`); `s = 1`. `Ext_a(C)`, `0 < a < ½`: el núcleo se reescala a masa `1−2a` y
`Q̃_núcleo ↦ φ·Q̃`, `φ = (1+2a)/(1−2a)`; se agregan `A⁻` (baja) y `A⁺` (alta) de masa `a` con

    Q̃(A⁺, i) = 1 si i baja, 0 si alta;   Q̃(A⁻, i) = 0 si i baja, −1 si alta;
    Q̃(A⁺,A⁺) = 1,  Q̃(A⁻,A⁻) = −1,  Q̃(A⁺,A⁻) = 0.

`Ext_a(C)` es bimodal con `s = 1` (cuenta directa) y `col(A⁺) − col(A⁻) ≡ 1`.
`T4 = Ext_{1/10}(C₀)`, `C₀` = dos mitades con `Q̃ = diag(−1, 1)`.

**Teorema R3 (Probado).** `ρ*(Ext_a(C)) ≤ a + (1−2a)·ρ*(C)`. En particular, si `ρ*(C) = ½`
entonces `ρ*(Ext_a(C)) = ½`, para todo `a ∈ (0,½)`.

*Prueba.* Sea `(x, α⁻, α⁺)` un halving de `Ext_a(C)`, `x = (1−2a)ξ` con `ξ ≤ w`. Los grados
son: parte baja `i` del núcleo, `(1+2a)(Q̃ξ)_i + α⁺`; alta, `(1+2a)(Q̃ξ)_i − α⁻`;
`A⁻`: `−α⁻ − X_alto`; `A⁺`: `α⁺ + X_bajo`.
(i) Si las dos anclas están en el soporte: `deg A⁺ − deg A⁻ = α⁺ + α⁻ + X = masa ≤ ½`.
(ii) Si falta al menos un ancla, `α⁺ + α⁻ ≤ a`. Para `i, j` en el soporte del núcleo, la
diferencia de grados es `(1+2a)[(Q̃ξ)_i − (Q̃ξ)_j]` más `0` o `±(α⁺+α⁻)`; como es `≤ ½` en
valor absoluto, `ventana_C(ξ) ≤ (½ + a)/(1+2a) = ½`: `ξ` es un halving de `C`, `Σξ ≤ ρ*(C)`, y
la masa total es `≤ a + (1−2a)ρ*(C)`. Si el soporte no toca el núcleo, la masa es `≤ a`. ∎

*Controles.* Exacto en racionales (`B2_exacto_anclas.py`): `Ext_{1/5}Ext_{1/5}C₀` (`K = 6`,
`w = (9/50, 9/50, 3/25, 3/25, 1/5, 1/5)`) y `Ext_{1/4}³C₀` (`K = 8`, partes `≤ 1/4`):
`ρ* = ½` exacto en los dos. Numérico (`B2_anclas.jl`): siete combinaciones de anclas, `K ≤ 8`,
`ρ* = 0,50000000`. Aleatorio (`B2_tests.jl`, T-ext): 1.500 núcleos bimodales `D(M,π)`,
`k ≤ 3` (628 resistentes, el resto no), `a` al azar: 0 violaciones de
`½ ≤ ρ*(Ext_a C) ≤ a + (1−2a)ρ*(C)`, con exceso máximo `1,9·10⁻¹⁵` (la cota se alcanza).

**Corolario R4 (Probado).** Para todo `β > 0` hay un grafón escalonado con `ρ* = ½` exacto y
todas las partes de masa `≤ β` (iterar `Ext_a` con `a = β`). «Resistencia exacta ⟹ una parte
grande» es falso; el techo `1/K` de §1 es lo único que da el modelo.

**Perfil de los iterados (Probado en los dos primeros, exacto; Medido el resto).**

| Grafón | `χ_{0,45}` | `χ_{0,40}` | `χ_{0,35}` | `χ_{0,30}` |
|---|---|---|---|---|
| T4 | 17/40 | 0 | 0 | 0 |
| `Ext_{1/5}²C₀` (`K = 6`) | 41/180 = 0,228 | 106/1185 = 0,089 | 27/1580 = 0,017 | 0 |
| `Ext_{1/4}³C₀` (`K = 8`) | 293/2140 = 0,137 | 43/1070 = 0,040 | 0 | 0 |
| `Ext_{0,1}³C₀` (`K = 8`) | 0,331 | 0,163 | 0,077 | 0,030 |

Los colapsos de masa `0,30–0,35` son selecciones fraccionales sobre las partes bajas
(núcleo bajo + anclas bajas, p. ej. `x = (9/245, 3/35, 1/5)` en `K = 6`): **iterar anclas achica
las partes pero no impide el colapso de masa constante.** Los iterados refutan A1, no A1′.

**Familia «doble» (marco; Probado lo indicado).** `Z` con `k` partes, `π ∈ Δ(Z)`, `M` real
`k×k` con `Mπ = −1`, `N`/`T` sus partes simétrica/antisimétrica. `D(M,π)` sobre `Z × {L,H}`,
masas `π/2`: `Q̃(Lz,Lz') = N`, `Q̃(Hz,Hz') = −N`, `Q̃(Lz,Hz') = T(z,z')`. Es bimodal,
simétrico por complemento, y (Probado, cuenta) el spread de la mitad `L` es `rango(Tπ)/2`:
**las mitades son regulares sii `Tπ = 0`**. `LP_V = ½` sii existe `ν ∈ Δ(Z)` con `Mᵀν = −1`.
T4 es `k = 2`, `M = [[−3/2, 1], [−1, −1]]`, `π = (4/5, 1/5)`, `ν = δ₂`.
**Medido** (`B2_familia_sim.jl`, `k = 2`, grilla de `(a, r, t)`): 37.632 puntos con `ρ* = ½`,
con `|t|` hasta el mínimo de la grilla (`0,125`): la resistencia exacta sobrevive a un cruce
antisimétrico arbitrariamente chico, y ahí el spread de las mitades es de primer orden en `t`
con ganancia de halving nula. Eso mata también la forma local de A1 (`c ≤ Cε` cerca de las dos
mitades).

## 5. Frontera medida

**(a) `(ρ* − ½)` contra `c`, con `χ_{½−η} ≥ c`** (`B2_adv.jl`, 20–240 s por punto, 2 hilos).

`K = 3` — A1 se sostiene:

| `η` | `c = 0,02` | `c = 0,05` | `c = 0,10` | `c = 0,20` | `c = 0,30` |
|---|---|---|---|---|---|
| 0,02 | 0,0171 | — | 0,0200 | — | 0,0200 |
| 0,05 | 0,0303 | 0,0342 | 0,0343 | 0,0417 | 0,0470 |
| 0,10 | 0,0565 | — | 0,0784 | — | 0,1000 (χ = 0,25) |

`ε = 2(ρ* − ½)` mínimo `≈ 1,7η; 1,2η; 1,1η`: en 3 partes, no tener un inducido casi regular de
masa `½ − η` cuesta `ε ≳ 1,1·η`, es decir A1 con `C ≈ 1` (**Medido**; `K = 3` tiene poder
pleno: `> 2·10⁷` evaluaciones y miles de reinicios por punto).

`K ≥ 4`, `η = 0,05` — A1 cae:

| `K` | `c = 0,10` | `c = 0,30` | `c = 0,40` | `c = 0,44` |
|---|---|---|---|---|
| 4 | 0,000000 (χ = 0,381) | 0,000000 (0,415) | 0,000000 (0,428) | 0,0074 (0,438) |
| 5 | — | 0,000013 (0,369) | 0,000005 (0,411) | 0,0100 (0,430) |
| 6 | — | 0,0014 (0,368) | 0,0001 (0,406) | 0,0239 (0,421) |
| 8 (sembrado, 8 hilos) | — | 0,0062 (0,368) | 0,0056 (0,405) | 0,040 (0,398; corrida cortada por el reinicio de la VM) |

Con `η = 0,02`, `K = 4`: `ρ* = 0,500000` con `χ_{0,48} = 0,465` (techo trivial `0,48`).

La frontera es **plana en 0 hasta `c ≈ 0,43`** (el techo trivial es `c ≤ 0,45`): `c` acotado
lejos de 0 con `ρ* = ½`. Los valores de `K = 6, 8` por encima de 0 son déficit de poder (§2),
no frontera: T4 con partes gemelas da 0 en todo `K ≥ 4`.

**(b) Perfil de Ψ: `sup κ*(μ₀)`** (`B2_adv_kappa.jl`, arranque `mix`; entre paréntesis, azar).

| `K` | `μ₀ = 0,45` | `0,41` | `0,35` | `0,30` | `0,25` | `0,20` |
|---|---|---|---|---|---|---|
| 4 | 0,975 (0,931) | 0,908 (0,901) | 0,713 (0,710) | 0,497 (0,493) | — (0,415 a 0,26) | techo trivial |
| 5 | 0,975 (0,899) | — | — (0,710) | 0,601 (0,578) | 0,444 | techo trivial |
| 6 | 0,974 | — | 0,792 | 0,668 | 0,545 | 0,343 |
| 7 | — | — | — | — | 0,537 | 0,412 |
| 8 | 0,971 | — | — | 0,619 | 0,508 | 0,396 |

(`K = 8`, `μ₀ = 0,15`: `0,073`, sólo 2 reinicios útiles; `K = 6`, `μ₀ = 0,17` y `K = 7`,
`μ₀ = 0,16`: ningún arranque con `κ* > 0`, pegados al techo `1/K`. Las corridas de `K = 8`,
`μ₀ = 0,30` y `0,25` terminaron con error en el cierre; sus mejores puntos impresos están
recalculados y valen.)

Lectura (Medido, cota de búsqueda):
- Para cada `(K, μ₀)` hay un valor `< 1` que el adversario no supera, y los puntos de
  `κ*(0,45) ≈ 0,975` son resistentes (`ρ* = 0,5000`) o casi: a masa cercana a `½` no hay nada
  que ganar, como dice la refutación.
- **A `μ₀` fijo `κ*` crece con `K`** mientras el buscador tiene poder: `μ₀ = 0,30`:
  `0,497; 0,601; 0,668` (`K = 4, 5, 6`); `μ₀ = 0,25`: `0,444; 0,545`; `μ₀ = 0,20`:
  `0,343; 0,412` (`K = 6, 7`). Las bajas en `K = 7, 8` son déficit de poder (monotonía por
  partes gemelas). **No hay evidencia de saturación**: la frontera `κ̄(μ₀) = sup_K` no quedó
  medida, sólo acotada por abajo.
- En exponentes (`a = 1 − ln(1/ρ)/ln(1/(κρ))`), con los mejores valores: todo grafón hallado
  admite un paso con `a ≥ 0,03` a masa `0,45`; `0,18` a `0,35`; `0,25` a `0,30`; `0,30` a
  `0,25`; `0,36` a `0,20`.

## 6. Lado prueba: dónde vale A1

**P1 (Probado). Dos partes: A1 con `C = ½`.** Una parte sola tiene ventana 0, luego
`ρ* ≥ max(w₁, w₂)`; resistencia a nivel ε da `max w ≤ (1+ε)/2`, y la otra parte tiene masa
`≥ ½ − ε/2` y spread 0. ∎

**P2 (Probado). Grafones aditivos `W = f(x)+f(y)`: A1 con `C = 1`.** Por E §12.1,
`ρ* = max_U min(w(U), R/(2·rango_U f))`, `R = rango(f) = s`. Sea `η = ε` y
`U = {f < f_max − ηR}`: `rango_U(f) < (1−ε)R < R/(1+ε)`, luego la resistencia obliga a
`w(U) ≤ (1+ε)/2`. `Y = {f ≥ f_max − εR}` tiene masa `≥ ½ − ε/2`, y por la misma razón masa
`≤ (1+ε)/2`; su ventana (selección completa) es `w(Y)·rango_Y(f) ≤ ε(1+ε)/2 · s ≤ ε·s`. ∎
(Vale igual con la banda inferior: son los dos conglomerados de E §12.1.)

**P3 (Probado; constante sin optimizar). Rango uno positivo `W = c ± u(x)u(y)`, `u ≥ 0`.**
Normalizar `⟨u,w⟩ = 1`; entonces `ventana(x) = ⟨u,x⟩·rango_{supp x}(u)`, `s = R = rango(u)`.
(i) *Ganancia:* `ρ* ≥ ½ + ¼·E_w|u−1|`. Prueba: basta `⟨u,x⟩ ≤ ½`. Sea `T = {u ≤ 1}`,
`τ = w(T)`, `A = ∫_T u ≤ τ`. Si `A ≥ ½`, `x = w_T/(2A)` tiene masa `τ/(2A) ≥ ½ + (τ−A)`. Si
`A < ½`, `x = w_T + ((½−A)/(1−A))·w_{T^c}` tiene masa `½ + (τ−A)/(2(1−A)) ≥ ½ + (τ−A)/2`. Y
`τ − A = E(1−u)⁺ = ½E|u−1|`. Luego `E|u−1| ≤ 2ε`.
(ii) `Y_δ = {|u−1| ≤ δ}` tiene masa `≥ 1 − 2ε/δ` y ventana `≤ 2δ`; con `δ = R/4` sería un
halving de masa `≥ 1 − 8ε/R`, así que la resistencia fuerza `R ≤ 16ε/(1−ε)`: el núcleo es
aditivo a error relativo `O(R) = O(ε)` (`uu = 1 + v + v' + vv'`, `v = u − 1`), y el argumento de
P2 con `η = ε + 2R` da `Y` de masa `≥ ½ − ε/2` y ventana `≤ (ε+2R)(1+R)·s ≤ 40ε·s` para
`ε ≤ 1/40`. ∎

**P4 (Medido). Tres partes.** §5(a): `ε ≳ 1,1η`. No se escribió la prueba por casos (sólo un
subcaso a mano, sin valor de prueba).

**P5 (Probado, sin control numérico). Rigidez del colapso en spread lineal.** Sea
`osc(Q) = max Q − min Q`. Si `ρ* ≤ (1+ε)/2` y `x` tiene soporte `U` con `w(U) > (1+ε)/2`,
entonces `ventana(x) ≥ s·w(U)/(1+ε) − (w(U) − Σx)·osc(Q)`: completar `x` a `w_U` suma a cada
grado una cantidad entre `(w(U)−Σx)·min Q` y `(w(U)−Σx)·max Q`, y `w_U` tiene ventana
`≥ s·w(U)/(1+ε)` (hecho de §1). Con `s` comparable a `osc(Q)` (spread lineal no degenerado),
un colapso de masa `½ − η` sólo puede vivir en soportes de masa `≤ ½ + O(η + ε)`: **los
colapsos son uniones casi completas de partes de masa ≈ ½**. Es lo que T4 evita (ninguna unión
de partes de masa `½` es regular: `{L1,L2}` y `{H1,H2}` tienen spread `s/2`).

**Qué falla en la ruta T5/C6 → A1.** El paso propuesto por E (certificado de `V`, luego
`U = V ∖ supp π⁺`) no tiene contenido cuando `supp π±` es chico: en T4, `V ∖ anclas` es otro
resistente, sobre-amplificado, con su propio certificado uniforme, y la masa `½` nunca queda
regular. La compacidad en `K` partes existe pero no ayuda: el caso exacto (`ε = 0`) ya es falso
desde `K = 4`.

## 7. Filtro obligatorio

Se aplica a lo que sobrevive: R1–R4 (refutación) y A1′ (candidata, §8).

- **Refutación.** T4 y sus extensiones no son gadgets del repo: no son sustituciones
  (en la realización finita los bloques son cuasi-aleatorios con densidades `1/6`, `1/2`, `5/6`:
  ninguna parte es un módulo) y no salen de `H_r`, `Q_t`, ni de las 4 operaciones. Son invariantes por complemento como clase
  (`Q̃ ↦ −Q̃` intercambia `L`/`H`).
- **A1′ en las familias** (¿existe `Y` de masa constante con `Ψ(Y) ≤ κΨ(V)`?):

| Familia | `Y` | masa | `θ = spr(Y)/s` | pasa |
|---|---|---|---|---|
| `H_r(G)` | puntas `2rG` (o centros) | ½ | `≤ 1/(2r−1)` | sí |
| `Q_t[G]` | altos `K_t[G]` | ½ | `s_G/s`, chico | sí |
| `Q_t` bent | altos (clique) | ½ | 0 | sí |
| complementos | el mismo `Y` | igual | igual (`Ψ` invariante) | sí |
| `G ⊔ (G∨G)` | `G∨G` | 2/3 | `s_G/(n + s_G)` | sí |
| `(J∨J) ⊔ kJ` | `kJ` | `k/(k+2)` | `s_J/s` | sí |
| `G ⊔ Ḡ` | ver abajo | — | — | **no automático** |

  `G ⊔ Ḡ` es la única operación que no pasa sola: si los grados de `G` están centrados en
  `(n−1)/2`, `spr(G ⊔ Ḡ) ≈ spr(G)` y un `Y ⊆ G` con `Ψ_G(Y) ≤ κΨ_G` queda con
  `Ψ_H(Y) ≤ 2κ·Ψ_H(V)` (la masa relativa se divide por 2 y el spread no). O sea: **A1′ con
  `κ < ½` se hereda por `G ⊔ Ḡ`; con `κ ∈ [½, 1)` no está probado que se herede.** No es una
  equivalencia con #82 (A1′ no menciona `F`), es una dilución: obliga a enunciar A1′ con
  `κ` chico o a tratar `G ⊔ Ḡ` aparte. T4 ⊔ T̄4 es un escalonado de 8 partes y está dentro de la
  clase barrida en §5(b).
- **A1′ no es puntual**: es agregada (un inducido de masa constante) y robusta a injertos de
  `o(m)` vértices; el filtro del injerto de C1 no la toca.

## 8. Qué queda en pie

1. **A1 tal como estaba: Refutado** (R1–R3). Tampoco vale con `√ε`, ni con ninguna `g(ε) → 0`,
   ni localmente cerca de las dos mitades.
2. **A1 en clases: Probado** en 2 partes, aditivos y rango uno; **Medido** en 3 partes.
3. **A1′ (CAÍDA DE Ψ) — Abierto, mejor versión viva.** *Existen `μ₀ > 0`, `κ < 1` tales que
   todo `H` con `s ≫ √(m ln m)` tiene `Y`, `|Y| ≥ μ₀m`, `spr(H[Y])/|Y| ≤ κ·s/m`.*
   - Es lo mínimo que necesita P_L en spread grande: da un paso `(ρ, θ)` con `θ ≤ κρ`,
     `a ≥ ln(1/κ)/ln(1/(κμ₀))`, sin F chico. Un halving con ganancia `ε₀` es el caso
     `κ = 1/(1+ε₀)`, `μ₀ = ½`; el colapso de A1 es `κ → 0`.
   - Coherente con C7 de E y la barrera de `θ ∈ [½, θ_max]`: en T4 el halving no gana nada y el
     paso bueno tiene `θ` chico (`L1`: `ρ = 2/5`, `θ ≈ 0`).
   - **Frontera medida** (§5(b)), cotas inferiores de `sup_K κ*(μ₀)`: `0,975` (0,45); `0,79`
     (0,35); `0,67` (0,30); `0,55` (0,25); `0,41` (0,20). Con `μ₀ = ¼`: `a ≳ 0,30` en todo lo
     hallado. ⚠ Crece con `K` y no se vio saturar: la medición **no apoya ni refuta** A1′ con
     constantes absolutas; sólo fija que, si vale con `μ₀ = 0,30`, entonces `κ > 0,67`.
   - **Por qué no está decidida:** con `K` partes hay siempre una parte de masa `≥ 1/K` con
     `Ψ = 0`; A1′ sólo puede fallar por una sucesión con `K → ∞` en la que **todas** las
     uniones y selecciones de masa `≥ μ₀` tengan `Ψ` casi mínimo. R4 da partes chicas con
     `ρ* = ½`, pero sus selecciones bajas colapsan (§4). El adversario de `K ≤ 8` no ve esa
     escala.
4. **Forma intermedia que T4 también refuta:** «masa `≥ ½ − Cε`» no se puede relajar a
   «masa `≥ 0,41`» con spread `O(ε)`: en T4 a masa `0,41` el spread relativo es `0,365`.
   La masa del colapso de T4 es exactamente la de su parte mayor.

## 9. Qué haría el turno siguiente

1. Gate con instrumento propio de R1 (15 LP racionales), R3 (prueba de diez líneas) y del lema
   de transferencia.
2. A1′: (a) adversario con estructura — familias `D(M,π)` con `k = 4–8` y `M` libre, objetivo
   `κ*(μ₀)` con `μ₀ = 0,15–0,25`, que es donde `K = 8` genérico no tiene poder; (b) lado prueba:
   en bimodales, mostrar que la mitad baja siempre tiene una selección de masa `≥ μ₀` con
   ventana `≤ κ·masa` (en los iterados de anclas es una cuenta: el núcleo bajo más las anclas
   bajas se compensan); (c) decidir la herencia por `G ⊔ Ḡ` para `κ ≥ ½`.
3. Versión con F chico de T4 bajo ¬#82 (`R[G]`), para saber si A1 cae también restringido a la
   clase de la cadena.

## 10. Código, corridas y estado de la VM

Todo en `codigo/factory_2026-11-11/B2/`.

| Script | Qué hace |
|---|---|
| `B2_lib.jl` | núcleo: simplex propio, `ρ*`, `χ_μ`, `κ*(μ₀)` por soportes |
| `B2_core.py`, `B2_valida.jl/.py`, `B2_valida_kappa.jl/.py` | instrumento HiGHS independiente y control cruzado |
| `B2_adv.jl` | adversario de la frontera `(ρ* − ½, c)` y controles de poder (`sinchi`, `sinrho`) |
| `B2_adv_kappa.jl` | adversario del perfil de Ψ (`rand`, `anclas`, `mix`) |
| `B2_exacto.py`, `B2_exacto_anclas.py` | verificación racional de T4 y de los iterados |
| `B2_anclas.jl` | iterados de `Ext_a` y su perfil |
| `B2_familia_sim.jl` | familia doble `k = 2` (grilla) |
| `B2_finito.py` | T4 en grafos finitos (pelado) |
| `B2_tests.jl` | controles aleatorios de P2, P3(i), R3 y del spread de la mitad del doble |
| `B2_anatomia.py`, `B2_resumen.py` | lectura de logs |
| `B2_lote_vm.sh`, `lote{A,B,C}.txt` | lotes de la VM; `B2_lanzar*.ps1`, `lote1.txt`, `lote2.txt`: lanzadores locales, en desuso |
| `B2_adversario.py` | primer adversario (Python/MILP), descartado por lento; no produjo datos usados |

| `B2_resumen_kappa.py` | lectura de logs de `κ*` |

Corridas: local (antes de la orden de mover todo a la VM): validaciones, `B2_exacto.py`,
`B2_finito.py` (`m = 500, 2000, 6000`), pruebas cortas `prueba_K3/K4.log`; sus logs están en
`logs/` (ahí quedan también algunos logs vacíos o parciales de los primeros intentos en Python y
del `lote1` local que la coordinadora cortó: **no se usan**). VM `erdos3`: `loteA` (poder +
frontera, 2 hilos), `loteB` (κ al azar; cortado por mí tras `K = 5`), `loteC` (κ `mix`, 2
hilos), exactos T4/T6/T8, `B2_familia_sim.jl`, `B2_tests.jl`; tras el reinicio de la VM de las
01:19 UTC (que cortó el final de A y C), `loteD/E/F` con 8/8/6 hilos (sufijo `8t` en los logs).
Todos los logs de la VM están bajados a `logs_vm/` (84 archivos). **Ningún proceso de B2 queda
vivo** en la VM ni en local (verificado con `pgrep` al cierre).

Controles de `B2_tests.jl` (`logs_vm/tests.log`): P2 en 2.992 aditivos al azar, 0 violaciones
de `χ_{½−ε/2} ≤ ε(1+ε)/2`; P3(i) en 3.000 de rango uno, 0 violaciones de `ε ≥ ½E|u−1|`; R3 y el
spread de la mitad del doble, 0 violaciones en 1.500. P3(ii), P5 y la tabla del filtro §7 son
pruebas/cuentas escritas **sin control numérico propio**.
