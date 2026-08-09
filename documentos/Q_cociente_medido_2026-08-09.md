# (Q) medido: el cociente central de M2-min da 1, exhaustivo y con criterio prefijado

**2026-08-09 (tarde).** La "heurística a acreditar" del ensamblaje
(`M2min_ensamblaje_2026-08-08.md` §1): `(Q) = W₁(a,b,c)/|𝒲(a,b)| ≈ (1−x_ac)^{y−2}`.
Nunca se había medido directo. Conteo **exhaustivo** sobre `E` (hasta `C(37,3)` por
plantilla), 250 plantillas válidas por host/`y`, volumen exacto hipergeométrico
`V = C(m−3−|D'|, y−2)/C(m−3, y−2)`. Código: `medir_Q.py`;
datos: `resultados_funsearch/medir_Q.json`. Etiquetas: **Medido**.

## Criterios (fijados antes) y resultado

```
CQ1 (agregado ΣW₁/Σ(|𝒲|·V) ∈ [⅔, 1.5])    CUMPLE  en 10/10 host×y no-control
CQ2 (mediana por plantilla ∈ [½, 2])       CUMPLE  en 10/10
```

| host | y=4 agregado / mediana | y=5 agregado / mediana |
|---|---|---|
| 4 minimizadores certificados `m=36` | 0.98–1.01 / 0.98–1.01 | 0.92–0.99 / 0.84–0.93 |
| `G(40,½)` | 1.00 / 1.01 | 0.97 / 0.90 |
| contraejemplo `m=40` (control) | 1.23 / 1.28 | 1.08 / 0.94 |

## Lecturas

1. **El cociente es 1 donde importa.** En los hosts duros reales y en el control
   aleatorio, `(Q)/V ∈ [0.92, 1.01]` agregado — el condicionamiento al patrón
   ventana-1 no distorsiona la distribución espacial de `E` respecto de `D'_ac`.
   Es la contraparte exacta del tilt de M1 (`E[Z|Φ] = E[Z]`, medido hoy a la mañana):
   dos caras de la misma ortogonalidad patrón ↔ posición.
2. **La deriva leve a `y=5` (mediana 0.84–0.93) es tamaño finito**: el agregado queda
   en 0.92+ y la dirección es la que la corrección hipergeométrica `O(y²/m)` predice.
3. **El contraejemplo apenas se corre** (1.08–1.28): la estructura A1 sesga el cociente
   pero ni de cerca lo bloquea a esta escala — consistente con que el bloqueo de
   M2-min, si existiera, es un fenómeno de coherencia (malas/XOR-módulos), no de
   volumen. Exactamente lo que la capa Mod-2/Ψ modela.
4. **Estado de M2-min tras esto**: la reducción a cocientes es identidad (probada), las
   capas mod-q están probadas condicionales a (H̄-final), S1 está probada, y el término
   gaussiano — la única pieza sin prueba propia — está ahora **medido en 1 exhaustivo
   con criterio prefijado**. Lo que falta es su prueba (rutas R1 switchings de
   cociente / R2 del ensamblaje), con la certeza empírica de que el enunciado es
   verdadero en los hosts que existen.
