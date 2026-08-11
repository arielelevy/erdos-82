# Predicción de `Σ^{1/k}` sobre la curva, fijada ANTES de que lleguen las celdas `k = 5,6,7`

**2026-08-11, con las celdas `k=3,4` en el log y las demás corriendo.** El proyecto lleva
ocho barras mal calibradas; ésta se escribe antes de ver el dato, y se commitea antes.

## La descomposición

`Σ^{1/k} = A · Φ`, con `A = 2^{1−L/k}` (escala del objeto **firmado**, Lema TD-Σ) y
`Φ = S4` (cociente RMS/media sobre `J₀`). Medido en gnp:

```
        A        Φ       Σ^{1/k}
k=3   1.267    1.291     1.626
k=4   1.310    1.288     1.689
```

**Toda la subida de `Σ^{1/k}` está en `A`; `Φ` está plano.** Y `A` tiene techo: `L/k → ½`
(medido `0.628 / 0.597 / 0.557 / 0.532 / 0.518` en `k = 3…7`, `TD_leyk` §3) ⟹ `A → √2 =
1.414`. La subida **satura**.

## Predicciones (gnp sobre la curva)

```
P1  Φ = S4 permanece PLANO:  Φ(k) ∈ [1.24, 1.34]  en k = 5, 6, 7.
    (±4 % alrededor de 1.29; es el único factor que puede matar a (TD))
P2  A(k) sigue la L/k ya medida:  A(5) ≈ 1.355, A(6) ≈ 1.380, A(7) ≈ 1.397.
P3  ⟹  Σ^{1/k}(5) ≈ 1.75 ,  Σ^{1/k}(6) ≈ 1.78 ,  Σ^{1/k}(7) ≈ 1.80 ,
    las tres por DEBAJO de la vara 1.947, con margen 7–10 %.
P4  El control twin queda por encima del sano en las tres, con Φ_twin ≥ 1.45
    (medido 1.568 en k=3) contra Φ_gnp ≈ 1.29.
```

**Qué la falsifica**: `Φ` derivando hacia arriba. Si `Φ(7) > 1.377 = 1.947/√2`, entonces
`Σ^{1/k}` cruza la vara aunque `A` sature, y (TD) no cierra en la coordenada de la cadena.
Si en cambio `Φ` se queda plano, el límite es `√2 · Φ ≈ 1.82 < 1.947`: **(TD) con margen
6 % asintótico**, y el margen ya no depende de ninguna extrapolación de `ρ_typ`.

**Lo que NO predice**: nada sobre `spread` a `k=3` (6 de 12 plantillas sin resolver ⟹ su
`1.878` es el modo conservador, no una medición), ni sobre `k ≥ 8` (fuera de la corrida).
