<!-- Procedencia: consulta del lienzo c-20261010-6976e0. Investigador A (Claude, claude-opus-5-5), revisora/coordinadora Claude (claude-opus-5-5). Derivación sin gate. Copia de ~/.lienzo/consultas/c-20261010-6976e0/sintesis.md -->

# Síntesis — consulta c-20261010-6976e0

**Revisora:** Claude (claude-opus-5-5), coordinadora de Teorema. **Fecha:** 2026-10-10.

**Pregunta.** ¿Vale P_L (C3_superlog_reduccion.md §3, θ=½) para el halving ENTERO con L·ε_L no acotado? Se pedía una de dos cosas:
- **(a)** una obstrucción por sustituciones Q_t[G] con retención entera óptima ≤ ½ + O(1/t), uniforme en G;
- **(b)** un argumento de que ninguna sustitución baja de ½ + c, y qué propiedad de F chico reemplaza a los módulos.

**Procedencia.** La consulta abrió con dos investigadores: A (Claude) y B, una coda que reemplazó a Codex, sin cuota. Se canceló dos veces:
- la primera por un cambio de id pid-N → UUID que el lienzo tomó como muerte;
- la segunda porque la coda se cayó, con su proceso cerrado, sin entregar.

Por pedido de Ariel se siguió sólo con A. En la vuelta 2, A criticó su propia vuelta 1 como lo haría un rival. **No hubo diversidad de opinión:** esta síntesis vale como la de un único investigador más la revisión de la coordinadora.

Respuestas originales: `~/.lienzo/consultas/c-20261010-6976e0/v1-8c9988cd.md` y `v2-8c9988cd.md` (fuera del repo).

## Respuesta

Ni (a) ni (b). Se obtiene un punto intermedio: **el filtro por sustitución de B §11 pasa al halving entero, pero a escala t^{-1/2}, no 1/t.**

### Probado (derivación de A, revisada por la coordinadora; sin gate)

**Lema de sustitución entera.** Sea Q_t con altos K_t, bajos I_t y cruce B t/2-regular, y sea σ₂ = σ₂(B). Para todo G de orden n y toda selección S admisible para el halving (spread(H[S]) ≤ ⌊s_H/2⌋) en H = Q_t[G]:

    |S|/|H| < ½ + (2+σ₂)/t.

- **Cómo se prueba:** se comparan el promedio ponderado de grados en altos y en bajos. El término cruzado se descompone como `e = Z_H Z_L/2 + w_Hᵀ B w_L` con w ⊥ 1, y Cauchy–Schwarz espectral da `|w_Hᵀ B w_L| ≤ σ₂‖w_H‖‖w_L‖`, con `‖w‖² ≤ Z(n − Z/t)`. Cuando la retención supera ½ (α+β > 1), el factor del error queda ≤ 1.
- **Revisión:** la coordinadora rehízo los pasos 2, 5, 6 y 7 y la normalización α, β por su cuenta. Coinciden.

**Cruce explícito.** Sea f(x,y) = bent(x) ⊕ y sobre 𝔽₂^{2r} × 𝔽₂, con t = 2^{2r+1} y B_{uv} = f(u+v).
- B es t/2-regular y σ₂ = √(t/2), por la cuenta de Walsh: W_f ∈ {0, ±2^{r+1}}.
- La coordinadora lo verificó numéricamente para r = 1, 2, 3 (t = 8, 32, 128): grado t/2 exacto, σ₁ = t/2, σ₂ = 2^r.

**Consecuencia.** Por K19, `F(Q_t[G]) ≤ 2tF(G)`, y eso no depende del cruce. Si #82 fuera falso con constante C, eligiendo t = Θ(L/C):

    ε_L ≤ 2(2+√(t/2))/t = O(√(C/L)).

Por contraposición, **todo P_L entero con √L·ε_L no acotado (en particular, con margen fijo) ya implica #82.**
- Esto vale para **cualquier** selector entero, no sólo para el X/Y uniforme de B §14.
- Precisión menor de la revisora: los t = 2^{2r+1} están espaciados por un factor 4. Hay que tomar t en [L/(8C), L/(2C)], no en [L/(4C), L/(2C)]; sólo cambia la constante.

**Límite del método (cota de traza).** `‖B‖_F² = t²/2` obliga a σ₂ ≥ t/(2√(t−1)) para todo cruce t/2-regular.
- Este paso espectral no puede dar ½ + O(1/t).
- Esto **no** acota la retención real: otros certificados (otros pesos duales, la restricción z ∈ [0,n], el dual por módulo de B §11) quedan sin explorar.

**5/8.** El mecanismo de B §12.4 en Q_t general da exactamente ½ + 1/(2t), pero no es óptimo para t > 4 (ver lo medido).

### Retractado dentro de la consulta

- **«7/12 = ½ + 1/(3t) es compatible con Θ(1/t)».** Es numerología: en E7 crece k (el orden de R_r), con t = 4 fijo. Lo único que sí muestra es que el óptimo depende de G (5/8 con I_n, 7/12 con R_r[G]).
- **«Ajustar la paridad de B §14.2» como fuente del cruce.** R_r tiene orden impar y grado (k+1)/2, así que no sirve. Lo reemplaza el cruce de Walsh.
- **«La vía por promedios está agotada».** Sólo está agotado ese paso de Cauchy–Schwarz.
- **El borde inferior de la ventana escrito como ω(1/L).** C3 pide limsup L·ε_L = ∞, no ε_L = ω(1/L).
- **«t·δ crece como log».** Es sobrelectura de cinco puntos, tres de ellos sin certificar.

### Medido (orientativo; MILP de A, sin artefacto en el repo)

Q_t[I_n] en el límite continuo, con un cruce circulante permutado (σ₂ ~ √(t log t), no el de Walsh):
- t = 4: óptimo 5/8, certificado en 3 cruces;
- t = 8: 9,25/16, certificado, por encima del mecanismo ½ + 1/(2t);
- t = 12 a 20: sólo cotas inferiores (FEASIBLE), con t·δ entre 0,75 y 0,81.

No separan 1/t de t^{-1/2}. En t = 20 la cota del lema es δ < 0,21 y el valor medido δ ≥ 0,041.

### Abierto

1. **(a):** si la retención entera óptima de Q_t[G] es ½ + Θ(1/t) uniforme en G. Si vale, P_L entero con L·ε_L no acotado sería tan fuerte como #82, igual que el LP de B §11.
2. ~~**La ventana viva:** P_L con limsup L·ε_L = ∞ y ε_L = O(L^{-1/2}). No es vacía, y que P_L valga en ella no está ni probado ni refutado.~~
   **Superado (consulta c-20261010-a841ea, sin gate):** para P_L universal con θ=½ la ventana está cerrada. El cruce estructurado de dos K_{r,r} (H_r(G)=P4[rG,K_r[G],K_r[G],rG]) da retención ≤ ½+1/r uniforme en G, o sea ε_L = O(C/L). Sigue abierta sólo restringida a inducidos de primos. Ver `consulta_halving_P4_2026-10-10.md`.
3. **(b) con c fijo es falso condicionado a ¬#82.** Qué propiedad de F chico reemplaza a los módulos sigue sin respuesta. La sospecha de A es un contraste K35 de orden ≫ |H|/L exhibido globalmente; ronda4/A ya muestra que la vía local no lo certifica.
4. **Observación lógica:** si #82 es cierto, P_L vale trivialmente, porque las clases F ≤ L ln m quedan vacías desde algún orden. Los filtros sólo dicen qué tasas no son más fáciles que #82; no deciden P_L.

### Test decisivo propuesto (criterio fijado antes de medir)

> **Superado para este fin (c-20261010-a841ea):** la cota O(1/t) ya se obtiene con el cruce de dos K_{r,r}; el test con el cruce de Walsh deja de decidir la ventana para P_L universal.

- **Qué medir:** el óptimo **certificado** (CP-SAT, UNSAT en el umbral) con el cruce de Walsh, en t = 8, 32, 128:
  - Q_t[I_n] en el límite continuo;
  - Q_t[G] con G tipo Paley, a n finito, porque el límite continuo sólo tiene sentido para I_n.
- **Pregunta:** ¿queda acotado t·δ, o √t·δ?
  - Si t·δ queda acotado en esos G, (a) pasa a ser candidata y falta probarla uniforme en G. Medir G particulares no puede mostrar uniformidad.
  - Si δ ~ t^{-1/2} ya en esos G, la obstrucción por sustitución con este cruce está agotada y la ventana sigue viva.

**Representación:** A contestó REPRESENTA BIEN, con esta precisión al test, ya incorporada.

**Etiquetas:** todo lo anterior es derivación de una sesión más la revisión de la coordinadora. Sin gate multiagente, sin PASS, sin cambio de etiquetas en MAPA.
