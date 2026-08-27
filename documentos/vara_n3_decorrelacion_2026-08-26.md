# (n3) — la decorrelación de pares del puente típico: ensamblaje en dos regímenes que se solapan, y el lema de fibras

> **Qué es esto (26/08, noche).** El ítem que `vara_teorema_ensemble` §4 re-etiquetó de
> «escritura» a «técnico». Acá queda: el ensamblaje completo (aritmética, §2), el único
> insumo aislado (lema de fibras, §3) con su esquema de prueba por switching agregado y su
> test exhaustivo PASADO, y el estado honesto (§4).
>
> Etiquetas: **Cuenta (ensamblaje) / Reducción probada con esquema + Verificado (fibras) /
> lo fino: escritura del switching agregado (~2 pp, tecnología MW clásica)**.

## 1. Qué hay que acotar

Puente típico (`vara_1r_tipico` §3–4): por celda, `Var(T | anclas) = Σ_{R∩R′≠∅} Cov`, y
por el Lema (1r-indep) sólo pares solapados contribuyen. Con `|R∩R′| = t`,
`N_t ≈ C(M,k−w)²·C(k−w,t)²t!/M^t` pares y `P_t := P(ambos compat | comparten t)`:

```
   Var/(E·den)²  ≤  Σ_{t≥1} [C(k−w,t)² t!/M^t] · P_t/P²
```

y hace falta `≪ 0,886^{2(k−w)}`, con `k = Θ(log m)` (el régimen de T2).

## 2. Los dos regímenes, y se SOLAPAN — **Cuenta**

- **`t` chico** — con el lema de fibras (§3), `P_t ≤ C^{t²}·P²`:
  `término_t ≈ (k²C^t/M)^t/t!` ⟹ la suma es `≈ k²C/M = polylog/m`. Vale mientras
  `C^{t²} ≤ m^{t/2}`, o sea **`t ≤ t₁ = ln m/(2 ln C)` — lineal en `ln m`**.
- **`t` grande** — la cota cruda `P_t ≤ P` (ambos ⊆ uno):
  `término_t ≈ (k²/M)^t·t!·(1/P)` con `1/P = e^{Θ(k log k)}` ⟹ gana cuando
  `t·ln m ≥ Θ(k·ln k) = Θ(ln m·lnln m)`, o sea **`t ≥ t₂ = Θ(lnln m)`** (con `C^{t²}`
  constante la versión previa pedía `(lnln m)²`; con la cruda alcanza igual).
- **Solape**: `t₂ = Θ(lnln m) ≪ t₁ = Θ(ln m)` ⟹ **no queda hueco en `t`**. ∎(aritmética)

## 3. El lema de FIBRAS — Reducción probada con esquema + **Verificado exhaustivo**

> **Lema (fibras).** Sea `𝒲` la familia de grafos ventana sobre `r` vértices (perfiles
> ancla fijos, `q` en el rango MW), `S₀` un conjunto de `t` vértices y `H` cualquier
> asignación de las `C(t,2)` aristas internas de `S₀`. Entonces
> ```
>        P(compat | G[S₀] = H)  ≤  C^{t²} · P(compat)
> ```
> con `C` absoluta (dependiente sólo de la densidad, no de `k` ni de `t`).

*Esquema (switching agregado, género McKay–Wormald).* Mapear `𝒲_H → 𝒲_{H′}`: toggle de
las aristas internas (`≤ C(t,2)`), que desbalancea los grados de `S₀` en `≤ t(t−1)`
unidades; cada unidad se repara con un **2-switch** `(v,−1; v′,+1)` vía un `x ∉ S₀` con
`v∼x`, `v′≁x` — preserva `Σd` y `deg(x)`, y la ventana se relaja en `±t` durante el
proceso (estándar). En el conteo agregado adelante/atrás cada reparación cuesta `O(1)`
(las elecciones de `x` son `Θ(r)` en el rango MW, con las correcciones de co-grado
sumadas sobre la clase, como en MW), y hay `≤ t(t−1)` reparaciones ⟹
`|𝒲_H|/|𝒲_{H′}| ≤ C^{t²}` para todo par `(H,H′)` ⟹
`|𝒲_H|·2^{C(t,2)}/|𝒲| ≤ C^{t²}`. ∎(esquema)

**Verificado exhaustivo** (`codigo/vara_n3_fibras.py`, F3-1/2 prefijados; todas las `H`,
todos los grafos, varios `(a,b)`):

```
        k=6                      k=7                    lectura
t=2     max ratio 1,548          max ratio 1,458        NO crece con k  ✓
t=3     max ratio 3,871          max ratio 3,461        NO crece con k  ✓
```

`1,5 ≈ C^{1}` y `3,9 ≈ C^{3}` con `C ≈ 1,5–2` — exactamente la forma `C^{C(t,2)}` del
lema, y decreciente en `k`. (El `min ratio = 0` a `t=3` son fibras vacías: permitido —
el lema es cota superior.)

## 4. Estado de (n3)

```
el ensamblaje en dos regimenes con solape        CUENTA, completa (S2)
el lema de fibras                                enunciado exacto + esquema de switching
                                                 agregado + test exhaustivo PASADO (S3)
lo que falta                                     la escritura MW del switching agregado
                                                 (~2 pp: conteo adelante/atras con
                                                 co-grados) — TECNICO clasico, sin idea
                                                 nueva pero con bookkeeping real
```

⟹ **(n3) queda reducido a UN lema con esquema clásico y test pasado.** Con (n3) escrito,
el puente típico completo queda probado, y toda la vara pende de un solo enunciado de
investigación: el término (3) de `eslabon2_forma_final_2026-08-26.md`.
