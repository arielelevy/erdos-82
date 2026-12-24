# Code review: QA final del objetivo c540774b (caminos nuevos)

**Fecha:** 2026-12-23. **Revisor:** Claude Code (`claude-opus-5-6`), una sesión, sin subagentes. Skill `code-audit`.
**Alcance:** commits `874d7d1`, `672aac7`, `250c609`, `cc3304b`, `887cebf` y `3a25c7d`, más las correcciones de este QA.
El único código que agregó el objetivo es `review/2026-12-23/ramas_RV/gate_rv_controles.py`. El resto son documentos,
notas en papel y registros de corridas.

| Severidad | Cantidad | Estado |
|---|---|---|
| Crítica | 0 | |
| Alta | 0 | |
| Media | 1 | corregida |
| Baja | 3 | una corregida, dos aceptadas |

## Media: el control de cruce de V no probaba el factor 2
`gate_rv_controles.py`, bloque V1, recorría matrices de hasta 3×3, 2×4 y 4×2. En esos tamaños también vale la cota más
fuerte `r_ij + r_ji`. Si la prueba hubiera tenido mal ese factor, el control igual daba verde. Lo mostró el mutante M4, que
sobrevivió (`c540774bdffb-ola-3-qa/resultados/mutar-1.log`).

**Arreglo.** Se agregó 3×4. Con ceros en una fila y una columna, el error es 6 y `r_ij + r_ji` da 5. Ahora M4 muere y la
cota del enunciado, `2r_ij + r_ji`, sigue valiendo. **La prueba de V no cambia.**

## Bajas
1. **Corregida.** R2 imprimía `bola < q` y exigía `bola < q/2`.
2. **Aceptada.** `gate_rv_controles.py` corre todo al importarse y usa un contador global. Es un guion de una sola corrida, de
   142 líneas; partirlo no agrega control.
3. **Aceptada.** El control de enlaces no recorre `documentos/`: allí el patrón confunde un corchete seguido de paréntesis, en fórmulas, con
   enlaces (25 marcas, casi todas falsas). La nota del objetivo se controla aparte en `test_caminos.py`.

## Código nuevo
`review/factory/c540774bdffb-ola-3-qa/test_caminos.py`: tres pruebas, biblioteca estándar, menos de 1 s. Construye Δ
desde el enunciado de T, sin importar nada de la autora. Tiene control de poder: sin prohibir `v` el máximo es `n`.

## Seguridad y dependencias
Sin dependencias nuevas, secretos, red ni escritura de archivos. Las huellas SHA-256 de los registros de `erdos4` y de los
tres scripts coinciden con los archivos del repo.

## /simplify
No hizo falta otro cambio: se reutilizó el control de enlaces existente y no se agregaron abstracciones.
