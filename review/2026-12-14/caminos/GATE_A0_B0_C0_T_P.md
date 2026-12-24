# Gate de A₀, B₀, C₀, D₀, T y P · 23/12/2026

Revisor: sesión del QA final de `c540774b` (Claude Opus 5.6). Autoras: sesiones de Astra (gpt-6.3-astra).
Es un gate de **un** agente, de otro modelo que las autoras y sin parte en la crítica. **No es ciego:** leí cada prueba
antes de rehacer sus cuentas. No resuelve #82 y no alcanza para sacar nada del repo.

**Por qué ahora.** El objetivo pedía decidir tres lemas con un gate cada uno (G1, G2 y G3). Los tres se refutaron en la
ola 0 y T y P se probaron en la ola 4, siempre sin revisión independiente.

## Dictamen

| Resultado | Fuente | Dictamen | Qué decide |
|---|---|---|---|
| **A₀ refutado** (G1) | [LLUVIA_astra](LLUVIA_astra.md) A, ataque 1 | Correcto | Con `D ≤ q` no siempre se conservan `q^δ` grupos de `b^δ` filas con cruces constantes |
| Extracción `st ≤ b/32` | ídem, ataque 2 | Correcto | Quedan `s/2` grupos de `t/2` filas; da `F = Ω_ε((log b)²)` |
| **B₀ refutado** (G2) | ídem, B, ataque 2 | Correcto (caso `σ = 1` de T) | La versión suficiente falla con `B` asimétrica y `h = Θ(n²/log n)` |
| **C₀ refutado** (G3) | ídem, C, ataques 1 y 2 | Correcto | Con `r ≤ 2^√(log p)` tramos, el mínimo de `log hom` es `Θ(√log p · log log p)`: no hay `p^δ` |
| D₀ | ídem, D | Correcto | Si todas las copias `xH` son irregulares, `d ≥ 4τ`; el umbral se alcanza |
| T, preguntas 1 y 2 | [RAMA_T](RAMA_T.md) | Correcto | `M = L` para todo σ; algún σ da `hom(G) ≤ 8 ln n` |
| P, primer lema | [RAMA_P](RAMA_P.md) | Correcto | Bajo (I) y `N ≥ 16`, `M ≥ ln b/(2048 ρ ln(e/ρ))` |

Cero hallazgos bloqueantes o graves. **Ninguno refuta ni acerca #82, Q₀ en general o TR.**

## Cuentas rehechas

**A₀.** `D = q−1`. Dos filas por grupo excluyen el cruce lleno, porque un emparejamiento no contiene un cuadrado 2×2.
Cada grupo aporta una fila que no es el representante, y evitar un par cuesta `1−1/m`. Con `s−1 ≥ 4m ln(qm)` el
exponente es `≤ −s ln(qm)`. `s = O(m²) = q^{o(1)}` corta todo δ. Invertir cruces completos no cambia discrepancias. El
testigo tiene `F ≥ q`: refuta la extracción, no un enunciado sobre `F`.

**Extracción.** `Y` y `Z` son independientes, así que `min_c P(Y≠c) ≤ P(Y≠Z) ≤ u+w`. La suma da `≤ 2qbD` errores y la
esperanza retenida es `≤ 2s²t²/b ≤ st/16`. Se pierden a lo sumo `s/8` grupos.

**T y B₀.**
- Los márgenes se anulan por cuadros y por el enlace externo. `h = L(2m²+2m)`. Con `L ≥ 3` no hay dos sentidos con signo.
- Fila más columna da `e_i ≡ k+1`. Con k impar, la condición de columna deja sólo `k = 1`. Con k par alternan los signos
  y se ocupan todos los bloques, con `a ≥ 1` de cada signo.
- `ΣP−ΣN = a` choca con `≤ 0` en un orden y con `≥ La` en el otro. Ahí entra la exclusión de `v`.
- `hom`: el exponente `1 + t(log₂ n + 1 − t/2)` es `≤ 1 − t/2` con `t ≥ 2 log₂ n + 3`. `4 log₂ n + 6 ≤ 8 ln n` desde `n = 15`.
- Cada bloque es `(m−1)`-regular de orden `2m`, así que `F ≥ 2m`.

**C₀, ataque 1.**
- Extremos: la banda j tiene a lo sumo `B²` intervalos de longitud `≤ max(1, B^{j−1})`, y en total son `≤ (1+u)B² ≤ 2^√u`
  para p grande.
- Sin vuelta modular: dentro de cada mitad las distancias son `≤ M`.
- En un nodo de tamaño `B^k` los candidatos distan más que cualquier intervalo de color. Cada exclusión cuesta
  a lo sumo un candidato por lado o por par, menos de `4t³` en total. Quedan `≤ 2(8t³)^d` puntos, con `d = O(√u)`.

**C₀, ataque 2.**
- Hay a lo sumo `R²(2S+1)` pasos malos, y `S'+1 ≤ (1+R+2R³)(S+1) ≤ 8R³(S+1)`. Entran `D = Θ(√u)` escalas en `[1, M]`.
- La mayor escala discrepante fija el color, y `a > S` separa las sumas.
- Traslado: a lo sumo `|I| < p` traslados tocan `v`. Eso da Q₀ **sólo en esa clase** de circulantes.

**D₀.** Una clase mala aporta al menos 4 defectos, dos por ciclo y dos ciclos iguales. Si `xH` no toca clases malas,
multiplicar por a actúa transitivamente. En el testigo hay entre 1 y `(l−1)/2` aristas: queda un vértice aislado y otro no.

**P.**
- `|S| ≤ N/64 + N/256`, porque `ρ ln(e/ρ) ≥ ln(eN)/N ≥ ln b/N`. Quedan `≥ N/8` candidatos y recién ahí se usa (I).
- `ln(C·27^{t−1}) ≤ (1/16 + ln 27/4) ln b < 0,89 ln b`.
- A lo sumo `r/4` bloques pierden más de `t/2` índices. Tres colores dejan `q ≥ r/4`. Los grados son `a + g(s−1) + (q−1)s`.
- El paso a un primo por hojas privadas cierra. **Sigue abierto** que un primo difícil tenga pares con (I) y ρ chico.

## Control exacto

`python review/factory/c540774bdffb-ola-3-qa/test_caminos.py`, menos de 1 s, con `(m, L) = (5,3), (6,3), (5,4)`:
- signos y pares libres al azar: márgenes, `h`, `B` binaria, `R_B` regular y los dos grados por pareja;
- máximo exacto módulo 2, exhaustivo por bloque: `L` si se prohíbe `v` y `n` si no se prohíbe.

`(5,4)` sale de la elección `L = ⌈log₂ m⌉`; la prueba sólo usa `L ≥ 3`. No controla `hom`, C₀, D₀ ni P.

## Límites
- A₁, F₀ y D₁ siguen **parciales y sin gate**. No los dictamino.
- C₁ (regulares no homogéneos en circulantes) y B₁ siguen abiertos.
- No busqué antecedentes. Sin atribución de novedad.
