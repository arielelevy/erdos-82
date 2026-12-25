# Informe · hallazgos menores del gate de la v3 · 25/12/2026

Autor: un frente Claude Sonnet 5.6, sin subagentes, sin VM. Encargo: `encargo-menores-v3.md`. Fuente:
`GATE_manuscrito_v3.md` §3. **Diff revisado por otro agente** (la coordinadora, Opus 5.6): pasa. Ver al final.

Archivos: `paper/v3/main.tex`, `paper/v3/main.pdf`, `paper/v3/LEEME.md` y este informe.

**Resumen:** aplicados H1, H2, H3, H4, H5 y H9. H7 coincide con la fuente y no cambia nada. H6 y H8 no se aplican.

| # | Aplicado | Texto anterior | Texto nuevo | Motivo | Cómo se comprobó |
|---|---|---|---|---|---|
| H1 | sí | Resumen: «crossover `min(n^{2/3}, √(n/L))`». Ítem 4: ídem, «(Section 5)» | Resumen: «`√(n/h)` … for the linear family `W=(x+y)/2` with types uniform on `[½−h, ½+h]`». Ítem 4: «`√(n/h)` for the linear family of Section 5» | la predicción está formulada y medida para esa familia; `h` queda definido ahí mismo | leído en el PDF. La fórmula de la Sección 5 no se tocó |
| H2 | sí | «with every witness verified by hand and an infeasible verdict counting as proof» | certificado = testigo de tamaño al menos `F` chequeado fuera del solver (cota inferior) e `infeasible` en `F+1` para todo grado (cota superior), sin certificado independiente | no hubo chequeo a mano de una persona | `exact_F_cpsat.py`: `_verificar` compara los grados inducidos y `at_least` exige `len(S) ≥ k`; `transicion_heterogeneidad.py` usa esa rutina; el JSON guarda el grafo y `F`, no el testigo. No se volvió a correr `verificar_108.py` |
| H3 | sí | «those windows are narrower than `ωy^{-1/2}`, so Proposition 4.1 covers them» | «…; a narrower window is contained in a window of width `ωy^{-1/2}` inside `[0,1]`, so…» | el paso faltaba | ventana `[β', β'+w']`: se toma `β = min(β', 1−w)`, con `w<1`. La contiene, y entonces `S ⊂ B`. La Prop. 4.1 vale para todo `S ⊆ B` de tamaño `y` y `μ̄_S` no depende de la ventana |
| H4 | sí | Resumen: «the optimal constant obtainable». Tras la Conj. 1.3: «is optimal for it» | «the infimum of the constants obtainable», en los dos | con `T` fijo sale una constante mayor que `√(2e)` | DM v3 (`codigo/equipo_2026-10-07/O1_lit/DM_2604.08215v3.txt`), prueba del Teor. 1.1, ec. (3.5): `(2(1+η)en/(k² tanh T))^k`, o sea `F ≤ (√(2e/tanh T)+o(1))√n`. No escribí que ningún modelo lo alcanza: nada probado lo descarta. La conjetura y su título no cambiaron |
| H5 | sí | Ítem 3: «the conditional first moment (Proposition 4.5)» | Ítem 3: «an illustrative conditional first moment (…), not used in the proof of the theorem». Antes de §4.2: «Proposition 4.5 is illustrative: the proof of Theorem 1.4 does not use it.» | la prueba no la usa | `prop:first` aparece en la lista de resultados, en su enunciado, en la Remark de la constante (heurística) y en la declaración de IA. Ni en la prueba del Teor. 1.4 ni en el apéndice. `\eqref{eq:c}` son las constantes, no la proposición |
| H6 | no | — | — | el encargo lo excluye | — |
| H7 | no hace falta | «`W(x,y)=p(x)p(y)` con `p(x)=1/4+x/2`» | sin cambios | coincide | arXiv:0710.2106, PDF p. 8, §3.1, prueba del Teor. 1.4: `p_i = 1/4 + i/(2n)` y arista con probabilidad `p_i p_j`. El PDF quedó en `.temp/aks-0710/` |
| H8 | no | — | — | el encargo lo excluye | — |
| H9 | sí | `(1−2α)^{-(k−1)}` | `(1−2α)^{-k}` | hay `k` tipos | la raíz `k`-ésima de `(1−2α)^{-k}` es `1/(1−2α)`, el factor que ya está en la fórmula mostrada; `2eC/(1−2α)` no cambia |

## Comprobaciones

- Compilado con el comando de `paper/v3/LEEME.md`: código 0. Sólo un aviso `Underfull \hbox` (línea 1512). 22 páginas.
- Texto del PDF: 0 `??`, 0 `[?]`, 0 `frac`. Las 2 apariciones de `ceil` son «ceiling» y texto superpuesto de la
  extracción; el PDF anterior tiene las mismas 2.
- Los 22 bloques `theorem`, `proposition`, `lemma`, `conjecture`, `definition`, `corollary` y `hypothesis` son idénticos
  a los de `HEAD`.
- Leí los pasajes cambiados en el texto extraído del PDF. No miré las páginas como imagen.

## Visto de paso, sin tocar

- La Sección 5 sigue diciendo que `L` se lee como la menor constante de Lipschitz, hablando de la frase de la v1. El gate
  nota que eso no vuelve invariante a `L` (H1).

## Revisión del diff (coordinadora, Opus 5.6, 25/12)

**Pasa.** Es la revisión de un agente, y sólo del diff contra el gate: no repite el gate.

- Con un script propio, 51 bloques idénticos a los de `HEAD`: los enunciados, las 17 pruebas y las ecuaciones numeradas.
- H2: `at_least` (`exact_F_cpsat.py`) comprueba cada testigo fuera del solver, y `certified_F` sólo certifica si ningún grado
  queda indeciso en `F+1`. La frase nueva dice eso y no más. No se volvieron a correr las 108 instancias.
- H9: el factor cambia en una potencia de `(1−2α)`; la raíz `k`-ésima mostrada es la misma.
- Leí los pasajes cambiados en el texto extraído del PDF nuevo: 22 páginas, sin `??` ni escapes rotos.

ESTADO: revisado
