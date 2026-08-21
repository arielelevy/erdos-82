# Barrido de prioridad para el paper A — un teorema CAE (Seidel), la reducción SOBREVIVE

> **Qué es esto.** El chequeo de anterioridad enunciado-por-enunciado, ANTES del esqueleto
> (la regla que la v1 del type-based pagó por no hacer). Resultado: **los Lemas 9/10 son
> teoría clásica de two-graphs (Seidel) y pierden el claim de novedad**; **la reducción por
> retención sobrevive el barrido** con posicionamiento obligatorio contra AKS
> (`Large nearly regular induced subgraphs`), cuya coordenada es el RATIO y no el spread.
>
> Etiquetas: **lectura de literatura, verificada contra los textos.**

---

## 1. ⚠⚠ Lemas 9/10: CAEN como inéditos — son two-graphs de Seidel

La teoría clásica (Seidel, años 70): *las ternas con número impar de aristas de un grafo
forman un two-graph; el two-graph es invariante de la clase de switching*. Nuestro caso
degenerado («`e(S)` de paridad constante en toda terna») es exactamente **el two-graph
trivial** = la clase de switching de `∅` o de `K_n` = **bipartito completo o dos cliques**
— la caracterización del Lema 9, textual. El Lema 10 (nivel `y`) se reduce al caso `y=3`
y vive en el mismo territorio.

**Consecuencia para el paper**: los Lemas 9/10 pasan de «teorema propio» a **hecho clásico
citado** (Seidel; ver también el survey de two-graphs). Sigue siendo nuestro: la
consecuencia `hom ≥ ⌈m/2⌉` (inmediata pero pertinente), su rol en (P-3)/duales, y la
versión ROBUSTA vía KSSS 10.1. ⚠ Y esto es EXACTAMENTE para lo que era el barrido: si el
paper hubiese salido llamándolos teoremas nuevos, un referee lo desarma en una línea.

## 2. ✅ La reducción por retención: SOBREVIVE, con posicionamiento obligatorio contra AKS

**AKS (Alon–Krivelevich–Sudakov, `Large nearly regular induced subgraphs`), enunciados
textuales extraídos del PDF:**

```
Definición: c-nearly regular  ⟺  ∆(G) ≤ c·δ(G)          ← RATIO multiplicativo, no spread
Prop 1.1    f(n,K) ≥ n^{1−b/K}  (K ≥ 2,1)
Thm 1.2     densidad ≥ p ⟹ inducido (1+ε)-nearly-regular de ≥ 0,5(ε/6)^{144/(ε²ln(1/p))}·n
Thm 1.3     f(n, 1+ε) ≥ n^{ε²/(250·ln(1/ε))}
Thm 1.4     f(n,1) ≤ O(n^{1/2}·log^{3/4}n)               ← mejora de Bollobás
y declaran: "We are unable to prove or disprove this conjecture" (f(n,1)/ln n → ∞)
```

**La diferencia, punto por punto** (esto va al related work del paper):

```
                     AKS                            la reducción por retención
coordenada           ratio ∆/δ (multiplicativo)     spread ∆−δ (aditivo) — la moneda
                                                    que gobierna F (medido en el repo)
forma                UN paso a ventana (1+ε),       ESCALERA de halvings con retención r,
                     retención constante            compuesta a regular EXACTO (bifase
                     (pero ~(ε/6)^{144/ε²})         con endgame m^{2/3})
enunciado            cotas para f(n,c)              REDUCCIÓN: r > ½ ⟺ umbral que
                                                    resuelve #82, techo r ≤ 2^{−1/4}
hacia exacto         Thm 1.3: n^{ε²/250ln(1/ε)}     f ≥ n^{(1−1/p)(2/3)} desde pendiente
                     (no compone a exacto)          p > 1; adversarial medido p ≈ 1,9–2,4
```

**Ninguna búsqueda encontró una reducción del tipo umbral/techo para #82.** Además el
techo del paper debe citar Thm 1.4 de AKS (`O(n^{1/2}log^{3/4}n)`) junto a la mejora
`C·√n` del type-based reciente.

## 3. Los demás enunciados

- **Dualidad de momentos** (`ΣT_j^p = ΣT_p^j`): identidad elemental, probable folklore en
  algún ropaje (trazas de potencias de Hadamard) — **sin claim de novedad**; se usa como
  herramienta con prueba incluida.
- **Lema SEL / paso suave**: aplicación de Banaszczyk 1998 + LSV — citar como aplicación,
  la novedad es la composición con la banda y el enunciado del paso.
- **Citas obligatorias del área**: KSSS (arXiv:2208.02874 — el pariente directo, mismo
  espacio de probabilidad), KSW (arXiv:0808.2023, `n^{2/3}` en `G(n,½)`), AKS
  (arXiv:0710.2106), Erdős–Szemerédi + Liu (arXiv:2602.03865), CGMS (mejora diagonal
  Ramsey), Bollobás (el techo previo), y los dos papers de 2026 del área
  (arXiv:2604.08215, arXiv:2604.23882).

## 4. Consecuencia para el paper A

El núcleo **sobrevive**: la reducción (inédita) + el umbral y techo + los mecanismos de
pendiente 2 con su teorema condicional + la evidencia adversarial certificada. Cambia:
Lemas 9/10 se citan (Seidel), no se enuncian como nuevos. Siguiente paso: **gate
adversarial por workflow** sobre los ocho enunciados del paper, antes de cualquier LaTeX.

## 5. Fuentes

Two-graphs: Wikipedia/Two-graph, aeb.win.tue.nl/graphs/twographs, MathWorld Seidel
switching. AKS: web.math.princeton.edu/~nalon/PDFS/regind4.pdf (arXiv:0710.2106), texto
extraído en sesión. KSSS: arXiv:2208.02874. ES explícito: arXiv:2602.03865.
