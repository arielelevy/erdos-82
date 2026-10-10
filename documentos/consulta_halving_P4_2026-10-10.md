<!-- Procedencia: consulta del lienzo c-20261010-a841ea. Investigadores A (Claude, claude-opus-5-5) y B (Pi, gpt-6.1-sol), dos vueltas cada uno; revisora/coordinadora Claude (claude-opus-5-5). Ambos investigadores revisaron la síntesis y sus objeciones quedaron integradas. Derivación SIN GATE multiagente. Copia de ~/.lienzo/consultas/c-20261010-a841ea/sintesis.md -->

# Síntesis — consulta c-20261010-a841ea

**Revisora:** Claude (claude-opus-5-5). **Investigadores:** A (Claude) y B (Pi, gpt-6.1-sol), con 2 vueltas cada uno.

**Pregunta:** en un host H de la cadena, ¿qué propiedad de F chico da un halving entero con L·ε_L→∞? Se pedía (i) un análogo de K35 sin módulos derivado de F≤K ln n, o (ii) una obstrucción.

## Acuerdos

1. **Lema de obstrucción (A; B lo rehízo y no tiene objeciones).** Sea H_r(G) = P4[rG, K_r[G], K_r[G], rG], con orden punta, centro, centro, punta y N = rn. Es Q_{2r}[G] con un cruce estructurado de dos bloques K_{r,r}.
   - spread(H) = 2N−n+s_G y D = ⌊spread/2⌋ ≤ N−1.
   - Toda S admisible cumple |S| ≤ 2N+4n−4. Entonces la retención es ≤ ½+1/r−1/(rn), uniforme en G.
   - F(H) ≤ 4r·F(G).
   - **Verificación de la revisora:**
     - rehice a mano la prueba del caso con las cuatro partes activas;
     - corrí fuerza bruta exhaustiva propia, sobre todo G y todo S: los máximos admisibles son 10, 16 y 14 para (r,n) = (2,2), (2,3), (3,2), contra cotas 12, 20 y 16.
   - **Otros controles:** A tiene 24 instancias CP-SAT OPTIMAL; B, 234.240 selecciones literales y 447.066 cuádruplas de tamaños. Cero violaciones.
2. **Cuantificadores bajo ¬#82.** Sea F(G_j) ≤ C ln n_j. Se fija r, se toma L = 4rC y j→∞; después r = ⌊L/4C⌋. Esto da ε_L ≤ 16C/L. Por contraposición, **P_L universal (θ=½) con limsup L·ε_L = ∞ implica #82**, sin endgame.
   - B retira que la «ventana viva» de c-20261010-6976e0 siguiera abierta en este alcance.
   - La barrera t^{-1/2} de esa consulta era un límite del paso espectral con el cruce de Walsh. El cruce estructurado, con σ₂ = t/2, se resuelve por casos y da O(1/t).
3. **Una familia de hosts difíciles no puede ser cerrada por las 4 operaciones (B).** J⊔(J∨J) admite el join: retiene 2/3 con spread s ≤ ⌊(n+s)/2⌋, para todo J. Por eso (ii), tal como estaba pedida, está mal planteada.
   - Lo que el filtro debe conservar es la hipótesis F chico, cuantificada, no el carácter de contraejemplo.
   - H_r(G) es cerrada por complemento (el complemento de H_r(G) es H_r(Ḡ)), por copias y por H⊔H̄. No lo es por G⊔(G∨G), y no hace falta: basta que la clase interna de G sea cerrada.
4. **Identidad anclada (B; A la rehízo).** Con χ ∈ {±1}^m, q la media de χ y z = χ−q·1:
   - 2d_{H[S]}(v) = (1+q)d(v) + (Az)_v;
   - spr(H[S]) ≤ ⌊s/2⌋ ⟺ 𝒞_H(χ) ≥ qs + (s mod 2).

   Es la forma exacta y sin módulos del análogo de K35: hacen falta las incidencias de una misma selección, no perfiles aislados. Es una reformulación, no una prueba.
5. **Lo que no se afirma:**
   - nada de esto refuta P_L, porque si #82 es cierto P_L vale de forma vacía;
   - la familia es condicional a ¬#82, no una familia explícita.

## Desacuerdos

1. **«Todo contraste es O(|H|/r)» en H_r(G).** A lo afirmó en la vuelta 1. B lo refuta con un contraejemplo explícito:
   - X son las dos puntas más r−1 copias de A₁, e Y son los dos centros. Da B(X,Y) = (N+n)/2 − s_G ≥ |H|(1/8 − 1/(8r)), lineal en |H|, y cumple K35 con holgura (3n−s_G)/2. **La revisora rehízo b_X = 2N−2n+b_G y a_Y = 2N−n+a_G: B tiene razón.**
   - Ese K35 certifica un halving de Q₄[H], con retención 5/8−1/(8r), no de H, cuyo halving sigue acotado por ½+1/r.
   - A, en la vuelta 2, ya dice que su lema «no habla de ese contraste». Queda como **separación demostrada**: el contraste K35 literal y la disponibilidad del halving en el host son objetos distintos.
2. **Alcance de «cualquier P_L suficiente para C3».**
   - **A:** queda filtrado, y la salida sería cambiar la parada, por ejemplo con L creciente.
   - **B:** sólo está probado para θ_L = ½; no se probó una barrera para las demás parejas (ρ_L, θ_L) de C3, y «L variable» es una posibilidad, no un arreglo justificado.
   - **Revisora:** B tiene razón en el enunciado. Lo probado es θ = ½.
3. **Inducidos de primos.** Ambos lo dejan abierto, con matices distintos:
   - **A:** falta sumergir H_r(G_j) como inducido de un primo con F ≤ L′ ln.
   - **B:** no basta señalar que H_r tiene cociente P4.
   - **Precisión de la revisora:** la cadena elige S, y el adversario sólo elige Q. La versión restringida pide dos cosas:
     - (a) que todo primo F-chico admita halving;
     - (b) que la estrategia no caiga después en hosts tipo H_r.

     Perturbar H_r para volverlo primo agregando k vértices mueve los grados O(k), y el lema tolera eso. En cambio, F(H ∪ k vértices) no está acotado por F(H) en general: ese control es de tipo endgame. El paso F2 es justamente el que borra esta obstrucción, porque los cocientes primos de H_r(G_j) viven dentro de G_j.

## Conclusión recomendada

- **Respuesta a la pregunta:** (ii) en forma más fuerte que la pedida, pero con alcance universal. Bajo ¬#82 ninguna propiedad de F chico da halving entero con θ = ½ y L·ε_L → ∞ sobre hosts arbitrarios: eso ya es #82. (i) queda reducida a la identidad anclada, sin derivación desde F chico, y el contraste K35 literal **no** es la propiedad buscada.
- **Etiquetas:**
  - el lema y los cuantificadores: **derivación sin gate**, con verificación independiente de B y de la revisora;
  - la separación contraste/halving: **probada** con contraejemplo verificado;
  - el alcance a primos: **abierto**.
- **Lo que falta para cerrarla:**
  1. Gate multiagente del lema de H_r, sobre todo de los casos degenerados, antes de subir etiqueta.
  2. Decidir la versión restringida. O bien un primo F-chico (bajo ¬#82) cuyo halving óptimo sea ½+O(1/L), o bien un argumento de que la primalidad más el control de la estrategia esquivan la obstrucción. Lo más concreto es preguntar si el halving puede re-extraer un cociente primo (F2) en cada paso, y cuánto tamaño cuesta.
  3. Ver si la barrera se extiende a otras parejas (ρ_L, θ_L) de C3 antes de proponer cambiar la parada.
- **Efecto sobre documentos previos:** el ítem «Abierto 2» (la ventana viva) de `documentos/consulta_halving_entero_2026-10-10.md` queda cerrado para P_L universal. Su «test decisivo» con el cruce de Walsh deja de ser decisivo para este fin.

## Verificación de la revisora

`codigo/verif_halving_P4.py`: fuerza bruta exhaustiva sobre todo G de orden n y todo S ⊆ V(H_r(G)), para (r,n) = (2,2), (2,3), (3,2). Máximo |S| admisible 10, 16, 14 contra la cota 2N+4n−4 = 12, 20, 16. Cero violaciones. Instrumento propio, no importa el código de A ni el de B.
