# Molienda de (RAM), primera pasada: dos ítems cerrados con verificación exacta

**2026-08-09 (noche).** Primera pasada sobre la lista de `teorema_RAM_2026-08-09.md` §3.
Dos ítems cerrados (con verificación numérica exacta, `verificar_molienda.py`), y una
corrección a `TD_formal` que la molienda encontró. Etiquetas: **Probado / Corregido**.

## 1. Ítem "energía en el piso": la identidad de Krawtchouk — **Probado (exacta, 0 fallas)**

> **Lema En-K.** Para todo conjunto de índices permitidos `W` y todo `w`:
> ```
> Σ_{|J|=w, J⊆W} S_J²  =  Σ_{v,v'} K_w(D_W(v,v'))
> ```
> con `K_w` el polinomio de Krawtchouk sobre `|W|` y `D_W` la distancia de Hamming de
> filas restringida a `W`. *(Verificada exacta en `w = 1,2,3`, `m = 18`: 0 fallas.)*

*Prueba:* `χ_J(v)χ_J(v') = (−1)^{|J ∩ (N(v)ΔN(v'))∩W|}` y la suma sobre `|J| = w` es la
definición de `K_w`. ∎

**Consecuencia**: la energía por peso es un funcional de la **distribución de
distancias entre filas** — el objeto del Lema D y del colapso de `Hw_cuantificada` §1.
El término diagonal da `m·C(|W|,w)` (el "piso" `Σ S² ≈ C·m` que la cuenta de (TD)
necesita — ⚠ **corregido en `TD_formal` §2**: decía `C(m,w)·O(1)`, es `C(m,w)·O(m)`;
el `ε = O(m^{−½})` final ya lo tenía incorporado y no cambia); el fuera-de-diagonal es
`Σ_{v≠v'}K_w(D)`, con `|K_w(D)| ≤ C(|W|,w)·(1−2D/|W|)^w`-escala — pagado por gap de
gemelos en el típico y por (H̄) en la cola: exactamente la maquinaria declarada.

## 2. Ítem "λ ↔ B_spec": cerrado por unificación — **Probado**

`Ĉ = BᵀB` (`B = A − p𝟙ᵀ`) y `C̃ = A² − ddᵀ/m` difieren en `R` de **rango ≤ 3**
(span `{d, Ap, 𝟙}`), y sobre `𝟙^⊥` vale exacto:

```
xᵀĈx = xᵀA²x        y        xᵀC̃x = xᵀA²x − (dᵀx)²/m ≤ xᵀĈx     (x ⊥ 𝟙)
```

⟹ ambos `λ_max` encajonan a `max_{x⊥𝟙} xᵀA²x` (con corrección `(dᵀx)²/m`, chica cuando
el autovector top es casi ⊥ a `d ≈ p̄m𝟙` — el caso medido). **Medido: ratio = 1.000 en
los 4 hosts** (`‖R‖/m ≈ 0.4–0.5` y sin efecto en el top: el residuo vive lejos del
autovector dominante).

⚠ **Resolución CORREGIDA (2026-08-09, `centrado_y_conjunta` §3).** La unificación de
esta sección se midió en 4 hosts con `q ≈ ½`, que es exactamente donde las
normalizaciones coinciden; fuera de ahí **no** coinciden (`integracion_constantes` §4.1
midió factores 30–56×). El parámetro único del programa es el **centrado**:

```
B̂_σ := ‖Σ‖²_op/m ,  Σ = P^{−1/2}(A − p𝟙ᵀ) ,  P = diag(p_v(1−p_v))
B̂_σ ∈ [3.87, 4.37]  para TODA densidad y todo m  (Bai–Yin; medido C3, 0/21)
sandwich probado:  κ₀·B̂_σ  ≤  B̂_spec  ≤  ¼·B̂_σ ,   B̂_spec = ‖A−p𝟙ᵀ‖²_op/m  (el de S1)
```

Con eso: C1-E pasa a constante **1** (`μ₂^c ≤ (B̂_σ−1)/(m−1)`) y S1 se afila a
`Σdev² ≤ m·B̂_σ·D`. **El `B_spec` de T2 (`λ_max(codeg centrada)/(2s̄√m)`, `T2_B_codeg`)
sigue siendo una tercera escala** y su identificación con `B̂_σ` **no** queda cerrada por
esta sección: es el `λ ↔ B_spec` que `M1_bulk` §5 declara pendiente.

## 3. Pasada 2 (misma noche): S2, S3 y la suma sobre plantillas — **Reducciones**

**S2 (la meseta, `a ∼ b` / paso doble) — Reducción probada.** La meseta
`Δ = (+1,−1)` tiene una jugada de plateau a `𝒲` por CADA slot nulo con testigo: el
movimiento baja el `+1` y sube un cero (M1-P §2 de `M1_bulk`), y la disponibilidad del
testigo es el mismo conteo `W₁` del kernel (Q) con **multiplicidad `y−2`** (cualquier
slot nulo sirve). La meseta hereda el estatus de M2-min con margen `Θ(y)` — no es un
abierto propio. (Medido desde antes: rescate de 2 pasos = 95 %+.)

**S3 (arcos menores / `q > Q₀`) — DISUELTA en suma finita.** El vector de grados vive
en `{0,…,y−1}^{y−1}` (soporte acotado) ⟹ la inversión de Fourier del CLT local es
**exacta sobre `ℤ_Q^{y−1}`** con cualquier `Q ≥ y` (DFT de soporte finito): no hay
integral del toro ni arcos menores continuos — sólo frecuencias racionales de
denominador `Q = O(y)`. Con `Q = 2^{⌈log₂ y⌉+1}`, las capas son diádicas `q = 2^j ≤ 2y`
y cada una la paga W1-q/Ψ-q (probadas; `q = 4` lenta pero positiva, `λ₄ = 0.707`).
La "plantilla estándar de CLT local" del ensamblaje §2 queda reemplazada por una suma
finita con dueños existentes.

**Suma sobre plantillas (el margen `η`) — identidad + forma `ψ`.** La suma
`Σ_{S∈𝒲}N₁(S) = Σ_{(a,c)}Σ_{b∈N(c)∖N(a)}W₁(a,b,c)` (ensamblaje §1, exacta) con
`(Q) = V·(1±o(1))` (probado condicional vía (TD)) da, por plantilla `(a,c)`:
`#b·V ≈ (x_ac·m/2)·(1−x_ac)^{y−2}` — **la forma `ψ(x) = x(1−x)^{y−2}` de T v2**: la
suma agregada es el primer momento de T v2 transferido a la familia 𝒲, y los extremos
de `ψ` ya tienen dueño (Lema D el lejano, A1 el cercano). Falta sólo la uniformidad
de `|𝒲(a,b)|` sobre pares dentro del rango `x ≤ x*` (mismo género que (TD), una
aplicación más del switching de gemelos).

## 4. Lo que sigue en la lista (sin tocar)

Entrada blanda, constantes del telescopio (K = 1.5), banda rala determinística
(patrón-pesos del 𝓗-conteo), constantes de (TD) §2, y el afinado GNNW
(`ℛ*`/`L₀`/`o(k)`). El grueso del riesgo bajó: todos los ítems con álgebra nueva de
hoy están verificados exactos o con criterio prefijado cumplido.

⚠ **Nota para la entrada blanda (encontrada en esta pasada): NO es host-free.** El
host unión-de-cliques da `P(Φ ≤ Ky) = m^{−Θ(y)}` (los grados por coordenada viven en
valores discretos con huecos), no `m^{−O(log y)}`. Ese host tiene gemelos exactos
masivos (sesgos `t ≈ 1` con masa llena ⟹ rama A1/GNNW de la dicotomía) — así que la
entrada blanda se enuncia y prueba **bajo el perfil**, como todo lo demás: con sesgos
de nivel 2 acotados, `ρ = O(y/m)` en la covarianza `(σ²−ρ)(I+J)` del determinante
`(*)` y la bola es blanda (`√K` por coordenada, sin retículo): producto de
Berry–Esseen por coordenada + corrección de covarianza. No intentar probarla
incondicional por host.
