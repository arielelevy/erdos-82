# (H2) uniforme en la escala: la Reducción CIERRA — y el motivo es que la recursión no baja

**2026-08-16 (noche).** El paso que faltaba para que (H2) deje de ser hipótesis. Etiqueta:
**Reducción → PROBADA módulo redacción**. Estado global: `estado_2026-08-09.md`.
Verificación: `codigo/h2_uniformidad_escala.py`.

---

## 1. El problema

La absorción de F.2(2) está probada **en el tope de escala**: los autovectores localizados
del subespacio que remueve el corte viven en `|Sᵢ| ≤ m^{1−κ}` coordenadas, y un `L` típico
los toca con probabilidad `≤ ℓ·m^{−κ}`, que el presupuesto `m^{−δ}` de `L`-típicos absorbe
**si `δ < κ = b₀/4`**.

⚠ **Pero el costo empeora al bajar de escala**: `m_i^{−κ}` **crece** cuando `m_i` baja. Si
la recursión llegara a escala chica, la absorción se rompería y con ella el argumento. La
pregunta, entonces, no es analítica: es **hasta dónde baja la recursión**.

## 2. La respuesta: se queda en `n^{0,97}`

Del balance de DIC-B5 (`dicb_balance_corregido.py`, reproducido exacto: `δ′ = 0,02238`), la
fracción de `log₂n` que consume el bancado es

```
σ = (½+δ−g) / (tasa + (½+δ)·c_v) = 0,03181
```

⟹ la escala **terminal** es `m_f = n^{1−σ} = n^{0,9682}`. **La recursión no baja a escala
chica: se queda a un 3 % del exponente.** Ése es el hecho que cierra el paso, y no era
obvio — el peel *parece* agresivo (razón geométrica `≈ 0,62` por escala) pero la cantidad
total de bancado es diminuta.

## 3. La cota de unión

Con `m_i ≥ m_f = n^{1−σ}` en toda la recursión:

```
fallo por escala   ≤ ℓ · m_i^{−κ} ≤ ℓ · n^{−(1−σ)κ}
ℓ = O(log n),  T = O(log n) escalas
fallo total        ≤ O(log²n) · n^{−(1−σ)κ}  =  o(1)   para todo κ > 0
```

**Y la condición sobre `δ` se aprieta, pero aguanta:**

```
antes (sólo el tope)   δ < κ            = 0,0500
ahora (uniforme)       δ < (1−σ)·κ      = 0,04841
   δ* = 0,0356   CUMPLE, margen 1,36×
   δ′ = 0,0224   CUMPLE, margen 2,16×
```

**Y la banda de `b₀` casi no se mueve**: el mínimo pasa de `4δ* = 0,1424` a
`4δ*/(1−σ) = 0,1471`, muy adentro de `(·, 0,45)`. El `b₀ = 0,20` fijado en el bautizo
**sigue sirviendo**.

## 4. Sensibilidad: no es un cierre al filo

Con `b₀ = 0,20` y `δ = δ*`, la condición aguanta hasta `σ = 0,288`. El `σ` real es
`0,0318` ⟹ **margen `9,1×`**. El bancado podría consumir un `29 %` de `log₂n` en vez del
`3,2 %` que consume, y la uniformidad seguiría valiendo. Esto importa porque `σ` depende de
`q⁺`, `ε₀` y `δ`, y todos se movieron durante el trabajo: el cierre **no es sensible** a
esos movimientos.

## 5. Qué queda para que (H2) deje de ser hipótesis

Con esto, de los dos frenos que tenía (a) —ver `ruta_incondicional_2026-08-16.md`—
**queda uno**:

```
[x] uniformidad en escala de la absorción     ✔ CERRADO acá (margen 9,1× en σ)
[ ] decidir corte vs estimador en la Def. 3.1
```

Y sobre ese último, lo que el material ya permite decir:

- **El corte es legítimo como referencia.** No toca el grafo: define la referencia
  `q_uv = q̄ + Σ_{i∈top} λᵢwᵢ(u)wᵢ(v)` contra la que se centra. Es una perturbación de
  **rank `O(log³m)`** (Lema F.1) ⟹ es una referencia **de producto por pares**, que es
  exactamente la forma que la cadena pide.
- **El estimador es el atajo de rank 1** de esa misma referencia, leído de los grados.
  Barato y medido (`75,8 → 3,99`, estimado = oráculo), pero sin teorema.
- ⟹ **la Definición 3.1 debería tomar el corte**, y el estimador pasa a ser la nota de
  implementación que lo vuelve computable.

⚠ **La carga que queda es concreta y está identificada**: re-derivar las referencias de
producto por-par (género RQ1/RQ2) para una referencia de **rank `O(log³m)`** en vez de
rank 1. No es una idea nueva; es el trabajo que `F_recentrado` ya nombraba como "la carga".

**Si eso cierra, (H2) deja de ser hipótesis y T2 queda colgando sólo de la vara.**
