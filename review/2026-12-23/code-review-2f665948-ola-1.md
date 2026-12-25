# Code review: ola 1 del objetivo 2f665948 (prueba de Howe y colaboración)

**Fecha:** 2026-12-23. **Revisor:** Claude Code (`claude-fable-5-2`), una sesión, una pasada, sin subagentes. Skill `code-audit`.
**Alcance:** el código del commit `6166e2e`: `controles.py`, `k_controles.py`, `l_controles.py`, `Gate.lean` y `Q0.lean`,
todos en `review/2026-12-23/`. El resto del diff es Markdown y una lista de huellas.

| Severidad | Cantidad | Estado |
|---|---|---|
| Crítica | 0 | |
| Alta | 0 | |
| Media | 0 | tres hipótesis contrastadas y descartadas |
| Baja | 4 | una corregida, tres aceptadas |

## Baja, corregida
**Rama muerta en `controles.py`** (función `cota`, l. 106): `ed=lambda u,v:v if False else random.choice((vm,vM))`.
Quité `v if False else`. La salida del script es idéntica antes y después (sha256 de stdout `a81af637…c85911`, rc 0).
No lleva prueba roja: no cambia comportamiento.

## Hipótesis contrastadas y descartadas
1. **Newton sin chequeo de convergencia en `k_controles.py`** (`inclinar`, 60 vueltas y sigue). Instrumenté una copia
   fuera del repo: 16 de 16 llamadas convergen, en 5 vueltas como máximo, con residuo máximo `4,9e-14`. Si no
   convergiera, el cociente exacta/fórmula se aleja de 1 y el control da FALLA: no es una falla silenciosa.
2. **El criterio de `k_controles.py` es débil** (sólo compara los extremos y exige `|r − 1| < 0,1`). Por magnitudes
   atrapa lo que declara su `FALLA:`: un factor 2 da `|r − 1| ≥ 0,5`, y con `Ξ` entre `−0,57` y `−0,75` un signo
   errado mueve el cociente por `e^{1,1}` o más. Sin mutante; eso va en el QA final.
3. **`l_controles.py` no lee el Lean**, así que no puede ver una constante mal transcripta. Las cotejé a mano con la
   copia local del port (`.temp/A/p82`, 38 de 38 huellas iguales a `fuentes_sha256.txt`): `choose_sparse`
   (`Part009.lean:1142–1148`), `choose_width` (`Part009.lean:1793–1803`) y `far_constants` (`Part012.lean:912–924`).
   `d`, `α`, `T`, `y`, `η`, `β` y `σ` coinciden con el script.

## Bajas, aceptadas
1. El control 2 de `l_controles.py` (`T = 1,6e8 A/δ`) es una identidad aritmética de la propia transcripción. Sólo
   comprueba `2·20000·4000 = 1,6e8`.
2. `Gate.lean` y `Q0.lean` terminan en `#print axioms`: una dependencia de `sorryAx` no rompe la compilación, hay que
   leer la salida. `registro_vm.md` la transcribe y `GATE_coordinadora.md` la reprodujo.
3. `controles.py` tiene líneas densas y dos envoltorios triviales (`grafos`, `inc`). No cambian resultados.

## Seguridad y dependencias
Sólo biblioteca estándar. Sin `subprocess`, red, secretos ni escritura de archivos. Semillas fijas (82 y 8243).

## Sin hacer
No recompilé el Lean: no hay Lean en esta PC y la VM está desasignada. No corrí mutantes ni linter: el repo no tiene
configuración de lint ni de formato, y `pyflakes` no está instalado. `py_compile` de los tres scripts: rc 0.
