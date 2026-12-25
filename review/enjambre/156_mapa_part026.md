# 156 · Mapa de `Part026.lean` (prueba de Howe y otros, port en `~/howe82`)

Autor: un agente (Claude Fable 5.2), sesión retomada tras un corte. Sin gate. Mapa de lectura, no prueba.
Fuente leída: `~/howe82/Conjectures/Erdos/P82/Part026.lean` (1905 líneas; 41 `lemma`/`theorem`, 4 definiciones:
1 `class`, 1 `structure`, 1 `noncomputable def`, 1 `def`). `~/howe82` existe; no se editó ni recompiló.

**Alcance de la lectura.** Leí todos los *enunciados* (41/41) y las pruebas completas de `k_eq_zero` (cierre numérico),
`dist_of_X_U_H_le`, `pigeonhole` y el bloque final `Bounty.Regular82.Marton`. Del resto de las pruebas leí sólo el
encabezado: no afirmo nada sobre su interior.

## 1. Qué hace el archivo

1. Es la **última parte del port de la conjetura de Marton (PFR) para grupos de torsión `m`** por el método entrópico
   de «multidistancia» (Gowers–Green–Manners–Tao); las secciones se llaman `MartonFile39`–`MartonFile42`
   (atribución a GGMT: mía, por la forma de los enunciados; el archivo no cita la fuente).
2. Prueba la regla de la cadena para multidistancia en una matriz `(m+1)×(m+1)` de variables (l. 15) y define el
   funcional `multiTau` con parámetro `η` y su minimizador (l. 344–466).
3. Analiza el minimizador: tres cotas de información mutua condicional `≤ m(4m+1)η·k` (l. 772, 1140–1244), cotas
   de entropía y distancia para las sumas `W`, `Z₂` (l. 1375–1516) y concluye `k = 0` con `η = 1/(32m³)` (l. 1715).
4. De ahí: toda variable `X` en un grupo abeliano finito de torsión `m` está a distancia de Ruzsa
   `≤ 64m³·d[X;X]` de la uniforme en un subgrupo (l. 1804).
5. Exporta al resto de la prueba, en el vocabulario propio (`Entropic`, `GGMT` de Part017/Part005):
   `Marton.ggmt : GGMT m (64 m³)` para `m ≥ 2` (l. 1886). **No hay grafos, ni `n`, ni `∀ᶠ` en el archivo.**

## 2. Definiciones y lemas principales (20)

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 5 | `Proof82FinSub` | Fórmula `rfl` de la resta en `Fin n` como entero módulo `n` (auxiliar suelto, sin relación con Marton). |
| 2 | 15 | `cor_multiDist_chainRule` | Para `X` independiente indexada por `Fin(m+1)²`: `I[sumas por columna : sumas por fila | suma total] ≤ Σ_{j<m}(D[X_{·j}] − D[X_{·j} | sumas de cola]) + D[X_{·,último}] − D[sumas por fila]`. |
| 3 | 339 | `class MeasurableFinGroup` | Grupo abeliano finito con σ-álgebra discreta. |
| 4 | 344 | `structure multiRefPackage` | Datos: `m ≥ 2`, torsión `m•x = 0`, variable de referencia `X₀`, `0 < η ≤ 1`. |
| 5 | 356 | `multiTau` | `τ(X) = D[X_1..X_m] + η·Σ_i d[X_i; X₀]`. |
| 6 | 378 | `multiTauMinimizes` | `X` minimiza `τ` sobre todas las `m`-tuplas medibles en espacios de probabilidad. |
| 7 | 399/428/448 | `multiTau_continuous`, `multiTau_min_exists_measure`, `multiTau_min_exists` | `τ` es continua en las leyes y existe un minimizador (compacidad; sin cota cuantitativa). |
| 8 | 467 | `multiTau_min_sum_le` | En el minimizador `Σ_i d[X_i;X₀] ≤ 2m·η⁻¹·d[X₀;X₀]`. |
| 9 | 507/532 | `sub_multiDistance_le`(`'`) | `D[X] − D[X'] ≤ η·Σ_i d[X_{φ i}; X'_i]` para todo `X'` (y toda permutación `φ`). |
| 10 | 565/646 | `sub_condMultiDistance_le`(`'`) | Lo mismo con `D[X'|Y]` y distancias condicionales. |
| 11 | 772 | `mutual_information_le` | Para una matriz `m×m` independiente cuyas columnas son copias permutadas del minimizador: `I[sumas col. : sumas fila | total] ≤ m(4m+1)·η·k`, `k = D[X]`. |
| 12 | 1140/1177/1244 | `mutual_information_le_t_12/23/13` | Las tres `I[Z_a : Z_b | W] ≤ m(4m+1)ηk` con `Z₁=Σ i·Y_ij`, `Z₂=Σ j·Y_ij`, `Z₃=Σ(−i−j)Y_ij`, `W=ΣY_ij` (`Z₁+Z₂+Z₃=0`, l. 1114). |
| 13 | 1332/1347 | `Q_dist`, `Q_ent` | Las sumas por columna `Q_j`: `d[Q_j; −Q_{j'}] ≤ 2k` y `H[Q_j] = k + m⁻¹ΣH[X_i]`. |
| 14 | 1375 | `entropy_of_W_le` | `H[W] ≤ (2m−1)k + m⁻¹ΣH[X_i]`. |
| 15 | 1420 | `entropy_of_Z_two_le` | `H[Z₂] ≤ (8m²−16m+1)k + m⁻¹ΣH[X_i]`. |
| 16 | 1473 | `mutual_of_W_Z_two_le` | `I[W : Z₂] ≤ 2(m−1)k`. |
| 17 | 1516 | `sum_of_conditional_distance_le` | `Σ_i d[X_i; Z₂ | W] ≤ 4(m³−m²)k`. |
| 18 | 1615 | `dist_of_U_add_le` | Si `T₁+T₂+T₃=0`, existe `U` con `d[U;U] + αΣd[Y_i;U] ≤ (2+αn/2)(I₁₂+I₁₃+I₂₃) + αΣd[Y_i;T₂]` (usa `ent_bsg`, Part023:901). |
| 19 | 1715 | `k_eq_zero` | Con `η = 1/(32m³)` el minimizador tiene `D[X] = 0`. |
| 20 | 1804 | `dist_of_X_U_H_le` | Torsión `m ≥ 2`: existe subgrupo `H` y `U` uniforme en `H` con `d[X;U] ≤ 64m³·d[X;X]`. |
| + | 1865/1886/1890/1898 | `entropic_bounded`, `ggmt`, `exists_ggmt`, `exists_ggmt_pos` | `Entropic m (64m³)`; `GGMT m (64m³)`; `∃ C ≥ 1, GGMT m C` para `m ≥ 2` y, pasando por `2m`, para `m > 0`. |

Lemas no listados (auxiliares): `multiTau_of_ident` 362, `multiTauMinimizes_of_ident` 387, `multiDist_of_cast` 684,
`iIndepFun.sum_elim` 710, `condMultiDist_of_cast` 749, `Q_eq` 1111, `sum_of_z_eq_zero` 1114, `indep_yj` 1131,
`torsion_mul_eq` 1170, `Q_ident` 1306, `Q_mes` 1327, `Q_indep` 1363, `Z2_eq` 1412, `pigeonhole` 1589.

## 3. Constantes y parámetros (leídos en la fuente)

| Línea | Constante | Dónde |
|---|---|---|
| 1715, 1826 | **`η = 1/(32 m³)`** | elección del parámetro del funcional; única elección libre del archivo |
| 1804, 1865, 1886 | **`C = 64 m³`** (`= 2/η`, l. 1855–1857) | constante de Marton/GGMT exportada |
| 467 | `2m·η⁻¹` | suma de distancias a la referencia en el minimizador |
| 772, 1140–1244 | `m(4m+1)·η` | información mutua condicional |
| 1375 | `2m − 1` | entropía de `W` |
| 1420 | `8m² − 16m + 1` | entropía de `Z₂` |
| 1473 | `2(m−1)` | `I[W:Z₂]` |
| 1516 | `4(m³ − m²)` | suma de distancias condicionales |
| 1615 | `2 + αn/2` (con `α = η`, `n = m`) | BSG entrópico |
| 1332 | `2` | `d[Q_j; −Q_{j'}] ≤ 2k` |
| 1779–1781 | desigualdad de cierre: `m(2+η/2)·3m(4m+1)η + 4η(m³−m²) < 1` | lo que fija `η`; con `η = 1/(32m³)` da aprox. `(24.2m³+…)/(32m³)` |
| 1890–1894 | `C ≥ 1` vía `64·2³ = 512` | `exists_ggmt` |
| 1899 | `m ↦ 2m` | `exists_ggmt_pos` usa la constante de `2m`: `64(2m)³ = 512m³` |

En `GGMT` (Part005:462) la constante entra como `2C·(H(diffLaw p) − H p)`: defecto `128 m³` por unidad de duplicación entrópica.

## 4. `∀ᶠ`

**Ninguno.** `grep` de `∀ᶠ`, `Eventually`, `eventually`, `atTop` en el archivo: 0 apariciones. (`open Filter` en l. 10
no se usa en ningún enunciado.) Todo es exacto y finito: el archivo no aporta umbrales a la lectura `exp₄`.

## 5. Dependencias

**Hacia atrás** (por `grep` de nombres usados): importa `Part025` (l. 1). Usa de Part025 `multiDist` (l. 20),
`condMultiDist`, `multidist_eq_zero` (l. 710), las reglas de la cadena (`multiDist_chainRule` 1001,
`cond_multiDist_chainRule` 1070, `iter_multiDist_chainRule` 1235) y `multidist_ruzsa_*` (245–481); de Part023
`ent_bsg` (l. 901); de Part017 `Entropic` (l. 680) y `gGMT_of_entropic` (l. 697); de Part005 `GGMT` (l. 462).

**Hacia adelante** (`grep` en Part000–Part036, fuera de Part026):

- `Marton.exists_ggmt`: **Part027:8**, con `m := 2`.
- `Marton.ggmt`: **Part034:238, 256, 306** (con `m` general `≥ 2`) y **Part034:335** (con `m = 2`).
- `exists_ggmt_pos`, `entropic_bounded`, `dist_of_X_U_H_le`, `k_eq_zero`, `multiTau`, `multiRefPackage`,
  `cor_multiDist_chainRule`, `mutual_information_le`, `Proof82FinSub`, `MeasurableFinGroup`: **no aparecen en
  ningún otro archivo**. `exists_ggmt_pos` y `Proof82FinSub` quedan sin uso.
- La proposición `GGMT` como hipótesis circula por Part005, 007, 008, 013, 014, 015, 017, 033, 034: ahí es donde la
  constante `C` de este archivo entra a las cotas de grafos (no leído acá: ver los mapas de esos archivos).

## 6. Dónde se pierde cuantitativamente

No hay exponenciales, factoriales ni potencias de logaritmo en el archivo (`grep` de `Real.exp`, `factorial`: 0).
La única pérdida es **polinomial en `m`**:

- **`C = 64m³`** (l. 1804). Viene de `η⁻¹ = 32m³` (l. 1715) por el factor 2 de `multiTau_min_sum_le` (l. 467).
- El cubo sale de sumar en `k_eq_zero` (l. 1779) `m·2·3m(4m+1)η ≈ 24m³η` (tres informaciones mutuas, l. 1140–1244,
  cada una con un `m²`, por `m` del paso `D[U,…,U] ≤ m·d[U;U]`) y `4m³η` (l. 1516).
- `entropy_of_Z_two_le` (l. 1420) con `8m²` es cuadrática pero no entra en el término dominante directamente
  (entra a través de l. 1516).
- **Existencia del minimizador por compacidad** (l. 428): no constructiva, pero no cuesta nada cuantitativo.

**Para la tasa de #82** (leído en Part027:1–10 y Part034:225–340, sólo enunciados):

- Part027:8 (`from_direct`, el paso al teorema final `F(n)/log n → ∞`) usa `exists_ggmt` con **`m = 2`**: `C = 512`.
- Part034:335 (`eventual_binary_bound`) usa `ggmt` con `m = 2`. Es el enunciado con `η = exp(−(log log n)^M)` y
  `τ n = (log log n)^(−b)`: la pérdida iterada está ahí, no en `C`.
- Part034:238 (`nonbinary_obstruction`, `m ≥ 3`), 256 (`common_test`, `m ≥ 2`, pide `m ≤ n`) y 306 usan `ggmt` con
  `m` **cuantificado antes del `∀ᶠ n`**: en esos enunciados `m` es fijo respecto de `n`.
- PARCIAL: no leí quién instancia esos tres lemas ni con qué `m`. En `common_test` la hipótesis `m ≤ n` y el uso
  de `log m ≤ log n` (l. 255–257) dejan abierta una instancia con `m` creciente; ahí `C = 64m³` entraría vía
  `entropyConstant m` y `rankRate`. Con `m` acotado, Part026 **no es cuello** de la tasa.

## 7. Cambios baratos posibles

1. **`m = 2`: usar la constante conocida de PFR en característica 2.** PARCIAL (cita de memoria, sin leer la fuente
   acá): la literatura da para `m = 2` constantes de un dígito o dos (GGMT `12`, mejoras posteriores `≤ 11`, `9`),
   contra `64·8 = 512` de l. 1886. Barato sólo si esa prueba ya estuviera portada; no está en este archivo. Mejora
   un factor constante (`~50×`) en `C`, y por lo tanto en lo que dependa de `C` aguas abajo; no cambia la forma de la
   tasa si `C` es constante.
2. **Afinar `η`.** La desigualdad de cierre (l. 1779) tiene poca holgura. Control numérico (no es prueba; script
   abajo) de `m(2+η/2)·3m(4m+1)η + 4η(m³−m²) < 1` con `η = 1/(d·m³)`, `m = 2..1999`: pasa para `d = 32, 31, 30`;
   **falla** en `m = 2` para `d = 29` (`1,0010`) y en todo `m` probado para `d = 28`. Ganancia máxima por esta vía:
   `C = 60m³` en vez de `64m³`. Irrelevante para la tasa: `28m³η < 1` es el límite del método tal como está.
   Para bajar el exponente 3 habría que cambiar el argumento (los tres `m(4m+1)` de l. 1140–1244), no la constante.

   ```python
   for m in range(2,2000):
       for d in (32,31,30,29,28):
           e=1/(d*m**3); v=m*(2+e/2)*(3*m*(4*m+1)*e)+e*4*(m**3-m**2)
           if v>=1: print(m,d,v)
   ```
3. **Borrar `exists_ggmt_pos` (l. 1898)** o no usarla: mete `512m³` en vez de `64m³` y no tiene usuarios. Sin efecto
   en la cota final; sólo limpieza. Ninguno de los tres cambia un `exp_k`.

## Qué queda probado
- Nada nuevo. Lo de arriba es lectura de enunciados de un archivo que compila (según la cabecera del 23/12).

## Qué no
- No leí el interior de 37 de las 41 pruebas. De Part034 y Part027 leí sólo los enunciados que llaman a `ggmt`.
- La atribución a GGMT y las constantes «de la literatura» del §7.1 son de memoria, sin fuente leída.

## Primer paso que falta
- Saber con qué `m` se instancian `nonbinary_obstruction`, `common_test` y el lema de Part034:~296 aguas abajo
  (¿`m` acotado o `m = m(n)`?). Si es acotado, Part026 sale de la lista de candidatos para atacar la tasa.

## Siguiente paso concreto
- `grep -n "nonbinary_obstruction\|common_test\|entropyConstant" Part03*.lean` y seguir el `m` hasta el teorema
  final; anotar cómo entra `entropyConstant m` (función de `C`) en `rankRate`, `lengthScale` y `cut`.

ESTADO: PARCIAL — mapa de lectura: 41 de 41 enunciados cubiertos (20 + 4 finales en tabla, 14 auxiliares listados) y 4 pruebas leídas enteras; el archivo es Marton/PFR de torsión `m` con `C = 64m³`, sin ningún `∀ᶠ`.
