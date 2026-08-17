# `B_spec` en R1: el centrado por FILAS no alcanza — `aks` lo rompe con `Θ(m²)`

> **Qué es esto.** Una auditoría del propio mapa. Yo escribí hoy que `(P-3)` cuantitativo queda
> «condicional a `B_spec`», apoyándome en que `(H2)` se cerró el 16/08 porque *«el corte la
> entrega por construcción»*. **Eso es de (RAM), donde el host lo PRODUCE el corte. En R1 el
> host está DADO y es adversarial: no hay corte que la entregue.**
>
> Resultado: con la convención de centrado que mis dos notas de casi-gemelos usan —por
> **filas**— **`B_spec` es FALSA para `aks`**, el `C`-Ramsey heterogéneo canónico, y falla por
> `Θ(m²)`. Con **doble centrado** vale, y `aks` cae exactamente en el rango de `gnp`.
>
> Etiquetas: **Derivado (la predicción, antes de medir) / Medido (8 hosts × 5 tamaños, exacto) /
> Corrige dos notas propias del mismo día**.

---

## 1. La predicción, derivada y escrita ANTES de medir

Para `aks` (`p_i = ¼ + i/2m`, arista con probabilidad `(p_i+p_j)/2`):

```
E[M_ij] = 1 − p_i − p_j = f(i) + f(j)      con f = ½ − p     ⟹   E[M] es de RANGO 2
centrado por FILAS   X₁ = M − c𝟙ᵗ   quita  f𝟙ᵗ  y deja  𝟙(f−f̄)ᵗ  = RANGO 1
   ⟹ σ_max(X₁) ≥ √m·‖f−f̄‖ = m·sd(f) = m/√48   ⟹  λ₁²/m² → 1/48 = 0,020833   ⟹ FALLA
DOBLE centrado       X₂ = M − c𝟙ᵗ − 𝟙cᵗ + g𝟙𝟙ᵗ   quita el rango 2 completo  ⟹  λ₂²/m = O(1)
```

Y para el segundo momento: la parte estructural aporta `ρ̃_{uv} ≈ var(f) = 1/48` **constante**,
luego `Σ_{u≠v}ρ̃²/m ≈ 1 + m·var(f)² = 1 + m/2304`.

## 2. Medido — exacto, 8 hosts × 5 tamaños (`m = 256..4096`)

```
                λ_raw²/m²      λ₁²/m² (filas)   λ₁²/m     λ₂²/m (doble)   δ de λ₂²/m
gnp              → 4/m           → 4/m           4,01…4,03   4,01…4,03      +0,0034
aks              0,0213          0,02122          7,3 → 86,9  3,96 → 3,90    −0,0025
clique3log       → 4/m           → 4/m           4,02…4,03   4,01…4,03      +0,0029
indep √m         → 4/m           → 4/m           4,01…4,05   4,00…4,05      +0,0054
densa (p=¾)      0,2500          0,000753         3,08        3,08           −0,0113
2cliques         0,9990          0,9990           4092        4092           +1,0051
umbral           0,4054          0,4051           1659        415,6          +0,9921
explotado        → 8/m           → 8/m           8,09        8,09           −0,0053
```

- **(S-3) la predicción, confirmada**: `aks` con centrado por filas da
  `λ₁²/m² = 0,0286 · 0,0249 · 0,0227 · 0,0218 · 0,02122` → **`1/48 = 0,020833`** ⟹ `λ₁² = Θ(m²)`
  ⟹ **`B_spec` FALLA**, y la cota de casi-gemelos queda **vacía** (`O(m²)` donde pide `O(m·polylog)`).
- **Y el segundo momento igual**: `Σρ̃²/m` (filas) da `1,07 · 1,18 · 1,40 · 1,85 · 2,72` contra la
  fórmula `1 + m/2304` = `1,11 · 1,22 · 1,44 · 1,89 · 2,78` — **a ~3 % en los cinco tamaños**.
  Con doble centrado: `0,92` **plano**.
- **El doble centrado lo arregla del todo**: `aks` pasa a `λ₂²/m = 3,90` plano, **el mismo valor
  que `gnp` (4,03)**.
- **(S-1) control de centrado**: `densa` da `λ_raw²/m² = 0,2500` = `(1−2p)²` exacto, y centrado
  cae a `3,08` plano ✓ — el código de centrado anda.
- **(S-2) DIENTES**: el centrado **no rescata** lo genuinamente estructurado — `2cliques` y
  `umbral` dan `δ ≈ +1`, o sea `λ₂² = Θ(m²)`. Sin este control, un «pasa» no significaría nada.
- **(S-4)** los cuatro hosts **en clase** dan `δ ∈ [−0,003, +0,006]` con doble centrado: plano.

## 3. ⚠⚠ Qué corrige, y son dos notas mías del mismo día

1. **`R1_casigemelos_de_Bspec` §3 y `R1_lema_casigemelos` §4 dicen `σ_max²(aks) = m²/72 + 4m`.**
   **La constante es `1/48`, no `1/72`.** El ajuste se hizo con **dos** tamaños (`m = 128, 256`),
   donde el término de ruido `Θ(m)` todavía domina; con cinco tamaños el `Θ(m²)` se separa y da
   `1/48`. *Un ajuste de dos parámetros con dos puntos no mide nada.*
2. **Y lo más serio: «el lema va sobre el objeto CENTRADO, y ahí sí cierra» es INSUFICIENTE
   como está escrito.** El centrado de esas notas es por **filas** (`ρ̃ = ρ − c_u c_v`), y por
   filas **`aks` no se arregla**: `Σρ̃²/m` crece lineal en `m`. El `1,13` que la nota leyó como
   plano estaba a `m ≤ 384`, donde la parte estructural vale `0,17` contra un ruido de `1,0`.
   **Es la trampa del `m` chico, por quinta vez en este repo.**
3. ⟹ **la cadena de casi-gemelos hay que re-derivarla con doble centrado**, y con eso cambia la
   identidad del §1: `ρ − c_u c_v = (4/m)(codeg − deg_u deg_v/m)` es la versión por filas. El
   «empalme con la convención de `(F-recentrado)` F.4» que esa nota listaba como pendiente
   **deja de ser prolijidad y pasa a ser obligatorio**: es exactamente esta corrección.

## 4. Y lo que esto le hace al conteo de lo que falta en R1

```
antes (mi propio conteo, de hoy)     (P-3) cuantitativo ⟸ B_spec, "sin abiertos propios"
                                     (P-2) la unica abierta
ahora                                (P-3) ⟸ B_spec-DOBLE-CENTRADO, que NO es gratis en R1:
                                     medida (δ≈0, λ²/m ≈ 3,9-4,1) en cuatro hosts en clase,
                                     NO probada, y cuya version por filas es FALSA
                                     (P-2) la abierta de fondo (= el teorema)
```

⚠ **La diferencia con (RAM) es estructural y hay que decirla**: (RAM) obtiene `(H2)` **porque el
corte construye el host**. R1 **recibe** el host de un adversario, así que `B_spec` en R1 es una
**hipótesis añadida**, no una consecuencia. O se prueba para todo `C`-Ramsey (y `2cliques`/`umbral`
muestran que hay grafos con `λ₂² = Θ(m²)`, aunque ésos tienen `hom = m/2` y la hipótesis los
excluye), o `(P-3)` cuantitativo queda condicional a ella y se dice así.

★ **Y lo que sí quedó firme**: los cuatro hosts en clase (`gnp`, `aks`, `clique3log`, `indep √m`)
dan `λ₂²/m ≈ 4` **plano en `m` sobre 16×**, y los dos que la hipótesis excluye dan `δ ≈ +1`.
O sea que **la separación entre «en clase» y «excluido» es limpia y del tamaño de `m`** — es la
mejor señal disponible de que `B_spec` con doble centrado es el enunciado correcto.

## 5. ⚠ El bug de instrumento, y por qué el criterio lo cazó

La primera corrida devolvió `λ₁ = λ₂ = 0` en `m = 256, 1024, 4096` y valores buenos en `512, 2048`.
**Arranqué la iteración de potencia en `𝟙`, que está EXACTAMENTE en el núcleo de la matriz
centrada por filas** (sus filas suman cero): la iteración devolvía `0`, salvo cuando el redondeo
dejaba un residuo del que crecer. Arreglado con arranque aleatorio de semilla fija y dos
reinicios. **Lo delató `(S-1)`**: `densa` tenía que dar `λ_raw²/m² = 0,25` y algo finito centrado,
y daba cero. *El control de sanidad pagó su costo en la primera corrida.*

## 6. Código

```
codigo/R1_bspec_auditoria.py   (S-1)…(S-5): λ crudo, por filas y doble centrado, Σρ̃² con las
                               dos convenciones, y el exponente δ por regresión log-log
```
