# Code review: QA final del objetivo 53b93a1e3d57 (borrador de Charroin)

**Fecha:** 2026-12-23. **Revisor:** Claude Code (`claude-opus-5-6`), una sesión, sin subagentes. Skill `code-audit`.
**Alcance:** commits `5a16c89`, `c7dfee2` y `e93840b`, más las correcciones de este QA. El único código que tocó el
objetivo es `review/factory/53b93a1e3d57-ola-2-enlaces.py`. Leí además `controles.py`, `k_controles.py` y
`l_controles.py` de `review/2026-12-23/`, que son del objetivo `2f665948` y la ola 1 usa como prueba.

| Severidad | Cantidad | Estado |
|---|---|---|
| Crítica | 0 | |
| Alta | 1 | corregida |
| Media | 0 | |
| Baja | 3 | aceptadas |

## Alta: el control de enlaces daba un verde falso
`53b93a1e3d57-ola-2-enlaces.py` sólo miraba si el destino existía en disco. Con un destino sin versionar salía con 0 en
la carpeta de trabajo y con 1 en la copia del commit. Pasó en la ola 2 con `review/2026-12-12/caminos-nuevos.md`.

**Arreglo.** Compara contra `git ls-files`: si el origen está versionado, el destino también tiene que estarlo. Si git
falla, el control corta con error; no sigue sin ese dato. De paso distingue mayúsculas, que Windows no distingue.
Lo cubre `53b93a1e3d57-ola-2-qa/test_enlaces.py`; los mutantes M1, M2 y M3 mueren.

## Bajas, aceptadas
1. El control no comprueba anclas, URL externas ni rutas escritas sin enlace. La ola 2 ya lo declaró.
2. El patrón corta los destinos con espacios. Hoy no hay ninguno roto por eso y el error sería un rojo, no un verde.
3. `controles.py` tiene una rama muerta (`v if False else …`, en `cota`) y líneas densas. No cambia resultados y es
   evidencia aceptada de otro objetivo, con huella citable. No la toqué.

## Seguridad y dependencias
- Sólo biblioteca estándar. `subprocess` recibe una lista, sin shell. No hay secretos ni escritura de archivos.
- El repo es privado (`gh repo view`), así que versionar la revisión de Charroin no la publicó.

## /simplify
El script quedó en dos funciones y una entrada, sin opciones. No hizo falta otra cosa: el resto de lo que tocó el
objetivo es Markdown.
