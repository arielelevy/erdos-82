# El LEMA de casi-gemelos, escrito — y cierra con un lema que (RAM) ya tiene probado

> ⚠⚠ **NOTA SUPERADA (19/08).** Su §5 instruye reescribir «en la convención del doble
> centrado», y eso quedó **descartado**: `R1_empalme_producto_2026-08-19.md` muestra que el
> doble centrado falla contra estructura multiplicativa y que la convención correcta es la
> **de producto** (modularidad), en la que `R1_casigem_producto_2026-08-19.md` reescribió la
> cadena. ⚠ Etiqueta: «Probado módulo `B_spec`» debe leerse **Condicional**, no Probado.

> **Qué es esto.** Los ítems 2 y 1 del plan, en ese orden porque **2 cambia el enunciado de 1**:
> primero optimizar el par `(umbral, presupuesto)`, después escribir el lema con las constantes
> que salieron. Resultado: **la cadena cierra con `tr(X⁴) ≤ λ²m²`, que es el lema B.1/B.2 de
> (RAM) — ya probado**, y el parámetro sensible **no** es el umbral sino `p₀`.
>
> Etiquetas: **Probado (la cadena, módulo `B_spec`) / Verificado (identidad exacta, constantes
> en cuatro hosts y tres tamaños)**.

---

## 1. El lema

> **Lema (casi-gemelos por Frobenius centrado).** Sea `G` un grafo en `m` vértices,
> `c_u = 1 − 2·deg(u)/m`, `d(u,v)` la distancia de Hamming entre filas, y `X` la adyacencia
> re-centrada. Para `δ ∈ (0,½)` con `η := 1 − 2δ − max_u c_u² > 0`:
> ```
> #{ (u,v) : u ≠ v,  d(u,v) ≤ δm }   ≤   (16 / (η²·m²)) · tr(X⁴)
> ```

*Demostración.* En cuatro pasos, todos elementales.

```
(i)    d(u,v) ≤ δm   ⟺   ρ := 1 − 2d(u,v)/m ≥ 1 − 2δ
(ii)   ρ − c_u c_v = (4/m)·( codeg(u,v) − deg_u·deg_v/m )
       [de d = deg_u + deg_v − 2·codeg y c_u c_v = 1 − 2(deg_u+deg_v)/m + 4deg_u deg_v/m²]
(iii)  luego  ρ ≥ 1−2δ  ⟹  ρ − c_u c_v ≥ 1 − 2δ − max_u c_u² = η
(iv)   Markov sobre (ρ − c_u c_v)²:
       #{pares con ρ−c_uc_v ≥ η} ≤ Σ(ρ−c_uc_v)²/η² = (16/(η²m²))·Σ(codeg − deg·deg/m)²
                                 = (16/(η²m²))·tr(X⁴)                                    ∎
```

⚠ El paso **(ii) está verificado a tolerancia de máquina** (`2,2·10⁻¹⁶`, cuatro hosts,
`m = 64,128,192`): no es una aproximación, es una identidad.

> **Corolario ((CASI-GEMELOS) ⟸ `B_spec`).** Si `tr(X⁴) ≤ λ²m²` —que es **el lema B.1/B.2 de
> (RAM), ya probado**— y `λ ≤ K√m` (`B_spec`), entonces
> ```
> #{ pares a distancia ≤ δm }  ≤  16·K²·m / η²  =  O(m)
> ```
> Con `δ = 1/t` y `t ≈ log m`, `η → 1 − (1−2p₀)²`, una constante ⟹ **`O(m)`, dentro del
> `O(m·polylog)` que (CASI-GEMELOS) pide.**

## 2. ★ Lo que salió del ítem 2: el parámetro sensible es `p₀`, no el umbral

```
el umbral entra SOLO por η = 1 − 2δ − max c²,  y δ = 1/t → 0
⟹ optimizar δ gana una CONSTANTE (medido: 1,56× al pasar de δ = 2/log₂m a 1/t) y nada más
⟹ el que ata es max_u c_u², o sea la DENSIDAD lejos de ½: pide p₀
```

Medido, `max c²` y el umbral efectivo `η`:

```
host        m=128   m=256   m=384        η(m=384)
gnp         0,062   0,024   0,021          0,861
aks         0,191   0,153   0,115          0,768
densa (¾)   0,451   0,420   0,365          0,517
```

`max c² → 0` para los hosts con densidad `→ ½`, así que `η → 1` y la cota mejora con `m`. Para
`densa` se estabiliza en `≈ (1−2p)² = 0,25` más fluctuación ⟹ `η ≈ 0,5`, y la cota sigue siendo
`O(m)` con constante peor. **Es exactamente la hipótesis `p₀ ≤ p ≤ 1−p₀` que el paper del repo
ya tiene.**

**Y los momentos altos no compran nada** (lo otro que el ítem 2 preguntaba): `Σρ̃⁴/Σρ̃² ≈ 0,01`,
o sea que el cuarto momento es `~100×` más chico que su cota espectral, y la cota espectral es la
**misma** `σ_max²` para todo `k` (por Schur: `λ_max(G^{∘k}) ≤ λ_max(G)` para `G` PSD de diagonal
unidad). ⟹ **subir `k` no mejora la cota**; mejoraría si hubiera una cota mejor para `Σρ̃⁴`, y
eso queda anotado como la única palanca visible.

## 3. Las constantes, medidas

```
host        m=384:  Σρ̃²/m    η      cota/m     #casi-gemelos reales
gnp                  1,01   0,861    1,36            0
aks                  1,13   0,768    1,91            0
densa (¾)            0,56   0,517    2,10            0
explotado            3,00   0,855    4,11          384 = m
```

- La cota da `1,4m–4,1m` en todos los hosts ⟹ `O(m)` con constante chica.
- **`explotado` es el control de ajuste**: tiene exactamente `m` casi-gemelos (sus `m/2` pares de
  gemelos, contados en los dos órdenes) y la cota da `4,1m` — **admite el extremo conocido con un
  factor 4**, o sea que no es una cota vacía ni una cota que excluya lo que debe permitir.
- Y `Σρ̃²/m ≈ 1` para `gnp`/`aks` contra `16λ²/m` con `λ² ≈ 4m`: la cota espectral daría `64`,
  o sea que **hay un factor `~60` de holgura** entre lo que `B_spec` entrega y lo que hace falta.

## 4. ⚠ Y por qué el centrado es imprescindible, con su testigo

Sin centrar, la cadena se vacía:

```
Σρ²/m   (crudo)      m=128   m=256   m=384
densa (¾)             8,14   16,49   25,15    ← crece LINEAL en m ⟹ Σρ² = Θ(m²)
Σρ̃²/m  (centrado)     0,61    0,58    0,56    ← PLANO
```

> ⚠⚠⚠ **CORREGIDO el mismo día — `R1_bspec_no_es_gratis_2026-08-17.md`.** Dos cosas de esta
> sección están mal: (a) la constante es **`1/48`**, no `1/72` (el ajuste de abajo tiene dos
> parámetros y dos puntos, y a `m ≤ 256` el ruido `Θ(m)` domina; con cinco tamaños
> `λ²/m² → 0,020833`, medido `0,02122`); (b) **«el lema tiene que ir sobre el objeto centrado, y
> va» es insuficiente**: el centrado de esta nota es por **filas**, y `E[M](aks) = f(i)+f(j)` es de
> **rango 2**, así que las filas dejan un residuo de rango 1 con `σ ≥ m/√48`. `Σρ̃²/m` (filas) para
> `aks` crece como `1 + m/2304` — medido `1,07 · 1,18 · 1,40 · 1,85 · 2,72` a `m = 256..4096`,
> la fórmula a ~3 %. El «plano» del §4 vale para `densa`, **no** para `aks`.
> ✅ **Con DOBLE centrado sí cierra**: `aks` da `λ²/m = 3,90` plano, igual que `gnp`. ⟹ **el
> pendiente 1 del §5 (empalmar con `(F-recentrado)` F.4) deja de ser prolijidad: es esto**, y la
> identidad (ii) del §1 hay que reescribirla en la convención doble.

Y para `aks`, `σ_max(M)² = m²/72 + 4m` (ajuste verificado a `<1 %`: predice `739` y `1934`,
medido `749` y `1933`) ⟹ **`Θ(m²)`, la cota cruda es vacía asintóticamente aunque a `m ≤ 256`
parezca `O(m)` porque la constante es `1/72`.**

⚠ Eso **corrige lo que escribí en `R1_casigemelos_de_Bspec` §3** («`aks` no lo rompe»): sí lo
rompe, y no se veía por el tamaño. Es la trampa que el repo tiene escrita: *a `m` chico las
escalas coinciden numéricamente*. **El lema tiene que ir sobre el objeto centrado, y va.**

## 5. Estado

```
(P-3) cuantitativo  ⟸ (CASI-GEMELOS) ⟸ tr(X⁴) ≤ λ²m² [PROBADO en RAM] + B_spec + p₀
                    ⟹ queda CONDICIONAL a B_spec y p₀, sin abiertos propios
(P-2)               la única pieza abierta, y por Fourier amurallada (cuatro certificados)
```

> ⚠⚠ **Y ese cuadro quedó corregido el mismo día — `R1_bspec_no_es_gratis_2026-08-17.md`**:
> `B_spec` **no es gratis en R1** (`(H2)` se cerró en (RAM) porque **el corte construye el host**;
> R1 **recibe** el host de un adversario), y además la convención por **filas** es **falsa** para
> `aks` (`λ² = Θ(m²)`, constante `1/48`). Con **doble centrado** vale y queda plana en los cuatro
> hosts en clase, pero está **Medida, no Probada** ⟹ **`(P-2)` NO es la única abierta.**

**Lo que falta para cerrar del todo esta pieza** (y es escritura, no ideas):

1. Empalmar `tr(X⁴) ≤ λ²m²` con la convención exacta de re-centrado de `(F-recentrado)` F.4 —
   el `X` de B.1/B.2 y el `codeg − deg·deg/m` de acá tienen que ser el mismo objeto, y hay que
   verificar la constante.
2. El `max_u c_u²` pide `p₀` **uniforme**; si el corte espectral sólo da densidad `≈½` en
   promedio, hay que tratar los vértices de grado extremo aparte (son `O(δm)` por el Lema 2).

## 6. Código

```
codigo/R1_casigem_espectral.py   la cadena cruda por host
(las mediciones de esta nota: centrado por grados, identidad de codegree, convergencia de
 la iteracion de potencia y momentos altos — en el log de la jornada)
```
