# (RAM) — esqueleto del manuscrito: los enunciados formales, con su etiqueta real

**2026-08-16.** Base directa para el LaTeX. **Cada enunciado lleva su etiqueta interna**
(regla del repo: nada sale con etiqueta superior a su estado). Escrito a mano sobre la
cadena post-reparaciones; plano en `RAM_simplificacion_v2_2026-08-16.md`.

---

## Teoremas

> **Teorema 1.** Sea `δ < δ* = 0,0356`. Existe `n₀(δ)` tal que todo grafo `G` de orden
> `n ≥ n₀` **cuyo host post-AKS satisface el gap de gemelos** cumple
> `F(G) ≥ (½+δ)·log₂ n`.
>
> *Etiqueta: **Condicional** — a (i) el gap de gemelos (única hipótesis de host) y (ii) la
> vara de cancelación (**Medido**: exacta en el puro `k ≤ 8`, en curva `Σ^{1/k} =
> 1,61–1,70` contra vara 1,947, con celdas resueltas a `k = 4` y `k = 6`).*

> **Teorema 2.** Para todo `δ < δ*`, `f(n) ≥ (½ + δ′(δ))·log₂ n` con
> **`sup δ′ = 0,0224`** (ventana de bancado `q⁺ = 0,570`), **sin hipótesis de host**.
>
> *Etiqueta: **Corolario de T1** (usa la cadena entera; "sin hipótesis de host" refiere a
> las hipótesis, no al aparato). Condicional a la vara. **Requiere `δ ≥ 0,0273`.***
>
> ⚠ **No enunciar como "`f(n) ≥ 0,521 log₂n`"**: ese número sale de una fila que no llega
> (`t = 0,10` da `0,520946`) y con la ventana publicada `[0,40, 0,60]` el techo es
> `0,52013`. El excedente probado sobre el piso de Ramsey vigente es **`+0,0031·log₂n`**,
> y el mecanismo se anula si la constante diagonal de GNNW baja ~4 %.

---

## §1 Preliminares exactos

> **LM1 (Parseval de trazas graduado).** Para `L ⊆ V`, `f : V∖L → ℝ`, y `z_v` los
> centrados normalizados con `q_v` **la densidad empírica sobre `V∖L`**:
> `Σ_{S⊆L} T_S(f)² = Σ_τ (Σ_{u ∈ celda τ} f(u))² / p_τ`.
> *Etiqueta: **Probado exacto** (PL2 `1e−14`; escala 4096 `1e−13`; anclada RF2 `2e−16`).*
> **Corolarios de una línea**: `Q`/`ε₂` (`f ≡ 1`) · `R′(i)` · `R′(ii)(iii)` (`f = ε′_v, Z_c`)
> · **S2.1** · **el piso diagonal de L2.2′** · **Lema W-max** · **el puente `Q(L∪F)`**.

> **Lema M (transferencia grado-`s` ← grado-1).** `w_1..w_n ∈ [−M,M]`, `S` uniforme de
> tamaño `s ≤ n/2`: `|E_S[Π_{v∈S} w_v] − w̄^s| ≤ 2s²M^s/n`.
> *Etiqueta: **Probado exacto** (RF1, margen 18×). **Subsume BK-K.1** con mejor constante
> (`s(s−1)M^s/n`) y sin la condición `2(w−1)² ≤ n`; 10.320 casos exactos, 0 fallas.*

> **Lema D (disyunción de coordenadas).** La admisibilidad `ω` de una tupla `F₀` es
> función de sus aristas **internas**; la desviación `dev²` lo es de las **externas**.
> Las dos familias son **disjuntas**.
> *Etiqueta: **Probado**. ⚠ Es el instrumento que evita expandir (§6).*

> **LM4 (Markov masa-típico).** El motor del cuantificador *"todos salvo `m^{−δ}`"*.
> *Etiqueta: **Probado**.*

## §2 El input de host

> **Lema E (energía espectral).** `Σ_{u≠v}⟨x_u,x_v⟩² = tr(X⁴) − m³ ≤ λ_max²m²`.
> *Etiqueta: **Probado** (HE1–HE3 exactos). Define `B_spec`; subsume B.1, la cuenta de
> L2.2, A.1-restringido y F.1.*
> **Motor Gram** (PSD + Schur + `ξ⊥1`): ⚠ **insustituible** en `2 ≤ w ≪ log m` —
> reemplazarlo por Frobenius pierde `√m` (medido `‖H‖_F/λ_max = √m/3`).

## §3 Preparación del host

> **(F-recentrado).** Re-centrado **por pares** con el perfil **estimado del propio host**.
> *Etiqueta: **Probado** (rank gratis, tricotomía F.2, F.3(a–c), F.4) + **Medido**: reduce
> `B_spec` de 75,78 a 3,99 (**19×**, nivel gnp), **no crece con `m`**, y **cuesta 0 bits**
> (HG12). El estimado iguala al oráculo ⟹ identificabilidad.*

## §4 El conteo global

> **L2.2′.** `Q(L) = (2^ℓ−1)/n + (2^ℓ/n)·ε_D + Δ/n²`, con
> `|ε_D| ≤ √(Π_{v∈L}(1+θ_v²/4) − 1)·√Q` (**determinista por `L`**, `ζ_v = θ_v z_v` exacto)
> y `E_L[|Δ⁺|]/n² ≤ polylog·(2(1−ε₀))^ℓ/m`. Markov **sobre `Δ⁺`** ⟹
> `Q ≤ 2·2^ℓ/n` para todos salvo `m^{−δ}`.
> *Etiqueta: **Corolario de LM1 + Lema M** (no lema propio). Verificado: el orden `|T|=1`
> se anula (`2,4e−12`), la cuadrática cierra (`κ_L·2^ℓ/n = 0,011`, margen 44×).*
> ⚠ **El gap de gemelos va de UN SOLO LADO** (`w̄ ≤ 1−2ε₀`): los anti-gemelos existen,
> están en clase y son imbancables.
> ⚠ **El piso `2^ℓ/n` es diagonal e irreducible**: ninguna cota sobre `Q` puede quedar
> debajo. *(El "apretón" `(2(1−ε₀))^ℓ` aplicado a `Q` es falso — y nunca fue necesario:
> el presupuesto de `ε₂` tiene holgura `m^{0,44}`.)*

## §5 `ε₂ ≡ Q`, el rebanado y el árbol

> **Identidad.** `ε₂(F) = Q(F)`, y en forma fuerte **`β_c = T_c/n` coeficiente a
> coeficiente**. *Etiqueta: **Probado exacto** (`1e−15`, cruzado).*
> **Puente.** `Q(L∪F)` se descompone por celda de `L`. *Etiqueta: **Probado exacto**
> (HG7: `2e−15`–`6e−15`, 6 celdas). ⚠ Sin él el enunciado por-nivel da `m^{0,091}·2^ℓ/m_j`.*
> **El árbol** se escribe con **A.1 + Markov en masa**; `R′(iii)` es el mismo enunciado y
> estrictamente peor (paga `m^{2δ}`).
> ⚠ **El layer-cake NO va entero al apéndice**: `δ*` se calcula con su `γ`.

## §6 (SMOOTH)

> **S1.1** (ley de conservación de la ventana). *Etiqueta: **Probado exacto** — 947 keys,
> 0 fallas. **Prueba larga.***
> **El ensamble** (base sesgada, masa cancelada). *Etiqueta: **Probado + verificado**
> (SC1 `1,8e−15`). **Prueba larga.** ⚠ `m₀` astronómico (`≥ 2^45`) que **domina el `n₀`**.*
> **E.2** — *ahora media página*:
> ```
> Avg_adm[dev²]/Avg[dev²] = Avg[ω·dev²]/(Avg[ω]·Avg[dev²])        (definición)
> |Cov(ω,dev²)| ≤ 2·max_π |E[dev²|π] − E[dev²]|                    (Lema D: ω = ω(π))
> max_π |·|/E[dev²] ≤ C·C(k₁,2)·β₂ = O(log²m·m^{−1/2}) = o(1)      (Lema E, nivel ≤ 2)
> ```
> *Etiqueta: **Reducción VALIDADA** — ✔ revalidado con la `ω` REAL de S1.1 (HG13): el
> twin **discrimina 6,1× y 10,0×** (el criterio que había fallado), no crece en `k` y
> decae en `m`. Falta sólo el control de órdenes superiores (mismo género, más margen).*
> ⚠ **La ruta vieja (expandir en `T`) está muerta**: crece con `k` (8× de `k=4` a `k=5`) y
> la cota `ρ^{|T|}` pierde **27–255×** contra los `λ_T` reales.
> **Paley–Zygmund** (S3) + **S3b**. *Etiquetas: **Probado cond.** / **Cerrado**.*

## §7 RATIO-EQ, F.3c y la conjunta

> **(RATIO-EQ)** reducción a dimensión 1. *Etiqueta: **Probado** (identidades).*
> **F.3(c)** cociente modulado (mismo-𝒜 de S1.1). *Etiqueta: **Probado** (FC1, 20×).*
> **La conjunta `δ* = 0,0356`.** *Etiqueta: **Cuenta ✓** — es una **envolvente** de Ramsey
> off-diagonal en `λ ∈ [2,3]`; pedido externo `R(k, 2,56k) ≤ 7,106^k`. Confirmada por cinco
> vías; grillas con spread 0.*

## Apéndice A — Bancos (T2)

> **DIC-B4 (both-sides).** `both_c = (deg_c(u)+deg_c(v) − dis)/2 ≥ q⁻ − dis/2`, con
> `dis = (r−(1−2ε₀))/(r+1)`, `r = q⁺/(1−q⁺)`. ⚠ **Decir en qué host y con qué
> normalización se certifica el par**: con `z` normalizado un acuerdo de Hamming `0,8276`
> ya rompe `|w̃| < 1`. *Etiqueta: **Probado**.*
> **DIC-B5(b′).** Peel **acumulativo** con corte en `εM` y salida por la rama (a).
> *Etiqueta: **Probado por construcción**; falta 1 línea (densidad del candidato con los
> acumulados).* ⚠ La rama (a) **no "cierra sola"**: garantiza `u_ef` en el min-max.
> **DIC-B3.1.** El ½ del crossover por composición off-diagonal con `ℛ`.
> *Etiqueta: **Probado**; el punto está en `∂ℛ` ⟹ encoger por `η` pagando `(1+O(η))`.*
> **DIC-B2** (anidamiento) + la cuenta `δ′`.

## Apéndice B — La vara · Apéndice C — Redundancias verificadas

C: H-cola **con** el layer-cake · (H̄)/B.2 · **MX′** (el enunciado correcto; el viejo era
falso: la ley es por **vértices corriendo**, no por orden) · la ruta espectral histórica.

---

## Checklist de salida (regla del repo)

```
BLOQUEA la salida:
  [x] revalidar E.2 con la ω real de S1.1        ✔ HECHO (HG13: twin discrimina 6-10x,
                                                  no crece en k, decae en m)
  [ ] órdenes superiores en max_π                (mismo género, más margen)
  [ ] bookkeeping de DIC-B5(b′)                  (1 línea)
  [ ] fijar ε₀ en UN lugar (banda [0,044, 0,068]) y la tabla de notación
NO bloquea:
  [ ] la vara: spread y twin con celdas resueltas (corriendo; gnp ya dio k=4 y k=6 limpias)
  [ ] el exponente de la fluctuación de muestreo  (reserva medible)
ANTES DE ENVIAR: checklist enunciado-por-enunciado contra el estado + pasada adversarial.
```
