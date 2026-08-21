# Validaciones numéricas — contar subgrafos regulares por trazas (Erdős #82)

**Publicado**: https://gist.github.com/arielelevy/fb3bf43fa8f6afeb22c0ea5b9298a06f

Verificaciones que respaldan los enunciados del manuscrito. Cada una tiene **criterio de
corte fijado antes de medir** y, cuando corresponde, **un control sobre un caso ya
probado**: si el control falla, el medidor está mal y el resultado se descarta.

Problema: `F(G) = max{|U| : G[U] regular inducido}`, `f(n) = min{F(G) : |V(G)| = n}`.

---

## Las identidades exactas (precisión de máquina)

| qué | resultado | script |
|---|---|---|
| **Parseval para trazas** `Σ_{S⊆L}T_S(f)² = Σ_τ(Σ_celda f)²/p_τ` | error rel. `≤ 6e−14`; a escala `m=4096`: `1e−13` | `rebanado_l2_test.jl` |
| **`ζ_v = θ_v·z_v`** (los cuadrados centrados son los mismos `z` amortiguados) | `3,3e−16` en gnp y dos perfiles | `huecos_vm2.jl` |
| **El puente `Q(L∪F)`** por celda (lo que hace usable la identidad en la recursión) | `1,9e−15` a `6e−15`, 6 celdas | `huecos_vm3.jl` (HG7) |
| **`ε₂ ≡ Q`** — la energía de sesgos ES el χ² de trazas, coeficiente a coeficiente | `1e−15`, cruzado en el mismo (host, F) | — |
| **Factorización de `Avg_U`** contra enumeración completa de los `m²` pares | `1,8e−15` (control del medidor de HG1) | `huecos_vm2.jl` |

## El piso diagonal (por qué una cota "apretada" era imposible)

`E_L[Q]` tiene un piso que viene de los términos `u = u′` y que **ninguna hipótesis sobre
pares puede tocar**. Predicho contra medido, gnp `m=2048`:

```
 ℓ     Q_total      Q_diag predicho = medido     off-diagonal   diag/total
 6    2,9026e−02   3,1342e−02 = 3,1342e−02       −2,3e−03        1,080
 8    1,2015e−01   1,2549e−01 = 1,2549e−01       −5,3e−03        1,044
10    4,9522e−01   5,0245e−01 = 5,0245e−01       −7,2e−03        1,015
```

La diagonal es el **100 %** del valor. Script: `diag_piso_l22.py`.

## El piso CLT (correlaciones planas en el orden)

Mediana de `|β_T|` por orden `s = 2..8`, contra el piso `m^{−1/2}`:

```
   m       piso      s=2    s=3    s=4    s=5    s=6    s=7    s=8     veredicto
  1024   3,13e−02   2,10   2,07   2,12   2,16   2,27   2,19   2,01    PLANO (×10⁻²)
  8192   1,10e−02   0,62   0,73   0,74   0,68   0,78   0,79   0,81    PLANO (×10⁻²)
```

Plano en cuatro escalas, al nivel del piso. Una cota `β^{s/2}` (que decae geométrico) es
insatisfacible. Script: `huecos_vm2.jl` (HG3).

## La ley de decaimiento: por vértices, no por orden

Pendiente log-log en `m` de `|Avg_U[·]|`, con enumeración exacta (control arriba):

```
 (r,j)   medido    −r/4 (por orden)   −j/2 (por vértices)   veredicto
 (4,1)   −0,529    −1,000             −0,500                por VÉRTICES
 (6,1)   −0,495    −1,500             −0,500                por VÉRTICES
 (6,2)   −1,021    −1,500             −1,000                por VÉRTICES
 (8,2)   −0,995    −2,000             −1,000                por VÉRTICES
```

En los cuatro casos donde las leyes difieren gana la de vértices; donde coinciden
(`r = 2j`), el ajuste es exacto. Script: `huecos_vm2.jl` (HG1).

## Objeto contra cota: van en direcciones opuestas

El punto central del principio de "no expandir". Enumeración exacta:

```
la COTA expandida   Σ_s C(nb,s)ρ^s|corr_s| :  crece  ×7,4–8,5  de k=4 a k=5  (4/4 hosts sanos)
el OBJETO real      Avg_adm[dev²]/Avg[dev²]:  DECRECE ×6–12     de k=4 a k=5
```

Y con los coeficientes **reales** la suma en valor absoluto es `0,12–0,88`, contra `7–140`
usando la cota estándar `ρ^{|T|}`: **pierde 27–255×**. Scripts: `e2_k_vm.jl`,
`e2_cancelacion_vm.jl`, `e2_reparacion_vm.jl`.

## La validación del paso central (con la admisibilidad real)

Criterio que había fallado con una admisibilidad simplificada, y pasa con la real:

```
 host      m    E_rel        ratio twin/sanos
 gnp      28    0,10376
 gnp      34    0,05790
 twin     28    0,63190      6,09×
 twin     34    0,57737      9,97×     ← y el ratio CRECE con m
```

Más: no crece en `k` (0,227 y 0,001) y decae en `m` en los hosts sanos.
Script: `hg13_omega_real.jl`.

## Re-centrado por pares: saca estructura espectral a costo cero

```
   m    η      crudo    por columna   por pares (oráculo)   por pares (ESTIMADO)   umbral
  2048  0,10   33,04       10,39            4,01                  4,01             6,00
  2048  0,15   75,78       24,23            3,99                  3,99             6,00
```

El **estimado iguala al oráculo** (el perfil se lee de los grados) y **no crece con `m`**,
a diferencia del re-centrado por columna. Script: `hg12_recentrado_pares.jl`.

## La vara de cancelación — el único "Medido" que carga peso

Todo lo anterior son identidades o refutaciones. **Esto es lo único etiquetado *Medido, no
Probado* de lo que depende un enunciado**, así que va con su margen, su control y sus
faltantes. `Σ^{1/k}` sobre la curva operativa, en tres familias de host:

```
                k=3     k=4     k=5     k=6     k=7      vara S1 = 1,94739
gnp            1,625   1,700   1,811   1,655   1,869     5/5 CUMPLE
spread         1,651   1,724   1,827   1,680   1,880     5/5 CUMPLE
twin (control) 1,8575  1,9554  1,9054  1,9351   —        ⚠ SUPERA en k = 4,5,6
```

**El control supera la vara en `k = 4, 5, 6`** (`1,9554 / 1,9054 / 1,9351` contra
`1,94739`) mientras los sanos quedan en `1,62–1,88`: el estadístico **discrimina**, no
cumple por vacuidad. Ése es el punto del `twin`. ⚠ En `k = 3` da `1,8575` y **no** la
supera — decir "el control supera la vara" sin el rango de `k` es más de lo que el dato
sostiene.

**El margen, con la distinción que importa:**

```
estimación puntual S1   peor punto sano (spread, k=7) = 1,880  ->  3,6 %
cota superior S2 (hi)   peor punto sano (spread, k=7) = 1,895  ->  2,8 %   <- el citable
```

S2 es el número defendible porque aplica el **reemplazo conservador** sobre las celdas sin
resolver, y está **RESUELTO 5/5**. La estimación puntual no está certificada a `k = 7`.

**Y una lectura que hay que hacer junto con la anterior, o se concluye lo contrario:**
`Σ^{1/k}` **crece** con `k` (pendiente `+0,044`). Contra una vara *constante* la cruzaría en
`k ≈ 8,6–8,8`. Pero la vara **no es constante**: el criterio prefijado S3 compara las dos
tendencias y la vara crece más rápido (`+0,055` contra `+0,044`; `+0,057` contra `+0,041`),
así que el margen relativo **no se cierra**. Citar S1 solo invita a la extrapolación
equivocada.

**Lo que no se resolvió** (leído de los logs crudos, no redondeado):

```
gnp     k=5   {w2: 11/16}          spread  k=5   {w1: 1/16, w2: 14/16}
gnp     k=7   {w2: 12/12, w3: 12/12, +2}   spread  k=7   {w2: 12/12, w3: 12/12, +2}
k=3, k=4      {} en las tres familias  <- resueltas de verdad
```

En `k = 7` hay **dos clases de peso enteras** sin resolver en los dos hosts sanos. Por eso
el margen citable es el de S2 y no se escribe "con celdas resueltas" salvo para `k ≤ 4`.
Scripts y logs: `res_vara_gnp.log`, `res_vara_spread.log`, `res_vara_twin.log`.

## El balance de la cota final

```
ventana publicada [0,40, 0,60]:  piso 0,52013
ventana óptima     q⁺ = 0,570:   piso 0,52238   ← el óptimo NO es interior: lo fija
                                                  la restricción K(q⁺) ≥ ½+δ
piso de Ramsey heredado (GNNW):       0,51929
```

Script: `dicb_balance_corregido.py`.

---

## Criterios que fallaron (y por qué eso importa)

Registro de todos los criterios prefijados que **no** pasaron, porque en todos los casos
resultaron defectos de calibración que la teoría explicaba — y varios **confirmaron**
cuantitativamente la prueba que estaban testeando:

- un umbral de control puesto en valor absoluto cuando el discriminante correcto era la
  **monotonía** (el control separa 28×, pero por la pendiente, no por el valor);
- un estimador Monte Carlo cuyo **piso de ruido era mayor que la señal** — medía ruido, y
  se reemplazó por cálculo exacto;
- dos criterios cuya calibración a `m` finito no correspondía al régimen asintótico;
- **S5 (`RMS/media` limpio) falla en `gnp` y `spread`**, y **S4 falla en `spread` a `k=7`
  por `0,001`** (`1,378` contra `1,377`). S5 tiene explicación medida: el factor de
  contaminación S5c es `1,03–1,50`, siempre `≥ 1` como predice la desigualdad triangular,
  y es él quien empuja el cociente por encima de la vara. S4 en `spread` es un roce, no un
  margen: se registra como tal y no se cita como cumplido.

Ninguno de estos dos se usa para sostener un enunciado: el enunciado descansa en **S1/S2**
(cumplen 5/5) y en **S3** (la tendencia). Se listan porque un criterio prefijado que falla
se reporta, cumpla o no el rol de sostener algo.

---

# Segunda tanda: la vara desarmada (2026-08-16, noche)

Al cerrar la línea se atacó la única pieza *Medido* de la cadena — la vara de cancelación.
Lo que sigue son las mediciones que la desarmaron, **incluidas las que refutaron hipótesis
propias**.

## Qué es la vara, identificado

Leyendo el código exacto: `sg = (−1)^{α − a₁ + d₁}` es una **paridad** de la configuración,
y el ensemble admisible está definido por `deg_i + a_i + b_i ∈ {q, q+1}` — **una ventana de
grados**. Así que

```
ϱ^{k−w} = |Σ_{adm} g_τ·sg| / Σ_{adm} |g_τ|
```

es la correlación entre una paridad y el peso sobre un ensemble condicionado por grados:
**una suma de carácter**, no "cancelación de signos" genérica. Eso explica el decaimiento
`~k^{−0,9}` observado — es un fenómeno de **CLT local**, no de cancelación aleatoria (que
daría `2^{−ck}`). Scripts: `vara_caracter.py`.

## El enunciado, localizado

`Σ_w C(k,w)·ε^{k−w} = (1+ε)^k` **idénticamente**, así que la condición
`Σ ≤ VARA^k` es literalmente `ε ≤ VARA − 1` — **independiente de `k`**, verificado en
`k = 7, 20, 50, 100, 200, 400`. Y los pesos extremos **se regalan gratis**: dejar `Λ_w = 1`
(probado) para `w ≤ 0,1k` y `w ≥ 0,9k` no mueve `ε_max`.

⟹ **basta probar `ϱ_eff(w) ≤ 0,91` en la franja media.**
Scripts: `vara_enunciado_minimo.py`, `vara_donde_vive.py`.

## La medición que decide

DFT de la transferencia extendida a `w ≥ 2`, validada contra enumeración exacta:

```
zona                    k=12     k=16     k=24     k=80
w = 1   (regalable)                       0,862    0,945   ← cruza la vara en k≈40
w = 2   (regalable)                       0,636    0,857
w = k/2 (LA QUE IMPORTA) 0,0873  0,0886   0,0864     —     ← un orden de magnitud debajo
```

**La patología `ϱ_eff → 1` vive en los pesos extremos**, que son justamente los que no hay
que probar. En la franja media la tasa es `≈ 0,087` y **plana** al duplicar `k`.

⚠ **Límite de precisión declarado**: la DFT suma términos de orden 1 que se cancelan, y el
`ratio` implicado es `tasa^{k−w}`. A `k ≥ 32` en doble precisión eso da `1e−17` o menos —
**por debajo del epsilon de la máquina, y no se lee**. `k = 24` se confirmó en `BigFloat`
(256 bits) dígito por dígito. Scripts: `exacto_w2.jl`, `dft_w2.jl`, `dft_bigfloat.jl`.

## La vara depende de `δ` — y el margen no era el que se citaba

`Σ^{1/k} ≤ 2^{1−δ/c}` con `c = ½+δ`, así que **cada `δ` tiene su vara**:

```
δ = 0,0202  →  1,94689      (la que se venía citando)
δ = 0,0224  →  1,94143      T2
δ = 0,0356  →  1,90995      T1
```

Con el `1,895` medido: márgenes **`0,79 %`** (T1) y `2,45 %` (T2) en unidades de `Σ`, o
`1,18×` y `1,88×` en unidades de `δ` — que es lo que el teorema pide. **Las dos lecturas
juntas o ninguna.** Script: `vara_por_delta.py`.

## Hipótesis propias, refutadas

Se registran porque el descarte es parte del resultado:

- **La ruta de conteo, refutada por mí mismo.** Propuse reducir la vara a *"basta contar
  cores"* vía `Λ_w ≈ 1/N_w`. Medido: `N·Λ` va de `1,16` a `8,75·10³` **y crece con `k`** ⟹
  los perfiles **se solapan masivamente** y el conteo sobra por cinco órdenes sin que `Λ`
  baje. `vara_conteo_refuta.py`.
- **La tendencia alarmante era un artefacto.** La pendiente `+0,044` de `Σ^{1/k}` se calcula
  sobre la serie **con el reemplazo `Λ:=1`**, y las celdas sin resolver caen exactamente en
  los dos puntos que la producen. Sobre el puntual la pendiente es **negativa**
  (`−0,013`). `vara_pendiente_real.py`.
- **Los anti-gemelos no eran un hueco.** Verifiqué que el banco no puede bancarlos
  (`both < 0`) y concluí que faltaba cobertura; la fuente ya lo tenía resuelto — no violan
  (H1), que es unilateral, así que **no hay que bancarlos**. El lema espejo que derivé
  queda como respaldo de un caso que no ocurre. `antigemelos_espejo.py`.

## El resto de la clausura

- **(H2) por construcción**: uniformidad en escala (la recursión termina en `n^{0,968}`,
  margen `9,1×`), precondición de banda, rank real `2` y no `log³m`.
  `h2_uniformidad_escala.py`, `rq_rank_r.py`, `rq_modulado_ventana.py`, `f3c_banda_ancha.jl`.
- **El spike de `B_spec`**: sobre la matriz de signos `B_spec = Θ((2q̄−1)²m)`, medido
  `41,98` a `q̄=0,570` contra la predicción `40,1`. Por eso (H2) va sobre la **re-centrada**.
  `h2_spike_verificacion.py`, `h2_escala_y_corte.py`.
- **Prömel–Rödl y el costo de AKS**: `c₂ ≤ c₁` sin depender de la constante;
  `log₂(1/γ(ε,½))` como segundo generador del `n₀`. `p1_costo_y_promelrodl.py`.
- **El balance de DIC-B3.1 y la re-entrada**: `|B_R−B_B| ≤ 2g·L_f` probada sin hipótesis
  sobre los colores (margen `31,6×`); presupuesto de re-entrada `0,187` bits/vértice.
  `b2_dicb31.py`, `b3_reentrada.py`.
- **Coherencia**: los 13 números del manuscrito recalculados desde las constantes.
  `coherencia_esqueleto.py`.

## Contexto

Esta línea se cerró el 2026-08-16. **Ninguna ruta de Ramsey puede resolver Erdős #82**:
`hom = max(ω,α)` no pasa de `2·log₂n` (Erdős 1947), así que `f(n)/log n` queda acotado por
construcción. Lo que estas mediciones respaldan es **el aparato** —que genera la ganancia
sin usar Ramsey— y **los límites con certificado**, no un paso hacia la conjetura.
