# El perfil de capas de la dicotomía: j ≥ 4 cerrado, las curvas C(t) honestas, y el número que decide δ*

**2026-08-09 (cierre).** Continúa `calco_GNNW_2026-08-09.md`. Tres resultados: el caso
`j ≥ 4` se cierra **limpio** (pivote de prefijo — ni DIC-C hace falta); las curvas
`C_boost(t)` vs `C_cake(t)` computadas punto a punto **corrigen el "sin gap" de anoche
en la cola alta**; y todo el `δ*` alcanzable queda colgando de UN número ya presente en
la maquinaria: la potencia `ℓ(w) = y−w` del layer-cake. Etiquetas: **Probado / Cuenta /
Corrección / El número que decide**.

## 1. `j ≥ 4`: pivote de prefijo — **Probado (cierra el ítem)**

Falla a orden `j`, escala `t`: `≥ m^{j−C}` tuplas `J` con `wt(A·1_J)` sesgado `t`.
Pigeonhole sobre el prefijo: existe `J' = (u₁…u_{j−1})` con `≥ m^{1−C}` completadores
`u_j`. Para cada uno: `fila(u_j)` correlaciona `t` con el **patrón fijo**
`z' = ⊕_{i<j} fila(u_i)`. Si el prefijo mismo está sesgado, recursión a orden menor
(termina en `j = 2`); si está balanceado, `|Z'| = mayoría(z') ≈ m/2` y la identidad de
dos líneas del calco §2 da el candidato `(B, Z')` con densidad `½+t/2` por fila —
**el mismo objeto que `j = 2`**. DIC-C queda como herramienta de repuesto.

## 2. Las curvas, punto a punto — **Cuenta + Corrección**

Cobertura de la capa `t`: hace falta `C_boost(t) ≥ C_cake(t)` donde

```
C_cake(t)  = c·(1 − (ℓ/y)·log₂(1/t))     (rareza que el cake exige a la capa t)
C_boost(t) = 2·(K(½+t/2) − ½ − δ)/K(½+t/2)   (rareza que el pivote+Lema 11 tolera)
```

**Escenario `ℓ = y/2`** (lo garantizado por el side-swap en el peor caso): zona libre
`t ≤ ¼`; el mínimo del margen se toma en `t ∈ [0.6, 0.9]` y da **`δ* ≈ 0.017`** —
⚠ **DEBAJO de la vara GNNW (0.0192): nace muerto**.

**Escenario `ℓ = y−w` por nivel** (la estructura real de Ψ: el nivel del cake para el
término `w` es `y−w`, y los `w` chicos — los de peso binomial dominante — tienen
`ℓ ≈ y`): zona libre `t ≤ ½` para los `w` chicos; el mínimo se corre a `t ≈ 0.8–1` y
da **`δ* ≈ 0.03`** — encima de la vara, con margen.

> ⚠ **DOS CORRECCIONES a este párrafo (2026-08-12, `codigo/conjunta_ws.py`).**
>
> **(1) El nivel no es `ℓ = y−w`, es `ℓ = w* = max(w, y−w)`.** El **side-swap** de
> `Hcola_layercake` §2(i) condiciona en el **lado grande**, de modo que `ℓ ≥ y/2`
> **siempre**. Con `ℓ = y−w` el rincón `w → y` no tiene potencia de cake y la cobertura
> muere (verificado: `δ* = 0` con el peor punto en `s → 1, t → 0`). Con el side-swap, no.
> La intuición del párrafo era correcta —los `w` chicos tienen `ℓ ≈ y`— pero por
> `max(w, y−w)`, no por `y−w`.
>
> **(2) "Los `w` chicos son los de peso binomial dominante" es falso**: `C(y,w)` es máximo
> en `w = y/2`. Lo que salva la cuenta no es que los `w` chicos dominen, sino que peso y
> nivel **pican en el mismo `s`**.

**La cola `t → 1`** (casi-gemelos): el Lema 11 es **lossy** ahí (`K(1) = 0.70` por mi
región, contra el `1.0` del extremo-completo — pero el mecanismo suma-de-cliques sólo
alcanza para `1−t ≲ 1/log m` por erosión, y A2 sólo para `1−t ≤ m^{−C}`): el tramo
`t ∈ [0.8, 0.98]` depende genuinamente de `K(p)` de Lemma 11 + el cake con `ℓ ≈ y`.
⚠ La amplificación recursiva del pivote NO existe (`2t−1 < t`): registrada como idea
muerta.

## 3. El número que decide — **la próxima cuenta, con navaja**

El `δ*` real sale de la **optimización conjunta `(w, t)`**: para cada `w ≤ y−1`, el
término de Ψ pesa `C(y,w)` y su cake corre a nivel `ℓ = y−w`:

```
para todo w, t:   C(y,w) · F(t) · t^{y−w}  ≤  (target de Ψ)
contra            F(t) > m^{−C_boost(t)}  ⟹  hom ≥ (½+δ)log₂m
```

La cuenta es finita, computable (30 líneas sobre `K_p_gnnw.py` + los pesos de Ψ), y
**decide si (RAM) incondicional queda en `δ* ≈ 0.03` (publicable) o en `≈ 0.017`
(subsumido por GNNW)**. Es el próximo bloque, con el criterio prefijado obvio:
`δ* > 0.0192` o la vía incondicional necesita una pieza más (candidatos: mejorar
`K(p)` en `p` alto — el tramo donde el Lema 11 pierde contra el óptimo verdadero — o
el lado azul/complemento del candidato, aún sin usar).

> ⚠ **Los dos candidatos ya tienen veredicto (2026-08-13).** (i) **Mejorar `K(p)`**: el
> binding no vive en `p` alto sino en el **borde de la zona libre** `p = 0,6125`, y ahí el
> `λ` que ata `ℛ` es **3,60** ⟹ mejorar `K` **es** mejorar `R(k, 3,6k) ≤ 9,304^k`, o sea un
> problema abierto de la literatura, no molienda; la palanca es `dδ*/dK = 0,66`, así que
> `δ* = 0,05` pediría `6,35^k` (otro −32 % sobre lo que logró CGMS/GNNW).
> (ii) **El lado azul NO es margen**: el Lema 11 **ya es bicolor**
> (`GNNW_lema11_blindaje` H10 concluye rojo en `X∪Y`, azul en `X` y azul en `Y`, y toma el
> máximo), y `teorema_RAM` §0.2 lo lista entre la **molienda declarada** — cubre el sesgo
> anticorrelado, no gana `δ`. ⟹ **la conjunta queda cerrada sin margen interno.**

## 4. Estado

```
j ≥ 4 (pivote de prefijo)          PROBADO     recursión a j=2; DIC-C de repuesto
Curvas C(t) punto a punto          CUENTA      corrigen el "sin gap" de anoche
δ* bajo ℓ = y/2                    ≈ 0.017     ✗ debajo de la vara — registrado
δ* bajo ℓ = y−w (estructura real)  ≈ 0.03      ✓ encima; a confirmar con la conjunta
La conjunta (w,t)                  PENDIENTE   30 líneas + pesos de Ψ; decide δ*
```

> **★ La conjunta `(w,t)` quedó HECHA el 2026-08-12** (`codigo/conjunta_ws.py`) — hasta
> entonces **nunca se había implementado**: ni `conjunta_centrada.py` ni
> `integrar_constantes.py` contienen `w`; las dos barren `ℓ/y` como parámetro **libre**
> sobre `{0.5, 0.75, 1.0}`, y el `δ*` que circula es el escenario `ℓ/y = ½`.
>
> Con `s = w/y`, peso `C(y,w) = m^{c·H(s)}` y nivel de side-swap `ℓ/y = max(s, 1−s)`:
> ```
> C_boost(t) >= c*[ H(s) - max(s,1-s)*log2(1/t) ] + 4*gamma        (para todo s, t)
> control: en s = 1/2 coincide con el C_cake viejo a cero maquina (4 valores de t)
> ```
> **Resultado: `δ* = 0.02489` (γ=0.01) / `0.03024` (γ=0.005), con el peor punto en
> `s = 0.500` exacto** — idéntico al escenario `ℓ/y = ½`.
>
> ⟹ **`s = ½` es el maximizador, y ahora está DERIVADO, no supuesto.** El motivo es
> estructural: ahí el peso binomial es **máximo** (`H = 1`) y el nivel del cake es
> **mínimo** (`max(s,1−s) = ½`), y alejándose de ½ los dos mejoran a la vez.
>
> ⚠ **Y con eso muere la ruta "subir `ℓ/y`"**: `ℓ/y = 1` sólo existe en `s → 0, 1`, donde
> `H(s) → 0`. El `δ* = 0.0353/0.0408` del escenario `lratio = 1` **no es alcanzable** —
> usa peso máximo con nivel máximo a la vez, que no corresponde a ningún `w`. El campo
> `D1_lratio1` del JSON **no debe leerse como una mejora disponible**.

**La foto**: la arquitectura incondicional sigue completa y sin hipótesis con nombre,
pero el `δ*` es una carrera de constantes genuina cuyo resultado depende de la potencia
por nivel del cake — un número que ya está en `Hcola_momentos`, no una incógnita nueva.
La regla del proyecto aplica: la conjunta se corre con criterio prefijado antes de
declarar la ventana.

## 5. ► LA CONJUNTA, CORRIDA (misma noche) — **CUMPLE el criterio prefijado**

Con el cableado completo (`Hcola_layercake` §2–3): potencia = `w* ≥ y/2` ✓ (el
escenario conservador), y la pared del `+¼` **se disuelve** — el trade-off
`(γ, r, w₃)` del layercake §3 da `C > c + 4γ` con `γ` arbitrariamente chico pagando
`w₃ = O(c/γ)` constante. Primer intento: `δ* = 0.013` ✗ — autopsia: **bug en `K(p)`**
(usé `G(λ)` para `λ > 1`; el Teorema 1 vale para `ℓ ≤ k` — corresponde `λ·G(1/λ)`, y
`G(s) < 0` para `s < 1.59`: la región estaba subestimada justo donde muerde).
Corregido (`K_p_gnnw.py`):

```
K(p):  0.505 (p=½)  0.551 (0.6)  0.597 (0.7)  0.645 (0.8)  0.695 (0.9)
conjunta:  γ=0.02 → δ* = 0.014 ✗ | γ=0.01 → δ* = 0.025 ✓ | γ=0.005 → δ* = 0.030 ✓
                                    (binding t = 0.63 en todos)
```

> **δ* = 0.025–0.030 > 0.0192 = vara GNNW: la dicotomía CIERRA, incondicional,**
> con `γ ≤ 0.01` (constante, permitido). La ventana final de (RAM) incondicional:
> **`δ ∈ (0.02, ~0.03)`**. Caveats declarados: región `ℛ` por aproximación interior
> (sólo puede mejorar), pérdidas `o(k)` de GNNW y `ℓ ≥ L₀` van al `−O(1)` del
> enunciado, y el binding `t = 0.63` deja margen si `K(p)` se afina.

> ⚠ **Precisión al caveat de `ℛ`, y su verificación (2026-08-12, `codigo/K_p_refinar.py`).**
> El "aproximación interior ⟹ sólo puede mejorar" es **impreciso**: `K(p)` tiene dos
> discretizaciones con signo **opuesto**. La de `μ` es un máximo (grilla gruesa subestima
> `K`: conservador, y ahí el caveat vale). La de `λ` es un **mínimo** —
> `ymax(x) = min_λ (h(λ)/x)^{1/λ}` — así que grilla gruesa **sobre**estima `ymax` y con él
> `K`: **optimista**, y ahí el caveat **no** vale. Como `δ*` sale de `K(p)`, esto podía
> mover el número central.
>
> **Medido, y pasa**: refinando `λ` de 0,05 a 0,0005 (con el rango de 10 a 30) y `μ` de
> 0,01 a 0,0002 —hasta 100×, cuatro niveles— `K(p)` se mueve **≤ +0,00004** y **siempre
> hacia arriba**; los cuatro niveles coinciden en cinco decimales y el cruce con la vara da
> `p ≈ 0,5313` contra el `~0,531` declarado. El mínimo en `λ` se alcanza en la zona suave,
> que la grilla de 0,05 ya resolvía. ⟹ **`δ* = 0,025–0,030` no es artefacto de grilla.**
