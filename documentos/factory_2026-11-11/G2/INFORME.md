# Frente G2 — Gate adversarial de la ola 3: Teorema B⁺ (A2 contra C) y cografos T1/T2/C1 (E2)

**Procedencia:** frente G2 de la ola 3 de la factory del 11/11/2026; autor claude (claude-fable-5-2);
fecha 2026-11-11. **Gate de UN agente, independiente de los autores** (no es gate multiagente).
Instrumento propio en `codigo/factory_2026-11-11/G2/`, escrito desde los enunciados. No se ejecutó
ningún script de A2, C ni E2. De E2 se **leyeron como datos**, sólo para comparar al final, sus
archivos de filas `dualD9/dualS_<δ>_<s>.txt` y su log `E2_exacto_D9.log`.
**Nada de este informe sube etiqueta en `MAPA.md`. #82, EST, P_L y Q siguen Abiertos.**
Todo el cómputo corrió en la VM `erdos3` (≤ 6 hilos); nada en la PC local.

## 0. Veredicto

| Blanco | Veredicto | Bloqueantes | Graves | Menores |
|---|---|---|---|---|
| **1. Teorema B⁺** (A2 §1.4) contra Teorema B (C §5.2) | **A2 tiene razón.** B⁺ es correcto: bastan `λ₀·a > 1` y `L·a > K`; la hipótesis `L·a^{D_B+1} > K` de C sobra y su «sólo si» es falso. El Teorema B de C sigue siendo verdadero (hipótesis de más) | 0 | 0 nuevos (confirmo el grave G1 de A2 **contra C**) | 3 (sobre la presentación de A2) |
| **2. E2: contraejemplo, T1, T2, C1** | **Correctos.** Contraejemplo de orden 17 confirmado; prueba de T1 releída sin hueco; `t(1,7) = 8951/15881` y las 1.482 filas reproducidos con generador, evaluador y LP propios; además coinciden **los 36 pares** de la tabla T2 | 0 | 0 | 3 |

No hay contraejemplo a ningún enunciado de los dos blancos.

---

## 1. Blanco 1 — Teorema B⁺

### 1.1 Quién tiene razón, y por qué

Relectura de las dos pruebas (C §5.2, A2 §1.4). Coinciden en todo salvo en la salida (X):

- **Parte común, correcta.** Fases; `m_{j+1} ≥ m_j^{a}/p`; `log m_j ≥ a^j log n − c'` con
  `c' = log p/(1−a)` (la inducción cierra porque `a·c' + log p = c'`); un host cualquiera de la fase
  `j` (terminal o no) tiene `log|H| ≥ a^{j+1} log n − a·c' − log(1/ρ)` (su predecesor no terminal tras
  `t−1` contracciones cumple `θ^{t−1} m_j > 1`).
- **El punto en disputa.** La salida (X) en la fase `j` es `F(H_i) > L·log|H_i|`. C la contradice con
  `F(H_i) ≤ F(G) ≤ K log n`; A2 con `F(H_i) ≤ F(G)/λ₀^j ≤ K log n/λ₀^j`.

**¿«F bajó `λ₀^j`» se puede usar contra la cota del host ORIGINAL?** Sí, y no hay ambigüedad entre
«host original» y «host actual»: la salida (X) es una afirmación sobre el `F` del host **actual**, y
la cota `F(H_i) ≤ K log n/λ₀^j` es una cota del host actual **deducida** de la del original por una
cadena de desigualdades verdaderas: cada descenso da `F(G_{k+1}) ≤ F(H)/λ₀` con `H` el host (en clase)
del que se desciende, y `F(H) ≤ F(G_k)` por monotonía en inducidos; las contracciones no suben `F`.
Lo comprobé además en la dirección que podría romperlo: el tope tras un descenso es
`min(cap, L·log|H|)/λ₀` (el host del que se desciende está en clase), que sólo puede ser **menor**
que `cap/λ₀`. C usa esa misma cadena dos renglones antes, para acotar el número de descensos
(`F(G_{D_B+1}) ≤ K log n/λ₀^{D_B+1}`), y la descarta en la salida (X): es una pérdida, no una
obstrucción. Con ella, (X) en la fase `j` exige

    L·a·(λ₀a)^j < K + L·(c' + log(1/ρ))·λ₀^j / log n,

falso para `n` grande porque `(λ₀a)^j ≥ 1`, `L·a > K` y `j ≤ D_B` (acotado en términos de `K, λ₀, a`).
La condición efectiva por fase es `L·a·(λ₀a)^j > K`: la fase 0 es la más exigente.

**¿El piso de Ramsey acota bien el número de fases?** Sí. Si hubiera descenso `D_B+1`:
`c₀(a^{D_B+1} log n − c') ≤ F(G_{D_B+1}) ≤ K log n/λ₀^{D_B+1}`, o sea
`(λ₀a)^{D_B+1}(1 − c'/(a^{D_B+1} log n)) ≤ K/c₀`; por definición de `D_B`, `(λ₀a)^{D_B+1} > 2K/c₀`, y el
paréntesis es `≥ ½` cuando `a^{D_B+1} log n ≥ 2c'`. El círculo «la cota de descensos presupone tamaño
y el tamaño presupone la cota» se cierra por inducción en el número de descensos (las cotas de
tamaño de las fases `≤ D_B` no usan la cota de descensos). Los umbrales (`N`, `m_L`, `2c'`) se pagan
con `n` después de fijar `K, L`. `D_B ≥ 0` porque `K ≥ c₀` bajo el supuesto de contradicción.
La cota `D_B` es **floja** (ver §1.2: en cuatro de los cinco casos no hay ningún descenso admisible).

**Conclusión.** B⁺ (Probado; ahora releído por un segundo agente, sigue sin gate multiagente) es
correcto. De C §5 se retira exactamente lo que A2 dice: el «sólo si `L·a^{D_B+1} > K`» de §0.5, la
lectura «gana contra `L = 10³`» de §5.1, la segunda mitad del registro §10 y el Corolario B2 como
exigencia (`ε(L) ≥ exp(−c√log L)`); queda en pie el mecanismo del reinicio (exponente `a^{d+1}` en el
tamaño) y que el esquema escalar no cierra con `λ₀a ≤ 1`.

### 1.2 Adversario escalar propio (`G2_b1_adversario.py`, log `G2_b1_adversario.log`)

Host = `(x = log|H|, cota de log spr, d)`; contracción `x −= log(1/ρ)`, spread `−= log 2`; descenso
`x −= log p`, spread reiniciado a `x`, `cap_d = K u/λ₀^d`, admisible sólo si
`max(1, c₀x') ≤ cap_{d+1}` (Ramsey sobre el resultado). En cada host, en orden: **(X)** `L·x < cap_d`
(victoria: sale de clase sin contradecir nada); **(N)** `x < log N = 10 ln 2` (victoria por tamaño
finito); **(T)** spread ≤ 1 (muere por Q). Diagnóstico aparte, que **no** es criterio:
`winC` = hay host alcanzable con `x/u ≤ K/L` (el criterio de C). Dos modos: **exhaustivo** sobre
todos los estados `(d, T₀, t)` alcanzables, y **tardía** (contraer hasta el último host vivo y
descender) para `u` enorme. Umbral `u*` explícito sacado de la prueba de B⁺ (función `ustar`).

**Los cinco casos de A2 (más sus dos filas con `ε = ¼`).** Exhaustivo a `u = 300, 700, 1400, 3000`
nats; tardía a `u = 10⁴, 10⁶, 10⁸, 10^{10}, 10^{13}`.

| caso | `ε, λ₀, p, K, L` | `λ₀a` | `L a` | `L a^{D_B+1}` | `u*` | exhaustivo | tardía | descensos alcanzados | ¿se dispara el criterio de C? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ½, 4, 2, 1, 1,8 | 2,340 | 1,053 | 0,616 | 67 | **pierde ×4** | pierde ×5 | **0** | no |
| 2 | ½, 3, 2, 1, 1,75 | 1,755 | 1,024 | 0,599 | 145 | **pierde ×4** | pierde ×5 | **0** | no |
| 3 | ½, 4, 2, 2, 3,5 | 2,340 | 2,047 | 0,701 | 145 | **pierde ×4** | pierde ×5 | 1 (`x_min/u = 0,342`) | **sí** |
| 4 | ½, 6, 2, 2, 3,45 | 3,510 | 2,018 | 1,181 | 373 | **pierde ×4** | pierde ×5 | **0** | no |
| 5 | ½, 8, 3, 3, 5,2 | 4,680 | 3,042 | 1,779 | 365 | **pierde ×4** | pierde ×5 | **0** | no |
| 6 | ¼, 4, 2, 2, 7 | 1,288 | 2,254 | 0,0025 | 2,4·10⁴ | gana sólo por (N) a `u ≤ 1400` (`u < u*`); pierde a 3000 | pierde ×5 | 4 (`x/u → a⁵ = 0,003458`) | sí |
| 7 (el de C) | ¼, 4, 2, 2/ln 2, 10³/ln 2 | 1,288 | 464 | 0,054 | 2,3·10⁵ | gana sólo por (N) (`u < u*`) | **pierde ×5** | 5 (`x/u → a⁶ = 0,0011131`) | sí |

En **ninguna** corrida hay victoria por (X). En el caso 7 el host final tiene `L·x = 1,606·u` contra
`cap₅ = 0,00282·u`: está dentro de clase por un factor 570, como dice A2. Coincide con A2 en los
siete veredictos y en los números (`0,342`; `0,0011131`; 5 descensos).

**Controles del otro lado** (falta una hipótesis): `L a < K` con `λ₀a > 1` (3 juegos): gana por (X)
en la fase 0 en todas las corridas, exhaustivas y tardías. `λ₀a < 1` (4 juegos, `L` hasta `10^{12}`):
gana siempre, por (X) o por hosts de orden acotado tras `≈ log log n/log(1/a)` descensos.

**Barridos aleatorios** (semilla fija): (C) hipótesis de B⁺ verdadera, exhaustivo a `u = u*` y
`1,7·u*` (con `u* ≤ 2500`): **400 corridas, 0 victorias**; de ellas **252 separan B⁺ de B**
(`L a^{D_B+1} ≤ K`), con hasta **6 descensos** alcanzados, y en **136** el criterio de C se dispara
(hay host con `x/u ≤ K/L`) y el de la prueba no. (D) hipótesis falsa, tardía a `u = 10⁹`:
**400 corridas, gana en las 400**.

Alcance: aritmética escalar en flotante. Verifica que las cotas de B⁺ son las del esquema y dónde
se rompe; no dice nada de disponibilidad de EST_libre en grafos. No corrí `λ₀a = 1` exacto.

### 1.3 Menores del blanco 1 (sobre A2 §1.4; ninguno toca el teorema)

- **m1.** De los «cinco casos que separan» de la tabla de A2, **cuatro (1, 2, 4, 5) no ejercitan el
  mecanismo en disputa**: Ramsey prohíbe ya el primer descenso (`c₀·x' ≤ K u/λ₀` es imposible con
  `x' ≥ 0,585u − log p`), la cadena es de fase 0 pura y el caso se reduce a C3/Teorema A (`L a > K`).
  Tampoco el criterio de C se dispara ahí. Separan la **fórmula** de C de la de A2 (la hipótesis de
  B falla y el adversario pierde), no los dos criterios de victoria. Los casos que sí discriminan son
  el 3 (un descenso), el 6 y el 7; el exhaustivo con `u ≥ u*` sólo cubre el 3. Lo suple el barrido
  (C) de arriba: 136 corridas exhaustivas con `u ≥ u*` donde los dos criterios difieren, hasta 6
  descensos.
- **m2.** `D_B` no es el número de descensos sino una cota floja (casos 1, 2, 4, 5: `D_B = 1`,
  descensos posibles 0; caso 7: `D_B = 8`, alcanzados 5). Por eso «`L a^{D_B+1} ≤ K`» no implica
  siquiera que la trayectoria `x → a^{D_B+1}` exista.
- **m3.** En la prueba de B⁺ la cota de tamaño correcta de un host cualquiera de la fase `j` es
  `a^{j+1} log n − a·c' − log(1/ρ)`; A2 escribe `− c'` (más débil, válido). Y conviene decir que la
  condición por fase es `L a (λ₀a)^j > K`, de modo que sólo la fase 0 es crítica.

---

## 2. Blanco 2 — cografos (E2)

### 2.1 (a) El contraejemplo de orden 17 — confirmado

`G2_k17.py` (aristas escritas a mano, test de `P₄` sobre todas las 4-uplas, recorrido de los `2^{17}`
subconjuntos, sin DP ni cotree; log `G2_k17.log`):

| Grafo | grados | `(δ, s, D)` | `P₄` inducido | `h` | `h` del complemento | máximo por ventana `a = 0..4` |
|---|---|---|---|---|---|---|
| `K_{4,4} ⊔ (I₃∨K₂) ⊔ K_{1,3}` | `1³ 2³ 3 4^{10}` | (1, 3, 1) | no | **10** `< 11 = ⌈51/5⌉` | 10 | 10, 10, 10, 8, 8 |
| `K_{4,4} ⊔ ((P₃⊔K₁)∨K₁) ⊔ K_{1,3}` | `1⁴ 2² 3² 4⁹` | (1, 3, 1) | no | **10** | 10 | 10, 10, 10, 8, 8 |
| `K_{4,4} ⊔ K_{1,4} ⊔ (I₂∨K₂)` | `1⁴ 2² 3² 4⁹` | (1, 3, 1) | no | **10** | 10 | 10, 10, 10, 8, 8 |

Los máximos por ventana coinciden con la cuenta a mano del autor (`4+3+3`, `4+3+3`, `6+4+0`, `8`).
E3f entero es falso. **No verifiqué** que 17 sea el orden mínimo ni que sean exactamente 6 testigos
(eso es el censo M1, fuera de este encargo).

### 2.2 (b) Relectura de T1

- **Lema 1** (`n ≤ 2Δ` en conexos): correcto (el lado menor del join ve todo el lado mayor).
- **Lema 2** (la unión disjunta suma ventanas): correcto. `spr(H[S]) ≤ D` ⟺ existe `a ≥ 0` con todos
  los grados de `H[S]` en `[a, a+D]`; los grados de `H[S]` son los de cada `C_i[S∩C_i]`; la ventana
  es **común** a todas las componentes y `S∩C_i = ∅` aporta 0 (`g_C ≥ 0` con el vacío permitido).
  El rango `a ∈ {0,…,δ+s}` no pierde nada (ningún grado supera `Δ`).
  **Control literal** (`G2_lema2.py`): 60 uniones al azar de componentes de 10 pares, orden ≤ 16,
  `h_D` por fuerza bruta sobre el grafo entero contra `max_a Σ_i g_{C_i}(a)` con filas por
  componente: **0 diferencias**; y `h(H) ≥ t(par real)·|H|` con el par real de la unión: 0 fallas.
- **`D = ⌊s/2⌋` del par real.** T1(i) vale para cualquier `(δ,s)` con grados en `[δ, δ+s]`, con el `D`
  de **ese** `s`; C1 lo aplica al par real `(δ(H), s(H))`, que es lo que hace falta para que `h_D`
  sea `h`. La tabla tiene los 36 pares con `δ+s ≤ 9`, `s ≥ 2`, así que el mínimo sobre la tabla cubre
  todo cografo con `Δ ≤ 9`, `s ≥ 2`. Correcto. (En el control de arriba el par real de la unión
  difiere a menudo del nominal: se usó el real.)
- **(ii), alcanzabilidad.** `λ_C = N·ν_C/|C|` da `Σ_C λ_C g_C(a) = N·Σ_C ν_C g_C(a)/|C|` y `|H*| = N`:
  correcto. Las cliques `K_{δ+1}`, `K_{δ+s+1}` están en `𝒞(δ,s)`: el ínfimo es `t`, quizá no alcanzado
  con el par exacto en general. En `(1,7)` **sí** se alcanza: la mezcla óptima contiene `K_{1,8}` y
  `K_{8,8}`, su par real es `(1,7)`.
- **Complemento.** `spr(H̄[S]) = spr(H[S])` para todo `S`, luego `s` y `h` son invariantes; el
  complemento de un cografo conexo de orden ≥ 2 es disconexo; `Δ(H̄) = m−1−δ(H)`. La frase «la
  constante de la clase es `inf_{δ,s} t(δ,s)`» y la cláusula `δ(H) ≥ m−10` de C1 son correctas.
- **Dualidad.** No hace falta creerla: cada lado se verifica por separado en racionales (§2.3).

Sin hallazgos en la prueba.

### 2.3 (c) Recomputo independiente de las filas y del LP

**Generador propio (`G2_gen.py`), distinto del del autor.** El autor complementa uniones de conexos
y filtra por grado después. Acá: cotree canónico internado, con **poda por grado** (una co-parte `P`
de orden `k` en un conexo de orden `n` necesita `Δ(P) ≤ Δ_max − (n−k)`), directo a los conexos con
`Δ ≤ Δ_max`. Controles:

1. sin poda, conexos + disconexos = A000084(`n`) y conexos = disconexos, `n ≤ 16`: 16/16;
2. lista podada = lista sin poda filtrada por `Δ ≤ 8`, como conjuntos, `n = 2..16`: 15/15
   (y `Δ ≤ 9`, `n ≤ 13`: 12/12);
3. grados recalculados de la adyacencia literal de cada grafo emitido: coinciden;
4. **completitud sin cotree** (`G2_p4.jl`): todos los grafos **etiquetados** de orden 2..8
   (`2^{28}` en `n = 8`), filtro conexo + sin `P₄` por test directo; número de cografos conexos
   etiquetados `1, 4, 26, 236, 2752, 39208, 660032` (7/7 contra la sucesión conocida); el conjunto de
   filas del par `(1,7)` de orden ≤ 8 que sale por esa vía (274 filas) es **igual** al del generador
   por cotree.

**Evaluador propio (`G2_filas.jl`): fuerza bruta pura.** Para cada grafo, recorrido de **todos** los
subconjuntos con popcount sobre la adyacencia literal; ningún DP, ninguna tabla de perfiles.

**LP propio (`G2_lp.py`).** HiGHS en flotante sólo para proponer soportes; después sistemas lineales
en `Fraction` y verificación exacta e independiente de `t_inf = min_C Σ_a μ_a g_C(a)/|C|` (con `μ ≥ 0`
racional) y `t_sup = max_a Σ_C ν_C g_C(a)/|C|` (con `ν ≥ 0` racional).

**Resultado en el par pedido `(δ,s) = (1,7)`, `D = 3`:**

| | G2 (este gate) | E2 (autor) |
|---|---|---|
| cografos conexos con grados en `[1,8]` (órdenes 2..16) | 3.047 | — |
| filas distintas, clave `(|C|; g(a))`, `a = −2..8` (la del autor) | **1.482** | **1.482** |
| conjunto de filas | **idéntico** (0 sólo-autor, 0 sólo-G2) | |
| `t_inf` | **8951/15881** | 8951/15881 |
| `t_sup` | **8951/15881** | 8951/15881 |
| mezcla óptima | orden 31.762, 6 tipos, **17.902 en las nueve ventanas** | idem |

`μ` óptima mía: `a=0: 6048, 1: 6435, 2: 1008, 3: 864, 4: 756, 5: 770` (sobre 15881). Las filas de la
mezcla son `K_{1,8}` y tres «estrellas engordadas» de orden 9, una de orden 10 con fila
`(4,6,6,8,8,10,10,10,10)` (`K_{2,2,2,2,2}`) y `K_{8,8}`: la descripción del autor.
(Sobre `a = 0..8` solamente hay 958 filas distintas; las 1.482 cuentan también las columnas `a < 0`
que el autor guarda en la clave. No cambia el LP: esas columnas están dominadas por `a = 0`, y lo
verifiqué fila por fila.)

**Fuera de encargo, mismo instrumento: los 36 pares de T2.** Generador con `Δ ≤ 9` (10.119 conexos de
orden 2..18, más `K₁`), fuerza bruta de todas las filas, LP exacto: en **36/36** pares el número de
filas, el **conjunto** de filas y el valor exacto `t_inf = t_sup` coinciden con `E2_exacto_D9.log`
(`g2run.log`, líneas `RESUMEN`). En particular: el mínimo de la tabla es `8951/15881` en `(1,7)`; los
pares con `t < 3/5` son exactamente los diez en negrita; `(5,3)` vale `3/5` exacto; `s = 2` no baja de
`240/383`. La mezcla de `(1,3)` de orden 208 da 118 en las cinco ventanas (`59/104`).

Con esto el **punto frágil 2 del autor queda cerrado para toda la tabla**, no sólo para un par: el
lado inferior ya no depende del DP de perfiles (todas las filas salen por fuerza bruta), y el punto
frágil 1 (completitud) tiene un segundo enumerador con poda distinta más el control etiquetado sin
cotree hasta orden 8.

### 2.4 Menores del blanco 2

- **m4.** El «1.482 filas» del informe es el número de filas distintas con la clave `a = −2..8`; el
  juego tiene 958 filas distintas sobre las ventanas que entran al LP. Conviene decirlo (no cambia nada).
- **m5.** Las `μ` óptimas no son únicas: en `(1,3)` el autor da `a=3: 9/104, a=4: 0` y este gate
  `a=3: 1/13, a=4: 1/104`, las dos con `t_inf = 59/104`. La observación (b) de §3 de E2 («los pesos no
  siguen una fórmula visible») hay que leerla con eso: los pesos concretos dependen del vértice que
  devuelve el solver.
- **m6.** T1(ii): el ínfimo con el par **exacto** se alcanza sólo si la mezcla óptima realiza los
  grados extremos; el enunciado lo cubre con el límite, pero «se alcanza» está verificado nada más
  que donde se lo afirma (C1, par `(1,7)`; también `(1,3)`).

---

## 3. Alcance exacto de lo verificado

- B⁺: prueba releída entera; adversario escalar propio, 7 casos × (4 `u` exhaustivos + 5 tardíos),
  7 controles, 400 + 400 corridas de barrido. Flotante.
- E2 (a): 3 grafos de orden 17 y sus complementos, fuerza bruta completa.
- E2 (b): prueba de T1 releída; Lema 2 y T1(i) en 60 uniones al azar de orden ≤ 16.
- E2 (c): **todas** las filas de los 36 pares por fuerza bruta (órdenes ≤ 18), LP en racionales con
  los dos lados verificados; completitud del enumerador por tres controles (A000084 hasta 16; poda
  contra filtro hasta 16 con `Δ ≤ 8` y hasta 13 con `Δ ≤ 9`; etiquetados sin cotree hasta 8).

## 4. Lo que NO quedó verificado

- B⁺ sigue sin gate multiagente (dos agentes lo leyeron: A2, que lo escribió, y este gate).
- El adversario escalar no dice nada sobre si EST_libre vale en grafos, ni sobre el caso `λ₀a = 1`.
- No gateé el resto de A2 (U, A, lema de sustitución, constantes de `H_r`) ni el resto de C.
- E2: no verifiqué el censo M1 (orden mínimo 17, los «6 cografos», E3d sin violaciones a `n ≤ 18`),
  ni M2 (fraccional, MILP en flotante), ni T3 más allá de releer la prueba de Lovász (correcta), ni
  las cotas medidas de A1 (`t(2,11)`, `t(2,13)`, `t(3,9)`), que el propio autor declara no reproducidas.
- La poda del generador con `Δ ≤ 9` en órdenes 14–18 no tiene control contra la lista sin poda (sí
  lo tiene con `Δ ≤ 8` hasta 16, y las filas resultantes coinciden con las del autor en los 36 pares).
- El control etiquetado sin cotree llega a orden 8; por encima la completitud descansa en dos
  enumeradores por cotree independientes y en A000084.

## 5. Registro de cómputo

Todo en `erdos3`, `~/factory/codigo/factory_2026-11-11/G2/`, con `setsid nohup`, ≤ 6 hilos, corridas
de segundos a ~2 minutos. **Sin procesos vivos al cerrar** (`G2_FIN` presente).

| Script (en `codigo/factory_2026-11-11/G2/`) | Qué hace | Log |
|---|---|---|
| `G2_b1_adversario.py` | adversario escalar de B⁺ (exhaustivo, tardía, barridos) | `G2_b1_adversario.log` |
| `G2_k17.py` | fuerza bruta de los tres testigos de orden 17 | `G2_k17.log` |
| `G2_gen.py` | generador de cografos conexos con poda por grado + controles | `G2_gen_D8.log`, `G2_gen_D8_chk16.log` (control hasta orden 16); el de `Δ ≤ 9` va dentro de `g2run.log` |
| `G2_filas.jl` | filas `g_C(a)` por fuerza bruta | dentro de `g2run.log`; filas de `(1,7)` en `filas/filas_1_7.txt`, grafos en `grafos_D8.txt` |
| `G2_lp.py` | LP exacto y comparación con los datos del autor | `g2run.log` (37 bloques: `(1,7)` y los 36 pares) |
| `G2_p4.jl` | completitud por grafos etiquetados sin `P₄`, orden ≤ 8 | `G2_p4_1_7.log` |
| `G2_lema2.py` | Lema 2 y T1(i) en uniones al azar | `G2_lema2.log` |
| `g2run.sh` | orquesta generador, filas y LP | `g2run.log` |

En la VM quedan además `grafos_D9.txt` y `filas/f9_<δ>_<s>.txt` (5 MB, las filas de los 36 pares) y
la copia de los datos del autor usada para comparar (`autor_dualD9/`); no se bajaron al repo.
