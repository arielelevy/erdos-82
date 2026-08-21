# ESQUELETO — «A two-phase contraction reduction for the problem of Erdős, Fajtlowicz and Staton»

> **Estado: esqueleto post-gate (2026-08-20).** Construido SOLO con enunciados que
> sobrevivieron el gate adversarial (`GATE_paperA_2026-08-20.md`, 13 graves dispuestos) y
> el barrido de prioridad (`barrido_prioridad_2026-08-20.md`). Regla: Theorem ⟺ Probado
> acá; Medido ⟹ va como evidencia con salvedades; Esquema ⟹ NO entra como teorema.

---

## 0. La tabla de enunciados (el contrato del paper)

```
#   enunciado                                              etiqueta        fuente
T1  Reducción bifase: paso (ρ,θ) UNIFORME con p > 1        Teorema         teorema_pendiente
    + endgame f_{spread≤1}(m) ≥ c·m^γ (γ>0)                (probado)       Prop 1' corregida
    ⟹ f(n) ≳ n^{(1−1/p)γ}
T2  Techo condicional: f ≤ C√n ⟹ r ≤ 2^{−1+1/(2γ)}         Teorema         id., Corolario
    (γ=2/3 ⟹ 0,841; γ=½ ⟹ sin techo)                       (implicación)   corregido
T3  Baseline: azar da θ ≤ ρ+o(1) (exacto en suaves);       Proposición     retencion_paso
    selecciones afines EN EL GRADO se cancelan             (probado)       §1–3 corregidos
    (identidad + assortatividad medida ≈ 0)
T4  Graphons Lipschitz: el paso de banda es (w, w²(1+o(1))) Lema probado    teorema_pendiente
    — pendiente 2                                                          §3.1 (Lema 2)
T5  Tipos: F ≥ m^{1/2−o(1)} c.a.s. ⟹ #82 vale para todas   Teorema EN      id. §3.3 —
    las construcciones extremales conocidas                ESBOZO (†)      completar antes
T6  Lema SEL: selección balanceada con masa fija,          Lema (probado   paso_suave §1
    D = C₀·max(σ,1)·√log m, |X_uv| ≤ 1                     módulo B+LSV)   corregido
P7  Mecanismo borrado: en 2-átomos, borrar del denso        Proposición     seleccion_
    halvea el gap de medias con retención ¾                 (aritmética)    cuadratica §2
E8  Evidencia adversarial: r ≥ 0,70–0,75 (m=20..36,         Medido (con     retencion_paso §5
    CP-SAT certificado, criterios prefijados)               salvedades)     + JSONs
(P) El paso uniforme (r > ½)                                ABIERTO = el problema
(Q) El endgame en spread ≤ 1 (γ > 0)                        ABIERTO = #82 localizado
```

(†) T5 quedó REDUCIDO a un solo lema aislado (`T5_segundo_momento_2026-08-20.md`): el
**Lema L2.2-ventana** (enumeración McKay–Wormald con probabilidades en ventana casi
homogénea, `w√k ≤ L`, densidad en `(1/3, 2/3)`) — todo lo demás de la prueba de KSW
adapta mecánicamente (bootstrapping genérico, Rogozin per-vértice, y el costo `e^{−O(L²)}`
por vértice de `E[X]` que `R1_p1_auditoria` ya midió). **Y es el MISMO lema perturbativo
que el paper type-based anunció como trabajo en curso** — probarlo paga dos papers.
Recomendación: T5 como «Theorem modulo Lemma L2.2-window» con el lema enunciado exacto.
✅ La restricción de densidad quedó LEVANTADA (LW arXiv:1702.08373 prueban la Binomial
Approximation Conjecture para TODAS las densidades — PDF leído): T5 vale para `W` en
cualquier `[p₀, 1−p₀]`, cubre AKS y DM. — decisión final de Ariel.

**Pasada de consistencia numérica (tarea 3): HECHA el 20/08** — los 9 números del
esqueleto re-derivados desde las fórmulas y los JSON canónicos, 9/9 OK (`p(0,70)=1,9434`,
exponente `0,3236`, techos `0,8409/1/0,7071` según `γ`, `β²=0,5041`, pendiente banda
`2,119`, `c` endgame `1,442/1,410`, serie desde JSONs exacta), más los que el gate ya
había re-verificado con código propio.
**Lo que NO entra**: el paso suave no-graphon (Esquema, gate S6), la fila gnp de la banda
(no es diente), el «0,707 como techo» (retirado), γ = 2/3 como constante (va como
parámetro con su evidencia y su debilidad declarada).

## 1. Introducción

- #82 (Erdős–Fajtlowicz–Staton ~1980): `f(n)/log n → ∞`. Estado: `Ω(log n)` trivial
  (Ramsey), techo `O(n^{1/2}·log^{3/4}n)` (AKS, mejorando a Bollobás) y `C√n` (arXiv:2604.08215).
- **La contribución en una frase**: una reducción que LOCALIZA #82 en la coordenada del
  spread — el problema entero equivale a (P) un paso de contracción uniforme con
  pendiente > 1, más (Q) el problema restringido a grafos de spread ≤ 1 — junto con la
  prueba de que ninguna selección de primer orden (azar, banda por grado, tilt afín)
  alcanza (P), los mecanismos de segundo orden que sí lo alcanzan en las familias
  extremales conocidas (pendiente 2), y evidencia adversarial certificada de que la
  constante del paso está en 0,70–0,75, lejos del umbral ½.
- Por qué el spread: es la coordenada donde «bajar F cuesta» (evidencia), contra el
  RATIO de AKS — posicionamiento explícito (§6).

## 2. La reducción (T1) y el techo (T2)

Definiciones (paso (ρ,θ), pendiente, las dos fases). Prueba de T1 (media página, con la
cuantificación uniforme y el factor constante ρ^{O(1)} explícito). T2 con la fórmula
r_max(γ) y la tabla γ ∈ {2/3, 0,6, ½}. Discusión: qué pasa si γ es subpolinomial (la
cadena da c·log n — por eso (Q) es parte del enunciado).

## 3. Ningún método de primer orden alcanza (P) (T3)

Azar (cota superior, hipergeométrica + unión; exactitud en suaves); Spencer clásico
mejora el término equivocado; el tilt afín en el grado se cancela (identidad + la
medición de assortatividad en gnp/aks). Cierre: el contenido de (P) es de segundo orden
(selección cuadrática) — el puente conceptual con KSSS (mismo espacio de probabilidad).

## 4. Los mecanismos de segundo orden (T4, T5†, T6, P7)

Banda con pendiente 2 en graphons Lipschitz (T4, prueba corta); el teorema de tipos (T5:
F ≥ m^{1/2−o(1)}, cota superior C√n de la misma familia ⟹ ajustado — #82 VALE para todas
las construcciones extremales conocidas); el Lema SEL como herramienta de balanceo con
masa fija (T6); el mecanismo atómico (P7) y por qué el recocido adversarial aterriza
exactamente en su constante ¾.

## 5. Evidencia computacional (E8)

Metodología (recocido con fitness CP-SAT sólo-ÓPTIMOS, criterios prefijados, verificación
a mano de testigos); la serie 0,700/0,708/0,750/0,750/0,750; la tensión ¾ vs 2^{−1/2}
como pregunta abierta sobre r*; TODAS las salvedades (semilla única, presupuestos no
homogéneos, m chico, cotas superiores del mínimo adversarial); el endgame: la serie de
spread 1 con su estado real (caso duro certificado a m ≤ 28; √m ajusta la serie
adversarial igual de bien — γ como parámetro). Los JSON commiteados.

## 6. Related work

AKS (ratio vs spread — tabla de diferencias); KSSS/Erdős–McKay (el espacio grafo-fijo +
subconjunto aleatorio; anticoncentración como el contenido de (P)/(Q)); KSW (γ = 2/3 en
G(n,½): el endgame para el host aleatorio); Seidel two-graphs (la degeneración rank-2 —
citado, no reclamado); ES + Liu 2026 (ventana de densidad); Bollobás y arXiv:2604.08215
(techos); CGMS (Ramsey diagonal).

## 7. Problemas abiertos

(P) con su umbral y su evidencia; (Q) = #82 en spread ≤ 1 (estructura fuerte: ¿qué es un
grafo de spread 1? casi-regular exacto — el problema se concentra ahí); r* = ¾ o 2^{−1/2};
separar γ (½ vs 2/3) — el experimento que decide y su costo.

## 8. Declaraciones

Uso de IA (estilo Alexeev–Mixon, detallando el rol: derivaciones, código, gates
adversariales multi-agente); datos y código (repo + JSONs); agradecimientos.

---

## Tareas ANTES del LaTeX (en orden)

1. **Decidir T5**: completar el segundo momento inhomogéneo (el único trabajo matemático
   nuevo que el paper pide) o degradarlo a sketch citado. — decisión de Ariel.
2. **Corridas baratas: HECHAS (20/08, tarde)** — `retencion_paso` §6: multi-semilla 3×
   por tamaño (salvedad de semilla única LEVANTADA; robustez ✓), `m=32` extendido a 450
   pasos con procedencia verificable, y ★ **nuevo mínimo `0,7143 = 20/28` a `m=28`**
   (re-verificado desde JSON) ⟹ la serie mínimo-por-m es `0,700/0,708/0,714/0,750/0,750`
   y la tensión `¾` vs `2^{−1/2}` queda abierta (mejor documentada; `r* ≥ 0,71` en
   cualquier caso). El separador de `γ` (spread-1 a `m=36–40`) resultó NO local-factible
   (F exacto no certifica; y a `m ≤ 48` los exponentes no se separan ni con datos) ⟹
   **decisión tomada: `γ` va AGNÓSTICO en el paper**, como parámetro.
3. Pasada de consistencia numérica (todos los números del esqueleto desde las fuentes).
4. LaTeX → **gate adversarial final sobre el LaTeX** (regla del repo) → resumen a Ariel
   → decisión de envío.
