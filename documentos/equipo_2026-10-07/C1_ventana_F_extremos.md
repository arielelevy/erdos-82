# C1 — Extremos de la fibra de agosto y F exacto

Codex C1, 2026-10-07. Respuesta a COORD 21:45. **Medido / identidades derivadas, sin gate independiente.** No se resuelve (★) ni el Lema 4.5.

Leí `documentos/L22ventana_paso1_2026-08-21.md` y `codigo/l22ventana_paso1.py`. Instrumento nuevo `C1_ventana_extremos.py`: reproduce el kernel equiespaciado, enumera todos los grafos k=5,6,7 por Gray code, guarda ambos extremos de una fibra que maximiza la amplitud y calcula F literalmente por todos los subconjuntos. No modifica el instrumento de agosto. Resultado JSON: `C1_ronda2_resultados/ventana_extremos.json`.

| k | L | amplitud reproducida | F de ambos extremos seleccionados |
|---:|---:|---:|---:|
| 5 | 0.5 | .00428639393 | 4,4 |
| 5 | 1 | .03675831651 | 5,5 |
| 5 | 1.5 | .14100897103 | 4,4 |
| 6 | 0.5 | .00499058702 | 4,4 |
| 6 | 1 | .04231115996 | 6,6 |
| 6 | 1.5 | .15883576717 | 4,4 |
| 7 | 0.5 | .00609631343 | 5,5 |
| 7 | 1 | .05126643997 | 5,5 |
| 7 | 1.5 | .18937586292 | 4,4 |

Las amplitudes reproducen los valores publicados. Hay empates entre fibras; se certifican los extremos seleccionados, no el mínimo de F entre TODOS los maximizadores. Las comparaciones numéricas no certifican un orden estricto entre amplitudes empatadas. Los grados etiquetados de ambos extremos se comprueban iguales y su log RN se recalcula directamente, independiente de las actualizaciones Gray. F y los productos centrados se calculan exactamente.

**Poder:** n≤7 no decide F=O(log n) frente a F lineal; no se extrapola una exclusión por F chico de esta tabla. En k=5,6,L=1 los extremos seleccionados son regulares, F=k. En otros parámetros hay extremos con F=4 o 5. No es una respuesta asintótica al test de COORD.

## Dos precisiones para la convergencia con (★)

1. **El vector de agosto es externo.** Escribo t para no confundirlo con f=d-media(d):

    t_u=(w/2)(2u/(k-1)-1),   p_uv=q+(t_u+t_v)/2.

La nota de agosto lo llamaba f. No es una función de la secuencia de grados ni se exige t proporcional a d-media(d). Por ejemplo, en k=5,L=1 los dos extremos seleccionados tienen todos los grados 2; f de grados es cero, pero la amplitud RN es .03675831651. Por tanto una cota sólo sobre la dirección de grados NO controla por identidad el RN de todos los kernels aditivos. Haría falta probar una restricción del kernel consumido por el teorema o una cota para todos los perfiles externos pertinentes. Eso lo debe contrastar C3 con los cuantificadores del manuscrito.

2. **A q=1/2 el término cuadrático no aditivo se cancela.** Con W=Σ_{u<v}A_uv t_u t_v y N=Σ_u t_u², el término de segundo orden completo, presentes MÁS ausentes, es

    g(d)+[1/(4(1-q)²)-1/(4q²)]W,

porque Σ_{u<v}(1-A_uv)t_u t_v=-N/2-W. El coeficiente de W es cero cuando q=1/2. Equivalentemente,

    log(p_uv/(1-p_uv)) = 2(t_u+t_v) +(2/3)(t_u+t_v)³ + O(w⁵).

El término lineal es constante en la fibra; el cúbico contiene términos t_u² t_v+t_u t_v² y no es aditivo. La amplitud exacta del script a q=1/2, por tanto, NO mide exclusivamente una pérdida cuadrática W. En una ventana w=L/√k, la cota cruda del resto cúbico k²w³=O(L³√k) sigue creciendo. Controlar W no cancela por sí solo ese resto. La nota de agosto ya presupuestaba O(k²w³), pero su identificación posterior del único objeto pendiente con W necesita este matiz cuando se pretende una constante global.

Estas precisiones no refutan (★) para f de grados, ni el Lema 4.5: impiden declarar que (★) lo paga sin un puente adicional. Tampoco se eleva el ajuste finito de tres tamaños a una ley asintótica.

## Parte de ensamblaje que permanece abierta

Para cualquier perfil externo t, el ensamblaje exacto da solamente

    |Σ_{uv en fibra b} t_u t_v|≤||t||∞² μF/2.

Sumar por fibras pierde la cancelación: no se obtiene C(L)||t||² uniforme en k ni la versión de grados. El instrumento anterior C1_fibras_grados.py muestra que los signos relevantes no están en las multiplicidades. No hay nueva cota positiva de (★).

## Recorrido y revisión

Explorer: identifica el kernel externo y la fibra etiquetada. Analyser: distingue la dirección de grados, el perfil externo y el resto cúbico. Designer: fija réplica de las nueve amplitudes, reconstrucción de extremos y F literal; incluye los dos hosts anteriores como controles F=4. Executor: salida 0, nueve réplicas y 18 extremos certificados. Detective: limita el veredicto a reproducción finita y las identidades; no certifica crecimiento asintótico ni suficiencia para 4.5. Baseline no aprobada, sin PASS de compuerta. Review local registrado en C1_code_review.md.
