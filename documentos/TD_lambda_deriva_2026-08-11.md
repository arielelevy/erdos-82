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

## 5bis. ★ MEDIDO SOBRE LA CURVA — y corrige dos de las tres lecturas de §3–§4

Dos cambios de método hacen alcanzable lo que §4 daba por inaccesible
(`codigo/verificar_TD_curva.py`): **muestreo** de cores (desaparece el `C(m−4,k−1)` que
topaba `m ≈ 40`) y **host perezoso por hash** (`A[u][v] = mix(seed,u,v)&1`: memoria `O(1)`,
consulta `O(1)`, `m = 2^{20}` cuesta lo mismo que `m = 40`). Con eso la curva operativa
`k = 0.52·log₂m − 3` cae **exactamente** en `k = 3…7` para `m = 2^{12}…2^{20}`, o sea se
mide **sobre** la curva en vez de extrapolar hacia ella.

```
G(m,½) SOBRE LA CURVA    k=3     k=4     k=5     k=6     k=7      (m = 2^12 … 2^20)
E[s²] (piso restado)    0.094   0.032   0.029   0.032   0.017
vara 0.947^{2(k−1)}     0.804   0.721   0.647   0.580   0.520   ⟹ margen 8× – 30×
ϱ_typ                   0.554   0.564   0.641   0.709   0.712   (vara 0.947)
E[cA·cB] (medias cruz.) 0.047   0.046   0.038   0.040     —     ratio 1.00 vs E[s²]
```

**El estimador está validado** (`codigo/verificar_TD_cruzado.py`): partiendo la muestra en
dos mitades independientes, el producto **con signo** `E[cA·cB]` estima `s²` **sin piso**, y
reproduce el valor corregido con **ratio 1.00** en `k = 3,4,5,6` (frac(+) = 75–100 %; el
control `twin` da `0.32–0.65`). ⟹ el `≈ 0.03` es señal, no ruido de muestreo.

**Tres correcciones a §3–§4:**

1. **(TD) CUMPLE con margen 8–30× en todo `k` medible sobre la curva.** No hay refutación en
   ningún régimen accesible. La alarma de §3 valía para la *extrapolación*, no para lo
   medido.
2. **El cruce no está en `k ≈ 9` ni en `k ≈ 23`**: con `E[s²]` plano en `≈ 0.025` cae en
   **`k ≈ 35`**, o sea `m ≈ 2^{73}`. La extrapolación lineal de §3 era el modelo equivocado
   (`ϱ ≤ 1` siempre).
3. Lo que **sí** se sostiene: `ϱ_typ` sube `+0.046/k` sobre la curva y `E[s²]` no muestra
   decaimiento exponencial ⟹ **S1 FALLA** (pedía `≤ +0.02`). Y **S2 CUMPLE en `G(m,½)`**: la
   pendiente sobre la curva (`+0.046`) es menor que a `m` fijo (`+0.057`), o sea parte de la
   deriva era `k/log₂m` — parte, no toda. ⚠ Con los otros dos hosts medidos (§5ter) **S2 se
   cae**: vale sólo en el host sano.

## 5ter. Los tres hosts sobre la curva — S2 vale sólo en `G(m,½)`

Corrida completa de `verificar_TD_curva.py` en los tres hosts, mismo criterio S1–S4
(logs `TD_curva2_{gnp,spread,twin}.log`; `m = 2^{12}…2^{20}` sobre la curva, más el barrido
a `m = 2^{16}` fijo que es lo que separa «deriva en `k`» de «deriva en `k/log₂m`»):

```
ϱ_typ SOBRE LA CURVA      k=3     k=4     k=5     k=6     k=7   | pend. curva  pend. m fijo
G(m,½)                   0.554   0.564   0.641   0.709   0.712  |   +0.046       +0.057
spread                   0.557   0.673   0.716   0.758   0.787  |   +0.055       +0.043
twin  (CONTROL)          0.774   0.876   0.877   0.927   0.920  |   +0.034       +0.022
                                                          vara  =  0.947
zona alta q_alta:  sanos 0 % en las 10 celdas  |  twin 8 / 29 / 20 / 42 / 20 %
```

- **S4 OK en las 15 celdas** (`E[s²] ≥ 3×` piso; `den_med ≈ 600`, piso `≈ 0.0017`), y el
  estimador cruzado sin piso confirma con **ratio 1.00** también en `twin`
  (`TD_cruzado_twin.log`: `0.355 / 0.652 / 0.316 / 0.531`, frac(+) 100 %) ⟹ ninguna de las
  tres curvas es ruido de muestreo.
- **S1 FALLA en los tres** (pendientes `+0.034…+0.055` contra `≤ +0.02`). Su segunda mitad
  —`ϱ_typ ≤ 0.947` en todo el rango— **se cumple en los tres**, incluido el control.
- **★ S2 FALLA en `spread` y en `twin`**: la pendiente sobre la curva es **mayor** que a `m`
  fijo (`+0.055` vs `+0.043`; `+0.034` vs `+0.022`). En el host sano la lectura de §5bis se
  sostiene; en los estructurados **la deriva no es un artefacto `k/log₂m`** — sube al
  aumentar `m` junto con `k`. Con `n = 10–24` plantillas por celda las diferencias
  (`0.012`, `0.012`) están al borde del ruido, pero **el signo es el mismo en los dos hosts
  estructurados y el opuesto en el sano**, que es exactamente la dirección que preocupa.
- **S3 parcial**: `twin` domina al sano en los cinco `k` (margen `0.21 → 0.31`) ⟹ el
  mecanismo discrimina; pero **no cruza `0.947`** (máximo `0.9273` en `k=6`). Sobre la curva
  y a `k ≤ 7` la vara no la cruza ni el peor host conocido: el rango medible no contiene
  todavía el fenómeno que (TD) tiene que excluir.

> **Lectura**: (TD) sigue cumpliendo con margen en todo lo medible, y el margen sigue sin
> ser asintótico. Lo nuevo es que la salida barata de §5bis —«parte de la deriva era `k/m`»—
> **es propiedad de `G(m,½)`, no del mecanismo**. Con eso, la pregunta que decide deja de ser
> extrapolable desde estos tres hosts y pasa a ser exactamente la de
> `busqueda_adversarial_diseno_2026-08-11.md`: la ley de escala sobre finalistas de una
> búsqueda, no sobre hosts elegidos a mano. ⚠ Y el control `twin` marca el precio: para que
> la búsqueda sea informativa tiene que llegar a `k ≥ 8` (`m ≥ 2^{22}`), donde el peor host
> conocido sí cruzaría.

> **Lectura calibrada**: (TD) no está refutada ni sostenida asintóticamente. Lo medido la
> respalda con margen holgado hasta `k = 7`; lo que falta es distinguir «`E[s²]` plano» de
> «`E[s²]` decayendo lento», y el ruido a `n = 10–24` plantillas por celda no alcanza. Ése
> es exactamente el trabajo de la VM: la misma curva con 200 plantillas por celda.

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
────────────────── medido SOBRE la curva operativa (§5bis, §5ter) ──────────────────
(TD) cumple con margen 8–30× en k = 3…7          MEDIDO    S1(2ª mitad), S4, cruzado
Estimador sin piso validado (ratio 1.00)         MEDIDO    3 hosts, frac(+) 75–100 %
ϱ_typ deriva +0.034…+0.055 por unidad de k       MEDIDO    S1 FALLA en los tres hosts
La deriva NO es artefacto k/log₂m                MEDIDO    S2 FALLA en spread y twin
                                                          (OK sólo en G(m,½))
Ni el peor host conocido cruza la vara a k ≤ 7   MEDIDO    S3 parcial: twin tope 0.927
⟹ decidir pide k ≥ 8 (m ≥ 2^22) y búsqueda       ABIERTO   busqueda_adversarial_diseno
```

**La foto**: el bloque no cerró nada y abrió algo. La ganancia es de dirección: hasta hoy
(TD) figuraba como «condición numérica constante con margen 4–6× medido», y el margen
resulta ser una foto a `k` chico de una cantidad que deriva. La medición que decide es la
superficie `E[s²](k,m)` a lo largo de la curva operativa, y es cara pero corrible.
