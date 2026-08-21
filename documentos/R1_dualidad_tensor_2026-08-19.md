# La DUALIDAD DE MOMENTOS: subir el momento y subir el nivel son la MISMA escalera

> ⚠⚠ **DOS CORRECCIONES DEL GATE (21/08, `documentos/GATE_paperB_2026-08-21.md`).** (1) La cadena de la parte matricial
> —`|Σ'ρ³| ≤ Σ'ρ² ≤ σ_max²`— usa dos propiedades de la matriz `±1` **CRUDA** (`|ρ| ≤ 1` y
> `‖M‖_F² = m²`), así que **sustituir `σ_max` por el del objeto centrado no es válido**: la
> «salvedad de siempre» del §1 hay que reescribirla, no aplicarla. ★ Y hay un matiz nuevo a
> favor que nadie evaluó: como el contraejemplo a `B_spec` global quedó retirado el mismo día
> (§1a del gate), la cadena podría cerrarse con `B_spec` **cruda** sin refutación conocida.
> (2) El **`⟺` de `(M4-j3)` es FALSO en clase** (contraejemplo medido): queda `⟸`.
> **Lo que sobrevive**: el Lema D (dualidad, error 0), el Lema C como descomposición
> (identidad exacta), el Lema S (Schur nivel 2) y los dientes medidos.

> **Qué es esto.** El paso siguiente de `R1_tensor_j3`. Tres lemas nuevos —los tres Probados y
> verificados con error **exactamente 0** en aritmética entera— que (i) convierten el cuarto
> momento del 3-tensor en el **tercer momento del 4-tensor**, (ii) aíslan el contenido tensorial
> de `(M4-j3)` en **un solo término `D`**, con todo lo demás acotado por la maquinaria `j=2` ya
> existente, y (iii) prueban que la `B_spec` del **nivel 2** (productos de Hadamard de pares de
> filas) sale **gratis** de la del nivel 1, por Schur.
>
> El resultado estructural: **la jerarquía `(LOW-W)` es UN solo objeto de dos parámetros,
> `M(j,p) = Σ T_j^p`, simétrico en `(j,p)`** — subir el momento en un nivel ES subir el nivel a
> momento fijo. Eso deriva desde el álgebra el «cada nivel un factor `m` peor» de `R1_j4_refuta`,
> y reescribe `(M4-j3)` como un enunciado F₂ del nivel 4 **con signo y de un solo lado**.
>
> Etiquetas: **Probado (Lemas D, C, S) / Verificado exacto (error 0, int64) / Medido con
> dientes / `(M4-j3)` sigue ABIERTO** — esto lo aísla y lo reduce; no lo cierra.

---

## 1. Los tres lemas

Con `x` la matriz `±1` simétrica (`x_{iv} = (−1)^{A_{iv}}`, diagonal `+1`) y
`T_j(i₁..i_j) = Σ_v Π_a x_{i_a v}` (el `j`-tensor de correlaciones; `T₂ = M²`, `f_W = T_{|W|}(W)/m`
la familia F₂ del repo):

**Lema D (dualidad de momentos).** Para todo `j, p ≥ 1`:

```
Σ_{i⃗ ∈ [m]^j} T_j(i⃗)^p  =  Σ_{v⃗ ∈ [m]^p} T_p(v⃗)^j
```

*Prueba (3 líneas).* Los dos lados expanden a `Σ_{i⃗,v⃗} Π_{a,t} x_{i_a v_t}`, que factoriza como
`Π_a [Σ_{i_a}…]` en una dirección y `Π_t [Σ_{v_t}…]` en la otra. ∎

El caso `(3,2)` es la identidad `ΣT₃² = m³Σρ³` que `R1_tensor_j3` verificó; el caso `(3,4)` es el
nuevo: **`ΣT₃⁴ = Σ_{v⃗∈[m]⁴} T₄(v⃗)³` — el cuarto momento del 3-tensor ES el tercer momento del
4-tensor.** ⚠ Y a diferencia del empalme con `K̂₃` (que era aproximado, razón hasta `1,32` en
`aks`), esto es **exacto**: verificado con error `0` en `int64`.

**Lema C (descomposición por coincidencias).** Como `x² = 1`, todo par repetido en `v⃗` colapsa
(`T₄(v,v,w,z) = T₂(w,z)`, `T₄(v,v,w,w) = m`). Contando patrones de coincidencia
(`m + 4m(m−1) + 3m(m−1) + 6m(m−1)(m−2) + #distintos = m⁴`, verificado):

```
ΣT₃⁴  =  (3m−2)·m⁴  +  (6m−8)·(ΣT₃² − m⁴)  +  D
D     =  Σ_{v⃗ distintos} T₄(v⃗)³  =  24·Σ_{|W|=4} (m·f_W)³        [CON SIGNO]
```

**Y todo lo que no es `D` es maquinaria `j=2`**: `ΣT₃² − m⁴ = m³·Σ_{v≠w}ρ³` con
`|Σ'ρ³| ≤ Σ'ρ² ≤ σ_max(M)²` (la cuenta (2) de `R1_casigemelos_de_Bspec`), o sea

```
parte matricial  ≤  3m⁵ + 6m⁴·σ_max²   =  O(m⁵)  bajo B_spec           PROBADO
⟹  (M4-j3)  ⟸  D = O(m⁵·polylog)  ⟺  Σ_{|W|=4} f_W³ = O(m²·polylog)
     (el 2º ⟺ es IDENTIDAD por el Lema C: D = 24m³Σf³. El 1º es sólo ⟸, y el
      contraejemplo del gate son los DOS UMBRALES: ver R1_b8_dos_umbrales_2026-08-22)
```

⚠ Con la salvedad de siempre: `σ_max` es el del objeto **centrado/deflactado** cuando el host
tiene spike de densidad o comunidades — exactamente las hipótesis que la cadena de casi-gemelos
ya carga (`R1_casigem_producto`, `R1_bspec_falsa_en_clase`). Para `gnp` crudo `σ² ≈ 4m` y la cota
es `O(m⁵)` sin polylog.

**Lema S (la `B_spec` del nivel 2 es gratis).** Sea `H` la matriz `m × m(m−1)` cuyas columnas son
los productos de Hadamard `x_v ∘ x_w` (`v ≠ w`). Entonces `HHᵀ = T₂∘T₂ − m·J`, y como `J ⪰ 0` y
`R = M²/m` es PSD con diagonal `1`, Schur da

```
σ_max(H)²  ≤  m²·λ_max(R∘R)  ≤  m·σ_max(M)²
```

*El espectro de los pares se controla con el espectro de las filas.* Medido: el cociente
`λ_max(HHᵀ)/(m·σ_max²)` vale `0,17–0,58` en los diez hosts — la cota es fina a `2–6×`.

## 2. Medido — criterios (U-1)…(U-7) fijados antes, todos pasan

`codigo/R1_dualidad_tensor.py`, local (VM caída), aritmética entera exacta donde el enunciado es
exacto. **(U-1)** dualidad a `m=64`: error `0` en 3 hosts. **(U-2)** `D` por residuo == `D`
directo (`24Σ_{i<j<k<l}T₄³` enumerado): error `0` a `m=64` y `m=128`.

```
host           m   ΣT₃⁴/m⁵   matricial/m⁵   D/m⁵     Σ(mf)³        Σ|mf|³      Schur coc
gnp          128     2,974       2,986      −0,012   −1,7e+07      2,5e+10      0,319
gnp          256     2,998       2,992       0,007    3,0e+08         —         0,291
aks          256     4,006       3,410       0,596    2,7e+10         —         0,177
explotado    256    11,895       8,964       2,931    1,3e+11         —         0,388
2com         256     5,127       4,017       1,110    5,1e+10         —         0,171
j3_m128_d9   128    64,342       2,973      61,369    8,8e+10      9,6e+10      0,564
j3_m256_d11  256    67,346       3,020      64,327    2,9e+12         —         0,374
B_adv_m128   128    13,989       8,220       5,769    8,3e+09      5,1e+10      0,461
B_adv_m256   256     7,952       6,193       1,759    8,1e+10         —         0,406
advb_p5000   256   254,848       6,118     248,730    1,1e+13         —         0,576
```

- **(U-3)** control `gnp`: `|D|/m⁵ = 0,012` y `0,007` — el momento impar genérico se cancela. ✓
- **(U-4) DIENTES**: en `j3_m128_d9` la inflación total sobre el genérico es `61,34` y
  `D = 61,37`; en `j3_m256_d11`, `64,35` contra `64,33`. **El 100,0 % de la inflación
  adversarial vive en `D`** — la parte matricial queda en `2,97–3,02`, indistinguible de `gnp`. ✓
- **(U-5) la predicción prefijada de `explotado`, acertada a tres cifras**: derivé antes de
  correr que su masa tenía que ser matricial (gemelos = visibles a `j=2`), con matricial
  `= 8,97`; **medido `8,964`**, y `D = 2,93` en la banda declarada `[2,5, 3,5]`. ✓
- **(U-6)** Lema S: `True` en 10/10 (es teorema; el chequeo caza bugs de implementación). ✓
- **(U-7) el SIGNO importa, medido**: `gnp` cancela `1400×` (`Σ(mf)³ = −1,7e7` contra
  `Σ|mf|³ = 2,5e10`); los adversariales `j3_*` **no cancelan nada** (`0,91` del absoluto) —
  plantan `f > 0` alineado. Y el absoluto genérico es `Θ(m^{5/2})` (medido `0,066·m^{5/2}`,
  contra el teórico `E|N|³/24 = 0,0665` — exacto), así que **la versión con valor absoluto del
  blanco es FALSA hasta para `gnp`**: el enunciado correcto es con signo, o de un solo lado.

## 3. La lectura — cada adversario del repo, clasificado por dónde vive

```
gnp           matricial 3,0   D ≈ 0      genérico puro
aks           matricial 3,4   D 0,6      heterogeneidad: casi todo matricial
explotado     matricial 9,0   D 2,9      gemelos = j=2: el 2º momento LO VE (como debía)
2com          matricial 4,0   D 1,1      comunidades = rango bajo = espectro: matricial
j3_*          matricial 3,0   D 61–64    invisible a j=2, 100 % tensorial
advb_p5000    matricial 6,1   D 249      el supresor de (B): EL objeto más tensorial del repo
```

⟹ la descomposición es un **clasificador con dientes**: separa exactamente a los adversarios que
`B_spec`/casi-gemelos ya controla (masa matricial) de los que no (masa en `D`). Y confirma desde
el álgebra lo que `R1_tensor_j3` midió: `j=3` no es «más de lo mismo» — es el término `D`.

## 4. La forma final del abierto, y por qué es mejor que las anteriores

```
(M4-j3)  ⟸  Σ_{|W|=4} f_W³  ≤  C·m²·polylog          f_W = 1 − 2·wt(⊕_{i∈W} r_i)/m
           ⚠ ⟸, NO ⟺ (gate B8). El blanco es ESTRICTAMENTE más fuerte: pide
             |1−2q| = O(m^{−1/4}) contra el O(m^{−1/6}) que pide (M4-j3).
```

- **Es del nivel `j=4` de la familia F₂** — el mismo objeto de `R1_familia_unica` — pero con el
  peso **correcto** (`f³`, con signo): ni el conteo crudo (refutado en `j≥4`, `Θ(m²)` con
  presupuesto `m·polylog`) ni el promedio (pesos por nivel). Los adversariales lo **saturan sin
  romperlo**: `Σf³ = 2,56·m²` y `2,68·m²` a `m = 128, 256` — meseta constante, que es exactamente
  la ley `64·m^{j−2}/j!` de `R1_j4_refuta` leída en esta normalización (`64/4! = 2,67`).
- **Sólo hace falta UN lado**: `ΣT₃⁴ ≥ 0` siempre, así que `D ≥ −matricial` es automático y el
  abierto es sólo la cota **superior** — o sea `Σ_{f>0} f³` (los `W` con `wt(⊕r) < m/2`, la
  casi-dependencia lineal F₂ de 4 filas del lado alineado). El caso exacto `⊕r = 0` es el Lema
  (paridad inducida), ya Probado.
- **La dualidad explica el «factor `m` por nivel» desde el álgebra**: `M(j,p) = M(p,j)` dice que
  la escalera de momentos y la de niveles son la misma, así que ninguna combinación de Markov
  con momentos más altos esquiva la jerarquía — la recorre. Es la versión teorema de lo que
  `R1_j4_refuta` midió.

## 5. La pared, dicha con precisión

Las herramientas `j=2` aplicadas al nivel 2 (Lema S + conteo Gram como en casi-gemelos) dan
`#{(a,b): |T₄| ≥ θm} ≤ m²Σρ⁴/θ²` y de ahí `|D| ≤ O(m^{5,5}–m⁶)`: **pierden exactamente un factor
`m^{1/2}–m` — la misma pérdida que las cuatro rutas muertas de `(P-2)`** (colisiones, `L^{2k}`,
Weyl, peel). El factor que falta **es** el contenido tensorial genuino, y ahora tiene nombre:
la cancelación de signos de `Σf³` que `gnp` exhibe (`1400×`) y que un `C`-Ramsey tiene que
tener a menos de `m²polylog` de masa alineada. ⟹ el abierto no es «acotar mejor»: es un
enunciado de **anti-alineación** sobre la clase — pariente directo de la anti-concentración
conjunta de `R1_A_no_es_elemental`, y del mismo género que (CASI-GEMELOS) pero en `j=4`.

## 6. Qué NO dice esta nota

- **No cierra `(M4-j3)`**: lo aísla en `D`, lo reduce a F₂ nivel 4 con el peso y el lado
  correctos, y entierra con certificado las rutas «momentos más altos» (dualidad) y «valor
  absoluto» (falsa en `gnp`, `Θ(m^{5/2})`).
- La cota de la parte matricial hereda las salvedades de `B_spec` (centrado por producto,
  deflación, `hom` de `2com` sin certificar — VM caída).
- `D` a `m = 256` se computa por la fórmula del Lema C (probada, y verificada exacta a
  `m = 64, 128`), no por enumeración independiente.

## 7. Código

```
codigo/R1_dualidad_tensor.py     los tres lemas + (U-1)…(U-7); exacto en int64
codigo/dualidad_tensor.json      la tabla
```
