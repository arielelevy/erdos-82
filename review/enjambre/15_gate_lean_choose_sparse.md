# Encargo 15 · Gate: el testigo logarítmico de `choose_sparse` y su cadena

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.** Vale también para los lemas propios de este gate.

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes. Revisa el frente 02 (`claude-fable-5-2`). Rutas `PartNNN:línea`
relativas a `~/howe82/Conjectures/Erdos/P82/`, que no se tocó. Lean 4.36.0. Archivos propios en `_gate15/`.

## Dictamen

| Punto | Resultado |
|---|---|
| 1. Mismo enunciado que `choose_sparse`; qué dice `weight_forced` | **Pasa** |
| 2. Aguas abajo sólo se usa la existencia de `α` | **Pasa**, comprobado por compilación |
| 3. `exp(2δ/α) = (1+4000A/δ)^40000` y lo que entra en `tilt_window` | **Pasa** en Lean. La altura en `n` (`exp₆`) es lectura |
| 4. Segundo cuello, `prior_density` | **Pasa** la altura, con **una omisión**: `sender_log_small` también pide `exp₆` |
| 5. Llegar al teorema final | **Pasa**: compila hasta el límite final por dos caminos |

El recorte vale. **No es una tasa probada:** `target` sigue siendo cualitativo, y `exp₆` es una lectura de umbrales.

## Qué queda probado

### 1. Enunciado — PROBADO (Lean)
- `choose_sparse_log` tiene las mismas hipótesis (`0 < A`, `0 < δ`), el mismo `∃ α > 0` y el mismo `∀ L ≥ 0, ∃ d ≥ 0, …`.
  Sólo agrega el conjunto `exp(2δ/α) = (1+4000A/δ)^40000`.
- `weight_forced`: para `Q ≥ 1`, `W ≥ 0`, `c ≥ 0`, `r ∈ ℕ` y `X` real, si `exp(QW)/Q^(r+1) + c ≤ e^(−X/2)`, entonces
  `X/2 ≤ (r+1)·log Q`. Se aplica al campo `regular` de `Arc.Parameters` con `X = δL`, `r = ⌊αL⌋`. Da `T ≥ δL/(2(αL+1))`.
- Alcance de `weight_forced`: acota `T` **con `α` dado**. No es una cota inferior sobre la prueba ni sobre `F(n)`, y
  ningún otro lema lo usa.

### 2. Uso de `α` aguas abajo — PROBADO (Lean)
- **Precisión sobre el encargo:** `choose_width` (Part009:1793) no llama a `choose_sparse`. Recibe un `α > 0` cualquiera. El único
  que lo llama es `choose_budget` (Part009:1192). El `choose_sparse` de Part014:16 es otro lema, de `Bounty.Regular82.Trace`.
- Después `α` viaja por existenciales: `choose_budget`, `ScaleCB.choose` (Part009:1900) y `Post.parameters`
  (Part014:1524). `T = 2δ/α` se define dentro de `choose_width`, para cualquier `α`.
- **Comprobación:** `rehacer.sh` copia el proyecto, cambia sólo la prueba de `choose_sparse` (`Part009.diff`) y recompila
  Part009 a Part036. Part010 a Part036 son copias idénticas (27 de 27). Los 28 archivos salen con código 0. Si algún lema
  dependiera del valor viejo de `α`, no compilaría.

### 3. Lo que entra en `tilt_window` — PROBADO (Lean) hasta `η`
A `tilt_window` (Part008:1032) no entra `exp(2δ/α)` directamente: entra `η`, que lo contiene. Con `P = (1+4000A/δ)^40000`,
`Cadena15.lean` prueba:

- `exp T = P`, `η = δ/(800A(P+g))` y `σ = δ²/(320000·A·(P+g)²)`;
- `tilt_umbral`: si `A ≥ 1`, `δ > 0`, `L > 0`, `log L > 0` y `(log L)^56 ≥ 4800A²(P+g)/δ`, vale la conclusión de
  `tilt_window` con ese `η`;
- `parameters_log`: para `L` grande hay un `z : Post.Parameters` con `z.δ = ξ/(800(z.m+1))`, `exp z.W = P(A, z.δ)` y
  `z.η = z.δ²/(320000·A·(P+z.g)²)`.

**Alturas: lectura, no Lean.** `j₁ ≍ C⁵log⁶C` y `1/ξ = exp₃(O(j₁))` se toman de `L_contraste.md`. El resto se rehízo:

| Cantidad | Fuente | Código | Con el recorte |
|---|---|---|---|
| `1/l ≍ D/ξ` | `capRate`, Part014:1501 | `exp₃` | igual |
| `m = 2^(j+1)`, `j ≍ (1/l)·log(D/ξ)` | Part008:417, Part013:397 | `exp₄` | igual |
| `1/δ = 800(m+1)/ξ` | Part009:1134 | `exp₄` | igual |
| `g`, con `j ≍ (1/l)·log(D/δ)` | Part013:397, con `δ` | `exp₄` | igual |
| `e^T` | Part009:1793 | `exp₅` | `P = exp₄` |
| `1/η`, `1/σ` | Part009:1793 | `exp₅` | `exp₄` |
| `1/ρ ≍ M⁴/(ξ²σ²)` | `far_constants`, Part012:912 | `exp₅` | `exp₄` |
| `tilt_window` con `η` y con `ρ`: `log L ≥ poly` | Part008:1032, Part013:21 | `n ≥ exp₇` | **`n ≥ exp₆`** |

`g` no sube a `exp₅` porque `l` no depende de `δ`: `log(1/δ)` es `exp₃`, y `exp₃` por `exp₃` sigue siendo `exp₃` en el exponente.

### 4. El segundo cuello
- **PROBADO (Lean, `Cuellos15.lean`).** La conclusión de `prior_density` obliga a `(log L)^4 ≥ 8·2^(d+1)·a/δ` para todo
  `δ > 0`, `L > 0` con `log L > 0`, `a` real y `d ∈ ℕ`. No es un desperdicio de su prueba. `a = expandedBound C + 2` no crece con
  la constante de `F ≤ C log n`: ese otro `C` sale de `Bank.scaled` y es absoluto.
- El informe 02 cuenta bien la altura: `2^(d+1)/δ = exp₄`, o sea `n ≥ exp₆`. El recorte no toca ni `d` ni `δ`.
- **Más preciso que 02 (cuenta en papel): tras el recorte manda `prior_density`, no hay empate.** Con las elecciones
  mínimas, `g ≥ (cD/δ)^(c'/l)`, con `c, c' > 0` absolutas. Para `C` grande supera a `P`, que tiene grado fijo 40000. Entonces:
  - `prior_density` pide `log L ≳ (g/δ)^(1/4)`;
  - `tilt_window` con `ρ`, donde `1/ρ ≍ (g/δ)^4` salvo factores en `A, D, ξ`, pide `log L ≳ (g/δ)^(1/14)`;
  - bajar el grado 40000, o aplicar el recorte 01 sin tocar `prior_density`, no cambia la altura.
- **Omisión de 02, y afecta al frente 04: `sender_log_small` (Part008:945).**
  - Llega por `pattern_uniform` (1339), `restoration_uniform` (1355) y `total_uniform` (Part009:651), con `C = u+1` y
    `ε = δ/200`. Su prueba pide `log L ≥ 400(u+1)/δ`.
  - **PROBADO (Lean):** su conclusión obliga a `(log L)^23 ≥ C/ε`. Con `1/δ = exp₄` son otra vez `n ≥ exp₆`.
  - No sube el cuello, pero es un tercer obstáculo a la misma altura.
  - Con 02 y 03 juntos, `1/δ = exp₂` y pide `n ≥ exp₄`. Por eso la fila «1, 2, 3 y un cuarto en `prior_density` → `exp₃`»
    de `04_tasa_piso_del_metodo.md` **no se sostiene**: falta un quinto recorte.
- `g` entra en `total_uniform` sólo por `arc_loss_small` (Part008:1964), y en `Ready` por `sender_range` (1187). Las dos
  piden `L` a lo sumo polinomial en `g` y `1/δ`: `n ≥ exp₅`. Era lo que 02 dejó sin leer.

### 5. Hasta el teorema final — PROBADO (Lean)

| Camino | Qué compila | Axiomas |
|---|---|---|
| A. `rehacer.sh`, `final.sh` | el proyecto con la prueba nueva en Part009, hasta `Bounty.target` | `propext`, `Classical.choice`, `Quot.sound` |
| B. `Cadena15.lean` | sobre el proyecto original: de `choose_budget_log` a `construct_sample_log` y `target_log` | los mismos |

- En A, `Final15.lean` comprueba que la prueba de `choose_sparse` usa `Real.log`. Contra el original da `false`, así que se
  compiló el árbol correcto.
- B repite `choose_budget`, `choose_width`, `parameter_window`, `uniform`, `choose`, `parameters` y `construct_sample`. Fue
  necesario sólo para dejar las constantes a la vista. Ningún lema intermedio fija el testigo viejo.

## Qué no
- **PARCIAL:** `n ≥ exp₆` como máximo de todos los umbrales. En `Post.parameters` leí los `∀ᶠ` que reciben `δ`, `g`, `T`, `σ`
  o `ρ`. No leí `eventually_scales` ni `eventually_class_count`, que reciben `A` y `ξ`, ni los que están fuera de `Post.parameters`.
- **Lectura, no teorema:** la tasa `(log₆ n)^{1/5}/(log₇ n)^{6/5}` de 02. Ningún enunciado compilado da un umbral explícito en `n`.
- No revisé el recorte 03 ni la combinación 02 + 03, salvo las alturas citadas.
- La comparación entre `prior_density` y `tilt_window` del punto 4 es una cuenta en papel, sin gate.

## Primer paso que falla o falta
En la cadena del recorte no falla ninguno. En el informe 02 falta `sender_log_small` entre los umbrales de altura `exp₆`.
Para tener una tasa falta un enunciado con el umbral de `Post.parameters` explícito.

## Siguiente paso concreto
1. Corregir la fila del «cuarto recorte» en `04_tasa_piso_del_metodo.md` y agregar `sender_log_small` a la lista de cuellos.
2. No gastar esfuerzo en el grado 40000. El próximo recorte útil después de 02 es `1/ξ` (frente 03).
3. Para bajar de `exp₄` con 02 y 03, atacar a la vez `prior_density` y `sender_log_small`. Las dos pagan `1/δ` en `log L`: una
   por `K ≤ exp(aL/(log L)^4)` y la otra por `senders ≍ L/(log L)^24`.

## Reproducir
Desde `review/enjambre/_gate15/`:

```bash
bash rehacer.sh    # camino A, unos 3 minutos, 4 núcleos; escribe arbol/
bash final.sh      # axiomas de target en arbol/ y control contra el original
python3 -I generar_cadena.py ~/howe82/Conjectures/Erdos/P82 ../_gate_lean/Sparse02.lean Cadena15.lean
bash ../../factory/enjambre-vm-2026-12-23/lean_suelto.sh "$PWD/Cadena15.lean"
bash ../../factory/enjambre-vm-2026-12-23/lean_suelto.sh "$PWD/Cuellos15.lean"
```

- Los scripts y los Lean quedan en la carpeta y no pegados acá: `Cadena15.lean` tiene más de 240 líneas.
- Registros: `rehacer.log`, `final.log`, `Cadena15.log`, `Cuellos15.log`. Borré `arbol/` al terminar; `rehacer.sh` lo rehace.
- En `rehacer.log`, `errores=1` en Part013 es un falso positivo del contador: es un aviso sobre un lema llamado
  `conditional_error`. El código de salida es 0.

## Leído y dado por bueno
- **Leído en el Lean:** Part008:405–440, 884–1070 y 1075–1480 (sin la parte de `box`), 1940–2069; Part009:640–670, 928–1040, 1105–1203,
  1740–1915; Part012:189–290, 905–965, 1064–1166; Part013:21–50, 215–285, 390–440; Part014:1461–1550; Part017:570–610.
- **Dado por bueno:** `j₁`, la altura `exp₃` de `1/ξ` y `exp₁` con el recorte 03.

ESTADO: PROBADO — el testigo logarítmico compila hasta el teorema final por dos caminos y nada usa el valor de `α`; la altura `exp₆` sigue siendo lectura, y al informe 02 le falta `sender_log_small` como cuello de esa misma altura.
