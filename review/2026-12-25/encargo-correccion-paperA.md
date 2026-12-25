# Encargo · corregir el paper A y el unificado según el gate · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Lo pidió la supervisora, que eligió la opción A de la coordinadora. **No es un sí de Ariel a
este caso:** es un borrador local y reversible. Revisa el diff Fable 5.2, que hizo el gate; después, la coordinadora.

**Leé primero:** `review/2026-12-25/GATE_paperA.md` entero (§3, los hallazgos; §6, la salida elegida). Después
`paper/retencion/main.tex` y, del unificado, el resumen, la introducción, la tabla de estado y las secciones que repiten §2 a §4.

## 1. La sección 4.3 (H1, H2, H3)

En los dos manuscritos:

- Sacá los lemas supuestos `lem:window` y `lem:windowlower`, la remark `rem:lwstatus`, el teorema `thm:types` con su esquema y
  la remark `rem:tight`. Revisá qué definiciones quedan sin uso (`d^*`, `p_k`).
- Poné en su lugar un enunciado **citado, no propio de este texto**: el Teorema 1.4 del manuscrito v3 (`paper/v3/main.tex`, `thm:main`): para
  `W` simétrica y Lipschitz con valores en `[p_0, 1−p_0]` y constante mínima `L > 0`, `F(G) ≥ c√m` con probabilidad
  `≥ 1 − e^{−c'm^{1/4}}`, con `c, c' > 0` que dependen sólo de `p_0` y `L`, para `m` grande.
- **Antes de escribirlo, comprobá que cubre el modelo del Teor. 4.1:** misma ley de los tipos, misma clase de núcleos, `L > 0` a
  partir de la heterogeneidad, y si la constante de Lipschitz se mide igual. **Si no lo cubre exactamente, pará y avisá a la coordinadora.**
- El texto tiene que decir, junto a la cita y no sólo en la bibliografía: que esa versión **no está publicada**; que sus pruebas nuevas
  las escribió y revisó una IA, con **revisiones de un solo agente** cada una y sin lectura humana; que la constante no está calculada; y que
  **François Charroin anunció antes** una cota de orden `√n` en un borrador. Usá la forma en que lo dice la v3 (su apartado «Priority»).
- **Esa cota no sale del paso de banda.** Hoy el resumen y la introducción dicen «as a consequence». Corregilo: el paso de banda (Teor. 4.1)
  queda como resultado propio sobre la contracción del spread, y la cota de `F` viene de otro argumento.
- Fuera de todo el texto: `m^{2/5−o(1)}`, `m^{2/3−o(1)}`, «modulo two enumeration lemmas» y lo que dependa de eso (resumen, introducción,
  tabla de estado, discusión, preguntas abiertas, trabajos relacionados, bibliografía sin uso).
- La remark que sigue al Teor. 4.1 dice que el conteo de KSW se aplica a núcleos con grado constante: no hay prueba. Sacalo o dejalo en lo
  que la cita cubre.

## 2. Los menores H4 a H11

Son ocho. Aplicá el arreglo que propone el gate en los dos manuscritos, donde el pasaje exista:

- H5 y H6: podés copiar cómo lo resolvió el unificado si ya lo hizo.
- H7: tres arreglos de redacción en el Teor. 4.1 y su prueba. **No cambies lo que el teorema afirma más allá de lo que el gate pide**; si hace
  falta, decilo en el informe.
- H8: es una nota sobre qué no se cotejó. El núcleo de AKS ya se cotejó hoy (`arXiv:0710.2106`, p. 8 del PDF, en `.temp/aks-0710/`). No hay
  que cambiar texto salvo que encuentres una diferencia.
- H10: para la referencia de McKay, no agregues datos de revista de memoria. Sólo si los comprobás.

## 3. Lo que no se toca

- Los enunciados y las pruebas de `thm:explicit`, `lem:degseq`, `thm:nostep`, `cor:retention` y `lem:sel`. Tienen que quedar idénticos a
  `HEAD`, salvo H11 (una frase sobre la uniformidad de la constante de McKay, en la prueba del lema).
- `paper/v3/`, `README.md`, `README.es.md` y `LICENSES.md`: los lleva otro frente o ya están cerrados.
- `AGENTS.md`, `MAPA.md` y `GATE_paperA.md`: los actualiza la coordinadora.

## 4. Al cerrar

1. Compilá los dos con el comando de `paper/v3/LEEME.md`, cambiando `-w` por `/paper/retencion` y `/paper/unificado`. 0 errores, sin
   referencias ni citas rotas. Si aparecen archivos auxiliares nuevos, no los dejes.
2. Extraé el texto de los dos PDF: 0 `??`, 0 `frac`/`ceil`/`tfrac` sueltos. Leé ahí cada pasaje cambiado.
3. Buscá en los dos `.tex`: `2/5`, `2/3`, `window`, `modulo`, `lem:window`, `thm:types`, `rem:tight`. Que no quede nada que dependa de lo que sacaste.
4. En `paper/README.md`, corregí las dos filas (paper A y unificado): la §4.3 está corregida y falta la revisión de ese cambio.
5. `review/2026-12-25/INFORME_correccion_paperA.md`: una fila por hallazgo (H1 a H11) y por manuscrito, con qué cambió; el cotejo del modelo;
   los bloques que quedaron idénticos; y lo no aplicado, con el motivo.

## Reglas

- El `.tex` se edita sólo con Edit o Write, **nunca por bash, sed ni python**. Lo mínimo; lo que veas de paso va al informe.
- Sin `git add`, `commit`, `checkout`, `stash`, `pull` ni `push`. Sin subagentes, VM ni cómputo pesado. El repo es público: sin correos, IPs ni ids.
- Al terminar, avisá por mensaje a `teorema-coordinadora-2` con un resumen y la línea `ESTADO: listo para revisar`. `entregar_informe` no sirve: el
  encargo no tiene id en Factory.
