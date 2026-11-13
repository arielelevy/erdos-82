# Frente GB — gate de N1, G4-S, cuentas de G3 §1.3–1.5 y herramientas de E

**Frente GB, ola 5 (Factory `ab6c5cbfba82a725448b33f3`), 13/11/2026. Gate de UN agente con
instrumento propio, no multiagente.** Agente: Claude Code (claude-opus-5-5), independiente de los
autores (C2, G4, G3, E). Instrumento: `codigo/factory_2026-11-13/GB/` (Julia 1.12.6 sin paquetes y
Python con scipy/HiGHS), escrito desde los enunciados. No importa ni ejecuta nada de
`codigo/factory_2026-11-11/*`; de ahí sólo se leyeron logs como datos. Cómputo en la VM `erdos3`,
≤ 24 hilos; el único cómputo local es la PRUEBA final (0,4 s). Este gate **no sube ninguna
etiqueta en `MAPA.md`**.

## 0. Veredicto por enunciado

| Enunciado | Fuente | Veredicto | Hallazgos |
|---|---|---|---|
| N1, ítems (1) y (2) (fórmula de `spr(Q[G])`, `h_D(H) ≥ q·h_D(G)` con `Q` regular, cota de `A(H)` con `Q` irregular) | C2 §5.2 | **Queda** | 1 menor |
| N1, lectura «la sustitución transporta la obstrucción de `G`, no la crea», torre de profundidad `≤ log₂(1/Ψ)`, factor `2^{1−o(1)}` | C2 §0, §5.2 | **Queda corregido** (se retira como consecuencia probada) | G-N1a |
| N1 aplicado a TC-2: «el gadget de spread 2 no puede ser una sustitución» | C2 §6.2, CIERRE §6.1 | **Cae en la forma dicha**; queda sólo para `Q` regular | G-N1b |
| Lema G4-S | G4 §2 | **Queda** (con un ajuste de redacción) | 1 menor |
| G3 §1.3 (AKS-ad-1, AKS-ad-2) | G3 | **Queda** | 1 menor |
| G3 §1.4(i) (A1′ ⟹ inducido de orden `≥ μ₀n^c` con spread `O(√(m ln m))`) | G3 | **Queda** | — |
| G3 §1.4(ii) (eso ⟹ `f(n,1+ε) ≥ n^{c'}` con `c'` independiente de `ε`) | G3 | **Queda** | 1 menor |
| G3 §1.5 (A1′ en spread lineal desde AKS Thm 1.2) | G3 | **Queda** | — |
| L0 (identidad de banda) y su refutación con testigos | E §2 | **Queda** | — |
| L1 (submuestreo, Hoeffding + unión) | E §3 | **Queda** | — |
| T2 (sandwich entero/fraccional) | E §4 | **Queda** | — |
| C3 (piso y perfil) | E §4 | **Queda** | — |
| C4 (proporcionalidad del spread) | E §5 | **Queda** | — |
| Dualidad de `LP_U` y T5 (certificados amplificados) | E §6 | **Queda** | — |
| C6 (medidas de contraste) | E §6 | **Queda** | 2 menores |

**Bloqueantes: 0. Graves: 2 (los dos sobre N1 y su uso). Menores: 6.**

## 1. Hallazgos

### Grave G-N1a — la lectura «transporta, no crea» no está probada

N1 (1)–(2) dan una condición **necesaria** sobre `Ψ`; no prueban que el módulo `G` obstruya.
1. La torre «profundidad `≤ log₂(1/Ψ(H))`, en el fondo un `G₀` que ya obstruye» aplica N1(2) en cada
   nivel, y eso exige `A(módulo) ≤ a`. N1 no da esa herencia: del ítem (2) sólo sale
   `A(H) ≥ max_D [1 − (ln(q/2) + ln(n/h_D(G)))/ln(s/D)]`, que no acota `A(G)` por `A(H)`.
2. El factor `2(q/2)^{−a/(1−a)}` es `2^{1−o(1)}` sólo si `a·ln q → 0`. Con `a = Θ(1/L)` y
   `q = |H|^{Θ(1)}` el factor es `|H|^{−Θ(1/L)}`, no `2^{1−o(1)}`.
3. **Testigo en datos** (`gb_n1.jl`, `n1.log`): en 74 de 2.062 pares `(Q, G)` con `Q` irregular,
   `A(Q[G]) < A(G)` estrictamente (con `spr(Q) = 1`, `A(Q)` no definido). Ejemplo:
   `Q = K₂ ⊔ K₁` (filas `[2,1,0]`), `G` de orden 5, filas `[14,5,3,1,0]`, `s_G = 3`:
   `A(H) = 0,7543 < A(G) = 0,7969`. A este orden no es una obstrucción (A grande); muestra que el
   cociente sí empeora el exponente, contra la frase «sólo transporta la de `G`».
4. La obstrucción también puede venir de `Q`: con trazas completas,
   `h_{nD'+s_G}(Q[G]) ≥ n·h_{D'}(Q)`, y con `G = K₁` es `Q` mismo.

**Corrección propuesta.** Lo probado es: si `|Q|` es acotado y `Ψ(G) → 0`, `A(Q[G]) → 1`; y en
general `A(H) ≤ a` exige `Ψ(G) ≥ 2(q/2)^{−a/(1−a)}Ψ(H)`. La frase de la tabla de C2 §0 debería
decir eso. La torre queda como heurística, sin etiqueta.

### Grave G-N1b — N1 no excluye los gadgets de spread 2 por sustitución

C2 §6.2 y CIERRE §6.1 dicen que un gadget de TC-2 (de `T` con `spr ≤ 1` a `H` con `spr = 2`,
`F(H) ≤ c_F F(T)`, `h₁(H) ≤ (½+c/c_F)|H|`) «por N1 no puede ser una sustitución». Con
`spr(Q[G]) = n·spr(Q) + s_G = 2` y `n ≥ 2` hay dos casos:
- `Q` regular, `s_G = 2`: N1(1) da `h₁(H) ≥ q·h₁(G)`; la obstrucción tiene que estar en `G`.
  **Queda.**
- `Q` irregular: fuerza `n = 2`, `spr(Q) = 1`, `s_G = 0`, o sea **`H = T[K₂]` o `H = T[2K₁]`**
  (duplicar cada vértice en gemelos) con `spr(T) = 1`. La cota de N1(2) es
  `A(H) ≥ 1 − ln(q/2)/ln 2 = 2 − log₂ q ≤ 0` para `q ≥ 4`: **vacía**. N1 no dice nada.

Testigo: todo `T` de spread 1 y orden `q ≥ 4` (verificado `spr(T[K₂]) = spr(T[2K₁]) = 2` en todas las
muestras de `gb_twin.jl`). Por el lema de sustitución `F(T[K₂]) ≥ 2F(T)`; la cota superior en `F`
no la tengo. Medido (`twin.log`, `|H| = 12..22`, 192 `T` y 384 hosts): `h₁/|H| ∈ [0,64; 0,95]` y
`F(H)/F(T) ≤ 2,4`. ⚠ Trampa del `m` chico: no decide nada; sólo muestra que el caso existe y que
N1 no lo cubre. **El blow-up por gemelos de un terminal es un candidato a gadget de TC-2 que sigue
abierto**, y el equipo gadget de la ola 4 debería saberlo.

### Menores

- **m-N1.** C2 §5.2, prueba de (2): `Ψ(G)/Ψ(H) = q·s_G/spr(H)` debe ser `q·spr⁺(G)/spr(H)`
  (difieren si `s_G = 0`). La desigualdad final está escrita con `spr⁺` y es correcta.
- **m-G4S.** «Vale exactamente una de (a)–(d)» falla para los regulares con `Δ ≤ 1` o `Δ(T̄) ≤ 1`
  (`I_M`, `K_M`, matching perfecto, su complemento): cumplen (a) y (b). Basta leer (b)–(d) para `T`
  no regular, como hace la prueba. Instrumento: (b), (c), (d) son mutuamente excluyentes y cubren
  todo `T` no regular en el exhaustivo y en el muestreo.
- **m-G3a.** §1.3: «densidad `≥ ½ − o(1)`» es más débil de lo que vale: AKS define densidad
  `|E|/C(|V|,2)` (p. 1 del PDF, leído en este gate), así que `max(q, 1−q) ≥ ½` exacto y Thm 1.2 se
  aplica con `p = ½` sin pérdida.
- **m-G3b.** §1.4(ii) es asintótico con umbrales enormes: con `C = 1` la rama densa da
  `Δ/δ ≤ 1 + 0,1` recién en `m ≥ 10¹⁹`, y `1 + 0,01` en `m ≥ 10³⁰` (`gb_g3.py`). No cambia la
  conclusión (es un enunciado `n → ∞`).
- **m-C6a.** C6 asume `s > 0` implícitamente (se divide por `s`); con `s = 0` no hay resistencia.
- **m-C6b.** La columna «desvío `L¹` rel. del contraste» de la tabla de E §6 depende del `μ`
  óptimo elegido (el dual no es único): en `Q_8` bent obtengo `R_V/m = 0,1250` igual que el autor,
  pero desvío `0,1429` contra `0,1250`. Es un dato del certificado, no un invariante del host.

## 2. Relectura de las pruebas (línea por línea)

**N1.** `deg_H(x,v) = n·deg_Q(x) + deg_G(v)` ⟹ `spr(H) = n·spr(Q) + s_G`. (1) Misma traza `T` en
todos los módulos: grado `deg_Q(x)|T| + deg_{G[T]}(v)`, spread `spr(G[T])`, y `s(H) = s_G`,
`m/h_D(H) ≤ n/h_D(G)` ⟹ `A(H) ≥ A(G)`. (2) Dos módulos: `2G` o `G∨G`, orden `2n`, spread `s_G`;
`D = spr⁺(G) < s`; despejar `A ≤ a` da `s/D ≤ (q/2)^{1/(1−a)}` y `Ψ(G)/Ψ(H) = qD/s`. Correcto.

**G4-S.** Criterio de un borrado (spread 2 sii queda un `B` no vecino y un `A` vecino), conjuntos
`P`, `Q`, y los pasos (i)–(iv) rehechos: (i) si `A ∩ P = ∅` todo `b` tiene grado `M−1`; (ii)
`|B| ≤ d+1`; (iii) `B ⊆ Q`, clique, `d+2−|B|` vecinos en `A`; (iv) `d ∈ {|B|−1, |B|}`; el primero da
`|A|(|B|−1) = |B|` ⟹ `P₄`, el segundo `M = d+2`. Sin huecos.

**G3.** §1.3: la traducción `spr ≤ εδ ≤ ε|Y|` vale en `H` y en `H̄` (spread invariante por
complemento). §1.4(i): mientras sigue, `κ^{k−1}m_{k−1} > C√(m_{k−1} ln m_{k−1})` ⟹
`m_{k−1} ≥ κ^{−2(k−1)}`; minimizar `max(κ^{−2j}, μ₀^j n)` da `n^c` con
`c = 2ln(1/κ)/(2ln(1/κ)+ln(1/μ₀))`. §1.4(ii): rama densa `Δ/δ ≤ Δ/(Δ − C√(m ln m))`, rama rala
Turán `m/(Δ+1)`; el independiente cuenta como regular. §1.5: `θ ≤ κμ`, `ρ = μ`,
`a = ln(1/κ)/ln(1/(κμ))`, creciente en `μ`. Los enunciados de AKS citados (Thm 1.2, 1.3, 1.4,
Prop 1.5) coinciden con el PDF `documentos/factory_2026-11-13/P/aks_0710.2106v2.pdf`, p. 2.

**E.** L0: `d_B = d − e_out` y rango de una diferencia. L1: Hoeffding con `deg_Y(v) ≤ Δ(H[Y])`
sumandos, `2t_Y²/Δ_Y = ln(4|Y|)` da `1/(2|Y|)` por vértice; la unión da `≤ ½`; `|S|` falla con
`≤ e^{−2}`; `½ + e^{−2} < 1`. T2: `OPT*` se alcanza (es `max_U LP_U`, y el óptimo de `LP_U` es
factible para `OPT*` aunque achique el soporte); escalado `(1−2t/D)`, `t_Y ≤ t`;
`⌊s/2⌋ − 2t ≥ (s/2)(1−τ)`. C3: L1 con `a = (D−2t_Y)/σ`. C4: `σ > ⌊s/2⌋` por resistencia, `a ∈ (0,1)`
porque `⌊s/2⌋ > 2t`; despeje correcto, también la recíproca. Dualidad: cambio `p = (1+g)/2`,
`γ = 2c − a_U`, multiplicadores, los dos coeficientes de un vértice suman `2W ≥ 0` ⟹ soportes
disjuntos; dualidad fuerte con `p = 0` factible. T5: `LP_U ≤ OPT* ≤ (h+√m)/(1−τ)`. C6:
`1ᵀAμ = sM − D(μ)` y `|1ᵀAμ − m| ≤ ‖1 − Aμ‖₁`; (1)–(3) salen. El cambio `Δ → Δ*` vale para
selección uniforme (C3, C4) porque `Δ(H̄[Y]) ≤ m−1−δ(H)`. Sin hallazgos fuera de los menores.

## 3. Números reproducidos (autor contra GB)

| Objeto | Autor | GB | Script / log |
|---|---|---|---|
| N1: pares `(Q,G)` sin violación de (1)/(2), `q ≤ 6`, `n ≤ 5`, `|H| ≤ 20` | (sin cómputo) | 2.484 pares, 0 fallas; la cota (2) se alcanza con igualdad (margen mínimo 0) | `gb_n1.jl` / `n1.log` |
| G4-S: grafos etiquetados de spread ≤ 1, `M = 4..7` | 32; 264; 3.382; 83.658 | 32; 264; 3.382; 83.658 | `gb_g4s.jl` / `g4s_exh.log` |
| ídem, no regulares | 24; 250; 3.210; 82.726 | idénticos | ídem |
| G4-S: `h₂` exacto | `M−1` fuera de (b), 0 en (b); `P₄` a `M = 4` (12) | igual, y **nuevo** `M = 8` etiquetado: 3.730.344 de spread ≤ 1, 3.684.408 no regulares, 1.316 en (b) con `h₂ = 0`, 3.683.092 con `h₂ = 7` | ídem |
| G4-S muestreo `M = 9..40` | (familias propias de G4) | 64.000 grafos de spread 1 exacto, 0 sin clase, 0 no exclusivos | `g4s_rand.log` |
| G3 §1.4(i): `c(κ=½, μ₀=½)` | fórmula | 0,666667; adversario 4.800 casos, 0 violaciones, `min (ln(final/μ₀)/ln n)/c = 1,0016` | `gb_g3.py` / `g3_vm.log` |
| G3 §1.3: `log₁₀ c(ε)` | fórmula | `−431,2` (ε=0,5); `−17.748,6` (ε=0,1) | ídem |
| G3 §1.5: exponente del paso | «minúsculo» | `a = 1,365·10⁻⁴` (`κ = γ = ½`) | ídem |
| E §2: grafos etiquetados `n = 7`, `s ≥ 2` | 2.013.494 | 2.013.494 | `gb_banda.jl` / `banda.log` |
| E §2: sin banda admisible `≥ m/2`, `n = 4..7` | 0; 0; 0; 84.700 | 0; 0; 0; 84.700 (y 0 fallas de L0) | ídem |
| E §2: testigo `[98,57,56,22,14,7,1]` | `s=3`, banda 1, `h=5` | `s=3`, banda 1, `h=5` | ídem |
| E §2: cografo `[1988,…,63]` | `s=2`, banda 1, `h=10` | `s=2`, banda 1, `h=10` | ídem |
| E §6 dualidad primal/dual | error `8,9·10⁻¹⁶` | 1.500 casos (`n ≤ 25`, `U`, `W` al azar, `W` no entero incluido): `1,8·10⁻¹³` | `gb_lp.py` / `lp.log` |
| E §6 estrella `K_{1,39}` | `LP_V/m = 0,5250`, `R_V/m = 0,0500` | 0,5250; 0,0500 | ídem |
| E §6 `Q_t` bent, `t = 8, 32` | `R_V/m = 0,1250; 0,0312` | 0,1250; 0,0313 (`= 1/t`) | ídem |
| C6 (1)–(3) | — | 397 grafos aleatorios con `R_V/m < 1`: 0 violaciones; `Q_8`, `Q_32`: se cumplen | ídem |
| T2/C3/C4 en `H_r(I_n)` (`h` exacto por C2 T1) | — | `m = 1000, 2000`, `s > 4t+1` sí: C3 `241 ≤ 510`, `624 ≤ 1010`; T2 con `LP_V ≤ OPT*` se cumple; L1 éxito 198/200 y 199/200; C4 `min Ψ(Y)/cota = 1,96; 1,57 > 1` | ídem |
| `h_D ≤ OPT* = max_U LP_U`, `LP_V ≤ OPT*` | — | 102 pares `(G, D)`, `n = 4..7`, todos los `U`: 0 violaciones | ídem |

## 4. Instrumento

| Archivo | Qué hace |
|---|---|
| `gb_common.jl` | grafos como filas `UInt32`, spread de inducidos, perfil exacto `h_D` por subconjuntos, `A(H)`, representantes no etiquetados, sustitución `Q[G]` |
| `gb_n1.jl` | N1 sobre todos los `(Q,G)` no etiquetados, `q ≤ 6`, `n ≤ 5`, `|H| ≤ 20` |
| `gb_twin.jl` | blow-up por gemelos `T[K₂]`, `T[2K₁]` (G-N1b) |
| `gb_g4s.jl` | G4-S: exhaustivo etiquetado `M ≤ 8` con `F`, `h₂` exactos; muestreo `M = 9..40` por Havel–Hakimi + 2-switches |
| `gb_banda.jl` | L0 en todas las bandas y conteo de E §2 |
| `gb_lp.py` | LP primal `LP_U` y dual de E §6 como LP separado (HiGHS); `OPT*` por enumeración de soportes; C6; T2/C3/C4/L1 en `H_r(I_n)` |
| `gb_g3.py` | cuentas de G3 §1.3–1.5 (sólo stdlib, sin escritura) |
| `run.sh` | lanzador de la VM |

Corridas en la VM: todas terminaron en minutos; logs bajados a `codigo/factory_2026-11-13/GB/`.
Al cerrar no quedó ningún proceso de GB vivo (verificado con `pgrep -u azureuser -af "gb_|run.sh"`;
el único proceso Julia de la VM era `GA_bruto.jl`, de otro frente, y no se tocó).

**No cubierto.** No busqué en la literatura N1 ni G4-S. No gateé T1, REG, T2, T3 ni COR de C2 (no
eran el encargo). N1 se verificó sólo hasta `|H| ≤ 20`; G-N1a y G-N1b son de lectura de la prueba,
y el testigo de G-N1b es estructural (la cota es vacía), no una obstrucción medida.

## 5. PRUEBA re-ejecutable

Comando (local, sin intérprete de shell, sin escribir archivos, < 1 s):

    C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe -I D:\Apps\Teorema\codigo\factory_2026-11-13\GB\gb_g3.py

Reproduce las cuentas de G3 §1.3–1.5. Salida obtenida el 13/11 (0,43 s), líneas clave:

    eps=0.5   log10 c(eps) = -431.2
    casos: 4800; violaciones de 'orden final >= mu0 n^c / ln n': 0
    min (ln(final/mu0)/ln n)/c sobre los casos = 1.0016 (G3: >= 1 salvo el factor ln m)
    c(kappa=0.5, mu0=0.5) = 0.666667
    primer m = 10^k con Δ/δ <= 1+0.1 en la rama densa (C=1): k = 19
    kappa=0.5 gamma=0.5: eps=kappa*gamma=0.25, log10 mu0 = -2,204.5, a = 1.365e-04
    a(mu) creciente en mu (kappa=1/2, grilla): True
    a(ρ=mu, θ=kappa*mu) = 0.365368 vs ln(1/k)/ln(1/(k mu)) = 0.365368

La misma salida se obtuvo en la VM (`g3_vm.log`).
