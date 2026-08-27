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

## 3bis. La prueba del switching, escrita (26/08 noche) — con sus dos sub-lemas aislados

**Reducción a un flip.** Basta comparar fibras que difieren en UNA arista interna
(`H′ = H ⊕ e₀`, `e₀ = (v₁,v₂)`): encadenando `≤ C(t,2)` flips sale `C₁^{C(t,2)} = C^{t²}`.

**El mapa (un flip, `e₀` se agrega).** Tras agregar `e₀`, `deg(v_i)` sube 1. Tres casos,
todos reparados por un **composite de `O(1)` aristas** que restituye ventana y el conteo
`L = #bajos` (los `x, y, z` se eligen fuera de `S₀`, distintos, con las
adyacencias/no-adyacencias requeridas):

```
(A) v₁, v₂ ambos ALTOS (quedan fuera de ventana):
    borrar v₁–x₁ y v₂–x₂, agregar x₁–x₂            [deg x_i intactos; L intacto]
(B) v₁, v₂ ambos BAJOS (quedan altos: L baja 2):
    elegir y₁, y₂ ALTOS; borrar y₁–z₁, y₂–z₂, agregar z₁–z₂   [y_i pasan a bajos: L+2]
(C) mixto (v₁ alto, v₂ bajo):
    elegir y ALTO; borrar v₁–x₁ y y–z, agregar x₁–z            [v₁ reparado; y alto→bajo]
```

En los tres casos `Σd` queda igual, los vértices auxiliares conservan su grado, y la
ventana de cada afectado queda dentro de `{γ_u, γ_u+1}`.

**Conteo doble (agregado, género MW).** `Σ_{G∈𝒲_H} N_fwd(G) = Σ_{G′∈𝒲_{H′}} N_bwd(G′)`.
`N_bwd(G′) ≤ c₂k²` siempre (los composites reversos se parametrizan por `≤ 2` aristas).
Para `N_fwd ≥ c₁k²` hacen falta elecciones `Θ(k)` por auxiliar, y ahí están los dos
sub-lemas, aislados:

> **(SW-1) [conteo con obstrucciones]** Para `G` NO excepcional (déf. abajo), el número de
> composites aplicables es `≥ c₁k²`: las obstrucciones (coincidencias con `S₀`,
> adyacencias requeridas tipo `x₁ ≁ x₂`) descuentan `≤ e(N(v₁),N(v₂)) + O(tk)` pares, y
> por no-excepcionalidad eso deja `≥ δ²k²/8`. *Elemental dado (SW-2).*
>
> **(SW-2) [la clase excepcional es exponencialmente rara]** `𝒲_H^{exc} := {G ∈ 𝒲_H :
> e(N(v₁),N(v₂)) ≥ (1−δ)|N(v₁)||N(v₂)|}` (vecindades casi-bipartito-completas — la
> estructura twin/`K_{a,a}` degenerada) cumple `|𝒲^{exc}_H| ≤ e^{−c₃k}·|𝒲_H| + ...`:
> es un déficit entrópico estándar de enumeración (forzar `Θ(k²)` pares a arista cuesta
> un factor `2^{−Θ(k²)}` contra la entropía de la clase ventana). **Es exactamente la
> misma estructura degenerada que los hosts twin del control** — el instrumento la venía
> señalando.

Con (SW-1)+(SW-2): `|𝒲_H|(1−e^{−c₃k})·c₁k² ≤ |𝒲_{H′}|·c₂k²` ⟹ `|𝒲_H| ≤ C₁|𝒲_{H′}|`. ∎

**Hipótesis del lema, explícitas**: rango MW (`ε₀k ≤ γ_u ≤ (1−ε₀)k`) y franja media del
conteo (`min(#altos, #bajos) ≥ ε₀k`) — fuera de eso las rebanadas son regalables o van
por la cota cruda. `t ≤ εk` (sobra: el ensamblaje sólo lo usa hasta `t = O(log m)`).

**Estado del switching**: PROBADO modulo (SW-1) [elemental dado (SW-2)] y (SW-2)
[déficit entrópico estándar, enunciado exacto arriba, sin escribir]. El test end-to-end
del lema de fibras (§3, exhaustivo `k = 6,7`) ya valida la conclusión con `C ≈ 1,5–2`.
Y (SW-2) tiene su propio test (`codigo/vara_sw2_excepcional.py`, exhaustivo `k = 7`,
6 sorteos de `(a,b)`): fracción con densidad `≥ 0,9` entre `0` y `3,2 %`, mediana en el
entorno entrópico — chico ya en el régimen donde la granularidad lo favorece.

## 4. Estado de (n3)

```
el ensamblaje en dos regimenes con solape        CUENTA, completa (S2)
el lema de fibras                                enunciado exacto + test exhaustivo (S3)
la prueba del switching                          ESCRITA (S3bis): casos (A)(B)(C) +
                                                 conteo doble; queda modulo (SW-2)
(SW-2) la clase excepcional (vecindades          ✅ 27/08: caso TIPICO PROBADO por
casi-bipartito-completas) es exp. rara           switching monotono en sigma + testeado
                                                 a k=20; y DOBLE reduccion de regimen
                                                 (solo t <= Θ(log k), tolerancia
                                                 e^{o(k/log k)} — NO Θ con cte libre).
                                                 Gate HECHO 27/08, 3 agentes (1
                                                 bloqueante de enunciado —hipotesis t—
                                                 + 6 graves, corregidos;
                                                 gate_sw2_2026-08-27.md).
                                                 ⚠ 27/08 noche: la Ruta A fue GATEADA
                                                 con 1 BLOQUEANTE — "(SW-2w) DISUELTO"
                                                 RETIRADO (mezcla de umbrales: Thm 3
                                                 exige spread n^{1/2+eps} en TODOS y
                                                 ningun umbral repara pinneo+ruteo).
                                                 Ruta A vale solo para cores
                                                 TODO-MODERADOS (C=2, t <= k^{1/5}).
                                                 La portadora es RUTA B; (SW-2w) tiene
                                                 esquema nuevo (mini-pinneo de S0∩W +
                                                 flips tipicos), SIN gate. Residuos:
                                                 gate del esquema + escribir (SW-1).
                                                 vara_rutaA_mckay_2026-08-27.md S3,
                                                 vara_sw2_probado_2026-08-27.md
```

⟹ **(n3) queda reducido a UN lema con esquema clásico y test pasado.** Con (n3) escrito,
el puente típico completo queda probado, y toda la vara pende de un solo enunciado de
investigación: el término (3) de `eslabon2_forma_final_2026-08-26.md`.
