# RESUMEN DE ENVÍO — Paper A (v2, 2026-08-21) — para la decisión de Ariel

> ⛔ **NO VIGENTE (25/12): no enviar ni citar.** Describe la versión del 21/08. La hipótesis (i) de su Theorem 2.2 es
> falsa para todo `(ρ,θ) ∈ (0,1)²` (`../../review/2026-12-25/REVISION_paperA_hipotesis_i.md`) y el paper se reescribió
> alrededor de ese resultado negativo (`../../review/2026-12-25/INFORME_paperA.md`). Lo de abajo se conserva como registro.

> La regla del repo: nada sale bajo tu nombre sin resumen previo y tu decisión.
> Esto es todo lo que el paper afirma, cómo se verificó, y qué riesgos quedan.

## 1. Qué afirma el paper, exactamente

**«A two-phase contraction reduction for the problem of Erdős, Fajtlowicz and Staton»**
(10 páginas, compila limpio). Sus enunciados, con etiqueta real:

```
Theorem 2.2   reducción bifase: paso (ρ,θ) UNIFORME p>1 + endgame γ>0     PROBADO
              ⟹ f(n) ≳ n^{(1−1/p)γ}                                       (prueba de ½ pág)
Corollary 2.4 localización débil: paso uniforme + F = ω(log m) en          PROBADO
              spread ≤ 1 ⟹ LA CONJETURA — lo que legitima "reduction"     (3 líneas)
Theorem 2.5   techo condicional r ≤ 2^{−1+1/(2γ)} (0,841 si γ=2/3;        PROBADO como
              sin techo si γ=½)                                            implicación
Prop 3.2      azar: sólo θ ≤ ρ+o(1) (exacto en suaves, DEFINIDO);          PROBADO
              afín-en-grado se cancela (identidad)                         (alcance fino)
Remark 3.3    banda por rango: retiene ≤ ½ en dos-átomos (EN el umbral)    aritmética
Theorem 4.1   banda por TIPO con pendiente 2, CON hipótesis de             PROBADO
              heterogeneidad genuina en el enunciado, prueba inline        (Chernoff+Bernstein)
Lemma 4.3     SEL: selección balanceada masa fija, max(σ,1)√log m          PROBADO módulo
                                                                           Banaszczyk+LSV
Lemmas 4.5/4.6 los DOS lemas ventana (enumeración sup + punto inf)         ASUMIDOS, exactos,
              con paridad correcta y estado de LW/KSW preciso              con fuente esperada
Theorem 4.8   tipos: F ≥ m^{2/5−o(1)} módulo 4.5/4.6 ⟹ la conjetura       CONDICIONAL
              vale para TODAS las construcciones extremales conocidas      (2 supuestos)
Remark 4.9    con la 3ª extensión (Thm 5.1-ventana de KSW): ½, tight       declarado NO asumido
§5            serie adversarial certificada 0,700–0,775 (cotas             MEDIDO, criterios
              SUPERIORES del mínimo; 3 semillas en m=20..36, 2 corridas    prefijados, testigos
              en m=40,44; TODAS las limitaciones declaradas —incluido      re-verificados
              el m=40 = 31/40, un vértice ARRIBA de 3m/4, sin
              explicación—, γ agnóstico, serie spread-1 de 3 puntos
              con pendiente 0,536 reportada)
§6            related work con la DEFENSA CUANTITATIVA vs AKS Thm 1.2      cuenta verificada
              (su pendiente en spread < 4·10⁻⁴; iterado da exactamente 1)  (3,95e−4 en ε=0,665)
§8            declaración de uso de IA con el protocolo descrito           estilo Alexeev–Mixon
```

**Lo que el paper NO afirma** (y los gates confirmaron que no debe): ninguna cota inferior
sobre `r*`; nada del paso suave no-graphon (Esquema); `γ = 2/3` como hecho; los Lemas 9/10
como propios (Seidel se eliminó — es material del paper B); tightness sin la 3ª extensión.

## 2. Cómo se verificó

- **Barrido de prioridad** enunciado-por-enunciado (cazó: Lemas 9/10 = Seidel; posicionó
  contra AKS/KSW/LW/KSSS con extractos textuales de los PDFs).
- **Gate 1 (workflow, 21 agentes)** sobre los 8 enunciados fuente: 13 graves/bloqueantes,
  TODOS confirmados por escépticos, TODOS dispuestos (incluida la cuantificación vacua de
  la reducción y el techo condicional).
- **Gate 2 (workflow, 24 agentes, 6 lentes)** sobre el LaTeX: ~13 graves de consenso +
  ~24 menores + 3 graves nuevos del referee hostil — TODOS dispuestos en v1/v2, con las
  verificaciones escépticas confirmando cada uno y con compilación verificada.
- **Consistencia numérica**: 9/9 números re-derivados; tabla == JSONs byte a byte;
  testigos re-verificados con CP-SAT desde los artefactos.

## 3. Riesgos residuales (declarados en el propio paper)

1. La contribución central es una reducción + condicionales + evidencia; un referee
   exigente puede pedir que alguno de los dos lemas ventana esté probado. Mitigación: el
   corolario débil, la defensa vs AKS, y que el lema está enunciado con precisión
   quirúrgica (el hostil ya no encontró cómo romperlo).
2. `m ≤ 36` en la evidencia: concedido textualmente.
3. Los lemas ventana son «expected to follow from the methods of [LW]» — si alguien los
   prueba antes, el Theorem 4.8 se vuelve incondicional (bien); si alguien los refuta,
   cae el condicional (el resto del paper no).
4. El PDF cita arXiv:2604.08215 y 2604.23882 (los dos de 2026) — hay que verificar una
   última vez los metadatos de ambos al momento del envío.

## 4. Decisiones que quedan (tuyas)

- **Enviar o no**, y **dónde**: (a) arXiv directo; (b) primero en privado a B. D. McKay
  (el precedente del plan RAM, y hay correspondencia activa); (c) journal objetivo
  después de arXiv (género: Combinatorics, Probability and Computing / Electronic J.
  Combinatorics para un paper de reducción+programa de 10 pp).
- Si querés cambios de tono/énfasis, es el momento: el contenido está gateado, el estilo
  es tuyo.
- Los artefactos (código + JSONs) están commiteados; para el envío hay que decidir si van
  como ancillary files de arXiv (recomendado — el paper los promete).
