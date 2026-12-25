# Encargo · revisar la corrección del paper A y del unificado · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Lo pidió la supervisora. Revisa un frente Claude Fable 5.2, el modelo que hizo el gate; la
corrección es de Opus 5.6. **No es un gate nuevo del paper:** se revisa el diff contra el gate.

- **Gate:** `review/2026-12-25/GATE_paperA.md` (hallazgos H1 a H11; la salida elegida está en §6).
- **Diff:** `git show e124bae -- paper/retencion/main.tex paper/unificado/main.tex`.
- **Leé al final, para no anclarte:** `review/2026-12-25/INFORME_correccion_paperA.md`.

## Qué decidir

1. **H1 a H11, uno por uno y en los dos manuscritos:** resuelto, resuelto en parte o no. Si el arreglo introduce un error nuevo, cuál.
2. **La cita del Teorema 1.4 de la v3** (`thm:quoted`): ¿el enunciado es el de `paper/v3/main.tex` (`thm:main`), con todas sus hipótesis? ¿Cubre
   los núcleos del Teor. 4.1, como dice el texto? ¿Están dichos los límites y la prioridad de Charroin, sin afirmar de más?
3. **¿Queda algo que dependa de lo que se sacó?** Resumen, introducción, tabla de estado, discusión y problemas abiertos.
4. **Los enunciados que cambiaron:** Prop. 3.2(a), Remark 3.4 y Teor. 4.1. Rehacé las cuentas cortas.
5. **H11:** el autor dice que el gate se equivoca y que borrar un vértice sólo aumenta el spread en a lo sumo 1. Decidilo.
6. **Las tres frases del unificado sobre `G_1`** que pasaron de afirmadas a esperadas: ¿es correcto? ¿Algún enunciado las usaba?
7. **Dos puntos sin aplicar.** Proponé qué hacer: que el Teor. 4.1 diga `L > 0`; y la remark del unificado con la medición sobre «AKS-kernel hosts at
   `m = 1024`», sin respaldo encontrado (buscá en `codigo/` y en `paper/unificado/ancillary/`).

## Salida

`review/2026-12-25/REVISION_correccion_paperA.md`: veredicto arriba, una fila por hallazgo y por manuscrito, los puntos 2 a 7 y qué no
verificaste. Con `ESTADO:` al final.

## Reglas

- **No toques ningún `.tex`** ni otro archivo que no sea tu informe. Los arreglos se proponen.
- Sin git de escritura, subagentes, VM ni cómputo pesado (cuentas de segundos, sí). La PC tiene poca RAM libre: no compiles ni abras programas.
- El repo es público: sin correos, IPs ni ids.
- Al terminar, avisá por mensaje a `teorema-coordinadora-2` con el veredicto y la línea `ESTADO`. `entregar_informe` no sirve: no hay id en Factory.
