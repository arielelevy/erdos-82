# 151 · Mapa de `Part021.lean`

24/12/2026 · objetivo `17442acd` · un agente, sin gate. Leí entero `~/howe82/Conjectures/Erdos/P82/Part021.lean`
(1745 líneas; sin contar los `set_option`, 1463). No recompilé nada. Las líneas son las del archivo original.

**Resultado.** Part021 no aporta ninguna pérdida cuantitativa: no tiene parámetros, umbrales, `∀ᶠ` ni constantes. Es la
biblioteca de entropía que usan Part022 a Part026 para probar Marton con constante `64·m³`. Para la tasa, la pérdida está
en Part026, y el piso de esa ruta es logarítmico en `m` (§7).

## 1. Qué hace el archivo

1. Define, para variables aleatorias, `H[X]`, `H[X|Y]`, `I[X:Y]` e `I[X:Y|Z]` (sección `MartonFile27`).
2. Prueba el álgebra básica: regla de la cadena, subaditividad, submodularidad, independencia ⟺ información mutua nula
   y procesamiento de datos.
3. `MartonFile28` prueba, para núcleos en un grupo, `max(H[X],H[Y]) − I[X:Y] ≤ H[X±Y]`.
4. `MartonFile29` repite eso para variables aleatorias, con las identidades de cizalla (`H[X, X+Y] = H[X,Y]` y similares).
5. Todo es exacto o una desigualdad de Shannon sin constante. No aparecen grafos, `n`, `F` ni `log n`.

## 2. Definiciones y lemas principales (veinte)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 13 | `entropy` | `H[X] = measureEntropy (μ.map X)`, en logaritmo natural |
| 38 | `entropy_le_log_card` | `H[X] ≤ log |S|` si `S` es finito |
| 126 | `entropy_comp_of_injective` | `H[f∘X] = H[X]` si `f` es inyectiva |
| 185 | `prob_ge_exp_neg_entropy` | algún valor `s` tiene masa `≥ e^{−H[X]}` (por la masa total) |
| 338 | `condEntropy` | `H[X|Y]`, promedio en `y` de `H[X | Y=y]` |
| 544, 577, 584 | `chain_rule'`, `chain_rule`, `chain_rule''` | `H[X,Y] = H[X]+H[Y|X] = H[Y]+H[X|Y]`, y su despeje |
| 658 | `entropy_comp_le` | `H[f∘X] ≤ H[X]` |
| 692 | `mutualInfo` | `I[X:Y] = H[X]+H[Y]−H[X,Y]` |
| 716 | `condMutualInfo` | `I[X:Y|Z]`, promedio en `z` |
| 735 | `mutualInfo_nonneg` | `I[X:Y] ≥ 0`; de ahí sale `entropy_pair_le_add` (755) |
| 760 | `mutualInfo_eq_zero` | `I[X:Y] = 0` ⟺ `X`, `Y` independientes |
| 799 | `iIndepFun.entropy_eq_add` | la entropía de `m` variables independientes es la suma |
| 1114 | `ent_of_cond_indep` | con `X`, `Y` independientes dado `Z`: `H[X,Y,Z] = H[X,Z]+H[Y,Z]−H[Z]` |
| 1141 | `entropy_submodular` | `H[X|Y,Z] ≤ H[X|Z]` |
| 1180 | `entropy_triple_add_entropy_le` | `H[X,Y,Z]+H[Z] ≤ H[X,Z]+H[Y,Z]` |
| 1233 | `condMutual_comp_comp_le` | `I[f(X):g(Y)|Z] ≤ I[X:Y|Z]` |
| 1432 | `Kernel.max_entropy_le_entropy_sub_prod` | para núcleos: `max(H[κ],H[η]) ≤ H[κ−η]` con producto independiente |
| 1469 | `entropy_add_right` | `H[X, X+Y] = H[X,Y]` |
| 1712 | `max_entropy_le_entropy_sub` | `X`, `Y` independientes: `max(H[X],H[Y]) ≤ H[X−Y]` (1705 para la suma) |
| 1719 | `max_entropy_le_entropy_sum` | independientes: `H[X_{i₀}] ≤ H[Σ_{i∈s} X_i]` si `i₀ ∈ s` |

La fila de las líneas 544, 577 y 584 agrupa tres formas de un mismo lema.

**Todas las declaraciones:** 4 `def`, 137 `lemma` y 2 `alias` (781 y 796), 143 en total. Ningún `theorem`.

## 3. Constantes y parámetros

- **Ninguno que afecte una cota.** No hay exponentes, factores ni elecciones de escala.
- Los únicos números son internos de Lean: `maxRecDepth 8000` y `maxHeartbeats 4000000` antes de cada declaración.
- `m` aparece sólo como cantidad de variables en 799. La torsión `m` entra después, en Part026.

## 4. Los `∀ᶠ`

**No hay ninguno.** Hay cuatro `∀ᵐ` (casi todo punto de una medida, sin asintótica): 45 y 52 (`X ω ∈ A`), 509 (`Y ω = y` bajo
la medida condicionada) y 1099 (`I[X:Y | Z=z] = 0`). `Filter.EventuallyEq`, en 907 y 914, también es del filtro `ae`.

## 5. Dependencias

**Fuente.** Usé `review/enjambre/_gate38/_tmp/deps.tsv`, la tabla de dependencias que el gate del informe 38 extrajo del entorno
compilado (`Deps.lean`, tipo y término de cada declaración). No la regeneré.

- **Hacia atrás:** importa Part020. Usa Part020 (entropía de medidas y de núcleos, `Kernel.chain_rule`, soporte finito),
  Part018 (`FiniteRange`, `Proof82Pair`, `PFRCondIndepFun`) y Part019 (`condDistrib_*`, `AEFiniteKernelSupport`).
- **Hacia adelante:** la usan directamente sólo Part022, 023, 024, 025 y 026. De Part027 en adelante, nadie.
- **Uso real:** 93 de las 143 declaraciones están en la clausura de Part036, y ésa pasa por `Marton.ggmt` (Part026:1886).
  Las otras 50 no llegan a la prueba final. De la tabla del §2, son 38, 185 y 1432; las demás filas sí llegan.

Usos de los tres principales, por `grep`:

| Lema | Dónde |
|---|---|
| `entropy_triple_add_entropy_le` (1180) | Part023:304, 844, 972; Part024:125. Part022:220 usa la versión de núcleos, de Part020:1581 |
| `max_entropy_le_entropy_sub` (1712) | Part023:234, 246, 255; Part024:548; Part025:408 |
| `condMutual_comp_comp_le` (1233) | Part026:1151, 1204, 1271, las tres cotas de información mutua del minimizador |

**Cadena hasta #82:** Part021 → distancia de Ruzsa (022 y 023) → multidistancia (024 y 025) → `dist_of_X_U_H_le` (026) →
`ggmt : GGMT m (64·m³)` (Part026:1886) → `entropyConstant m = 64·m³` (Part034:220) → `eps`, `alpha`, `rankRate`.

## 6. Dónde se pierde

- **En Part021, en ningún lado.** No hay exponenciales, factoriales ni potencias de logaritmo que crezcan. El único `exp`
  es `e^{−H[X]}` (185 y 274), y esos dos lemas no se usan en la prueba.
- Las desigualdades usadas son las de Shannon con constante 1. Se alcanzan: `I ≥ 0` y la submodularidad, con independencia
  (condicional); `max(H[X],H[Y]) ≤ H[X−Y]`, con `Y` constante o con `X`, `Y` uniformes en un mismo subgrupo.
- **La pérdida aguas abajo está en Part026.** `k_eq_zero` (1715) fija `η = 1/(32m³)`, y `dist_of_X_U_H_le` da `2/η = 64m³`.
  El cubo sale de dos sumandos: `m·(2+η/2)·3m(4m+1)·η` (tres informaciones mutuas, 1140, 1177 y 1244) y
  `4(m³−m²)·η` (distancias condicionadas, 1516).
- **Efecto en la tasa.** Según `L_contraste.md` (no lo rehíce), con primos `q ≤ Q ≍ C log C`, el `q³` pone 3 de las 5
  potencias de `C` en `j₁ ≍ C⁵ log⁶ C`.

## 7. Dónde mejoraría una cota

**Dentro de Part021 no hay ningún cambio que mejore algo.** Los tres lugares son de Part026, el destino de estos lemas.

1. **`η` en `k_eq_zero` (Part026:1715) y `dist_of_X_U_H_le`: barato y casi inútil.** La prueba sólo necesita
   `(28m³+2m²)η + (6m³+3m²/2)η² < 1`. Con `η = 1/(30m³)` alcanza para todo `m ≥ 2`: el lado izquierdo es a lo sumo
   `28/30 + 1/30 + (6+3/4)/(900·8) < 0,97`. Daría `60m³` en lugar de `64m³`. `c` mejora un factor `(64/60)^{3/5} ≈ 1,04`.
   Con `28m³` o menos el argumento no cierra.
2. **Binario, `m = 2`: reemplazar 512 por la constante de la prueba especial de característica 2.** Las formas que
   recuerdo de Gowers–Green–Manners–Tao dan `d[X;U_H] ≤ (11/2)·d[X;X]`. **Es de memoria:** no leí el enunciado y el
   proyecto no lo trae. El código usa `C_g` en dos factores (`100·C_g` y `100(C_g+1)`), así que la `K_∞` de 67 bajaría
   `512·513/(5,5·6,5) ≈ 7300` veces y `c`, por la raíz quinta, subiría unas 5,9. No cambia ningún exponente. Portar esa
   prueba no es barato.
3. **El cubo para `q` primo impar: lo único que movería un exponente.** Si `GGMT q C_q` valiera con `C_q ≍ q^a`, `a > 0`,
   la misma tabla daría `j₁ ≍ C^{a+2}` salvo logaritmos, y `(log₄ n)^{1/(a+2)}` en lugar de `(log₄ n)^{1/5}`.
   **PARCIAL:** es sustituir `q³` en la tabla ajena. No es un cambio barato.

**Piso para el punto 3 (PROBADO acá, sin gate).** Para todo primo `q ≥ 5` y todo real `C` con `GGMT q C`:
`C > log⌊√q⌋ / (2 log 2)`.

> Sea `G = ℤ/q`, `N = ⌊√q⌋ ≥ 2` y `p` uniforme en `{0,…,N−1}`. Es simétrica respecto de `s = N−1`, como pide `GGMT`
> (`Reflected`, Part005:462). `H(p) = log N`, y `diffLaw p` vive en a lo sumo `2N−1` puntos, así que
> `δ = H(diffLaw p) − H(p) ≤ log((2N−1)/N) < log 2`. Los subgrupos son `0` y `G`.
> Con `V = 0`, la primera condición de `GGMT` da `log N ≤ 2Cδ`.
> Con `V = G`, la segunda da `log q ≤ log N + 2Cδ`, o sea `2Cδ ≥ log(q/N) ≥ log N`.
> En los dos casos `2Cδ ≥ log N > 0`. Entonces `C > 0`, `δ > 0` y `C ≥ log N/(2δ) > log N/(2 log 2)`. ∎

Consecuencia: ninguna versión de `GGMT q C_q` uniforme en `q` tiene `C_q` acotada. Entre `log q` y `q³` queda **ABIERTO** acá.
No dice nada de rutas que eviten `GGMT` o los primos grandes.

## Qué queda probado

- **PROBADO:** el piso de `C` del §7, con la prueba escrita arriba.
- **PROBADO (cuenta):** `η = 1/(30m³)` cumple la desigualdad numérica de `k_eq_zero` para todo `m ≥ 2`. No compilé el cambio.
- Por lectura completa: Part021 no tiene `∀ᶠ`, constantes ni parámetros.

## Qué no

- No verifiqué la tabla `deps.tsv` ni las tablas de `L_contraste.md` y del informe 67: las tomo como están.
- De Part022 a Part026 leí los enunciados y tramos citados, no las pruebas completas.
- No leí la fuente de la constante `11/2`.

## Primer paso que falta

Un `GGMT q C_q` con `C_q = o(q³)` para `q` primo impar. No encontré ninguno en el repo; no busqué en la literatura.

## Siguiente paso concreto

Leer en Part026 los dos sumandos cúbicos (1140–1244 y 1516–1585) y decidir si, para `q` primo, alguno baja de `m³`.
Tienen que bajar los dos: con uno solo, el otro mantiene el cubo.

## Control numérico (segundos; no es prueba)

```python
from fractions import Fraction as Q
from math import log,isqrt
g=lambda m,e:m*(2+e/2)*3*m*(4*m+1)*e+4*(m**3-m**2)*e      # Part026, k_eq_zero: hace falta g<1
for c in (28,29,30,32): print(c,[g(m,Q(1,c*m**3))<1 for m in (2,3,4,5,7,11,101,10007)])
for q in (101,10007,1000003):                               # intervalo de largo N en Z/q
    N=isqrt(q); d=sum(-(w/N**2)*log(w/N**2) for w in [N-abs(t) for t in range(-N+1,N)])-log(N)
    print(q,N,d,min(log(N),log(q/N))/(2*d),log(N)/(2*log(2)))
```

Salida: con 28 falla en los ocho `m`; con 29 falla sólo en `m = 2`; con 30 y 32 pasa en todos. En el intervalo, `δ` = 0,4912,
0,4999 y 0,5000, y `C` tiene que ser al menos 2,34, 4,61 y 6,91 (la cota escrita da 1,66, 3,32 y 4,98).

ESTADO: PARCIAL — mapa de lectura: leídas las 143 declaraciones del archivo (4 `def`, 137 lemas, 2 alias), 20 filas en la tabla; Part021 no pierde nada cuantitativo, el `64·m³` nace en Part026.
