# ¿Se puede demostrar la vara? — sí, y el enunciado se localiza: **basta la franja media, y los extremos son gratis**

**2026-08-16 (noche).** Reducción del objetivo a un enunciado mínimo, con los números.
Etiqueta: **álgebra exacta** (la reducción) + **numérico** (los rangos).
Verificación: `codigo/vara_enunciado_minimo.py`, `vara_donde_vive.py`.
Estado global: `estado_2026-08-09.md`.

---

## 1. La identidad que fija el objetivo

La condición es `Σ = Σ_w C(k,w)·√Λ_w ≤ VARA^k`. Si se pide cancelación en la forma
`√Λ_w ≤ ε^{k−w}` (una tasa por vértice libre `ε`), entonces **por el binomio**

```
Σ_w C(k,w)·ε^{k−w}  =  (1+ε)^k     (identidad exacta)
```

⟹ la condición es **literalmente** `ε ≤ VARA − 1`:

```
T1 (δ* = 0,0356):  VARA = 1,90995  ⟹  ε ≤ 0,90995
T2 (δ′ = 0,0224):  VARA = 1,94143  ⟹  ε ≤ 0,94143
```

**Y es independiente de `k`** — verificado en `k = 7, 20, 50, 100, 200, 400`: `ε_max`
constante a `0,90995` en las seis. No hay deriva asintótica que perseguir en esta parte.

## 2. ★ Los extremos se pueden regalar, y casi no cuestan

`Λ_w ≤ 1` está **probado** (Cauchy–Schwarz: `|Ĉ_J| ≤ Ĉ_J^{tri}`). Así que se puede dejar
`Λ_w = 1` —**sin probar nada**— en una franja de `w`, y pedir cancelación sólo en el resto.
Cuánto cuesta:

```
        w que se regalan      k=20     k=50    k=100    k=200      (ε_max, vara de T1)
              nada libre    0,9099   0,9099   0,9099   0,9099
               w ≤ 0,1k     0,9099   0,9099   0,9099   0,9099
               w ≥ 0,9k     0,9099   0,9099   0,9099   0,9099
      w ≤ 0,1k y w ≥ 0,9k   0,9099   0,9099   0,9099   0,9099
      w ≤ 0,2k y w ≥ 0,8k   0,9084   0,9099   0,9099   0,9099
      w ≤ 0,3k y w ≥ 0,7k   0,8904   0,9077   0,9098   0,9099
```

**Regalar el 10 % de cada extremo no cuesta absolutamente nada**; el 20 % cuesta `0,0015`
sólo a `k = 20` y nada a partir de `k = 50`; el 30 % cuesta `0,0001` a `k = 100`.

⟹ **el enunciado mínimo:**

> **Basta probar `ϱ_eff(w) ≤ 0,91` para `w` en la franja media** (digamos
> `0,2k ≤ w ≤ 0,8k`), y **no probar nada** fuera de ella.

## 3. ★★ Y esto desactiva la alarma del DFT — cae en la franja regalable

El resultado que parecía fatal —la DFT hasta `k = 80` con `tasa → 1`, cruzando `0,947` en
`k ≈ 80`— **está medido en `w = 1`** (`ratio^{1/(k−1)}`). Y `w = 1` está en
`w ≤ 0,1k` para todo `k ≥ 10`: **la franja que se regala gratis.**

El repo ya llegaba a la misma conclusión por otra vía (*"el término `w=1` aporta `k^{0,1}`
contra `1,947^k`"*), pero como una cuenta puntual. Acá es el **principio general**: los `w`
extremos no requieren prueba alguna porque `C(k,w)` es exponencialmente chico ahí, así que
lo que pase con la tasa en esos `w` —incluso que tienda a 1— es **irrelevante para la
vara**.

## 4. Dónde vive la vara de verdad, y la ironía del estimador

Aporte a `Σ` por peso, con el perfil medido (`gnp`, `k = 7`):

```
  w   C(k,w)   Λ_w    √Λ_w   aporte   % de Σ   ¿resuelta?
  0        1  0,26   0,510     0,51     2,3 %      sí
  1        7  0,01   0,100     0,70     3,1 %      NO
  2       21  0,00   0,000     0,00     0,0 %      NO
  3       35  0,00   0,000     0,00     0,0 %      NO
  4       35  0,02   0,141     4,95    22,0 %      NO
  5       21  0,21   0,458     9,62    42,7 %      sí
  6        7  0,67   0,819     5,73    25,5 %      sí
  7        1  1,00   1,000     1,00     4,4 %      sí
```

⚠ **La ironía**: las celdas que **no resuelven** son las de `Λ_w ≈ 0` — las que **más
cancelan**. El estimador no las ve *precisamente porque* la cancelación es fuerte, y el
código les asigna entonces `Λ := 1`, que es **no-cancelación**. Se pierde lo mejor que hay:
el reemplazo multiplica `Σ` por `5,10` (de `22,5` a `114,9`) y `Σ^{1/k}` por `1,26`, cuando
esas celdas en el perfil real aportan el `25 %`.

## 5. Respuesta

**Sí, es demostrable en principio, y el objetivo quedó chico y explícito:**

```
probar        ϱ_eff(w) ≤ 0,91   para 0,2k ≤ w ≤ 0,8k
NO probar     nada fuera de esa franja (Λ_w ≤ 1 alcanza, y está probado)
no perseguir  deriva en k: ε_max es EXACTAMENTE VARA−1, constante en k
ignorar       la tasa en w = 1, incluso si → 1: está en la zona regalada
```

⚠ **Lo que sigue sin estar**: la prueba de `ϱ_eff(w) ≤ 0,91` en la franja media. Lo que sí
hay es que **el perfil medido la cumple con enorme holgura ahí** (`Λ_w ≈ 0` en `w = 2,3`),
y que la franja donde hace falta es **la misma donde el estimador no resuelve** — o sea que
la corrida de la VM ataca exactamente el rango que la prueba tendría que cubrir.
