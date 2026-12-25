# 163 · Mapa de `Part033.lean`

24 y 25/12/2026. Un agente (`claude-opus-5-6`), sin subagentes. **Sin gate.** Leí entero `~/howe82/Conjectures/Erdos/P82/Part033.lean`
(2091 líneas, 23 secciones `Source…`, 97 teoremas, 27 `def`, 8 `∀ᶠ`). Las líneas sin archivo son de Part033.

**Resultado aparte del mapa:** las constantes del potencial entrópico están muy holgadas. Cambiarlas compila hasta
`Bounty.target` con los tres axiomas habituales (§7.1). Mejora constantes, no la altura de la torre ni el exponente `1/5`.

Notación: `C` es la de `F ≤ C log n`; `C_g` es la constante de GGMT (`C` en este archivo). Part034:220 pone
`C_g = 64q³`, así que es 512 para `q = 2`. `N = |X|`, `L = log n`.

## 1. Qué hace

1. Prueba un teorema inverso para sumas en grupos de torsión `m`: si la suma de `2^j` copias tiene un átomo de masa
   `e^{−D}`, la variable cae en una clase de un subgrupo `V` con masa `exp(−O(C_g D)·(1−eps)^j)` y `log|V| = O(C_g D)`.
2. Lo aplica a columnas muestreadas de una matriz sobre `ℤ/m`: se reconstruyen con pocos generadores y pocas filas.
3. Con un momento de validación y una cota de unión sale la **prueba de residuos**: si la matriz no tiene rectángulos
   grandes casi de rango bajo, menos de `n^{1−σ/32}` filas dejan de tener dos residuos populares en `D`.
4. Da la hipótesis «sin rectángulos» por dos vías: `m = 2` desde `¬RefSplit`, y `m ≥ 3` desde `Rich5` con caracteres.
5. Elige los parámetros de escala: `packetB`, `priority`, `radius`, `lengthScale`, `rankRate`, `cut`, `tolerance`.

## 2. Definiciones y lemas principales

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 62 | `potential` | `H(q) + M·KL(q‖p)`, con `M = 100(C_g+1)` (Part005:603) |
| 2 | 100 | `atom_halving` | pasar de `p*p` a `p` contrae el potencial por `1−eps` y paga `(1/10)·log|V|` |
| 3 | 213 | `atom` | átomo `≥ e^{−D}` en `2^j` copias ⟹ clase de `V` con masa `≥ exp(−10MD(1−eps)^j)` y `log|V| ≤ 10MD` |
| 4 | 250 | `alpha` | `−log(1−eps)/log 2`; por `eps_power` (259), `(1−eps)^j = (2^j)^{−α}` |
| 5 | 284, 287 | `rankRate`, `cut` | `10M(B+1)/log 2 + 3` y `ση/(4096m²(D+1))` |
| 6 | 323 | `sample_sizes` | elige `q` (momento) y `r` (muestras) que cumplen el presupuesto |
| 7 | 386, 390 | `PrefixOK`, `lengthScale` | existe `2^d ≤ h` con `10M(B+1)(1−eps)^d ≤ σ/128`; `⌈D·τ^{−2/α}⌉` |
| 8 | 482 | `packet_scale` | para `d` grande, `radius ≤ (β/100)·priority`, `radius ≤ c·d` y `A·log(2d+1)+2 < d/(32·priority)` |
| 9 | 513 | `residue_scale` | para `d` grande y `d ≤ 2t`, `C(packetB+1)·t^{−α} < d^{−α/2}/128` |
| 10 | 596 | `packet_parameters` | para `D` grande hay `K` tal que, con `d = lengthScale`, `rankRate ≤ K(1+log 1/τ)` y vale `PrefixOK` |
| 11 | 649 | `row_compression` | la imagen de un morfismo desde `C` la determinan `≤ log₂|C|` filas |
| 12 | 846 | `sample_description` | columnas en una clase de `H` con `m|H| ≤ 2^j`: las recuperan `j` columnas y `≤ log₂ m^j` filas |
| 13 | 979, 1048 | `validation_moment`, `validation_union` | cada fila de control multiplica el momento por `p+(1−η)^q`; unión sobre `N^j·2^r` descripciones |
| 14 | 1152 | `many_samples` | si cada fila cubre fracción `c` de `D`, muchas `r`-tuplas cubren fracción `δ` a la vez (Jensen) |
| 15 | 1308 | `common_residue_test` | versión abstracta: `RectangleFree` + entrada atómica + presupuesto ⟹ menos de `E` filas malas |
| 16 | 1391 | `sufficient_budget` | con `A ≥ 8` y `L ≥ 4`, los tamaños de `sample_sizes` cierran el presupuesto |
| 17 | 1568 | `scaled_test` | la prueba en potencias de `n`: malas `< n^{1−σ/32}` |
| 18 | 1651 | `coset_scales` | elige `l` y `j` para el caso `m ≥ 3`, con umbral en `L` |
| 19 | 2012 | `eventual_nonbinary_free` | `Rich5` ⟹ `RectangleFree` para todo rango `d ≤ D·log n`, `m ≥ 3` |
| 20 | 2044, 2069 | `nonbinary_test`, `binary_test` | las dos salidas del archivo, aplicadas a la incidencia de un grafo |

## 3. Constantes y parámetros

| Línea | Valor | Papel |
|---|---|---|
| Part005:603, 606 | `M = 100(C_g+1)`, `eps = 1/(100M) = 1/(10⁴(C_g+1))` | contracción; se usan sólo en Part033 |
| 44, 104 | peso `1/10` de `log|V|` | de ahí el 10 de `10MD` (151, 216) y de `rankRate` |
| 250 | `1/α ≈ 6931·(C_g+1)` | `3,56·10⁶` con `C_g = 512` |
| 284 | `10M(B+1)/log 2 + 3` | rango por unidad de `log n` |
| 287 | `4096·m²·(D+1)` | popularidad mínima `θ` |
| 331–332 | `q = ⌈σL/(32η)⌉`, `r = ⌈896·m(D+1)L/(ση)⌉` | momento y cantidad de muestras |
| 387 | `σ/128` | error admitido por prefijo |
| 390 | exponente `−2/α` | `d ≍ D·τ^{−2/α}`; `2/α ≈ 7,1·10⁶` en el caso binario |
| 435, 438, 441 | `(A+4)log(2d+1)+11`, `⌊√(2d)⌋`, `⌈2·packetB+8⌉` | `packetB`, `priority`, `radius` |
| 1571–1579 | exponentes `1−σ/128`, `1−σ/64`, `1−σ/32`, `1−σ/16` | tamaño de `X`, lado `S`, filas malas, lado `T` |
| 1571 | `8 ≤ σL/32` | `L ≥ 256/σ` |
| 1617–1622 | `l·D·log m ≤ σ/8`; `R = L/4`; excepciones `n^{1/5}`; `σ ≤ 1/4` | reparto de `coset_sizes` |
| 1660–1667 | `l = min(1, σ/(8D log m))`, `j = ⌈100·C_g·log 8/l⌉`, `K = 4·2^{2j}` | profundidad de la vía de caracteres |
| 1863, 1999 | `separation = min(ρ/(2m), cos(π/m)/4)`, `tolerance = separation/8` | error por entrada en `m ≥ 3` |

## 4. Los ocho `∀ᶠ`

| Línea | Lema | Variable | Condición |
|---|---|---|---|
| 446 | `packet_log` | `d` | `a·log(2d+1)+b < c·d^α` |
| 483 | `packet_scale` | `d` | las cinco condiciones de `priority` y `radius` (fila 8) |
| 514 | `residue_scale` | `d` | `C(packetB+1)t^{−α} < d^{−α/2}/128` para todo `t` con `d ≤ 2t` |
| 578 | `prefix_packet` | `d` | `PrefixOK` para todo `h ≥ d` y `τ ≥ d^{−α/2}` |
| 597 | `packet_parameters` | `D` real | existe `K` que sirve para todo `τ ∈ (0,1]` |
| 1654 | `coset_scales` | `L` | `L ≥ 8`, `L ≥ 8(log 2+log m)/σ`, `L ≥ −4·log(cos(π/m)/2)·K` (671–673) |
| 2014 | `eventual_nonbinary_free` | `n` | la anterior con `L = log n`, y `n > 1` |
| 2046 | `nonbinary_test` | `n` | la anterior, `n > 1`, `L ≥ log m`, `L ≥ 256/σ` (2058–2060) |

Los cinco primeros son umbrales de escala, no de `n`. `binary_test` no tiene `∀ᶠ`: pide `8 ≤ σL/32` como hipótesis.
Alturas, tomadas de los informes 33 y 45 y no recalculadas acá: los tres últimos son `exp₂` de un polinomio en `C`, que
esos informes cuentan como `≤ exp₃`. Ninguno es cuello en `exp₄`.

## 5. Dependencias

**Antes** (importa sólo Part032, que arrastra el resto):
- Part005: `Prob`, `H`, `KL`, `conv`, `dyad`, `push`, `GGMT` (462), `M`, `eps`, `mass`, `kl_push`, cocientes.
- Part007: `halves`, `pairInfo`, `delta` y `halves_mean_subgroup` (1976), que es donde entra GGMT.
- Part014 y Part015: `dotChar`, `rotate`, `cos_pos`; `rate` (468), `err`, `RichOn`, `incidence`, `low_order` (955),
  `CappedPiece`, `pieceSize`, `sum_over_pieces` (1206), `affine_dot_le` (1409).
- Part032: `TwoPopular` (1178), `modal_of_failure` (1184). Part000: `degIn`, `adj`, `Rich5` (531), `RefSplit` (538).

**Después** (`grep` de palabra completa en Part034–036):
- `binary_test`: sólo Part034:87, en `eventual_binary_test`.
- `nonbinary_test`: sólo Part034:120, en `eventual_fixed_test`.
- `scaled_test`: sólo Part034:256, en `common_test`.
- `packet_parameters` (Part034:71), `prefix_packet` (Part034:116), `packet_rank_bound` (Part034:177) y `packet_scale` (Part034:707): un uso cada uno.
- Las definiciones `packetB`, `priority`, `radius`, `rankRate`, `lengthScale`, `cut` y `tolerance` siguen hasta Part035.
- `atom_power` y `residue_scale` no aparecen en Part034–036; `residue_scale` se usa dentro del archivo (581). `atom_power`
  (269) no se usa en ningún archivo.

## 6. Dónde se pierde

| Línea | Pérdida | Efecto |
|---|---|---|
| 250, con `eps` | `1/α ≍ C_g = 64q³` | **la más importante.** `log d_q ≍ (1/α_q)·log C ≍ q³ log C`; con `q ≤ Q ≍ C log C` da el `C³` de `log D₀` |
| 390 | `τ^{−2/α}` | potencia de `log log n` de grado `≈ 87·7,1·10⁶` en la escala binaria. Es absoluta |
| 482–535 | `d^{−α/2}`: la mitad de `α` se gasta en absorber un logaritmo | factor constante en `log d_q` (§7.2) |
| 284 | `D = rankRate ≍ C_g·B`, con `B ≍ A·log d` | multiplica `D/σ`, que es la entrada de la torre en Part014 |
| 1660–1681 | `L ≥ 4^{j+1}·O(1)`, `j ≍ C_g·D·log m/σ` | exponencial en `L`: `n ≥ exp₂(poly C)` |
| 1055 | unión `N^j·2^r` | la paga la validación. Fuerza `r ≍ mDL/(ση)` |
| 287, 332 | `θ ≍ ση/(m²D)` | en binario `η = exp(−(log L)^M)`, así que `−log θ` lleva `(log L)^M`; lo absorbe `Tiny` |
| 1904 | factor 4 de `pair_pieces`, más el 8 de `tolerance` | constante |

No hay factoriales en este archivo. Los `(2d_q)!` se forman después, con los `d_q` que salen de acá (Part034:481,
`fixedUnit`, según el informe 45).

## 7. Cambios baratos

### 7.1 Constantes del potencial (hecho en Lean, sin gate)

`contract_small` (40) sólo necesita, con peso `λ` para `log|V|`:
`2C_g(1+λ)+λ ≤ M/2` y `λ + eps·(4C_g(1+λ)+M+1) ≤ 1`. `contract_big` (29) pide `M ≥ 2` y `eps ≤ 1/2`. Para `C_g` grande,
`(M/λ)·(1/eps)` se minimiza en `λ = 1/3`. Tomé:

| | Original | Nuevo | Factor |
|---|---|---|---|
| `M` | `100(C_g+1)` | `16(C_g+1)/3` | 18,75 |
| `eps` | `1/(10⁴(C_g+1))` | `1/(16(C_g+1))` | 625 |
| peso de `log|V|` | `1/10` | `1/3` | |
| cota de `log|V|` | `1000(C_g+1)·D` | `16(C_g+1)·D` | 62,5 |
| `1/α` con `C_g = 512` | `3 555 845` | `5 689` | 625,04 |

**PROBADO** (compila, un agente): para todo `m` y todo `C_g ≥ 1` con `GGMT m C_g`, `atom` vale con `log|V| ≤ 16(C_g+1)D` y
masa `≥ exp(−16(C_g+1)D(1−eps)^j)`. Con `rankRate = 3M(B+1)/log 2+3` y `alpha` nuevas, copias de Part033–036
compilan sin errores ni `sorry` en Lean 4.36.0, y `#print axioms Bounty.target` da `propext`, `Classical.choice` y
`Quot.sound`. Part034 y Part035 no necesitaron ningún cambio salvo el `import`; a Part036 le agregué dos comandos de consulta.

**Efecto en la tasa: lectura, no teorema.** Con las fórmulas del informe 67, `log D₀ ∝ 1/α_q` baja 625 y `P` baja 62,5.
Entonces `depth ~ 3,2224·10³²·C⁵log⁶C` pasaría a `~ 8,25·10²⁷·C⁵log⁶C`, y la constante de la tasa subiría cerca de
`39062,5^{1/5} ≈ 8,3`. El `C⁵` no cambia, y tampoco la altura. No compilé esto junto con los recortes 02 y 03 (`Flat03`).

### 7.2 No gastar media `α` cuando `σ` está fijo (cuenta a mano, sin Lean)

`eventual_fixed_test` (Part034:100) usa `prefix_packet`, que pasa por `d^{−α/2} ≤ σ`. Con `σ` fijo alcanza pedir
`10M(B+1)·2^α·d^{−α} ≤ σ/128`. Con `M ≍ C³`, `B ≍ C⁴` y `1/σ ≍ C` (salvo logaritmos), eso da `log d_q ~ 8·log C/α_q` en vez de
`14·log C/α_q`: un factor `1,75`. Habría que escribir la variante de `residue_scale` y cambiar una línea de Part034.
En la escala binaria `τ` varía y la mitad de `α` sí cumple una función.

### 7.3 Reparto de `coset_sizes` (cuenta a mano, poco valor)

En 1622 se usa `R = L/4` y sobra lugar: el lado derecho es casi `n^{1−σ/2}` y el izquierdo `n^{9/20}`. Con `R = L/2` el
umbral de 1673 baja a la mitad. No cambia ninguna altura. Rinde más 7.1, que ya divide `D` por 62,5 dentro del exponente `j`.

**Lo que no es barato:** el exponente `1/5` de la lectura viene de `1/α_q ≍ q³`. Subirlo pide una dependencia mejor en `q` de la
constante de GGMT, u otro uso de los primos `q ≤ Q`; no lo da un ajuste de este archivo.

## Qué queda probado

- 7.1, como enunciado en Lean compilado por mí. No tiene gate.
- Las líneas y los enunciados de §§2–5 están leídos en la fuente.

## Qué no

- Las alturas de §4 y los órdenes en `C` de §§6 y 7 vienen de los informes 33, 45 y 67, o de cuentas a mano con esos datos.
- 7.2 y 7.3 no están en Lean.
- De Part005, 007, 014, 015 y 032 leí sólo los enunciados que se usan acá; de Part034 y 035, los tramos que llaman a este archivo.

## Primer paso que falta

Compilar 7.1 junto con `choose_sparse` logarítmico (02) y `Flat03` (03). Espero que no choquen, porque tocan otras partes, pero no lo comprobé.

## Siguiente paso concreto

Gate de 7.1 por otro agente, con el script de abajo (unos 22 segundos con Mathlib en caché de disco; varios minutos con la VM recién prendida), y después esa compilación conjunta.

## Reproducción de 7.1

Uso: `mkdir rep && python3 rec.py rep`. Sólo lee `~/howe82`; escribe en `rep`. Las definiciones nuevas se llaman `M₁` y `eps₁`.

```python
import os, re, subprocess, sys
R = os.path.expanduser('~/howe82'); P = R + '/Conjectures/Erdos/P82/'; D = os.path.abspath(sys.argv[1])
s = open(P + 'Part033.lean').read()
def cambiar(a, b, veces=None):
    global s
    n = s.count(a); assert n > 0 and (veces is None or n == veces), (a, n)
    s = s.replace(a, b)
# 1. contract_small: enunciado con 1/3 y prueba nueva
i = s.index("    b'+M C*(d+Δ)+(1/10)*w'"); j = s.index('set_option', i)
s = s[:i] + """    b'+M C*(d+Δ)+(1/3)*w' ≤ (1-eps C)*(B+M C*D) := by
  have hm := M_ge hC
  have h1 := mul_le_mul_of_nonneg_right (eps_small hC)
    (mul_nonneg (show 0 ≤ M C by linarith) hD)
  have h3 := congrArg (fun x => M C*x) he
  have h5 := mul_le_mul_of_nonneg_right
    (show 8/3*C+1/3 ≤ M C/2 by unfold M; linarith) hI
  have hc : 0 < C+1 := by linarith
  have h7 : 16*(C+1)*(eps C*B) = B := by unfold eps; field_simp
  have h8 : C*Δ ≤ C*(eps C*B) := mul_le_mul_of_nonneg_left hb (by linarith)
  have h9 : 0 ≤ eps C*B := mul_nonneg (eps_pos hC).le hB
  have h10 : (16/3*C + M C)*Δ + eps C*B ≤ 2/3*B := by
    unfold M
    nlinarith only [h7, h8, hb, h9]
  linarith only [h1,h3,h5,h10,hi,hq,hw,hB]
""" + s[j:]
# 2. eps_pos y eps_small para la definición nueva
i = s.index('theorem eps_pos'); j = s.index('set_option', i)
s = s[:i] + """theorem eps_pos (hC : 1 ≤ C) : 0 < eps C := by
  unfold eps
  have : 0 < C+1 := by linarith
  positivity
""" + s[j:]
i = s.index('theorem eps_small'); j = s.index('set_option', i)
s = s[:i] + """theorem eps_small (hC : 1 ≤ C) : eps C ≤ 1/2 := by
  unfold eps
  rw [div_le_iff₀ (by linarith)]
  linarith
""" + s[j:]
# 3. los 10 que salen del peso 1/10
cambiar('(1/10)*log', '(1/3)*log'); cambiar('≤ 10*potential', '≤ 3*potential'); cambiar('≤ 10*b', '≤ 3*b', 1)
s, n = re.subn(r'\b10( ?\* ?M C)', r'3\1', s); print('10*M -> 3*M:', n)
# 4. definiciones nuevas, que tapan a las de Part005
s = re.sub(r'\bM C\b', 'M₁ C', s); s = re.sub(r'\beps C\b', 'eps₁ C', s)
s = re.sub(r'unfold M\b', 'unfold M₁', s); s = re.sub(r'unfold eps\b', 'unfold eps₁', s)
k = s.index('set_option')
s = s[:k] + 'def M₁ (C : ℝ) := 16*(C+1)/3\ndef eps₁ (C : ℝ) := 1/(16*(C+1))\n' + s[k:]
open(D + '/Q033.lean', 'w').write(s)
for k in (34, 35, 36):
    t = re.sub(r'import Conjectures\.Erdos\.P82\.Part0', 'import Q0', open(P + f'Part0{k}.lean').read())
    if k == 36: t += '\n#print axioms Bounty.target\n#check @Bounty.target\n'
    open(D + f'/Q0{k}.lean', 'w').write(t)
lake = os.path.expanduser('~/.elan/bin/lake'); lean = os.path.expanduser('~/.elan/bin/lean')
lp = subprocess.run([lake, 'env', 'printenv', 'LEAN_PATH'], cwd=R, capture_output=True, text=True).stdout.strip()
env = dict(os.environ, LEAN_PATH=D + ':' + lp)
for k in (33, 34, 35, 36):
    r = subprocess.run([lean, '+leanprover/lean4:v4.36.0', '-j4', '-o', f'{D}/Q0{k}.olean', f'Q0{k}.lean'],
                       cwd=D, env=env, capture_output=True, text=True)
    print(k, 'salida', r.returncode, 'errores', r.stdout.count(': error'), 'sorry', r.stdout.count('sorry'))
    if r.returncode: print(r.stdout[-3000:]); break
print('\n'.join(r.stdout.splitlines()[-2:]))
```

Salida: Part033–036 con `salida 0 errores 0 sorry 0`, y los tres axiomas para `Bounty.target`.

ESTADO: PARCIAL — mapa de lectura: 97 de 97 teoremas leídos y 20 filas descritas; la mejora de constantes de §7.1 compila hasta el teorema final, sin gate.
