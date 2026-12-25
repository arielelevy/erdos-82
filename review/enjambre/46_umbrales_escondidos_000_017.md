# Encargo 46 · Umbrales que no se escriben con `∀ᶠ`: Part000 a Part017

24/12/2026. Frente 46 (`claude-fable-5-2`), un agente, sin subagentes. **Sin gate.**
Fuente: `~/howe82` (existe; sólo lectura; nada editado ni recompilado). Rutas relativas a `Conjectures/Erdos/P82/`.
La sesión se cortó una vez y se retomó con 23 minutos. Todo es lectura: nada de esto es un teorema.
Alturas con la notación de `16_umbral_con_los_dos_recortes.md` §1 («altura `k`» = `exp_k(O(X))`).

## Respuesta corta

1. **Ningún umbral escondido de Part000–017 que yo haya podido decidir supera `exp₄`.** Supera `exp₄`: **0**.
2. **SIN DECIDIR: 1.** **B** · `local_splits`, Part014:1150–1154: `n^{1−σ/16} ≥ N`, con `N` el umbral de
   `SplitLemma`. No cambia la altura de `N` (exponente ≤ 64/63), pero `N` viene de `Update.Trials`, que se prueba
   fuera de Part000–017. No hay indicio de altura mayor; falta leerlo.
   **E quedó decidido al final (altura ≤ 2):** `extraction_of_ggmt`, Part015:1723, pide `exp(−(log log n)^M) < ρ`,
   o sea `n > exp₂((log(1/ρ))^{1/M})`. Leído en Part001:1219–1224 y 1293–1305: `d = 1/(128C)`,
   `a = −log(1 − e^{−d})`, `K > max(1, 128aC)` (por `exists_nat_gt`; lectura con `K` mínimo, como en el informe 16),
   `σ = 1/(8K)`, `β = σ/(64(C+2))`, `ρ = (1 − e^{−β})/4`. Entonces `1/ρ = O(C² log C)` y el umbral es
   `exp₂(O(log C))`, muy por debajo de `exp₄`. `scales` agrega además `log N ≥ 256` y `log N ≥ 64/ρ` (1313–1314,
   dentro de un lema con `∀ᶠ`): altura 1.
3. **Hallazgo que la tabla de `∀ᶠ` no ve (A):** `exclude` (Part001:1385–1387) convierte el umbral `n₀` de
   `PoolLemma ∧ SampleConstruction` en un número con `eventually_atTop.mp` y pide **`N ≥ n₀²`** para el orden `N`
   del grafo. El `n` de todas las tablas es el tamaño del reservorio `R` (`√N ≤ |R|`), no el orden del grafo. La
   altura no cambia (`exp_k(x)² ≤ exp_k(x+1)` para `k ≥ 1`), así que no toca `exp₄`; sí toca cualquier lectura de
   constantes.

## Conteo (MEDIDO, por grep y un script de agrupación)

- Líneas que casan con el patrón del encargo y no tienen `∀ᶠ`: **356** (000:11, 001:19, 002:15, 003:56, 004:12,
  005:1, 007:10, 008:51, 009:18, 011:7, 012:57, 013:19, 014:51, 015:24, 017:5; 006, 010 y 016: cero).
  Por tipo (se solapan): `atTop` 253, `eventually_` 241, `filter_upwards` 139, `Tendsto` 27, `Eventually` 9,
  `∃ N` 2, `∀ n ≥` 1; `∃ n₀`, `IsBigO`, `IsLittleO`, `=o[`, `=O[`: 0. (`isLittleO_…` aparece una vez, en minúscula:
  Part011:2051, dentro de `eventually_room`, que se enuncia con `∀ᶠ`.)
- Caen en **153 declaraciones**. En **120** el enunciado tiene `∀ᶠ` (292 líneas): son el cuerpo de la prueba de un
  umbral ya declarado, o el nombre de un lema `eventually_*`. No introducen umbral nuevo, con la excepción B.
- En **33** el enunciado no tiene `∀ᶠ` (64 líneas). Clasificadas abajo una por una.

**Límite del script:** toma como enunciado desde `theorem` hasta la primera línea con `:=`, y no distingue un `∀ᶠ`
de hipótesis de uno de conclusión. De las 120 revisé a mano sólo las que extraen un número con
`eventually_atTop.1` (`strengthen`, `local_splits`). Las condiciones dentro de los `filter_upwards` de esas 120 no
las re-tabulé: son el objeto de las tablas de `∀ᶠ` (encargos 20 a 33).

## Las 33 declaraciones sin `∀ᶠ` en el enunciado

### Introducen o transforman un umbral en `n`

| # | Dónde | Lema | Condición leída | Parámetros | Altura | ¿Camino a `target`? |
|---|---|---|---|---|---|---|
| A | Part001:1385–1387 (uso 1391–1395) | `exclude` | `N ≥ n₀²`, `N > 1`, más `Rich.reservoir` (declarado con `∀ᶠ`, 1323–1327); `n₀` = umbral conjunto de `hp (2C) ρ σ 1100 83` y `hs A ρ σ D ξ`, `A = 4(C+1)` | `C` | la de `n₀` (4 en la lectura 02+03; no sube) | Sí: `conditional_limit` (1407) → `limit_of_trials` (Part017:561) |
| B | Part014:1150–1154 | `local_splits` (enunciado con `∃ D, ∀ᶠ`) | `n^{1−σ/16} ≥ N`, `n > 1`; `N` = umbral de `split ρ (σ/4) (4(C+1)) M` | `C, ρ, σ, M, τ` | la de `N`; **SIN DECIDIR** (`N` viene de `Trials`, fuera de rango) | Sí, por `SplitLemma` |
| C | Part001:1547–1555 | `central_threshold` | `∃ N, ∀ n ≥ N`: `n·(e^{1/2}/2)^n < log(17/16)` | ninguno (constante absoluta, sin calcular) | 0 | Usado en `eventually_scale` (1614, 1622: `log q ≥ N`), consumido en Part003:827; no seguí más arriba |
| D | Part000:2139–2147 | `strengthen` (enunciado con `∀ᶠ`) | `N` con `d^N < b`; después, para cada `k < N`, el umbral de la hipótesis `Tendsto (u · k) l (𝓝 0)`, sin tasa | `d, b`, quien llame | la del llamador | **No:** `strengthen` no tiene ninguna otra aparición en Part000–036 |
| E | Part015:1551–1553, uso 1723 | `err_vanishes` → `extraction_of_ggmt` | `exp(−(log log n)^M) < ρ` | `ρ(C)`, `M` | ≤ 2 (`1/ρ = O(C² log C)`, ver arriba) | Sí, por `Extraction` → `pool_lemma` |

### Sólo componen umbrales ya declarados con `∀ᶠ`

- Part000:145–156 `exact_limit` y 162 `from_exclusion`: paso entre `Tendsto … atTop atTop` y `Exclusion`
  (definida con `∀ᶠ`, l. 142). Agrega `n > 1` y usa `Exclusion` en `max(C, 1)`.
- Part001:1407 `conditional_limit` y Part017:561 `limit_of_trials`: enunciado final; sin umbral propio.
- Part015:113–121 `pool_lemma`: junta `get_smalls`, `get_ordinary` y `n > 1`.
- Part015:1884–1887 `reassembly_of_ggmt`: junta `affine_tiles` y `reassembly_budget`.
- Part015:1713–1724 `extraction_of_ggmt`: junta `affine_tiles`, `fixed_piece_rate`, `power_cost`, `n > 1` y E.
- Part017:524–528 `split_of_trials`: pasa el umbral de `Trials` sin tocarlo.
- Part017:544–549 `construct_sample`: junta `bank_preparation`, `eventually_matrix` y `Post.parameters` (un `∀ᶠ L`)
  compuesto con `L = log n`. Es la exponencial ya contada en el informe 16; no agrega otra.

### Lemas `Tendsto` de utilidad (no fijan umbral; lo fija quien les aplica `.eventually`)

Part003:703 `raw_tendsto`, 709 `senders_tendsto`, 716 `width_tendsto`, 723 `log_width_tendsto`, 727 `mult_tendsto`;
Part014:1257 `log_lim`, 1261 `loglog_lim`, 1762 `wide_lim`. Dentro de Part000–017, todos sus usos que casan con el
patrón están en un `filter_upwards` de un lema enunciado con `∀ᶠ`, o en `construct_sample`/`extraction_of_ggmt`
(arriba). Los usos en Part018–036 no los miré.

### No son umbrales en `n`

- Medida (`∀ᵐ`, `Eventually.of_forall`, `filter_upwards` sobre `ae`): Part002 `quantile` (1267, filtro de
  entornos), `ball_integral_eq_marg` (1437), `mid_marg` (1491), `chernoff` (1640–1642), `mass_box` (1712–1713);
  Part003:205–206 `lower_tilt_zero`; Part005:1862 `meanArc_gaussian`; Part008:1515–1518 `box_ae`;
  Part011:1298 `integrand_integrable`, 1335 `F_comparison`.
- Series sobre `Finset`: Part007:623–635 `independent_series`, 708–712 `summable_shift_w_mul_pow`.
- Part012:81 `choose_count`: el `∃ N` es un cardinal (`N = ⌈x/2⌉`), no un umbral.

## Qué queda probado

- MEDIDO: el conteo de arriba (356 líneas, 153 declaraciones, 120 + 33).
- PARCIAL (lectura mía de las líneas citadas): de las 33 declaraciones sin `∀ᶠ`, 5 tocan un umbral (A–E), 8
  componen umbrales declarados, 8 son lemas `Tendsto` de utilidad y 13 no son umbrales en `n` (5+8+8+13 = 34
  porque `extraction_of_ggmt` figura como composición y como sitio de E).
- PARCIAL: A, B y C no suben la altura del umbral que reciben; D está fuera del camino a `target`; E pide altura ≤ 2.

## Qué no

- ABIERTO: la altura del `N` de B (umbral de `Trials`, fuera de Part000–017).
- No verifiqué que cada uno de los 292 renglones de las 120 declaraciones con `∀ᶠ` corresponda a una fila de las
  tablas 20–33; sólo que su lema se enuncia con `∀ᶠ`.
- No seguí `central_threshold` más arriba de Part003:827.

## Primer paso que falla o falta

Leer dónde se prueba `Update.Trials` (Part018 en adelante) y qué umbral da: es lo único que impide darle altura a B.

## Siguiente paso concreto

1. Cruzar B con el encargo de umbrales escondidos de Part018–036: altura del umbral de `Trials`.
2. Agregar a la tabla de umbrales una fila para A (`N ≥ n₀²`) y aclarar en ella que `n = |R|`.
3. Cruzar las 120 declaraciones con `∀ᶠ` contra las tablas 20–33 (el script deja la lista en una pasada).

## Script (agrupa cada aparición por declaración y mira si el enunciado tiene `∀ᶠ`)

```bash
cd ~/howe82/Conjectures/Erdos/P82/
P='Filter\.Eventually|Eventually|eventually_|atTop|Tendsto|∃ N|∃ n₀|∀ n ≥|IsBigO|IsLittleO|=o\[|=O\[|filter_upwards'
grep -nE "$P" Part00*.lean Part01[0-7].lean | grep -v '∀ᶠ' > /tmp/e46.txt
```

```python
import re,collections
base='/home/azureuser/howe82/Conjectures/Erdos/P82/'
decl=re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable )*(theorem|lemma|def|instance|abbrev)\s+(\S+)')
out=collections.OrderedDict()
for l in open('/tmp/e46.txt'):
    f,n,txt=l.split(':',2); n=int(n)
    L=open(base+f,encoding='utf-8').read().split('\n')
    i=n-1
    while i>=0 and not decl.match(L[i]): i-=1
    name=decl.match(L[i]).group(2) if i>=0 else '?'
    j=i; st=[]
    while j<len(L):
        st.append(L[j])
        if ':=' in L[j]: break
        j+=1
    has='∀ᶠ' in '\n'.join(st)
    out.setdefault((f,name,i+1,has),[]).append(n)
for (f,name,i,has),v in out.items():
    print(f[4:7],i,name,'STMT∀ᶠ' if has else 'NO∀ᶠ',' '.join(map(str,v)))
```

ESTADO: PARCIAL — 356 líneas en 153 declaraciones; 0 umbrales escondidos decididos por encima de `exp₄`, 1 SIN DECIDIR (B, por el umbral de `Trials` fuera de rango), y un umbral que la cuenta de `∀ᶠ` no ve: `N ≥ n₀²` en `exclude`.
