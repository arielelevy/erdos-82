# Encargo 49 · Umbral explícito para `tilt_window` (`Part008:1032`)

Archivo: `review/enjambre/_gate49/Umbral.lean`, sobre `Conjectures.Erdos.P82.Part036`. Autor: un agente. Sin gate.

## Qué queda probado (Lean)

**1. PROBADO — umbral en `n`, con `L = log n`** (`tilt_window_explicit`). Para todo `A ≥ 1` y todo `η > 0`:

```lean
theorem tilt_window_explicit {A η : ℝ} (hA : 1 ≤ A) (hη : 0 < η) :
    ∃ N₀ : ℕ, N₀ ≤ ⌈exp (exp ((6*A/η) ^ ((1:ℝ)/56)))⌉₊ ∧ ∀ n : ℕ, N₀ ≤ n →
      ∀ h : ℝ, |h - (senders (log n) : ℝ)/2| ≤ 3 * tol A (log n) →
        |2 * (h / (senders (log n) : ℝ)) - 1| ≤ η
```

- La conclusión es la del original con `L = log n`. El original está enunciado en `L` real; esa versión es
  `tilt_window_explicit_L`, con `L₀ ≤ exp((6A/η)^{1/56})`.
- `N₀` depende sólo de `A` y `η`, y es uniforme en `h`. No hay otras constantes.
- `tilt_window_again` recupera el enunciado original, con su `∀ᶠ`, a partir del umbral explícito.

**2. Los tres `∀ᶠ` del original quedan absorbidos; no queda ninguno.**

| Filtro del original | Qué pasa |
|---|---|
| `log_power_large 56` con `6A/η` (dominante) | pasa a `log L ≥ (6A/η)^{1/56}` |
| `0 < log L` | sale del anterior, porque `(6A/η)^{1/56} > 0` |
| `0 < L` | sale de `L ≥ exp(…) > 0` |

El filtro de Howe pide `log L ≥ max(6A/η, 1)` (`Part003:994`). Acá alcanza la raíz 56-ésima, sin el `max`.

**3. PROBADO — altura** (`N0_le_exp4`). Para `A ≥ 1`, `η > 0` y `X` real, si `6A/η ≤ exp₂(X)`, entonces
`⌈exp(exp((6A/η)^{1/56}))⌉ ≤ ⌈exp₄(X)⌉`.

**4. PROBADO — el umbral es necesario en ese orden** (`tilt_window_forces`, `tilt_window_fails`). Si `1 ≤ A ≤ L`,
`L > 1`, `raw L 24 = L/(log L)^24 ≥ 2` y `η > 0`, la conclusión en `L` obliga a `3A ≤ 2^80·η·(log L)^56`. Por eso
falla para todo `L` de ese rango con `L < exp((3A/(2^80 η))^{1/56})`.

- Entre las dos cotas de `log L` hay un factor constante, `(2^81)^{1/56} ≈ 2,73`.
- El testigo es `h = senders/2 + 3·tol`, un real. No se probó que lo alcance un `h` entero ni un grafo.
- El rango no es vacío si `η` es chico: `raw L 24 ≥ 2` vale desde `log L ≈ 115` (cuenta a mano, no en Lean).

## Altura en `C`

`N₀` es una exponencial doble de `(A/η)^{1/56}`; su altura en `C` es la de `1/η` más dos. La raíz no la cambia.

- **Condicional a la lectura de `16_umbral_con_los_dos_recortes.md`:** con los recortes 02 y 03, `1/η` y `1/ρ` son de
  altura 2 en `X = poly(C)`. Entonces el punto 3 da `n ≥ exp₄(poly(C))` para las dos llamadas.
- Sólo con 03, esa misma tabla da altura 3 para `1/η`, y el umbral queda en `exp₅`.
- Lo que era lectura y ahora es teorema es el paso `η ↦ N₀`. La dependencia `C ↦ η` sigue siendo lectura.

## Qué no

- **ABIERTO:** una cota en Lean de `1/η` y `1/ρ` en función de `C`. `choose_width` entrega `η` con un `∃`, sin tamaño.
- No se tocó ningún otro `∀ᶠ`: `moment_window`, `envelope`, `prior_density` y `pattern_uniform` siguen igual.
- El punto 4 habla de este lema. No es cota inferior para la prueba completa ni para `F(n)`.

## Primer paso que falta

`choose_width` (`Part009:1799–1802`) no exporta una cota inferior de `η`. Sin ella, `N₀` no se puede escribir en `C`.

## Siguiente paso concreto

Enunciar `choose_width` con `η ≥ <expresión en A, δ, α, g>` y componerlo con `tilt_window_real`; después, lo mismo
con `ρ` en `envelope` (`Part013:21`).

## Compilación

Comando: `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate49/Umbral.lean`

- Primera corrida: las pruebas pasan y los seis `#print axioms` dan `propext`, `Classical.choice`, `Quot.sound`, pero
  sale con código 1, porque el linter `constructorNameAsVariable` agota la recursión en dos teoremas.
- Segunda corrida, con `set_option maxRecDepth 8000`: código de salida 0, sin errores ni avisos, los mismos tres axiomas en
  los seis teoremas. El archivo no contiene `sorry` ni `axiom`.

ESTADO: PROBADO — `tilt_window` vale desde `N₀ ≤ ⌈exp(exp((6A/η)^{1/56}))⌉`, compilado con los tres axiomas habituales; la altura en `C` sigue dependiendo de la lectura de `η`.
