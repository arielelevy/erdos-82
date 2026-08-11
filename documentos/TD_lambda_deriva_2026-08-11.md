# Λ₁ = E[s²] es la cantidad que cierra (TD), y no decae con `k`: el margen 4–6× puede ser una foto

**2026-08-11.** Bloque abierto para medir el exponente de P1 y que terminó tocando **(TD)
misma**. Etiquetas: **Probado (identificación) / Medido (criterio prefijado) / Abierto**.
Estado global: `estado_2026-08-09.md`.

## 1. La identificación — **Probada (lectura de la cadena)**

`TD_cierre` §3.1 define la única cantidad que decide:

```
Λ_w := 𝒞_w/𝒞_w^{tri} = E_{ν_w}[ ϱ^{2(k−w)} ] ,   ϱ = (|Ĉ_J|/Ĉ_J^{tri})^{1/(k−w)} ,
Σ  := Σ_w C(k,w)√Λ_w ,        cierre  ⟺  Σ^{1/k} ≤ 2^{1−δ/c} = 1.94739 .
```

El `s` que P1 mide (`|num|/den`, con `den = Σ_F n_F` = la cota triangular) **es**
`|Ĉ_J|/Ĉ_J^{tri}`. Por lo tanto

> **`E[s²] = Λ₁`**: no es una reducción codiciosa de P1 — es la cantidad que la cadena
> consume. Y `Σ^{1/k} ≈ 1 + ϱ_typ` con `ϱ_typ = E[s²]^{1/(2(k−w))}`.

**Control de consistencia (pasa):** a `k = 5` se mide `ϱ_typ = 0.70–0.79` ⟹
`1+ϱ_typ = 1.70–1.79`, contra el `Σ^{1/k} = 1.678–1.787` medido independientemente en los
7 hosts duros (`estado` §3). Las dos mediciones, hechas por vías distintas, coinciden.

## 2. Medido, criterio prefijado A1–A4 (`codigo/verificar_TD_lambda.py`)

Restringido a estratos con `den ≥ 300` (o sea con el piso de fluctuación `1/den`
irrelevante: `den_med` llega a 1608 y el piso a `6·10⁻⁴`):

```
den ≥ 300            k=5      k=6      k=7     | zona alta (ϱ > ϱ₀ = 0.947)
G(36,½)   E[s²]    0.0629   0.0654   0.1208    |   0 %     0 %     0 %
G(40,½)   E[s²]    0.0548   0.0803   0.0933    |   0 %     0 %     0 %
spread(36)         (n = 5, 0, 1: sin masa suficiente a den grande)
────────────────────────────── CONTROL (gemelos) ──────────────────────────────
twin(36)  E[s²]    0.5201   1.0000   0.6287    |  54 %   100 %    60 %
```

- **A1 CUMPLE**: la poca zona alta que aparecía en sanos (1.7 % a `k=4`, 5–8 % en spread)
  desaparece al exigir `den ≥ 300` ⟹ era piso de fluctuación, artefacto de tamaño.
- **A3 CUMPLE**: `corr(log den, s²)` **negativa en las 16 corridas** (−0.09 a −0.61).
- **A4 CUMPLE, contundente**: la zona alta —**la única demanda del layer-cake**
  (`TD_cierre` §3.2(b))— está **vacía en hosts sanos (0/76 plantillas a `k = 5,6,7`)** y
  **llena en el control (54–100 %) aun con `den ≥ 300`**. El mecanismo discrimina.
- **★ A2 FALLA**: `E[s²]` a `den` grande **no decae con `k`**: sube
  (`0.055 → 0.080 → 0.093` en `G(40)`; `0.063 → 0.065 → 0.121` en `G(36)`).

## 3. Lo que A2 implica, con los dos cruces

`ϱ_typ = E[s²]^{1/(2(k−1))}` medido: **0.70 (k=5), 0.78 (k=6), 0.82 (k=7)** — deriva
`≈ +0.06` por unidad de `k` hacia la vara `0.947`.

```
si la deriva sigue lineal ..................... cruce en k ≈ 9
si E[s²] → λ = 0.09 constante ................. cruce en k ≈ 23
                                                (2(k−1)·log 0.947 = log 0.09)
régimen operativo de (RAM): k = y−3 ............ ≈ 30
```

Y el mismo cálculo explica la medición vieja: con `Λ_w = λ` constante,
`Σ^{1/k} = 2·λ^{1/(2k)}`, que da `1.59 (k=5)`, `1.73 (k=8)`, `1.89 (k=20)`, `1.947 (k=44)`
— o sea **la "planitud en `k`" de `Σ^{1/k} = 1.678–1.787` es exactamente la firma del caso
malo**, no de un margen.

> **⚠ El "margen 4–6×" de (TD) no está establecido como margen.** Es una foto a `k = 5–8`
> de una cantidad que, en el rango medible, deriva hacia la vara. Esto no refuta (TD): la
> cambia de "condición numérica con margen medido" a "condición numérica cuyo margen es la
> pregunta abierta".

## 4. El contra-argumento, que también está en los datos — y el límite de método

A `k` fijo, subir `m` **baja** `E[s²]` en 2 de 3 comparaciones (`k=7`: 0.121 → 0.093;
`k=5`: 0.063 → 0.055; `k=6` sube pero con `n = 6`). Si la deriva fuera efecto de `k/m`, eso
es lo que se esperaría.

Y hay un límite duro: en el régimen real `k = y−3` con `y ≈ c·log₂m`, medir `k = 7` pide
`m ≈ 2^{(k+3)/c} ≈ 2^{19}`. **A `m = 40` con `k = 7` el core ocupa el 18 % del host** — es
otro régimen. Ninguna medición accesible toca el régimen operativo; lo único que se puede
hacer es **medir la superficie `E[s²](k,m)` y extrapolar a lo largo de la curva operativa**
`m = 2^{(k+3)/c}`.

## 5. Estado de este bloque

```
E[s²] = Λ₁ (la cantidad que cierra (TD))        PROBADO   §1 + control de consistencia
                                                          con Σ^{1/k} medido por otra vía
Zona alta vacía en sanos / llena en control      MEDIDO    A4: 0/76 vs 54–100 %
El piso 1/den explicaba la zona alta chica       MEDIDO    A1, A3
E[s²] no decae con k (sube) a den grande         MEDIDO    A2 FALLA
⟹ el margen 4–6× de (TD) no está establecido     ABIERTO   §3: dos cruces, k≈9 y k≈23,
                                                          ambos bajo el k operativo ≈ 30
Efecto k/m como explicación alternativa          ABIERTO   §4: 2 de 3 comparaciones lo
                                                          apoyan; el régimen real es
                                                          inaccesible (m ≈ 2^19)
```

**La foto**: el bloque no cerró nada y abrió algo. La ganancia es de dirección: hasta hoy
(TD) figuraba como «condición numérica constante con margen 4–6× medido», y el margen
resulta ser una foto a `k` chico de una cantidad que deriva. La medición que decide es la
superficie `E[s²](k,m)` a lo largo de la curva operativa, y es cara pero corrible.
