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
autovector dominante). **Resolución**: el parámetro único del programa es
`B̂_spec := λ_max(Ĉ)/m = ‖A−p𝟙ᵀ‖²/m` (el del Lema S1); el `B_spec` de T2 es
equivalente en la práctica medida y encajonado en teoría. La "identificación por
interlacing" que `M1_bulk` §5 dejó pendiente **no hace falta**: se unifica el parámetro
en vez de identificar dos.

## 3. Lo que sigue en la lista (sin tocar hoy)

S2/S3 (plantillas; S3 tiene la vía DFT-de-soporte-finito anotada en borrador de sesión:
el vector de grados tiene rango `≤ y+1` ⟹ la integral del toro es una **suma finita**
sobre frecuencias racionales de denominador `O(y)` — sin arcos menores continuos),
suma sobre plantillas (forma `ψ`), entrada blanda, constantes del telescopio, banda
rala determinística. El grueso del riesgo bajó: los dos ítems con álgebra nueva ya
están verificados exactos.
