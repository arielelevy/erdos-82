# El teorema de la vara sobre el ENSEMBLE — enunciado consolidado y mapa de prueba

> **Qué es esto (26/08, noche).** El enunciado único que la jornada dejó demostrable, en
> forma absorbible por el paper unificado, con su mapa de prueba paso a paso (lema →
> documento → script) y sus DOS insumos externos citados. Más una corrección de etiqueta
> sobre (n3), declarada en §4.
>
> Etiquetas: **cada paso lleva la suya**. Nada acá está por encima de su estado interno.

## 1. El enunciado

> **Teorema (T-ens, la vara sobre el ensemble).** Sea `k → ∞`, `w = |J₀|` con
> `εk ≤ w ≤ (1−ε)k` (franja media), y el objeto de TD-F′ sobre el ensemble completo de
> `exacto_w2` (grafos casi-regulares con ventana `{q, q+1}`, vectores `(a,b)`, perfiles
> `(p_a,p_b)`, pesos `η_F`, `q` en el rango MW/LW). Entonces la tasa por vértice de la
> media condicional al ancla satisface
> ```
>       sup_ancla | E[χ_full | ancla] |^{1/(k−w)}  ≤  ½ + o(1)  ≪  0,94143
> ```
> y los pesos `w ∉ [εk, (1−ε)k]` son regalables (`Λ_w ≤ 1` probado + `C(k,w)` chico).

## 2. El mapa de prueba

| paso | enunciado | estado | fuente |
|---|---|---|---|
| 1–3 | signo = paridad del corte = `(−1)^{|J₀∩S|}` | **PROBADO** + exhaustivo (168.146) | `vara_krawtchouk` §1, `vara_signo_cruce.py` |
| 4 | factorización en el ensemble completo | **PROBADO** + exhaustivo (46.402) | `vara_factorizacion.py` |
| η± | `\|Π(F)\| ≤ 1`, `η_F = ±1` por sub-rebanada | **PROBADO** (4 líneas) + exhaustivo + gate | `vara_1r_eta_2026-08-26.md` §1 |
| 5 | condicionar al ancla saca el carácter extra | **PROBADO** (riguroso) | `vara_krawtchouk` §8 |
| 6 | identidad de los tres Krawtchouks | **PROBADO** + exacto en enteros (16/16) | `vara_tres_krawtchouk.py` |
| ★ colapso | `Σ_{Σn=s} Π_j K_{n_j}^{(M_j)}(m_j) = K_s^{(k)}(w)` | **PROBADO** (generatriz, 2 líneas) + 21.980/21.980 | `vara_1r_tipico` §5, `vara_kraw_colapso.py` |
| 7 | cota Beta uniforme en `n` | **PROBADO** (3 líneas) | `vara_krawtchouk` §22 |
| ★ 7′ | cota Beta **tilteada**, `C(ε,c)` explícita | **PROBADO** (escritura completa) + (B-1) | `vara_n1_tilt` §2, `vara_beta_tilt.py` |
| 8b | `N = N̂·(1+o(1))` con `N̂` producto por clases; `N_max/N_min = e^{O(1)}` | **PROBADO** dado [MW/LW] | `vara_8b_cita_2026-08-26.md` |
| n1 | firmada con `N` real = colapso tilteado + error sobre envolvente L¹ | **PROBADO** dado [MW/LW] + punta a punta `k=8..12` | `vara_n1_tilt` §1–3, `vara_n1_tilt.py` |
| n2 | ensemble completo por composición (paso 5 + n1) | **PROBADO** (composición) | `vara_n1_tilt` §4bis |
| `w` chico | regalable | **PROBADO** (previo) | `Λ_w ≤ 1`, CLAUDE.md |

**Insumos externos (los únicos dos):** McKay–Wormald 1990 (EJC 11, 565–580) y
Liebenau–Wormald (arXiv:1702.08373, Thm 1.4) — enunciados **leídos**, no de memoria
(`vara_8b_cita_2026-08-26.md` §1).

## 3. Qué NO dice T-ens, dicho primero

- **No es la vara que T2 consume.** T2 promedia sobre **celdas de un host**; T-ens es el
  ensemble. El puente típico (LLN + segundo momento) y el adversarial (dicotomía boost)
  son (1r′), y de eso lo único de investigación es el término (3) de
  `eslabon2_forma_final_2026-08-26.md`.
- La franja media alcanza para la vara (el resto es regalable), pero el rango exacto de
  `w` y el empalme con la suma binomial hay que escribirlos al ensamblar (rutina).

## 4. ⚠ Corrección de etiqueta sobre (n3), declarada

Etiqueté (n3) — el segundo momento del puente típico — como «escritura estándar género
KSW». **Al intentar escribirlo, falló la etiqueta**: el paso de decorrelación de pares
`P(ambos compatibles | comparten t vértices) ≤ γ^t·P²` para `t` chico **no es rutina** —
la cota cruda `P_t ≤ P` NO alcanza (deja `k²/(M·P)` con `P = e^{−Θ(k log k)}`), así que
hace falta la versión con vértices anclados de la enumeración con ventana (tecnología
MW/local-CLT, estándar pero trabajo real). ⟹ **(n3) se re-etiqueta: TÉCNICO-pendiente
(estándar, no trivial)**, no «escritura». La regla del repo («es escritura» se testea
escribiendo) mordió acá, y quedó registrado.

## 5. La foto de la vara completa, post-jornada

```
T-ens (ensemble, franja media, tasa ½+o(1))     PROBADO dado [MW/LW leídos]  ← §1–2
puente típico (LLN + 2º momento)                REDUCIDO; su único paso no-rutina es la
                                                decorrelación de pares (§4) — TÉCNICO
puente adversarial (dicotomía boost)            término (3): ventana ⊥ carácter — ÚNICO
                                                ítem de INVESTIGACIÓN; detector de cero
                                                parámetros validado (gnp 1,01 / twin 1,21)
evidencia de la DFT                             BigFloat k=12..32 plano (0,086–0,090);
                                                k=48 corriendo
```
