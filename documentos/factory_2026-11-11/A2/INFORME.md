# Frente A2 — Gate cruzado de los teoremas U, A, B de C, del lema de sustitución y de las constantes nuevas de A

**Procedencia:** frente A2 de la ola 2 de la factory del 11/11/2026; autor Claude (claude-fable-5-2);
fecha 2026-11-11. **Gate de UN agente, no multiagente.** Instrumento propio en
`codigo/factory_2026-11-11/A2/` (Julia sin paquetes y Python + CP-SAT), reescrito desde los enunciados
de `C/INFORME.md` y `A/INFORME.md`. No se importó ni se ejecutó como predicado ningún script de C ni de
A. Los fuentes de C se **leyeron** una sola vez, después de tener resultados propios, para localizar una
discrepancia (§1.4); nada de ese código corre acá.
**Nada de este informe sube etiqueta en `MAPA.md`. #82, EST_σ, P_L y Q siguen Abiertos.**
**Etiquetas:** Probado (prueba releída o escrita acá, sin gate multiagente) / Medido (cómputo de este
frente, con su alcance) / Abierto.

---

## 0. Veredicto

| Objeto | Veredicto | Hallazgos |
|---|---|---|
| **Teorema U** (potencial; incluye P_L con pareja `(ρ_H, θ_H)` variable por host) | **Correcto.** Prueba releída paso por paso; el bootstrap no es circular | 0 bloqueantes, 0 graves, 2 menores |
| **Teorema A** (`EST_σ ∧ Q ⟹ #82`) y su versión contable (§4.2 de C) | **Correcto**, con las constantes que dice | 0 bloqueantes, 0 graves, 1 menor |
| **Teorema B** (spread libre) | **Correcto como implicación, pero con una hipótesis de más**, y la lectura «sólo si `L·a^{D_B+1} > K`» es **falsa**: basta `λ₀·a > 1` y `L·a > K` (Teorema B⁺, §1.4). El «Medido» de C que sostenía la lectura usa un criterio de victoria que no es el de la prueba | 0 bloqueantes, **1 grave**, 2 menores |
| Equivalencia (Q-h) ⟺ (Q-cl) | **Correcta** | — |
| **Lema de sustitución** `F(Q)·F(G) ≤ F(Q[G]) ≤ |Q|·F(G)` | **Correcto para todo `Q` y todo `G`** (la cota inferior no necesita ninguna compatibilidad); la inferior no es igualdad | 0 / 0 / 0 |
| **Constantes de A**: `|S| ≤ 2N+2n−2`; `F(H_r(G)) = 2r·F(G)` (`r ≥ 2`) | **Correctas**; pruebas releídas, hecho NG verificado aparte | 0 / 0 / 1 menor |

**Total: 0 bloqueantes, 1 grave, 6 menores.** No hay contraejemplo a ningún enunciado de teorema o
lema. El grave no invalida ningún teorema: retira una afirmación de necesidad y una medición de C, y
**mejora** el Teorema B.

---

## 1. Teoremas U, A, B

### 1.1 Relectura de U (paso por paso)

Notación de C: `c₀ = 1/(2 ln 2)`, `spr⁺ = max(spr, 1)`, hipótesis `P^pot_L` con la desigualdad (★).

1. **Orden de cuantificadores.** `K` (del supuesto `F(G) ≤ K log n` a lo largo de una sucesión), después
   `L` con `L·a_L > K` y con él `a, β, κ, N, m_L`, y al final `n → ∞`. Ningún parámetro depende de `n`
   ni del host. `L > K` sale de `a < 1`, así que `G = H₀` no sale por (X). Correcto.
2. **Telescopio.** Para `j+1 < i`, `H_{j+1}` no paró: no es (X) ni (T), luego `spr(H_{j+1}) > 1` y
   `spr⁺ = spr`: los términos de spread telescopan y `κ` se cobra **a lo sumo una vez** (sólo en el paso
   que produce `H_i`). `spr(G) ≤ n − 1` y `spr⁺(H_i) ≥ 1` dan `(1−a) log n`. Correcto.
3. **Bootstrap, ¿circular?** No. Es de dos tiempos sobre **el mismo** host `H_i`, y sólo usa pasos
   que ya ocurrieron (los `j < i`): (crudo) `F(H_i) ≥ 1` ⟹ `log|H_i| ≥ a log n − β log(K log n) − κ ≥
   (a/2) log n` para `n ≥ n₁(K,L)`; (fino) Ramsey sobre ese tamaño ⟹ `F(G)/F(H_i) ≤ 2K/(c₀a)` ⟹ (2).
   Ningún paso presupone la cota que demuestra.
4. **Umbrales de «H grande».** La cadena, tal como está definida, puede también detenerse por
   `|H_i| < N` (C no lo nombra como tercera parada). No hace falta: (2) vale para **todo** host de la
   cadena, incluido uno en el que se hubiera detenido, y `C_L n^{a} > max(N, m_L)` para `n ≥ n₂`. Se
   paga con `n`, después de fijar `L`. Correcto (menor m1: conviene escribir la tercera parada).
5. **Salida (X).** `K log n ≥ F(G) ≥ F(H_i) > L log|H_i| ≥ L a log n + L log C_L`: contradicción con
   `L a > K`. No usa herencia de clase. Correcto.
6. **Salida (T).** Host de spread ≤ 1, dentro de clase `L`, de orden `≥ m_L`: contradice (Q-cl). Correcto.
7. **Piso de Ramsey.** `R(k,k) ≤ C(2k−2,k−1) < 4^{k−1}` ⟹ `hom(H) ≥ ⌊log₄|H|⌋ + 1 > ½log₂|H|`. Correcto.
8. **`spr⁺` y tolerancia terminal.** Son necesarios y están bien puestos. Sin `spr⁺`, la versión
   «pareja variable» sería **trivialmente verdadera y la reducción falsa**: en cualquier `H`, un solo
   vértice `S = {v}` tiene `spr = 0 ≤ θ·spr(H)` para todo `θ > 0`, y con `θ ≤ |H|^{−1/(1−a_L)}`,
   `ρ = 1/|H|` da `a(ρ,θ) ≥ a_L`; la cadena aterrizaría en un terminal de orden 1. Con `spr⁺`,
   `θ_H ≥ 1/spr(H)` y `κ = 0` (U con `β = 0`): correcto. En el Teorema A la pareja es fija y la
   tolerancia `κ = log(1/ρ)` cubre el aterrizaje; con `θ = ½` no hace falta (`spr(H) ≥ 2`).

**Equivalencia de las dos formas de Q.** (Q-h) ⟹ (Q-cl): inmediato. (Q-cl) ⟹ (Q-h) con
`h(m) = min{F(H) : spr(H) ≤ 1, |H| ≥ m}`: el mínimo existe (enteros positivos; hay regulares de todo
orden), es no decreciente, `F(H) ≥ h(|H|)` por definición, y `h(m) > L log m` para `m ≥ m_L`. Correcta.

### 1.2 Relectura de A y de la versión contable

`EST_σ(L) ⟹ P^pot_L` con `κ = log(1/ρ)`, `β = [log p + (1−a) log σ]/log λ₀`:
rama 1 con `spr(H[S]) > 1`: `log(1/ρ) = (1−a) log(1/θ) ≤ (1−a) log(spr(H)/spr(H[S]))`; con
`spr(H[S]) ≤ 1`: se cobra `κ`. `S` es propio (`spr(H[S]) < spr(H)`) y no vacío. Rama 2:
`spr⁺(G) ≤ σ·spr(H)` porque `σ ≥ 1` y `spr(H) > 1`; `β log(F(H)/F(G)) ≥ log p + (1−a) log σ`; `G` es
propio porque `F(G) < F(H)`. Correcto. `a ∈ (0,1)` exige `ρ > θ`, implícito en `L a > K`.

Versión contable: un host no terminal tras `t` contracciones y `d` descensos tiene
`log|H| > a log n − d·c`; si hubiera descenso `D+1`, Ramsey da `log n < 2(D+1)c/a`. Correcto, y
`2K/(c₀a) > 2/a > 2` (porque `K ≥ c₀`), así que `D ≥ 0` está bien definido. La cota del número de
descensos **sí** presupone retención de potencia, y la retención presupone la cota: el círculo se
cierra por inducción en el número de descensos (el descenso `D+1` se contradice usando sólo que hubo
`D` antes), no por petición de principio.

### 1.3 Adversario escalar propio (`A2_cadena.jl`)

Un host es `(log|H|, log spr⁺, cota heredada de F)`. El adversario elige en cada host qué rama se
materializa y con qué valores, respetando lo que todo grafo cumple: monotonía de `F`, Ramsey en
**cada** host, `spr < |H|`. **Criterio de victoria, escrito desde la prueba:**

- **WIN-X:** alcanza un host con `L·log|H| < F_cap`, `F_cap = K log n/λ₀^d` tras `d` descensos (puede
  declarar `F(H) = F_cap`: sale de clase sin contradecir `F(G) ≤ K log n`);
- **WIN-N:** alcanza un host de orden menor que el umbral `max(N, m_L)` (acá `2^{10}` o `2^{12}`);
- pierde en un terminal grande dentro de clase (lo mata Q).

| Juego | Qué recorre | Resultado |
|---|---|---|
| **A** (`EST_σ`), alcanzabilidad **exhaustiva** sobre todas las estrategias, grilla `(t,d)` | 2 `K` × 6 parejas `(ρ,θ)` (incluye `θ ≠ ½`) × 3 `p` × 4 `λ₀ ∈ [1,05; 16]` × 3 `σ ∈ [1; 10³]` × 6 valores de `L·a/K`; con hipótesis `u = log n ∈ {1; 2; 10}·u*`, sin hipótesis `u ∈ {10³, 10⁴, 10⁵}` nats; 401 corridas omitidas por costo (`u·d_max` grande) | **Con hipótesis (`L a > K`, `u ≥ u*` explícito): 3541 corridas, 0 violaciones** de `#descensos ≤ D`, de `log|H_i| ≥ a log n − Dc − log(1/ρ)`, de `#contracciones`, y 0 victorias. **Sin hipótesis (`L a ∈ {0,5; 0,9; 0,99}·K`): 3834 corridas, el adversario gana por X en las 3834.** Bajo el umbral `u₀ = 2(D+1)c/a` el adversario supera `D` (31 descensos contra `D = 27` a `u = 34`, `u₀ = 341`): el umbral no es decorativo. La cota es ajustada: `x_min = 0,007681` contra `0,007676`; `0,320911` contra `0,320581` |
| **U** (potencial), 300 jugadas aleatorias por caso + estrategia extremal (spread a 1 y `F` al piso de Ramsey) | 3 `K` × 4 `a ∈ [0,01; 0,6]` × 4 `β ∈ [0; 200]` × 3 `κ` × 4 valores de `L a/K`; el adversario puede **subir** el spread pagando con `F` | **Con hipótesis (`L a > K`, `u ≥ u₂` explícito): 864 extremales + 259.200 jugadas, 0 violaciones de (2), 0 victorias.** Sin hipótesis (`L a < K`; 172.800 jugadas más la estrategia pura «sólo spread»): gana por X en 576/576 juegos. Bajo el umbral del paso crudo (2) falla (`K=0,8, a=0,6, β=1, κ=0,7, u=5`: `0,914 < 0,99`) |
| **B** (spread libre), exhaustivo sobre `(d, T, t)` a `u ≤ 1400` nats y estrategia tardía hasta `u = 10^{13}` | 23 juegos de parámetros × 3 `u` (exhaustivo: 69) y 29 × 4 `u` (tardía: 116) | ver §1.4 |

Alcance: es aritmética escalar. Verifica que las cotas de los teoremas son las del esquema y dónde
se rompe el esquema; no dice nada de disponibilidad en grafos. El juego U es en parte tautológico
(la jugada «gasta todo lo que (★) permite» hace del telescopio una identidad): lo que verifica de
verdad es el bootstrap con Ramsey y los umbrales `n₁, n₂`.

### 1.4 GRAVE G1 — Teorema B: hipótesis sobrante, y un «Medido» con el objeto equivocado

**Qué dice C.** Teorema B pide `λ₀·a > 1` **y** `L·a^{D_B+1} > K`. El resumen (§0.5) dice «sólo si»;
§5.1 dice que con `λ₀ = 4`, `ε = ¼`, `K = 2` el adversario «gana contra `L = 10³`»; el registro (§10)
dice «spread libre: gana sii `λ₀a ≤ 1` o `L a^{d+1} ≤ K`»; y B2 concluye que el régimen `ε → 0` pide
`ε(L) ≥ exp(−c√log L)`, «mucho más exigente que `L·ε(L) → ∞`».

**El error.** La salida (X) en un host de la fase `j` (tras `j` descensos) se contradice contra
`F(H_i) ≤ F(G)/λ₀^j`, no contra `F(G)`: la monotonía más los `j` descensos dan
`F(H_i) ≤ K log n/λ₀^j`. La prueba de C descarta el factor `λ₀^{−j}` (usa `F(G) ≥ F(H_i)`), y su
instrumento declara victoria del adversario cuando `x = log|H|/log n ≤ K/L` (cabecera de
`C_presupuesto.jl`: «ahí salir de clase no contradice nada»). Tras `d` descensos eso es falso: para
salir de clase hace falta `L·x < K/λ₀^d`. En el caso de C (`x → a⁶ = 0,001113`, 5 descensos,
`K/L = 0,002`): `L·x = 1,113` contra `K/λ₀⁵ = 0,00195`; el host está **dentro** de clase por un
factor 570, la cadena sigue y termina en un terminal de orden `n^{a⁶}`, que Q mata. Es la falla que
`AGENTS.md` llama «el objeto medido no es el objeto del enunciado».

**Teorema B⁺ (Probado por este gate, sin gate multiagente).** Supongamos (Q-cl) y que para todo `K`
existe `L` tal que EST_libre(L) vale con `a = a_L < 1`, `λ₀ = λ₀(L)`, `p`, `N` finitos y

    λ₀·a > 1        y        L·a > K.

Entonces #82. (O sea: sobre los `L` con `λ₀(L)·a_L > 1`, basta `sup L·a_L = ∞`, la misma condición
de C3 y del Teorema A.)

*Prueba.* Como en B: fases, `m_j ≥ n^{a^j} e^{−c'}`, `c' = log p/(1−a)`, y a lo sumo
`D_B = ⌊log(2K/c₀)/log(λ₀a)⌋` descensos para `a^{D_B+1} log n ≥ 2c'` (esta parte de C es correcta: un
host no terminal de la fase `j` tras `t` contracciones tiene `1 < spr < θ^t m_j`, luego orden
`> m_j^{a}`). Todo host `H_i` de la fase `j ≤ D_B` cumple
`log|H_i| ≥ a^{j+1} log n − c' − log(1/ρ)`, que tiende a infinito: supera `N` y `m_L`. Salida (T):
contradice (Q-cl). Salida (X) en la fase `j`:

    L·(a^{j+1} log n − c' − log(1/ρ)) < F(H_i) ≤ K log n/λ₀^j
    ⟹  L·a·(λ₀a)^j < K + L(c' + log(1/ρ))·λ₀^j/log n.

Como `(λ₀a)^j ≥ 1`, `L a > K` y `j ≤ D_B` está acotado, es falso para `n` grande. ∎

**Corolarios corregidos.** B1: con `ε₀, λ₀` constantes y `λ₀ log₂(1+ε₀) > 1` basta `L > K/a₀` (no
`K·a₀^{−(D_B+1)}`). B2: con `λ₀(L)·a_L > 1` basta `sup L·ε(L) = ∞`; **no hay ninguna exigencia del
tipo `ε(L) ≥ exp(−c√log L)`**. (Además, aun con el Teorema B original la condición de B2 estaba mal
calculada: `D_B` depende sólo de `K` y `κ₀`, así que `L a^{D_B+1} > K` pide `log(1/a_L) = o(log L)`,
no `log²(1/a_L) = o(log L)`; menor m4, ya absorbido por B⁺.)

**Qué queda en pie de C §5.** (a) El mecanismo del reinicio (exponente `a^{d+1}` en el **tamaño**) es
correcto. (b) Con `λ₀·a ≤ 1` el esquema escalar no cierra: correcto, y el adversario propio lo
confirma (gana siempre a `u` grande, por X si `λ₀a < 1` y por hosts de orden acotado tras
`≈ log log n/log(1/a)` descensos en general). (c) El Teorema B y B1 son verdaderos tal como están
(hipótesis más fuertes que las necesarias). (d) La frase de `FACTORY.md` §4bis («no cierra salvo
`λ₀·a > 1`») es exactamente B⁺. Lo que se **retira**: el «sólo si `L·a^{D_B+1} > K`», la fila
`λ₀ = 4, L = 10³` «gana» de la tabla 2 de C, la segunda mitad del registro §10 y la lectura de B2.

**Medido (juego B de `A2_cadena.jl`; predicción de este gate: a `u` grande el adversario gana sii
`λ₀a ≤ 1` o `L a ≤ K`): 69 corridas exhaustivas y 116 tardías, 0 discrepancias.** Casos que separan
las dos condiciones (`λ₀a > 1`, `L a > K`, pero `L a^{D_B+1} ≤ K`; C predice «gana»):

| `ε` | `λ₀` | `p` | `K` | `L` | `λ₀a` | `L a` | `L a^{D_B+1}` | exhaustivo `u = 300, 700, 1400` | tardía `u = 10⁴…10^{13}` |
|---|---|---|---|---|---|---|---|---|---|
| ½ | 4 | 2 | 1 | 1,8 | 2,34 | 1,053 | 0,616 | pierde ×3 | pierde ×4 |
| ½ | 3 | 2 | 1 | 1,75 | 1,755 | 1,024 | 0,599 | pierde ×3 | pierde ×4 |
| ½ | 4 | 2 | 2 | 3,5 | 2,34 | 2,047 | 0,701 | pierde ×3 (1 descenso, `x_min = 0,342`) | pierde ×4 |
| ½ | 6 | 2 | 2 | 3,45 | 3,51 | 2,018 | 1,181 | pierde ×3 | pierde ×4 |
| ½ | 8 | 3 | 3 | 5,2 | 4,68 | 3,042 | 1,779 | pierde ×3 | pierde ×4 |
| ¼ | 4 | 2 | 2 | 7 | 1,288 | 2,254 | `< 2` | gana ×3 **sólo por WIN-N** (host `< 2^{12}`; efecto de tamaño finito, `u < u*`) | pierde desde `u = 10⁴` |
| ¼ | 4 | 2 | 2/ln 2 | 1000/ln 2 | 1,288 | 464 | `< K` | idem (WIN-N, `u < u* = 2,6·10⁵`) | **pierde** ×4, con `d = 5`, `x = 0,0011131` |

La última fila es el caso de C en sus unidades (su instrumento trabaja en `log₂`: `K = 2`, `L = 10³`
allá): reproduzco su trayectoria exacta (5 descensos, `x → a⁶ = 0,001113`), y con el criterio de la
prueba el adversario **pierde**; con el criterio `x ≤ K/L` (columna diagnóstica `winC` del log)
«ganaría». Controles del otro lado: `λ₀a ∈ {0,644; 0,877; 0,89; 0,966; 0,985; 0,991; 0,994}`, `L`
hasta `10^{15}`: gana en todas las corridas tardías; `L a < K` con `λ₀a > 1`: gana por X.
⚠ El exhaustivo llega a `u = 1400` nats; por encima sólo hay estrategia tardía (no exhaustiva) y la
prueba escrita. No se corrió `λ₀a = 1` exacto. ⚠ B⁺ es asintótico y el umbral puede ser astronómico
cuando `λ₀a` apenas supera 1: con `(ε, λ₀) = (¼; 3,2)` (`λ₀a = 1,03`, `D_B = 57`) y `(0,01; 70)`
(`λ₀a = 1,005`, `D_B = 209`) el adversario sigue ganando por WIN-N a `u = 10^{13}` nats, dentro de
`u < u*`; ahí no hay predicción ni discrepancia.

**Clasificación.** Grave, no bloqueante: ningún teorema de C es falso; hay una afirmación de
necesidad falsa, una medición con criterio equivocado y una conclusión (B2) que cambia de signo
(«mucho más exigente» → «igual de exigente que el Teorema A, más `λ₀ a > 1`»).

**Consecuencia para la factory.** EST_libre (sin cláusula de spread) pasa a ser una hipótesis
utilizable en el régimen `ε(L) → 0` siempre que el descenso divida `F` por más que `1/a_L ≈ ln 2/ε(L)`.
En `H_r(G)`, con las constantes de A, el halving falla sólo para `ε ≥ 1/r` y el descenso tiene
`λ₀ = 2r`: en la barrera `λ₀·a ≈ 2r·log₂(1+1/r) → 2/ln 2 ≈ 2,885 > 1`. La familia que motivó EST
cumple la condición de B⁺ con margen constante. No se afirma nada sobre hosts generales.

### 1.5 Menores de la parte 1

- **m1 (U, redacción).** Nombrar la tercera parada (`|H_i| < N`) y decir que (2) la excluye.
- **m2 (U2, ejemplo falso para `β > 1`).** «Borrar una fracción `β/F(H)` de los vértices para bajar
  `F` en 1» cumple (★) sólo si `β ≤ 1` (Bernoulli: `(1−1/F)^β ≤ 1−β/F` sii `β ≤ 1`). Con `β = 10`,
  `F = 20`: `log(|H|/|H'|) = 0,693 > 10·log(20/19) = 0,513`. Lo admisible es retener
  `((F−1)/F)^β·|H|`. No toca el teorema.
- **m3 (unidades del instrumento de C).** El informe dice logaritmos naturales; `C_presupuesto.jl`
  trabaja en `log₂` con `c₀ = ½`. Los `K, L` de sus tablas son constantes en `log₂` (el cociente
  `K/L` y los exponentes no cambian; `D` y `D_B` sí dependen de la unidad a través de `K/c₀`, que es
  invariante: correcto, pero hay que decirlo).
- **m4 (B2).** Ver G1.
- **m5 (tabla §6 de C, fila `H_r`).** Con A: retención `≤ ½ + 1/(2r) − 1/(2rn)`, la rama 1 falla para
  `ε(L) ≥ 1/r` (no `2/r`), y `F(H)/F(G) = 2r` exacto si `r ≥ 2`. Y `θ < 1/(2r)` medido contra `spr⁺`
  falla en el caso degenerado `n = 1` (`spr(H) = 2r − 1`, `spr⁺ = 1`, `θ = 1/(2r−1)`).

---

## 2. Lema de sustitución `F(Q)·F(G) ≤ F(Q[G]) ≤ |Q|·F(G)`

**Prueba reescrita.** `Q[G]`: vértices `(x,i)`; `(x,i) ~ (y,j)` sii `x ~_Q y`, o `x = y` e `i ~_G j`.
*Superior:* si `R` induce un regular y `T_x` es su traza en el módulo `x`, el grado de `(x,i) ∈ R` es
`deg_{G[T_x]}(i) + Σ_{y ~ x} |T_y|`; el segundo sumando es constante en el módulo, luego `G[T_x]` es
regular y `|T_x| ≤ F(G)`; hay `|Q|` módulos. *Inferior:* para **cualquier** `W ⊆ V(Q)` con `Q[W]`
`d`-regular y **cualquier** `U ⊆ V(G)` con `G[U]` `e`-regular, `W × U` induce un regular de grado
`d·|U| + e`. No hay condición de compatibilidad entre el óptimo de `Q` y el de `G`: la inferior vale
para todo par. (Lo que **no** vale es la igualdad: un regular de `Q[G]` puede usar trazas de tamaños
y grados distintos en módulos distintos.)

**Fuerza bruta propia (`A2_sustitucion.jl`).** Clases de isomorfismo generadas acá (forma canónica
por mínimo sobre `S_n`; control `1, 2, 4, 11, 34, 156, 1044`), `Q[G]` construido literalmente (con
chequeo de simetría), `F` por recorrido de **todos** los subconjuntos, sin fórmula de grados.

- **Todos** los pares (clase de `Q`, clase de `G`) con `|Q|, |G| ≤ 7` y `|Q|·|G| ≤ 21`:
  **18.348 pares, 0 violaciones** de la inferior y de la superior. Igualdad en la inferior: 17.497;
  en la superior: 6.620; estrictas en ambas: 851.
- Extendido a `|Q|·|G| ≤ 24` (agrega `(|Q|,|G|) = (4,6)` y `(6,4)`, 1716 pares cada uno, `2^{24}`
  subconjuntos por par; corrido en la VM `erdos3`): **21.780 pares en total, 0 violaciones**; igualdad
  en la inferior 20.705, en la superior 7.332, estrictas en ambas 1.075.
- Mayor cociente `F(Q[G])/(F(Q)F(G))` hallado: **1,25**. Testigo: `Q = K_2 ⊔ K_1`, `G = K_4 ⊔ 2K_1`:
  `F(Q) = 2`, `F(G) = 4`, `F(Q[G]) = 10 > 8` (un `K_{3,3}` con un independiente de orden 3 en cada
  módulo de la arista, más el `K_4` del módulo aislado: 3-regular de orden 10). La inferior **no** es
  una igualdad; el enunciado de C no lo afirma.
- Controles negativos (deben fallar, y fallan): «`F(Q[G]) = F(Q)F(G)` siempre» falla en 18 de 289
  pares con `|Q|,|G| ∈ {2,3,4}`; «`F(Q[G]) = |Q|F(G)` siempre» falla en 153.
- **Por decisión (CP-SAT, `A2_sust_cpsat.py`, VM):** 48 pares aleatorios `G(q,p_Q)`, `G(n,p_G)` con
  `(q,n)` de `(5,6)` a `(9,9)` (`|Q[G]|` de 30 a 81), cuatro pares de densidades. «¿Existe regular de
  orden `≥ |Q|F(G)+1`?»: **UNSAT en 48/48**. Testigo `W×U` de orden `F(Q)F(G)` verificado literal:
  48/48. «¿Existe regular de orden `≥ F(Q)F(G)+1`?» (informativo): SAT en 8, UNSAT en 33, sin decidir
  en 7 (30 s): la inferior es estricta también a estos tamaños.

**Veredicto:** Lema correcto. Sin hallazgos.

---

## 3. Constantes nuevas de A para `H_r(G) = P4[rG, K_r[G], K_r[G], rG]`

### 3.1 Relectura

- **Grados y spread.** Puntas `d_G(v) + N`; centros `d_G(v) + (N − n) + 2N`. `spr(H) = 2N − n + s_G`,
  `D = ⌊spr(H)/2⌋ ≤ N − 1` porque `s_G ≤ n − 1`. Correcto.
- **Hecho NG** `dg(G) + dg(Ḡ) ≤ n − 1`: si los conjuntos óptimos `T, T'` comparten un vértice, sus
  `≥ k` vecinos y `≥ k'` no-vecinos son disjuntos en `V∖{x}`; si son disjuntos,
  `(k+1) + (k'+1) ≤ n`. Correcto. **Medido** (`A2_ng.jl`, `dg` por fuerza bruta sobre todos los `T`,
  sin pelado): **todos** los grafos etiquetados de orden `n ≤ 7` (2.131.019 grafos), 0 violaciones;
  el máximo de la suma es exactamente `n − 1` en cada orden.
- **(DB)(i)** (`a, b > 0` ⟹ `a + c ≤ D' + n`): vértice de grado interno mínimo en una traza de punta
  (`≤ dg(G) + b`) contra vértice de grado interno máximo en una traza de centro
  (`≥ a + b + c − 1 − dg(Ḡ)`). Correcto. **(ii)** (`b, d > 0`, `c = 0`): la punta `D` queda aislada,
  grado `≤ dg(G)`. Correcto.
- **Lema R.** Los 15 patrones de partes activas están cubiertos: cuatro activas `2D + 2n`; tres
  activas `N + D + n` (con (i), (i′), (ii), (ii′) según cuál falte); dos o una `2N`. Con `D ≤ N − 1`
  y `n ≥ 1` el máximo es `≤ 2N + 2n − 2`. Correcto.
- **Lema F.** Cada traza es regular en `G` (el aporte externo es constante en la copia). `a, b > 0`
  ⟹ `a + c = ι + |T'| − κ ≤ 2F(G) − 1`; `b, d > 0`, `c = 0` ⟹ `a + b ≤ 2F(G) − 1`. Luego
  `F(H) ≤ max(2rF, (r+2)F − 1, 4F − 2) = 2rF(G)` para `r ≥ 2`; la inferior, por las dos puntas.
  Correcto.

### 3.2 Instrumento propio, distinto del de A

A usó fuerza bruta por máscaras (`|H| ≤ 32`) y un DP de perfiles apoyado en las fórmulas de grado.
Acá (`A2_hr_cpsat.py`): **CP-SAT por decisión sobre la matriz de adyacencia literal de `H`**, sin
fórmulas de grado ni perfiles; simetrías rotas sólo con automorfismos de `H` (permutar copias de una
parte, espejo `A↔D, B↔C`, gemelos de `G` dentro de cada copia). Tres decisiones por instancia:
«¿existe `S` con `|S| ≥ 2N+2n−1` y `spr(H[S]) ≤ D`?» (debe ser UNSAT); lo mismo con `≥ 2N+2n−2`
(SAT cuando la cota se alcanza); «¿existe inducido regular de orden `≥ 2rF(G)+1`?» (UNSAT), con
`F(G)` por fuerza bruta y el testigo de orden `2rF(G)` verificado literalmente. Diez grafos por
`(n, r)`: vacío, completo, `K_{n−1}⊔K_1`, estrella, camino, ciclo, `K_{n−2}⊔K_2`, y `G(n,p)` con
`p = 0,3; 0,5; 0,7`.

**Alcance exacto (Medido).** 24 pares `(n, r)`, 240 instancias `(G, r)`, `|H| = 4rn` de 36 a 128:
`r = 2` con `n = 5…12`; `r = 3` con `n = 5…10`; `r = 4` con `n = 5…8`; `(n,r) = (5,5), (5,6), (6,5)`;
`r = 1` con `n = 9, 10, 11`. Las primeras 110 instancias (`r = 2` completo y `(5,3), (6,3), (7,3)`)
corrieron en local con límite 30 s antes de la regla de no computar en la PC
(`A2_hr_cpsat_local_parcial.log`, que además repite 9 de `(8,3)`); las otras 130 en la VM `erdos3`
(`A2_hr_cpsat_vm.log`), mismo script y mismo flujo aleatorio.

| Chequeo | Resultado sobre 240 instancias |
|---|---|
| `spr(H)` de la matriz `= 2N − n + s_G` | 240/240 |
| (R) «`|S| ≥ 2N+2n−1` con spread `≤ D`» | **UNSAT en 236; 0 SAT (0 contraejemplos); 4 SIN_DECIDIR** |
| «`|S| ≥ 2N+2n−2` con spread `≤ D`» (la cota se alcanza) | SAT en 52, UNSAT en 183, 5 sin decidir |
| (F) «regular de orden `≥ 2rF(G)+1`» (`r ≥ 2`, 210 inst.) y `≥ max(2F,4F−2)+1` (`r = 1`, 30 inst.) | **UNSAT en 239; 0 SAT; 1 SIN_DECIDIR** |
| testigo literal de orden `2rF(G)` (dos puntas) regular | 240/240 |

- Las 4 sin decidir de (R) son todas `G = C_n`: `(n,r) = (10,3), (5,4), (5,6), (6,5)`; la de (F) es
  `(10, 2)` con `G(10; 0,7)`. No son evidencia en ningún sentido; ahí vale sólo la prueba.
- La cota `2N+2n−2` se alcanza en **todos** los 24 pares `(n,r)`, siempre con `G = K_{n−1}⊔K_1` y con
  la estrella `K_{1,n−1}` (los dos tienen `s_G = n−2`, `D = N−1`), y en algunos `G(n,p)`. Nunca con
  `G` regular, camino o `K_{n−2}⊔K_2` en este rango.
- Controles negativos: umbral sin dividir (`D := spr(H)`) → SAT; regular `≥ 2rF(G)` sin el `+1` → SAT;
  objeto alterado (`C_4` en lugar de `P_4`, arista `A–D` agregada) → regular de orden `≥ 2rF(G)+1`
  SAT. Sensibilidad: con umbral `D+1`, `n = 6`, `r = 2`, `G = K_5⊔K_1` la cota ya se viola (SAT): la
  cota es ajustada también en el umbral.
- Diferencia con el alcance de A: A llega literal a `|H| ≤ 32` y por DP de perfiles a `n ≤ 8`. Acá
  todo es literal, con `|H| ≥ 36`, y `n = 9…12` no estaba cubierto por ningún instrumento. A cambio
  son 10 grafos por `(n,r)`, no todas las clases.

**Menor m6.** «El máximo `2N + 2n − 2` se alcanza para todo `(n, r)`» sigue siendo Medido (A lo
declara así). El rango nuevo sugiere el enunciado a probar: se alcanza con `G = K_{n−1}⊔K_1` para
todo `n ≥ 2`, `r ≥ 1` (24/24 acá).

---

## 4. Hallazgos, en una lista

**Bloqueantes: 0.**

**Graves: 1.**
- **G1.** Teorema B de C: la hipótesis `L·a^{D_B+1} > K` sobra; basta `λ₀a > 1` y `L a > K`
  (Teorema B⁺, §1.4). El «sólo si» de C §0.5, la fila «gana» con `λ₀ = 4, L = 10³`, el registro §10
  («gana sii … o `L a^{d+1} ≤ K`») y la lectura de B2 se retiran. Causa: el criterio de victoria del
  instrumento de C (`x ≤ K/L`) ignora que `F` ya bajó `λ₀^d`.

**Menores: 6.** m1 (tercera parada en U), m2 (ejemplo U2 falso para `β > 1`), m3 (unidades `log₂` del
instrumento de C), m4 (B2 mal calculado aun con B original), m5 (fila `H_r` de la tabla de C con las
constantes de A; `θ < 1/(2r)` falla contra `spr⁺` en `n = 1`), m6 (alcance de la cota: Medido).

## 5. Lo que NO quedó verificado

- U, A, B⁺ son pruebas de una sesión, releídas por un agente: falta gate multiagente antes de subir
  etiqueta. B⁺ en particular es una prueba **nueva** de este frente y nadie la releyó.
- El adversario es escalar: no verifica disponibilidad de EST_σ, EST_libre ni Q en grafos.
- Juego B: exhaustivo sólo hasta `u = 1400` nats; `λ₀a = 1` exacto sin correr; 401 corridas del
  juego A omitidas por costo (las de `u·d_max` más grande).
- No se gateó §4.3 de C con cómputo (crecimiento polinomial del spread, `a' = a − D(1−a)τ`): la cuenta
  se releyó a mano y cierra, sin instrumento.
- No se gateó la columna «rama 1» de la tabla §6 de C (7/12 de CIERRE, cotas Walsh de `Q_t`), ni las
  cinco familias salvo `H_r`.
- Lema de sustitución: fuerza bruta hasta `|Q[G]| ≤ 24`; por encima, sólo los pares aleatorios de §2.
- `H_r`: el alcance exacto está en §3.2; fuera de él valen sólo las pruebas escritas. Las instancias
  SIN_DECIDIR no son evidencia en ningún sentido.
- No busqué la referencia bibliográfica de NG para la degeneración.

## 6. Registro de cómputo

| Script (en `codigo/factory_2026-11-11/A2/`) | Qué hace | Log |
|---|---|---|
| `A2_cadena.jl` | adversario escalar: juegos U, A, B y tabla de B2 | `A2_cadena.log` |
| `A2_sustitucion.jl` | fuerza bruta del lema de sustitución | `A2_sustitucion.log`, `A2_sustitucion_24.log` |
| `A2_sust_cpsat.py` | lema de sustitución por decisión, pares aleatorios | `A2_sust_cpsat.log` |
| `A2_ng.jl` | hecho NG, todos los grafos etiquetados `n ≤ 7` | `A2_ng.log` |
| `A2_hr_cpsat.py` | constantes de `H_r` por decisión CP-SAT | `A2_hr_cpsat_local_parcial.log` (110 + 9 instancias), `A2_hr_cpsat_vm.log` (130); `A2_hr_cpsat_v1_parcial.log` es una primera tanda sin ruptura de gemelos, cortada, que no se lee |

**Dónde corrió.** `A2_cadena.jl`, `A2_ng.jl`, `A2_sustitucion.jl` (`≤ 21`) y la primera parte de
`A2_hr_cpsat.py` corrieron en la PC local, desde snapshot, antes de la regla de Ariel de no computar
en local. Desde esa regla todo fue a la VM `erdos3` (`~/factory/codigo/factory_2026-11-11/A2/`,
`a2run.sh` con `setsid nohup`, ≤ 4 hilos): `A2_sustitucion.jl 24`, `A2_sust_cpsat.py`, y el resto de
`A2_hr_cpsat.py` (argumento `11` = reanudar en la entrada 11 del plan). Logs bajados por `scp`.
**Sin procesos vivos** en la VM ni en la PC al cerrar (`A2_FIN` presente).
Incidentes: la primera versión del juego A agotó memoria (matriz `(t,d)` completa; reescrita con dos
filas); la primera tanda de CP-SAT dejaba SIN_DECIDIR los `G` muy simétricos a `|H| = 96` y se
relanzó con ruptura de gemelos; la corrida local de CP-SAT fue cortada por la coordinadora.
