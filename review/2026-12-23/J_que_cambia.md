# J · Qué cambia en la v2, en los mapas y en B₂, E₁ y (P)

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PARCIAL.** `MAPA.md` y `AGENTS.md` quedan al día; los
cambios al paper son una propuesta, no se tocó el manuscrito ni arXiv.

> **Después de este informe (23/12):** 4.1 y 4.3 pasaron el gate de un agente (falta el multiagente), la propuesta está
> escrita en `v3_propuesta.tex` y las ramas R y V se retomaron y cerraron (`ramas_RV/GATE_RV.md`).

## Paper arXiv:2608.08169 (v2)
| Lugar | Hoy | Propuesta |
|---|---|---|
| Resumen e introducción | #82 como problema abierto | «Hay una prueba formal en Lean de Howe, Huffman, Kohlmeyer y Kruer de `F(n)/log n → ∞`; es cualitativa» |
| Obs. 4.2 (l. 513–524) | «No such theorem is in the literature… central open ingredient» | Sacar: a esta escala la cota inferior sale de BH + Jensen (informe H) |
| Hip. 4.1 | Hipótesis | Proposición, si pasa el gate |
| Hip. 4.3 y Obs. 4.4 | Hipótesis | Proposición, si pasa el gate (informe I) |
| Teor. 1.4 | Condicional a 4.1 y 4.3 | Sin hipótesis, sólo si pasan los dos gates |
| Observación de la l. 598 («second open ingredient») | Abierto | Revisar junto con lo anterior |
| Conj. 1.3 y techo `O(√n)` | | No cambian |

La prueba nueva no reemplaza al paper: éste trata exponentes `n^{1/2−ε}` en un modelo aleatorio; aquélla, todos los
grafos, con una mejora sin tasa sobre `log n`.

Antes de citarla conviene una v3 única con H, I y esta novedad. La decisión es de Ariel.

## B₂, E₁ y (P)
Los tres siguen siendo ciertos, con el mismo gate de un agente. Cambia su uso.

- **E₁** (`F(G[W]) ≥ c ln b·ln r`) y **(P)** (`F(G) ≥ c ln(n/p)·min{ln(n/p), ln(n²/h)}`) son **cuantitativos**. En su
  régimen dan hasta `(log n)²`, más que lo que da la prueba nueva. Conservan valor.
- **B₂ débil simétrico:** vale la forma con `M` y `ρ`. El corolario «`F(R_B−v) ≤ K ln n ⇒ h = Ω(n²)`» queda **vacuo**
  para `K` fijo y `n` grande: su hipótesis ya no se cumple nunca.
- Lo mismo les pasa a todos los corolarios del tipo «si `F(G) ≤ K log n`, entonces…» con `K` fijo. Sólo sirven con
  `K = K(n) → ∞`.
- Los enunciados que el repo probó **equivalentes** a #82 pasan a ser verdaderos. Los que sólo lo **implicaban** no se
  deciden.
- Las refutaciones (lema CL, (DIC) en `s = 2` y las demás) no cambian.

## Ramas R y V
Siguen estacionadas: la prueba compiló, así que no se dio la condición para reactivarlas.

## Hacia dónde queda matemática
1. Tasa explícita en #82 (informe E).
2. Potencia de `n`: `F(n) ≥ n^c`, abierta.
3. Quitar las hipótesis del Teor. 1.4 (informes H e I) y después el paso a `Ω(√n)`.
