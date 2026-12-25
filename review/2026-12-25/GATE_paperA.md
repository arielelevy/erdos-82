# Gate de lectura del paper A · `paper/retencion/main.tex` · 25/12/2026

**Quién:** un agente, Claude Fable 5.2, solo, sin subagentes. **Es el gate de un agente**: no sube etiquetas ni
reemplaza el gate de varios agentes. No se tocó ningún `.tex`.

**Qué había visto antes de leer:** `AGENTS.md` (se carga solo) dice que la hipótesis (i) es falsa, que los
testigos son `H_r(K_1)` y un grafo aleatorio de spread 2 dado McKay 2011 Teor. 3, que hubo una revisión ciega
de Opus 5.6, y que el paper se reescribió. También dice, de agosto, que el «paso 1» hacia el Lema 4.5 quedó
refutado. La cabecera del `.tex` nombra `REVISION_paperA_hipotesis_i.md` y `PROPUESTA_cambio_paperA.md`. No
abrí `INFORME_paperA.md`, `REVISION_paperA_hipotesis_i.md` ni `PROPUESTA_cambio_paperA.md` antes de escribir
las secciones 1 a 4. La sección 5 (cotejo) se agregó después.

**Método:** leí el `.tex` entero (834 líneas) y rehíce cada cuenta. El Teor. 3 de McKay se cotejó contra el
texto del artículo (`.temp/A/pdf/mckay2011.txt`, arXiv:1002.3018v2). Cuentas de segundos con `python`.

## 1. Veredicto global

**La parte negativa PASA. La parte condicional de §4.3 NO PASA como está escrita.**

- `thm:explicit`, `lem:degseq`, `thm:nostep` y `cor:retention` (Teor. 2.2, Lema 2.3, Teor. 2.4, Cor. 2.5):
  **PASAN**. Rehice las pruebas y no encontré un paso que falle. El Teor. 3 de McKay dice lo que el texto usa.
- `thm:types` (Teor. 4.8) **sigue condicional** y ninguna etiqueta subió con la reescritura. Pero uno de los
  dos lemas que asume, el Lema 4.5 (`lem:window`), **es falso como está enunciado** cuando `q ≠ ½` (H1). Es el
  mismo defecto que tenía la hipótesis (i): un condicional sobre un supuesto falso. Además el mismo teorema
  afirma sin prueba una cota incondicional `m^{2/3−o(1)}` (H2), y su esquema de prueba no dice cómo cierra el
  segundo momento (H3). Los tres defectos ya estaban en el texto de agosto (`ae910a3`): no los introdujo la
  reescritura.
- La §2 de `paper/unificado/main.tex` es **idéntica** a la del paper A (comparadas sin espacios: 11.515
  caracteres iguales). Las §3 y §4 del unificado difieren en redacción y heredan H1, H2 y H3.

Hallazgos: 1 bloqueante para `thm:types` (H1), 2 graves (H2, H3) y 8 menores.

## 2. Veredicto por enunciado

Numeración del PDF (13 páginas).

| Enunciado | Veredicto | Motivo (cuenta rehecha) |
|---|---|---|
| **Teor. 2.2 (`thm:explicit`)** | **PASA** | Ver §2.1. Fuerza bruta en `H_2`, `H_3`, `H_4`: la cota de (a) es exacta para todo `t`. |
| **Lema 2.3 (`lem:degseq`)** | **PASA** | Ver §2.2. Cita cotejada. |
| **Teor. 2.4 (`thm:nostep`)** | **PASA** | Ver §2.3. |
| **Cor. 2.5 (`cor:retention`)** | **PASA** | Con `s=2`, `w=1`: todo inducido con `≥ ρm` vértices tiene spread `≥ 2 > ½·2`. |
| Remark 2.6 (variantes) | PASA | `w = ⌊θs⌋ < s`; el caso `s=2`, `w=1` excluye `max(1, θ·spr)`. La variante `spr > |V|^β` queda declarada sin decidir. |
| Remark 2.7 (implicación) | PASA | `⌈log n/log(1/θ)⌉` pasos dan orden `≥ ρ·n^{1−1/p}`. Dice que (i) es falsa. |
| Problema 2.8 | PASA | Abierto; no se afirma nada. |
| Prop. 3.2 (a) | PASA CON ARREGLO (menor, H5) | La cota superior sale. La inferior «`ρs − o(s)`» pide perfil liso a toda escala, no a una `β` fija. |
| Prop. 3.2 (b) | PASA | La identidad sale. `E[D_u − d̄·deg u | deg u] ≈ deg u·(1+p−2deg u/m) = (1−p)deg u(1+o(1))`. Es «proof sketch» y lleva una frase medida (H6). |
| Remark 3.3 | PASA CON ARREGLO (menor, H4) | «does halve the spread» no vale en general. |
| Teor. 4.1 (`thm:band`) | PASA CON ARREGLO (menor, H7) | La cota `spr(G[B]) ≤ |B|·Lw + O(√(wm log m))` sale. Dos descuidos de redacción. |
| Lema 4.3 (`lem:sel`) | PASA como esquema | Columnas de norma `≤ σ`; Banaszczyk; `lindisc ≤ 2·herdisc`. Fuentes sin cotejar. |
| **Lema 4.5 (`lem:window`), asumido** | **NO PASA** | Falso para `q ≠ ½` (H1). |
| Lema 4.6 (`lem:windowlower`), asumido | SIN DECIDIR | No encontré contraejemplo. Sigue asumido. |
| **Teor. 4.8 (`thm:types`)** | **NO PASA como está** | Condicional sobre 4.5 (H1); frase incondicional sin prueba (H2); el esquema no cierra el segundo momento (H3). |
| Remark 4.9 | SIN DECIDIR | Depende de 4.8 y de un tercer supuesto. Lo dice. |
| §4.2 (mecanismo atómico) | PASA | Brecha `m/8 − x/4`; `x = m/4`; retención `¾`. Dice que es de ese host. |
| §5 (cómputo) | PASA en lo recalculable | Fracciones de la tabla; `β² = 0,504`; pendientes `2,12` y `2,05`; `0,536`; `2^{-6} = 0,016`. Datos crudos sin revisar. |

### 2.1 Teor. 2.2

Grados inducidos con `(a,b,c,d)` vértices en `V_1..V_4`: `b`; `a+b+c−1`; `b+c+d−1`; `c`.

- (a) Si `a,b > 0`: `a+c ≤ t+1`. Si `c,d > 0`: `b+d ≤ t+1`. Cuatro bloques: `≤ 2t+2`. Tres bloques: `d=0` da
  `a+c ≤ t+1`, `b ≤ r`; `b=0` da `c+d ≤ t+1`, `a ≤ r`; en los dos, `≤ r+t+1 ≤ max(2r, 2t+2)`. Dos bloques o
  menos: `≤ 2r`. Completo.
- (b) `⌊(2r−1)/2⌋ = r−1`; la clique `V_2 ∪ V_3` tiene `2r` vértices. `H_2`: 8 vértices, spread 3.
- (c) `max(½, θ + (1−θ)/(2r)) < ρ` sii `ρ > ½` y `r > (1−θ)/(2(ρ−θ))`.
- Control: enumeración de todos los subconjuntos de `H_2`, `H_3` y `H_4`. El máximo con spread `≤ t` coincide
  con `max(2r, 2t+2)` en todos los `t`.

### 2.2 Lema 2.3 y el Teor. 3 de McKay

**Cita cotejada.** McKay, arXiv:1002.3018v2, Teor. 3: con `a,b > 0`, `a+b < ½`, si `d_j − d, x_j = O(n^{1/2+ε})`,
`X = O(n^{1+2ε})` y `min{d, n−d−1} ≥ n/(3a log n)`, entonces
`G(d,X) = √2·Ĝ(d,X)·exp(¼ − R_2²/(16A²n⁴) + λX²/((1−λ)n²) − D/(2An²) + O(n^{-b}))`, con
`Ĝ(d,0) = (λ^λ(1−λ)^{1−λ})^{C(n,2)}·∏ C(n−1,d_j)`, `A = ½λ(1−λ)`, `R_2 = Σ(d_j−d)²`. Con `X = 0` es lo que el
texto escribe. El artículo dice que el caso `X = 0` es de McKay–Wormald con error algo más débil.

- Hipótesis: `|e_v − ē| ≤ 2B` y `ē = k/2 + O(1)`. Se cumplen.
- Factor exponencial: `R_2 ≤ 4B²k`, así que `R_2²/(16A²k⁴) = O(k^{-2})`. Es `Θ(1)`.
- `C(k,2)·log(λ^λ(1−λ)^{1−λ}) = −C(k,2)·ln 2 + O(1)` porque `λ − ½ = O(1/k)`.
- Probabilidad: `Θ(1)·2^{−k(k−1)}·∏C(k−1,e_v) = Θ(1)·∏[C(k−1,e_v)·2^{−(k−1)}]`, y cada factor es
  `β_0 k^{-1/2}(1+O(1/k))`. El producto de `k` factores `(1+O(1/k))` es `Θ(1)`.
- Uniformidad: el lema pide la constante uniforme en todas las sucesiones con `|e_v − k/2| ≤ B`. Sale de leer
  el `O(n^{-b})` de McKay como uniforme dadas las constantes de las hipótesis, que es la lectura habitual. El
  texto no lo dice (H11).
- La mención de KSW, Teor. 2.1, queda **sin cotejar**: no hay copia en el repo.

### 2.3 Teor. 2.4

- Grados `d_v ∈ {c,…,c+s}` con suma par: existen. `Pr[D] ≥ C^{-1}(β_0/√m)^m` por el lema con `B = s+1`.
- **Caso A** (`t ≤ T_0`). Los `b_v` son independientes entre sí y de `X[S]`. Los grados `d_v − b_v` distan de
  `k/2` a lo sumo `T_0/2 + s + 1`: el lema se aplica con esa `B`, que depende de `ρ, s, w`. `Σ_j q_j ≤ w+1`
  porque cada entero cae en `w+1` ventanas; media aritmética y geométrica; cada valor lo toman
  `≥ m/(s+1) − C` vértices de `S`. Razón `β_0^{-t} m^{t/2}(m/k)^{k/2} ≤ C m^{T_0/2}`. Total
  `C m^{3T_0/2+1}((w+1)/(s+1))^m → 0`.
- **Caso B** (`t > T_0`). `max_x Pr[Bin(j,½) = x] ≤ 1/√(j+1)`: comprobado para `j ≤ 400` y vale siempre
  (`C(2n,n)/4^n ≤ 1/√(3n+1)`). Tres grupos de aristas disjuntos, expuestos en orden:
  `(w+1)^k/√(k!)`, `(t+1)^{-k/2}`, `1/√(t!)`. `m^m k^{-k} t^{-t} ≤ 2^m`. Queda
  `C m·(2·√2·(w+1)√e/β_0)^m·T_0^{-ρm/2} = C m K^m T_0^{-ρm/2} ≤ C m 2^{-m}`.
- Los dos casos cubren todo `S` con `|S| ≥ ρm`. La consecuencia: spread `≤ 2θ < 2` es spread `≤ 1`.
- No usa la pendiente, ni `ρ ≤ ½`: vale para todo par.

## 3. Hallazgos

**H1 · bloqueante para `thm:types` · l. 558–565 (y l. 589–612).** El Lema 4.5, asumido, es **falso** para
`q ≠ ½`. Su hipótesis admite el modelo homogéneo `p_uv ≡ q' = q + w/2` (o `q − w/2`) y vale «para toda
sucesión de grados». Con `d` la sucesión `d^*(k,q')`-regular, la probabilidad es `p_k(q')`. Por la fórmula de
McKay–Wormald, `p_k(q) = Θ(1)·(2πq(1−q)k)^{-k/2}`, así que

`p_k(q')/p_k(q) = Θ(1)·(q(1−q)/(q'(1−q')))^{k/2} = exp((2q−1)·wk/(4q(1−q))·(1+o(1)))`.

Con `w√k = L` el exponente es `(2q−1)L√k/(4q(1−q))`: del lado que aleja de `½`, crece como `√k` y supera a
todo `C(L,p_0)·k^{O(1)}`. Numérico, con `L = 1` (fórmula de McKay–Wormald con `d^*` redondeado):

| `q` | `k = 10^2` | `10^3` | `10^4` | `10^5` |
|---|---|---|---|---|
| 0,5 | 0,45 | 0,64 | 0,50 | 0,60 |
| 0,6 | 2,62 | 7,35 | 21,39 | 66,74 |
| 0,7 | 5,59 | 16,17 | 48,44 | 151,20 |

(logaritmo del cociente; `5·log k` vale 23, 35, 46, 58). En `q = ½` el testigo no refuta nada. La banda de
`thm:types` tiene densidad `W(c,c)`, en general distinta de `½`. **Arreglo propuesto:** reemplazar `p_k(q)`
por `max_{|q'−q| ≤ w/2} p_k(q')`, o agregar el factor `e^{C(L,p_0)√k}`, y rehacer el esquema del Teor. 4.8
con esa pérdida (ver H3). Mientras tanto, la fila de la Tabla 1 y el resumen deberían decir que uno de los dos
supuestos necesita reformularse.

**H2 · grave · l. 592–594 y l. 500–503.** El Teor. 4.8 afirma: «For hosts with nearly constant degree function
the bound `F ≥ m^{2/3−o(1)}` holds unconditionally on those lemmas by KSW-type counting at homogeneous
density». Función de grado constante no es densidad homogénea: `W(x,y) = ½ + ¼cos 2π(x−y)`, que el propio
texto pone de ejemplo, tiene probabilidades entre `¼` y `¾`. KSW trata `G(n,½)`. No hay prueba ni cita que dé
`m^{2/3−o(1)}` para esos hosts, y el manuscrito v3 obtiene sólo `c√n` para el modelo por tipos. **Arreglo:**
sacar la frase del teorema, o limitarla a `W ≡ ½` con la cita exacta. La misma afirmación está en la remark
que sigue al Teor. 4.1.

**H3 · grave · l. 597–612.** El esquema de prueba del Teor. 4.8 dice que el costo `e^{-C y}` del primer momento
(Lema 4.6) queda «absorbed by the `ω(1)^y` growth of the homogeneous expectation». Eso alcanza para que la
esperanza tienda a infinito, no para Chebyshev. En el segundo momento los pares con solapamiento `i ≥ 2` pesan
`≈ (y²/M)^i/i!`, y una cota superior de la probabilidad conjunta normalizada con `p_y(q)` (Lema 4.5) contra un
primer momento `≥ e^{-Cy}p_y(q)` deja un factor `e^{Cy}` que el peso `(y²/M)^2 = m^{-4ε}` de `i = 2` no
absorbe. El texto no dice cómo se cierra esa brecha. No tengo el artículo de KSW para ver si su argumento la
evita: **sin decidir**, pero el esquema escrito no es una prueba, y la Tabla 1 dice «conditional on the above»
como si lo fuera. **Arreglo:** poner «conditional; proof outlined» en la tabla y escribir el segundo momento,
o enunciar las dos cotas contra la misma normalización.

**H4 · menor · l. 430–432.** «a band of mass exactly ½ selects one atom and does halve the spread». El spread
de `G[S]` no lo fija el perfil de grados de `G`. En `H_r`, que es un perfil de dos átomos, cada átomo induce
spread 0 (clique o independiente). **Arreglo:** decir en qué host, o hablar del ancho de grados en `G` y no
del spread del inducido.

**H5 · menor · l. 379–384, 391–393, 413–416.** La cota inferior `ρs − o(s)` de la Prop. 3.2(a) usa niveles de
ancho `o(s)`, y la definición de `β`-liso sólo controla intervalos de ancho `βs` con `β` fija. Con `β` fija
sale `ρ(1−2β)s − O(√(m log m))`. **Arreglo:** pedir el perfil liso a toda escala, o enunciar con `(1−2β)`.

**H6 · menor · l. 156 y 407–408.** La Tabla 1 pone «proved» para la Prop. 3.2 y la Remark 3.3. La prueba es
«Proof sketch», la (b) incluye dentro del enunciado una frase medida («measured to be negligible») y la
Remark 3.3 es un argumento informal (H4). El unificado ya sacó la frase medida a una remark aparte.
**Arreglo:** copiar ese cambio y poner «proved (sketch)» en la tabla.

**H7 · menor · l. 466–470 y 478.** En el Teor. 4.1: (i) «slope `2 − o(1)`» pide `w → 0`; con `w` constante la
pendiente es `2 − log(1/η)/log(1/w)`. (ii) `E[deg_B(v)] = wm·g_{W,B}(x_v) + O(1)` no es cierto con tipos
aleatorios: el error es `O(√(wm log m))`. No afecta, porque la variación en `v` de `Σ_{u∈B} W(x_v,x_u)` es
`≤ |B|·Lw` directamente. (iii) «equivalently, `spr(G) = Θ_η(Lm)`» es consecuencia, no equivalencia.

**H8 · menor · l. 84–88, 453–456, 734–747.** Sin cotejar, no hay copia en el repo: el kernel de AKS
(`p(x) = ¼ + x/2`, multiplicativo), su Teor. 1.2, su Prop. 1.5 (`7Kn/log n`), la cota
`n^{ε²/(250 ln(1/ε))}`, la de Bollobás y el Teor. 1.1 de KSW (`2n^{2/3}`). Ninguna entra en una prueba. La
densidad `sech² x/(2 tanh T)` y `σ(X_i+X_j)` de Dyson–McKay sí están cotejadas.

**H9 · menor · l. 119, 452–456.** «a family containing … the constructions of AKS and DM». La de AKS usa una
grilla de tipos, no tipos aleatorios; el texto lo dice entre paréntesis en l. 456. Alcanza con decir «after
replacing the grid by random types» en el ítem 3 de la introducción.

**H10 · menor · l. 804–805, 828–829.** Bloom figura «accessed August 2026» y el texto describe el estado de
diciembre. McKay se cita sólo por arXiv; creo que salió en Combin. Probab. Comput. 20 (2011), sin cotejar.

**H11 · observación · l. 241–243.** Decir que la constante del Teor. 3 de McKay es uniforme en la familia.
Y en l. 679–680, «subadditive under deletion» es vago: lo que vale es que borrar un vértice cambia el spread
en a lo sumo 1.

## 4. Qué no se verificó

- La **prueba interna** del Teor. 3 de McKay: sólo cotejé el enunciado.
- KSW (Teor. 1.1, 2.1, 5.1, Lemas 2.2 y 3.1, ecuación (3)), AKS, Banaszczyk, LSV, Liebenau–Wormald (sólo vi
  que existe su Lema 2.2), KSSS, Liu, CGMS, HHKK: **sin cotejar**.
- El Lema 4.6 y la Remark 4.7: ni probados ni refutados.
- Los datos de §5: la serie de retención, las 108 instancias, la Tabla 2, los presupuestos. Sólo recalculé lo
  que sale de los números impresos.
- Que no exista ya en la literatura el Teor. 2.2 o el 2.4 (el texto no reclama prioridad).
- El PDF: extraje el texto de `paper/retencion/main.pdf` (13 páginas); sin `frac`/`ceil` sueltos ni `??`. No
  miré las páginas como imagen. No compilé.
- Del unificado sólo comparé las §2, §3 y §4 con el paper A; el resto no se leyó.

## 5. Cotejo con los informes previos (hecho después de escribir §1 a §4)

Abrí `INFORME_paperA.md` y `REVISION_paperA_hipotesis_i.md` enteros, y de `PROPUESTA_cambio_paperA.md` sólo las
líneas que nombran `thm:types`.

- **Parte negativa: coinciden.** La revisión de Opus 5.6 rehízo el argumento con los mismos pasos (ventanas,
  `(m/k)^{k/2} ≤ e^{t/2}`, tres grupos de aristas, `K`, `T_0`) y la misma cota `max(2r, 2D+2)`. Su fuerza
  bruta y la mía son scripts distintos y dan lo mismo. Su pedido de `k ≥ k_0(B)` en el lema ya está en el
  `.tex`.
- **Un dato de la revisión que el `.tex` no usa:** `H_2` excluye todo `ρ > ½` para todo `θ < ⅔`, no sólo
  `θ = ½` (con `θ·3 < 2` el spread permitido es `≤ 1`). Lo comprobé: sale de (a) con `t = 1`. Es una mejora
  de redacción posible, no un error.
- **§4 nadie la había revisado.** `INFORME_paperA` §6 dice que `thm:band`, `lem:sel` y `thm:types` «no se
  volvieron a probar», y la revisión dice que sólo verificó que no usan (i). **H1, H2 y H3 caen justo ahí y no
  figuran en ningún informe previo.** Tampoco H4, H5 y H7.
- **Lo que `INFORME_paperA` dice haber leído y yo no pude:** el Teor. 1.2, la Prop. 1.5 y el núcleo de
  Alon–Krivelevich–Sudakov, y las pp. 1–5 de KSW con su Teor. 2.1. Mi H8 queda como «cotejado por la autora,
  no en este gate».
- **Etiquetas:** `INFORME_paperA` §1 dice que ninguna subió. Lo confirmo contra `ae910a3`: el Lema 4.5, la
  frase de `m^{2/3}`, «Proof outline» y «conditional on the above» ya estaban así.
- **Pendientes que `INFORME_paperA` §5 anota y siguen en pie:** `fig_retention.pdf` sin uso y
  `ancillary/README.md` que todavía la nombra.

## 6. Control de la coordinadora (Opus 5.6, 25/12, no ciego)

- **H1, confirmado.** Rehíce el exponente `(2q−1)L√k/(4q(1−q))`. La fórmula de enumeración coincide con un conteo exacto mío
  para `k = 10, 14, 18`. Con `q = 0,7` y `L = 1`, el logaritmo del cociente es 477 en `k = 10^6`; el de `k^{10}` es 138.
  Con `q = 0,3` pasa lo mismo hacia el otro lado.
- **H2, confirmado leyendo el texto:** la frase no tiene prueba ni cita que la cubra. **H3:** coincido en que el esquema no lo
  explica; no lo decidí.
- **Otra salida para §4.3, sin aplicar:** el Teor. 1.4 del manuscrito v3 (`paper/v3/main.tex`, `thm:main`) usa el mismo modelo
  (`W` simétrica y Lipschitz con valores en `[p_0, 1−p_0]`, tipos uniformes) y da `F ≥ c√n` a.a.s. para todo `W` con `L > 0`.
  Es más fuerte que `m^{2/5−o(1)}`, no usa los Lemas 4.5 ni 4.6 y cubre también `½ + ¼cos 2π(x−y)`. Tiene gates de un agente,
  no está publicado y su orden ya lo anunció Charroin: habría que citarlo así.

ESTADO: PARCIAL. Los enunciados negativos (`thm:explicit`, `lem:degseq`, `thm:nostep`, `cor:retention`) PASAN
el gate de lectura de un agente, con McKay 2011 Teor. 3 cotejado. `thm:types` sigue condicional pero NO PASA
como está: el Lema 4.5 que asume es falso para `q ≠ ½` (H1), y hay dos graves (H2, H3). Sigue faltando el gate
de varios agentes.
