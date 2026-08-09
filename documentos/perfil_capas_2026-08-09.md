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

## 4. Estado

```
j ≥ 4 (pivote de prefijo)          PROBADO     recursión a j=2; DIC-C de repuesto
Curvas C(t) punto a punto          CUENTA      corrigen el "sin gap" de anoche
δ* bajo ℓ = y/2                    ≈ 0.017     ✗ debajo de la vara — registrado
δ* bajo ℓ = y−w (estructura real)  ≈ 0.03      ✓ encima; a confirmar con la conjunta
La conjunta (w,t)                  PENDIENTE   30 líneas + pesos de Ψ; decide δ*
```

**La foto**: la arquitectura incondicional sigue completa y sin hipótesis con nombre,
pero el `δ*` es una carrera de constantes genuina cuyo resultado depende de la potencia
por nivel del cake — un número que ya está en `Hcola_momentos`, no una incógnita nueva.
La regla del proyecto aplica: la conjunta se corre con criterio prefijado antes de
declarar la ventana.
