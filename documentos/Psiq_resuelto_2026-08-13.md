# Ψ-q RESUELTO en el host puro, y exacto: la vara del 08 estaba mal puesta, no el mecanismo

**2026-08-13.** Continúa `Psiq_test_2026-08-13.md` — y lo **corrige**: el test que esa nota
diseñó (convergencia en `m`, a `y` fijo) **no puede cumplirse nunca**, por una razón que no
tiene que ver con Ψ-q. Etiquetas: **Probado (identidad) / Calculado exacto / Corrección**.

## 1. La identidad que hace innecesaria la medición — **Probado**

En `G(m,½)`, los grados **internos** de un conjunto `S` de tamaño `y` dependen **sólo de
las `C(y,2)` monedas de adentro de `S`**. Entonces la ley conjunta de esos grados es
**exactamente** la de `G(y,½)`, para **todo** `m`. Por lo tanto

> **`Ψ_q(y) = q^y · P[todos los grados de G(y,½) ≡ 0 mod q]` NO DEPENDE DE `m`.**

⟹ el observable `r_q(m) = Ψ_q/B_q` es **constante en `m`** (salvo el `B_q` de tamaño
finito, que sí depende de `m` y sólo agrega ruido). **(Q1) y (Q2) del test eran imposibles
por construcción**, no por el mecanismo. La convergencia que Ψ-q afirma es **en `y`**.

⚠ Y la razón por la que `Psiq_test` §2 eligió `m` —"`B_q` no es monótono en `y`"— es el
**mismo** efecto de `y` finito que hace oscilar a `r_q`. Se descartó la variable correcta
mirando un síntoma de que la variable era correcta.

## 2. El cálculo exacto por caracteres — **Calculado exacto** (`codigo/psi_q_exacto.jl`)

Con `ω = e^{2πi/q}`, contando por el carácter de `(Z_q)^y`:

```
#{G ⊆ K_y : todos los grados ≡ 0 mod q} = q^{-y} Σ_a Π_{i<j} (1 + ω^{a_i+a_j})
```

y el producto depende sólo de **cuántas** coordenadas de `a` valen cada residuo ⟹ la suma
tiene `C(y+q-1, q-1)` términos. Normalizando por `2^{C(y,2)}`:

```
Ψ_q(y) = Σ_{(n_0..n_{q-1})} multinom(y; n) · Π_{r≤s} ((1+ω^{r+s})/2)^{e_rs}
         e_rr = C(n_r,2),  e_rs = n_r·n_s
```

Exacto y `O(y^{q-1})` — instantáneo hasta `y = 25`, contra `2^{C(y,2)}` de la fuerza bruta.

## 3. El resultado

```
q = 3     y:    4      5      6      7      8      9     10     13     16     20
        r_3:  8,000  1,966  1,591  0,884  1,037  1,0055 1,0002 1,0000 1,000  1,000

q = 5     y:    9     13     17     21     25
        r_5:  0,342  1,204  1,234  0,9969 1,0100

q = 4     y:   13     17     21     25
        r_4:  2,024  1,9994 2,00002 1,99999        ← converge a 2, NO a 1
```

- **★ Ψ-q vale para `q` impar.** `r₃ → 1` con **seis decimales desde `y = 13`**, y `r₅ → 1`
  también (más lento, como corresponde a `q` mayor). No es una medición con barras de
  error: es exacto.
- **★★ La falla del 2026-08-08 era `y = 6`, y sólo eso.** La convergencia arranca en
  `y ≈ 9`; a `y = 6` el valor **verdadero** es **1,5907**, y lo medido entonces fue
  `1,55–2,04`. Estaban midiendo bien contra una vara puesta en `[0,85, 1,15]`. **El
  mecanismo nunca estuvo en duda.** (Control: el `Ψ₃ = 1,883` reportado el 08 para una
  instancia de `G(40,½)` cae justo sobre el exacto del ensemble, 1,9133.)
- **★ `q` par converge a 2, y el 2 es la paridad del handshake.** Con `q` par, "todos los
  grados `≡ 0 mod q`" fuerza todos **pares** ⟹ la suma es automáticamente par, y el modelo
  independiente pierde el factor `1/P[suma par] = 2`. ⟹ **(Q4) —"`q=4` no se testea"— fue
  la decisión correcta, y ahora se sabe POR QUÉ**: la desviación es una constante exacta,
  no falta de equidistribución. El baseline correcto para `q` par es `2·B_q`.

## 4. Alcance — lo que NO queda cerrado

Todo lo anterior es exacto **para `G(m,½)`**. Para hosts bajo el perfil (minimizadores
certificados) los grados internos **no** son los de `G(y,½)` y `r_q` sí depende del host:
eso sigue necesitando MC. El contraejemplo (unión de cliques) da `r₃ ≈ 2,5–3,9` medido, o
sea que **(Q3) discrimina** y sigue en pie.

> **Estado del ítem**: Ψ-q pasa de *"criterio fallado, autopsia culpa a la calibración"* a
> **"el observable, el baseline y la variable estaban mal los tres; corregidos, Ψ-q vale
> exacto en el host puro"**. Lo que queda es la versión con host bajo el perfil, y ahora
> con la vara en el lugar correcto: convergencia en `y`, `q` impar, y a `y = 6` el
> objetivo es **1,5907**, no 1.

⚠ Cómo se llegó acá, para el registro: el humo de `psi_q.jl` (200k muestras) mostró `r₃`
clavado en ≈1,6 sin bajar. La primera corrección que escribí —paridad sobre `q=3`— fue
**equivocada de signo y de `q`**, y empeoró el número; al rehacerla en frío apareció que
`Ψ_q` no depende de `m`, y de ahí el cálculo exacto. El test por MC en `m` **no se corrió**:
quedó demostrado que no medía nada.
