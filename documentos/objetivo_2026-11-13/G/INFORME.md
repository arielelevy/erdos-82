# Gate M4 de A, B y C — objetivo del 13/11, ola 4

**Procedencia:** frente G, Claude Code con Sonnet 5.5, sesión del 10/12/2026. Es un gate de **un agente**, de otro
modelo que los autores: A lo escribió Claude Opus 5.5; B, C y `B/FILTRO_2.md`, Codex.
No usé código de los autores. Revisé su lógica leyendo los enunciados y releí del PDF las citas que sostienen A y C.
El instrumento de cómputo es propio: `codigo/objetivo_2026-11-13/G/gate_g.py`, escrito desde los enunciados.
**No se ejecutó.** erdos3 no está disponible (suscripción deshabilitada por crédito) y la coordinadora prohibió el
cómputo local. Ver §4, PENDIENTE-VM.
**#82 sigue abierto.** Nada de este gate acerca la cota inferior.

Criterio fijado antes de leer:
- **bloqueante**: un paso falso que invalida el enunciado.
- **grave**: un paso falso o faltante que se repara sin cambiar el enunciado, o un enunciado cuyo alcance hay que
  corregir.
- **menor**: precisión, cita o redacción.

Un número reproducido sólo cuenta como reproducido si sale de mi propia lectura o de mi propia cuenta.

## 0. Veredicto

| Enunciado | Veredicto | Etiqueta propuesta |
|---|---|---|
| A: A1, A2 | correctos | Probado (elemental) |
| A: A3, A4, A5, A6, A7 | 0 bloqueantes; 3 menores | Probado módulo gate de un agente |
| **A: Teorema A** | **0 bloqueantes, 0 graves** | **Probado módulo gate de un agente** (no multiagente) |
| A: Corolario A-h₁ | 1 grave, reparable y con el arreglo escrito (G-A1) | Probado módulo gate, **con el arreglo de G-A1** |
| A: Corolario A-rm | 1 menor (lectura de `X²`) | Probado módulo gate |
| A: tabla A0 y hueco H-3F | 5 citas releídas: coinciden | Lectura verificada |
| B: B1, B2, B3, B3bis, B4, B5, B6, B7 | correctos | Probado (elemental), gate de un agente |
| B: censo (TABLAS) | matemática del método correcta; números **sin reproducir** | sigue «cómputo del autor, sin gate» (PENDIENTE-VM) |
| B/FILTRO_2: TR ⇔ (A⇔B), REG-ind ⇒ TR, §3.1, §3.2, §5.2, §5.3 | correctos | Probado (elemental); §5.2 queda condicionado sólo al Teorema A |
| B: «filtro no decidido» | confirmado | se mantiene |
| C: (DIC) refutada; W5, W6 y W5×{0,1}^r | correcto | Probado (elemental) |
| C: host 12-regular de 26 vértices | correcto en papel; **sin recálculo** | Probado en papel, PENDIENTE-VM |
| C: Alon–Berman, Füredi y Steinitz | citas releídas: coinciden; 1 menor | Lectura verificada |
| C: Alon–Vũ ⇒ átomos `D^{Ω(D)}` | deducción correcta, dada la proposición | Prueba candidata; la Prop. 3.4.3 no la releí |
| C: §7, `R_lift = ∞` y B₃ = regulares de orden 6 | correctos | Probado (elemental) |
| C: alcance del entierro | 1 grave de alcance (G-C1) | entierro de (DIC) válido **sólo para `s = 2`** |

**Totales: 0 bloqueantes, 2 graves (G-A1, G-C1) y 8 menores.**

## 1. Camino A

### 1.1 Lo releído del PDF

Lo comprobé mirando las páginas renderizadas, sin el `verifica_citas.py` del autor:
- **McKay 2011, Thm 3 (p. 4).** Pide `a + b < ½`, `ε = ε(a,b)`, `d_j − d, x_j = O(n^{1/2+ε})`,
  `X = O(n^{1+2ε})` y `min{d, n−d−1} ≥ n/(3a log n)`. Fórmula:
  `√2·Ĝ·exp(¼ − R²/(16A²n⁴) + λX²/((1−λ)n²) − D/(2An²) + O(n^{−b}))`. Coincide con A0, salvo el menor M-A1.
- **CGM 2008, Thm 1 (pp. 2–3).** Pide `n = o(A²m^{1+ε})` y `m = o(A²n^{1+ε})`, «provided ε > 0 is small enough».
  Coincide.
- **Isaev–McKay 2018, Thm 5.8 (pp. 43–44).** «δ-bitame»: `δ ≤ λ̃_jk ≤ 1−δ` y `n₁, n₂ ≥ δn`. Coincide: los dos lados
  tienen que ser lineales.

El hueco H-3F está bien nombrado. Ninguna de esas tres fuentes cubre el bipartito denso con `|S| = m^α`, `α < 1`.

### 1.2 Verificación paso a paso

- **A2.** `P_unif = P_q(·|D)`. `D = D_S ∩ D_T`, y `G[S]` es independiente del resto. Las columnas de `B`, dado
  `b`, son uniformes e independientes. Correcto.
- **A3.**
  - Varianza: con `N/4` columnas y `π ∈ [θ/2, 1−θ/2]`, `V_i ≥ (N/4)(θ/2)(1−θ/2) ≥ 3θN/32 ≥ θN/16`. Correcto.
  - Unión sobre las `≤ N/2` columnas buenas: el factor `2^N` alcanza.
  - La propiedad de torre vale, porque `{V_i ≥ θN/16}` es `F_{i−1}`-medible.
- **A4.** Rehice la recurrencia: `E_i = E_{i−1} − (ρ_i − c_i)` y `ρ_i − c_i = F_{i−1} + γ_i + ξ_i`.
  De ahí sale `F_i = F_{i−1} − (γ_i + ξ_i)/r_{i+1}`, exacta.
  - El timón no se pasa de rango: si `F_{i−1} > √k` y `ξ ∈ [0, √k]`, entonces
    `F_i ≥ √k − (3 + √k)/r_{i+1} ≥ −3`, aun con `r_{i+1} = 1`.
  - Constantes recalculadas: `Φ(1) − ½ − 2·0,56/√400 = 0,285 ≥ 0,28`. Con `φ(1) = 0,242`, en `k = 88` queda
    `0,242 − 1,12/√88 = 0,121 ≥ 0,12`.
  - Invariante en `k₀ = 640.000`: `2√k + 3 + (k^{1/4} + 3)(1 + ln k) ≈ 2.053 ≤ 3√k = 2.400`.
- **A5.**
  - El término lineal de los binomiales cancela porque `Σw = 0`, y el cuadrático da `O(k)`.
  - Cociente punto/ventana: `n'^{−k/2}·n'^{δk/2}/(k/n')^{k/2} = k^{−k/2}·n'^{δk/2}`. Si `n' < k`, se usa
    `n' ≥ κk`. Correcto.
  - La parte mala tiene margen enorme: `e^{−Ω(kn')}` contra `e^{O(n' ln n' + k ln m)}`.
- **A6.** Si `k ≥ 4/η`, la densidad se desvía por lo menos `η − 1/(k−1) ≥ η/2`. Hoeffding da
  `2e^{−η²C(k,2)/2}`. Correcto.
- **A7.** Rehice el cociente.
  - `(q(1−q)/λ_e(1−λ_e))^{k/2} ≤ e^{C(t+2)}`, porque `|ē − q(k−1)| ≤ t + 2`.
  - `((m−1)/(k−1))^{k/2} ≤ e^{t/2+O(1)}`.
  - Correcto.
- **Teorema A, unión.** Los tres tramos de `t` cierran:
  - con `κ = q₀/4 < ½`, el último da `(m/2) ln m (2κ − 1) < 0`;
  - en el régimen medio, `1 − 3α/2 + δ/2 ≤ −δ` si `α ≥ 2/3 + δ`.
  - `max pmf Bin(t, q) ≤ max(q, 1−q)`, por inducción condicionando el primer ensayo.
- **Coherencia.** El umbral `2/3` coincide con el primer momento de KSW en `G(n,½)`, que FILTRO_2 §4.2 lee del PDF
  de KSW.

### 1.3 Hallazgos

**G-A1 (grave, Corolario A-h₁, tramo `t < C'`).** La prueba dice «la misma unión, ahora también sobre los patrones
`σ ∈ {0,1}^S`».
- Si se usa A7 para cada `e = r·1 + σ` y después se suma sobre `σ`, aparece un factor `2^k = 2^{m−t}`.
- Contra eso, el balance sólo da `4^{−(θm−t)} = 2^{−2θm+2t}`. La cuenta cierra sólo si `θ > ½`, imposible.
- El arreglo no cambia el enunciado: aplicar A7 **con ventanas** en vez de puntualmente.
  - Se escribe `P_q(A ∩ D) ≤ Σ_{ρ ∈ Π_v W_v} P(filas = ρ)·P_k(deg = 𝐝_S − ρ)`.
  - `P_k(deg = ·)` se acota por la cota puntual uniforme de A7, paso 2.
  - Queda `Π_v P(Bin(t,q) ∈ W_v)·e^{C(1+t)}m^{t/2}`, sin `2^k`.
- Las cotas que el autor escribe en los dos tramos de `T` chico, `(2C₂/√t)^k` y `4^{−(θm−t)}`, son las de esa forma
  con ventanas. Lo que no cierra es la frase de la prueba, no los números.
- Corrección propuesta para la prueba: «en `T` chico se usa A7 con ventanas `W_v` y no se suma sobre `σ`».

**Menores de A.**
- **M-A1.** McKay 2011, Thm 3, escribe `λX²/((1−λ)n²)`, con `X` el número de aristas de `X`. A0 y A-rm escriben
  `λX₂`.
  - En A-rm, `X ≤ m/2` hace ese término `O(1)`, no `O(1/n)` como dice el informe.
  - No cambia nada: alcanza con `e^{O(1)}`.
- **M-A2.** El `ε` de Thm 3 es `ε(a,b)`, fijo y chico. En A5 paso 4 hay que elegir `ε' < ε(a,b)`. El texto no lo
  dice.
- **M-A3.** `k₀` no es «absoluto chico». El paso de Chebyshev con `V₀ = 400` exige `k ≥ 640.000`. Conviene escribirlo,
  aunque el teorema es asintótico.
- **M-A4 (de A, sin cambio).** Berry–Esseen (Shevtsova) y Hoeffding siguen citados de memoria. Las dos formas usadas
  son las estándar. MW1990 no se leyó, y no hace falta: todo pasa por McKay 2011, Thm 3.

## 2. Camino B y FILTRO_2

### 2.1 Verificado en papel

- **B1.** El grafo completado es `d`-regular, el vértice nuevo se une exactamente a los de grado `d−1` y su grado es
  su cantidad. Correcto.
- **B2.** Correcto.
- **B3.**
  - Grado de `(i,a)`: `δ(a) + (n−1−deg i)b₀(a) + deg(i)·b₁(a)`. Si `G` no es regular, `b₀ = b₁`.
  - `|δ(c) − δ(a)| ≤ t−2 < n−1` vale también en `t = n`, porque no puede haber a la vez un vértice aislado y uno
    universal.
  - Por integridad, `b` y `δ` son constantes, y la unión de fibras es regular. Correcto.
- **B3bis.** `a_i − a_j = (i−j)(1 + 2n(i+j))` determina el par. Con `M > 2L` no se confunden los signos. Las coclases
  de `2ℤ/Mℤ` dan `M/2`. Correcto.
- **B4.** En un SRG, `N(v)` es `λ`-regular y `M(v)` es `(d−μ)`-regular. Correcto.
- **B5.** El estabilizador es transitivo sobre `N(v)`, el voraz da `⌈(m−1)/(d+1)⌉`, y la raíz de `d(d+1) = m−1`
  sale bien. Correcto.
- **B6.** Hay un núcleo de índice `p` con `p ≤ √m`. Correcto.
- **B7.** Correcto. En orden primo, vértice-transitivo implica circulante (Cauchy).
- **§3, clases.** «Multiplicadores = isomorfismos» en circulantes primos se sigue de que los Sylow de orden `p` son
  conjugados. Correcto.
- **FILTRO_2.**
  - §2 (TR ⇔ (A⇔B)): correcto, y es una reformulación lógica, como el autor declara.
  - §3: `REG-ind ⇒ TR`.
  - §3.1: con `m ≤ n^a`, `C log m ≤ (Ca/c)F(G)`.
  - §3.2: `R_B` es `(n−1)`-regular, y `(s−t)h = 2e(G[S]) − 2e(G[T])` sale de igualar las dos sumas del cruce.
  - §5.2: la biyección `R ↦ R − v` con `N_R(v) = N` fijo da el uniforme de spread 1.
  - §5.3: `P(H|x) = exp(Σx_i deg_H(i))/Π(1 + e^{x_i+x_j})`.
  - Todo correcto.
- **Veredicto del filtro, confirmado.** #82 ⇒ Q₀ vale. Q₀ ⇒ #82 sigue abierto. «Escalón genuino» no se puede probar
  sin refutar #82.

### 2.2 Números reproducidos

- **33.867 grafos etiquetados de órdenes 1..6.** Por cuenta propia, `1 + 2 + 8 + 64 + 1024 + 32768 = 33.867`.
  Reproducido.
- **Máscara 11114 del testigo de `p = 19`.** `2 + 8 + 32 + 64 + 256 + 512 + 2048 + 8192 = 11.114`. Reproducido.
  Que el testigo sea 3-regular y que `F(R−0) = 8` queda **PENDIENTE-VM** (§4).
- **`C₅ − v = P₄` y `F(P₄) = 2`.** A mano: ningún triple de `P₄` induce un regular. Reproducido.

### 2.3 Menores de B

- **M-B1.** B4 da `(m−1)/2` para **todo** SRG, así que «Paley queda cubierto por B4» es correcto. Pero los
  circulantes primos que no son SRG (`p = 19`, `±{2,4,5}`) son justo los que bajan de `(p−1)/2`. Conviene decirlo
  junto a la tabla.
- **M-B2.** §5.2 de FILTRO_2: `q(m) < (m−1)^{2/3+δ}` deja de estar «condicionado a un A sin gate». Ahora depende de un
  A con gate de un agente.

## 3. Camino C

### 3.1 Verificado en papel

- **W5.**
  - Las cuatro filas de `A` tienen dos unos por coordenada (contado a mano), así que complementarlas preserva el
    balance.
  - En dimensión 5, `E` tiene exactamente un elemento de cada pareja antipodal, y `W5` también. Por lo tanto `¬Z₂`.
  - Envolvente afín: si `H ≠ E`, `|H ∩ E| ≤ 8 < 12`, y `E` queda excluido por los 4 puntos impares. Correcto.
- **W6 y `W5 × {0,1}^r`.** Correctos. Con `D = 5 + r` y `N = 2^{D−1}`, el primer momento de parejas es
  `C(N,2)2^{−D} ≈ N/4 → ∞`. La familia es **infinita y está en la franja de conteo**, no sólo en `D` fijo.
- **Host.**
  - `P = 2K₅` (un 2-lift de `K₅` con `c = 1`), 4-regular.
  - `U` es el circulante `ℤ/16` con `±1, ±2, ±3, 8`, de grado 7.
  - Cada `p ∈ P` tiene 8 vecinos en `U`, porque `W5` está balanceada.
  - El host es 12-regular y tiene `26·12/2 = 156` aristas.
  - Que dos vértices de `U` extiendan a `P` exige trazas complementarias, y no las hay.
  - Hay 31 caracteres constantes, las uniones de parejas (`2^5 − 1`), todas de cardinal par. Correcto.
- **Alon–Berman.** Releído del escaneo, pp. 94–95:
  - Prop. 3.2 dice `D(n) ≤ ½(2n+1)^n`;
  - el Lema 3.1 (Steinitz en norma sup, `≤ n`) está en la p. 94;
  - `D(n,k) ≤ C(n,k)k^{n/2}` está en la p. 95.
  Coinciden con C §5.1, salvo el menor M-C1.
- **Füredi, Prop. 1.1 (p. 60).** `D(n,3) ≥ 2^{(n−6)/2}`. Coincide.
- **§5.2.** Las sumas parciales previas son distintas por minimalidad y hay a lo sumo `(2D+1)^D` puntos. Es la misma
  idea de la prueba de Alon–Berman, Prop. 3.2. Correcto.
- **§5.3.** El vector primitivo del núcleo unidimensional fuerza `u ∈ {0, w}`. Correcto, dada la Prop. 3.4.3 de
  Alon–Vũ, que no releí.
- **§7.1.** Correcto y trivial: el grafo vacío evita `L_t` para `t ≥ 2`.
- **§7.2.** Rehice los ocho regulares de orden 6 y sus fibraciones: en `C₆`, opuestos; en `2K₃`, homólogos. Correcto.
  En B₄ los grados posibles son `e + 3c ∈ {0,1,3,4,6,7}`. Correcto.

### 3.2 Hallazgos

**G-C1 (grave, de alcance).**
- El certificado refuta (DIC) en `s = 2`, con una familia infinita en la franja de conteo. Eso alcanza para enterrar
  la formulación **universal en `s`**.
- No hay ningún testigo para `s ≥ 4`, que es el régimen que le interesa a la familia de bloques (`s ~ log n`).
- El informe lo dice en §3 («se refuta con `s = 2`»), pero §1 y el título hablan de «entierro de la formulación» sin
  calificar.
- Hay que anotarlo en MAPA así: **«(DIC) refutada en `s = 2`, con una familia infinita; con `s` creciente, sin
  testigo y sin probar»**.

**Menores de C.**
- **M-C1.** `D(n,k) ≤ C(n,k)k^{n/2}` es, en Alon–Berman p. 95, una observación sin prueba («we can improve … using
  the methods described in [5]»). Füredi la cita como cota de Alon–Berman. La etiqueta debería ser «cota enunciada
  sin prueba en AB, citada por Füredi».
- **M-C2.** El «límite explícito» de §3.2 omite lo más fuerte: el host **entero** es 12-regular, o sea
  `F(host) = 26`. Ayuda decirlo en una línea.
- **M-C3.** N₄ = 8 y N₆ ≥ 28 (Dyson–McKay) no los releí en este gate.
- **M-C4, higiene.** `codigo/objetivo_2026-11-13/C/.temp/` guarda PDF y PNG de bibliografía y una base de pruebas.
  Conviene sacarlos del árbol versionado; no es asunto de este gate.

## 4. PENDIENTE-VM: reproducción numérica de B y C

El instrumento es `codigo/objetivo_2026-11-13/G/gate_g.py`, de biblioteca estándar.
- Es independiente de `B/census.py`, `q0_enum.cpp`, `C/construct.py` y `audit.py`: no los importa ni los leí.
- Lee `F` por barrido exhaustivo descendente de subconjuntos.
- Reconstruye el host de C desde el texto de §3.2, no desde `evidencia.json`.
- Sólo se compiló (`py_compile`, código 0). **No hay resultados.**

Comando en erdos3: `python3 gate_g.py` (agregar `--pesado` para `q(17)` y `q(19)`). Termina con código 1 ante la
primera diferencia.

| Número del informe | Fuente | Chequeo del instrumento |
|---|---|---|
| `F(R−0) = 8`, `Cay(ℤ/19, ±{2,4,5})`; testigo 3-regular | B §3 | barrido exhaustivo en 18 vértices; grados del testigo |
| `F(R−i)` = 6,6,8,8,6,6,8,8,6,8,8,5,6,6 en el testigo (14,6) | B §3 | graph6 decodificado a mano y `F` por barrido en 13 vértices |
| `q(p) = 2, 4, 6, 6` para `p = 5, 7, 11, 13` (y `8, 8` para 17, 19) | B TABLAS | mínimo sobre todos los conjuntos de conexión |
| W5 y W6: tamaño, balance, 0 parejas, envolvente afín completa, 0 caracteres | C §3.1, §8 | rango `F₂` y enumeración de los `2^D` caracteres |
| Host: 26 vértices, 12-regular, 156 aristas, elegibilidad, 0 extensiones, 31 caracteres pares | C §3.2, §8 | construcción desde el texto |

Fuera del alcance de este gate, salvo pedido: `q(13) = q(14) = 5` y el censo completo de orden `≤ 14`. Necesitan
nauty/geng y paralelismo en la VM, y repetirlos es repetir el censo.

## 5. Sugerencias para MAPA.md y AGENTS.md (no editados)

1. **Teorema A:** «Probado módulo gate de un agente (G, 10/12, Sonnet; 0 bloqueantes, 0 graves)». El Corolario A-h₁
   va con el arreglo G-A1, en la forma con ventanas. Con eso:
   - se pueden aplicar las correcciones de INFORME A §5.1, §5.2, §5.4 y §5.6 (P9, P10, G1, OBJETIVO §2);
   - en §5.1 hay que citar G-A1.
   - Si la regla del repo pide gate multiagente para «Probado», dejar «prueba candidata con gate de un agente».
2. **H-3F**, el bipartito denso desbalanceado, queda como hueco de literatura verificado contra el PDF: CGM pp. 2–3 e
   Isaev–McKay p. 43.
3. **Q₀:**
   - filtro no decidido;
   - B1–B7 y FILTRO_2 son correctos (gate de un agente);
   - el censo sigue siendo «cómputo del autor, sin gate» hasta correr `gate_g.py` en la VM.
   - `q(m) < m^{2/3+δ}` depende del Teorema A, ahora con gate de un agente.
4. **(ZS):** «(DIC) refutada en `s = 2` con familia infinita en la franja de conteo (W5 × {0,1}^r). Para `s`
   creciente: sin testigo, abierto. No se afirma equivalencia con RAM.»
5. **AGENTS.md, cabecera del objetivo del 13/11:** cambiar «Falta la ola 4» por «Ola 4: gate de un agente entregado
   (10/12, `G/INFORME.md`); falta la reproducción numérica de B y C en la VM».
6. Cerrar con `grep` de «SIN GATE» en las tres cabeceras de olas del 13/11 en AGENTS.md.
