# La cadena de casi-gemelos, re-derivada con DOBLE centrado — y cierra

> ⚠⚠ **CONCLUSIÓN SUPERADA (19/08, el mismo día).** «La cadena cierra con doble centrado» es
> falso: `R1_empalme_producto_2026-08-19.md` deriva y mide el cruce (`m ≈ 4400`) donde el
> doble centrado se despega, y la convención correcta es la **de producto** (modularidad) —
> `R1_casigem_producto_2026-08-19.md`. Las identidades verificadas de esta nota siguen siendo
> correctas *en su convención*; lo que no vale es la conclusión de que ésa sea la buena.

> **Qué es esto.** `R1_bspec_no_es_gratis` mostró que el centrado por filas es falso para `aks`.
> Acá está la cadena re-derivada en la convención buena, con las identidades **verificadas a
> error exactamente `0`**.
>
> Etiquetas: **Derivado / Verificado (error 0, aritmética exacta) / Condicional a `B_spec` doble**.

---

## 1. La simplificación que ordena todo

```
P = I − J/m   ⟹   P M P = P(J − 2A)P = −2·P A P =: −2X
```

**El doble centrado de `M` es, salvo el `−2`, el doble centrado de la adyacencia.** Y ahí
`tr(X⁴)` tiene el sentido que `R1_lema_casigemelos` le daba.

> ⟹ **eso explica la inconsistencia**: la **fórmula** de esa nota (`16·tr(X⁴)/(η²m²)`) es la del
> **doble** centrado, y su **identidad (ii)** es la del centrado **por filas**. Estaban en
> convenciones distintas — y es exactamente lo que *«empalmar con `(F-recentrado)` F.4»* quería
> decir. **Verificado a error `0`: `σ_max(PMP) = 2·σ_max(PAP)`.**

## 2. La identidad nueva

> Con `d̄` el grado medio, `V = Var(deg)`, `D_u = Σ_{w∈N(u)}(deg_w − d̄)`, `c_u = 1−2deg_u/m`,
> `a = c − c̄`, y `ρ̂(u,v) := 4(X²)_{uv}/m`:
> ```
> ρ̂(u,v) = (4/m)·[ codeg(u,v) − deg_u·deg_v/m − (D_u + D_v)/m + V/m ]        (V-1)
>         = ρ̃  +  (2/m)[(Xa)_u + (Xa)_v]  −  ‖a‖²/m                          (V-2)
> ```
> **(V-1) y (V-2) verificadas con error exactamente `0`** (7 hosts × 3 tamaños; con `m` potencia
> de 2 toda la aritmética es exacta en doble precisión).

★ **Y los términos nuevos los controla `B_spec` misma**: `Aa = Xa − (2V/m)𝟙` (porque
`degᵗa = −2V` y `𝟙ᵗa = 0`), luego `|(Xa)_u| ≤ λ‖a‖` con `λ = σ_max(X)` y `‖a‖ = 2√(V/m)`:

```
η̂  ≥  1 − 2δ − max_u c_u²  −  8λ√V/m^{3/2}  −  4V/m²
```

## 3. La cadena

```
#{(u,v) : d(u,v) ≤ δm}  ≤  Σρ̂²/η̂²  =  (16/(m²η̂²))·tr(X⁴)
                        ≤  (16/(m²η̂²))·λ²·‖X‖_F²   ≤   16·λ²·d̄/(m·η̂²)
                        =  O(m)   bajo B_spec (λ² ≤ K²m)
```

`‖X‖_F² = ‖PAP‖_F² ≤ ‖A‖_F² = m·d̄` porque `P` es una proyección ortogonal. **(V-4) la
desigualdad `tr(X⁴) ≤ λ²‖X‖_F²` y la cadena valen en 21/21 celdas.**

## 4. Medido (`m = 256, 512, 1024`)

```
host        λ_A²/m   λ_M²/m    Σρ̂²/m   #cerca   η̂ exacto   η̂ cota    cota/m
gnp          1,00     4,01      0,99       0        —        0,49→0,67   4,09→2,24
aks          0,98     3,90      0,92       0        —       −0,04→0,08   505→133
clique3log   1,01     4,01      1,00       0        —        0,48→0,67   4,43→2,26
explotado    2,05     8,21      3,00       m       0,95      0,30→0,56   3,33→3,10
densa (¾)    0,80     3,19      0,57       0        —        0,19→0,36   16,5→4,3
umbral       6,6→26   26→104    5,6→22,6  ~2·10⁵   0,15     NEGATIVA     448→965
2cliques     63→255  252→1020  247→1015  5·10⁵     1,00      0,80        255→1023
```

- **(V-5) dientes ✓**: `umbral` y `2cliques` —que la hipótesis excluye— dan `cota/m` **creciendo
  como `m`** (`448→965`, `255→1023`). El centrado **no** los rescata.
- **`explotado` es el control de ajuste ✓**: tiene exactamente `m` casi-gemelos (sus `m/2` pares
  contados en los dos órdenes) y la cota le da `3,1m` — **plana**, ni vacía ni excluyente.
- **`aks` cierra**, y con `η̂ → 1 − max c² − 8K√V/m^{3/2} − 4V/m² ≈ 0,35` la cota tiende a `≈8m`.
  El `133m` de `m=1024` es `δ = 1/log₂m = 0,1` todavía lejos de `0`, no un problema asintótico.

## 5. ⚠ Dos limitaciones, dichas

1. **`#cerca = 0` en los cuatro hosts EN CLASE** ⟹ el `η̂` **exacto** no se puede medir ahí (no
   hay pares a distancia `≤ δm`), y sólo se lee la cota derivada. **Sin poder para la versión
   fina**; lo que sí se mide es que la cadena no se viola y que los excluidos crecen.
2. **La cota de `η̂` pierde `0,571` en `aks`** (el Cauchy–Schwarz sobre `(Xa)_u`), y eso es una
   **constante**, no una pérdida creciente ⟹ la cadena vale, pero la constante fina pide un
   control mejor de `(Xa)_u` que `λ‖a‖`. Anotado como la palanca visible.

## 6. Estado

```
(P-3) cuantitativo  ⟸ (CASI-GEMELOS) ⟸ tr(X⁴) ≤ λ²‖X‖_F² + B_spec DOBLE + p₀
                    identidades verificadas a 0; cadena verificada en 21/21
                    ⟹ CONDICIONAL a B_spec doble, que está Medida y NO Probada
```

## 7. Código

```
codigo/R1_casigem_doble.py   (V-1)…(V-5)
```
