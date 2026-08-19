# El empalme con (RAM) NO es directo: hace falta el centrado por PRODUCTO, no el doble

> **Qué es esto.** El pendiente que `R1_lema_casigemelos` §5 dejó escrito: *«empalmar
> `tr(X⁴) ≤ λ²m²` con la convención de re-centrado de `(F-recentrado)` F.4»*. Leídos los dos
> enunciados y medido el punto donde difieren: **el empalme no es directo.**
>
> `(P-3)` cuantitativo necesita el centrado de **(RAM)** —por el modelo **producto**— y **no** el
> doble centrado que mi cadena usa. La buena noticia: **la convención de (RAM) es la correcta y
> funciona** (plana en cuatro tamaños).
>
> Etiquetas: **Derivado (la diferencia y el punto de cruce) / Medido / cambia la convención de
> `R1_casigem_doble`**.

---

## 1. Los dos enunciados, uno al lado del otro

```
(RAM), Lema B.1 (estado_2026-08-09 §):
    Σ_{u≠v} ⟨x_u,x_v⟩²  =  tr(X⁴) − m³  ≤  λ_max²·m²
y (F_recentrado §b): B.1/B.2 van «sobre el residuo Ā′ = Ā − M», con M el PRODUCTO modulado
`q_{uv}`  ⟹  centrado MULTIPLICATIVO.

mi cadena (R1_casigem_doble):
    X = PAP = A − (deg_u + deg_v − d̄)/m      ⟹  centrado ADITIVO.
```

**La diferencia, derivada.** Con `q_{uv} = p_u p_v/p̄` y `p = ½ + ε`:

```
E[M_{uv}] = 1 − 2q  ≈  −2(ε_u + ε_v) + 2ε̄  −  4·ε_u ε_v
             ────────────────────────────     ──────────
             aditivo (rango 2): el doble       RESIDUO de RANGO 1
             centrado lo quita EXACTO          que el doble centrado NO quita
```

⟹ el residuo es `−4·ε⊗ε`, de **rango 1** y norma `λ_estr = 4‖ε‖² = 4m·var(ε)`. Contra el piso de
ruido `λ_ruido ≈ 2√m`, cruzan en

```
4m·var(ε) = 2√m   ⟺   m = 1/(4·var(ε)²)        con var(ε) = 0,0075  ⟹  m ≈ 4400
```

## 2. ⚠ Y el primer test estaba confundido — por mi propia construcción

El host multiplicativo obvio (`p ∈ [0,25 , 0,75]`, `q = p_up_v/p̄`) tiene **`q` hasta `1,125`**, que
al clipear a `1` **planta un casi-clique** en el `6 %` superior ⟹ `ω ≈ 0,06m`, **fuera de clase**.
Su ruptura del doble centrado (`δ = +0,696`) era real pero **atribuible al clique**, no a la
estructura multiplicativa. **Declarado y rehecho** con `p ∈ [0,35 , 0,65]` (`q ∈ [0,245 , 0,845]`,
`0` clipeos de `4,2·10⁶`).

## 3. Medido — y el cruce aparece donde la derivación lo puso

```
mult2 (en clase, sin clipeo)     m=256    512   1024   2048   4096
  crudo /m                      10,29  20,26  37,84  74,82 147,10   ← Θ(m), como debe
  doble (ADITIVO) /m             3,844  3,812  3,873  4,106  5,576   ← arranca a CRECER
  producto /m                    3,844  3,813  3,879  3,807  3,811   ← PLANO
  predicción 4 + 16m·var²         4,09   4,18   4,92   5,84   7,69
```

```
δ de λ²/m sobre m = 256..2048:   doble +0,031   ·   producto −0,002
```

- **(C-1)/(C-2) controles**: `gnp` da `≈ 4` con los tres centrados; `aks` (aditivo por
  construcción) da `crudo` creciente y `doble` plano en `3,90` ✓ — reproduce lo ya medido.
- **(C-3) VEREDICTO: el doble centrado FALLA para un host multiplicativo en clase.** A `m ≤ 2048`
  parece plano (`δ = +0,031`) **porque el término estructural está debajo del piso de ruido**; a
  `m = 4096` sale a la superficie (`5,576` contra un piso de `3,87`), justo donde el cruce
  predicho (`m ≈ 4400`) lo pone.
- **(C-4) el arreglo funciona**: con el centrado por **producto** (`q_{uv} = deg_u deg_v/2|E|`) queda
  **plano en `3,81`** en los cinco tamaños, `δ = −0,002`.

⚠ **Trampa del `m` chico, sexta vez** — y hay que decir la secuencia completa: predije que el doble
centrado fallaba; el primer test *pareció* confirmarlo pero estaba confundido por el clique; el
segundo *pareció* refutarlo (plano a `m ≤ 2048`); y recién al **derivar el punto de cruce** y medir
ahí se confirmó la predicción original. **Sin la derivación, el «plano» de `m ≤ 2048` habría
cerrado el asunto en falso.**

## 4. ⟹ Consecuencia para `(P-3)` cuantitativo

```
la ESTRUCTURA de la cadena sobrevive:   Markov sobre ρ̂²  +  tr(X⁴) ≤ λ²‖X‖_F²  ⟹  O(m)
lo que CAMBIA:  X ya no es PAP (aditivo) sino Ā′ = Ā − M_producto (el de (RAM))
lo que hay que REHACER: la identidad de R1_casigem_doble §2
    ρ̂ = (4/m)[codeg − deg_u deg_v/m − (D_u+D_v)/m + V/m]
  está en la convención ADITIVA (verificada a error 0 ahí, y sigue siendo cierta ahí) ⟹ hay que
  reescribirla sobre el residuo de producto, y verificar la constante de nuevo.
```

★ **Y lo bueno**: el empalme deja de ser una incógnita. La convención de **(RAM) es la correcta**
—es la que resiste el host multiplicativo— así que `tr(X⁴) ≤ λ²m²` **es** el lema que la cadena
necesita, sobre **su** `X`. Lo que falta es reescribir una identidad, no encontrar un lema.

⚠ `mult2` es un host **plausiblemente** en clase (grafo aleatorio inhomogéneo con densidades en
`[0,245 , 0,845]`), pero **no le certifiqué `hom` con CP-SAT** — la VM está caída. Queda como
salvedad: es el mismo género que `aks`, que sí está en clase, pero sin certificado.

## 5. Código

```
codigo/R1_centrado_producto.py   los tres centrados (crudo, aditivo, producto) por host y tamaño
```
