# Objetivo `17442acd`, ola 4, encargo A · cierre documental

25/12/2026. Frente A (Claude Sonnet 5.6), sin subagentes. Sin VM, sin cómputo pesado, sin escrituras git.

## Qué se cambió

- **#82 como abierto:** `codigo/README.md` y los dos textos de `divulgacion/` lo daban por abierto. Ahora remiten al estado actual.
- **Paper A:** en `AGENTS.md`, «LISTO, esperando envío» y la decisión del 21/08 quedan marcados como superados. `PLAN_2026-08-22.md` también.
- **Gate de los manuscritos:** figura «en curso, sin resultado» en `AGENTS.md`, `MAPA.md` y `review/README.md`. Ninguna etiqueta sube.
- **Estructura:** la lista de `AGENTS.md` incluye `paper/v3/`, `README.es.md` y `docs/img/`.
- **Enlaces:** tres rutas mal escritas en `LA_LOGICA_DE_RAM.md` y una referencia «g-5 (ii)», pegada entre corchetes y paréntesis, que se veía como enlace (informe 75).
- **Verificador de enlaces:** ahora lee también `README.es.md`, el plan, `codigo/README.md` y `divulgacion/`.

## Hash citados

- **Identificados por mensaje, fecha o diff, y cambiados:** `17f3794`→`1c350e2`, `3d67ce8`→`0b23161`, `55b28f8`→`c22818d`, `96a6725`→`ccdae7d`, `bfacd63`→`69b33bb`.
- **Sin identificar, marcados «sha anterior a la reescritura del 25/12»:** `0a2aa40`, `512aa16`, `5776204`, `a2381e6`.
- **Ajenos o no son commits, sin tocar:** `7849104`, `db5beb6` (Charroin), `7d1a8c9` (`formal-conjectures`), `ab4b7a9` (PR externo), `7951719` (envío de arXiv), `ababbbb` (patrón de bits).
- `.git/filter-repo/commit-map` no contiene ninguno de los quince.
- En `review/factory/` no se reescribió evidencia. La nota única está en `review/README.md`.

## Inventario de sobrantes (no se borró nada)

- `review/enjambre/83_ruta_absorbentes_por_casi_gemelos.md.tmp.30702.ec9182899161`: borrador versionado del informe 83. Tiene 7 líneas que no están en el final, por eso se conserva.
- Sin versionar y ajenos, sin tocar: `docs/cerebro-dory-plan.md`, `review/2026-12-12/encargo-*.md`, `review/2026-12-14/dory-encargo-C.md`, `review/2026-12-14/dory/`.
- Propio: el script de edición en `.temp/a/`, ya borrado.

## Para la coordinadora

- **Otra sesión editó durante este encargo** `README.md`, `README.es.md`, `docs/img/figuras.py`, `caminos*.svg` y creó `rutas*.svg`. No los toqué ni los declaro.
- En `paper/`, fuera de alcance: `paper/retencion/RESUMEN_envio_2026-08-21.md` sigue presentando el paper A anterior como listo para enviar.
- En `paper/`: `PLAN_unificado_2026-08-22.md` no dice que la hipótesis (i) es falsa.

## Qué no hice o no verifiqué

- No releí enteros `AGENTS.md`, los informes ni los manuscritos; busqué por tema.
- No corrí los cinco roles de pruebas ni el skill `code-audit`: el único código son dos líneas de la lista del verificador, que miré a mano.
- El verificador sólo mira enlaces Markdown relativos; no mira anclas, `<img src>` ni rutas escritas entre backticks.
- Dory: `ent_621fa188095adb37` (no achicar el README) se respetó; las otras entradas del encargo no aplican.

## Ideas

- Poner un aviso de «no vigente» en `RESUMEN_envio` cuando termine el gate de los manuscritos.
- `AGENTS.md` pide ser corto y tiene casi 1.000 líneas: pasar el registro de agosto a `historia/` sería un encargo aparte.

PRUEBA: python review/factory/53b93a1e3d57-ola-2-enlaces.py .
archivos=511 enlaces=241 problemas=0; salida 0
FALLA: review/factory/53b93a1e3d57-ola-2-enlaces.py | un enlace relativo roto o a un archivo sin versionar en los documentos de entrada, divulgacion, docs o review
ARCHIVO: AGENTS.md
ARCHIVO: MAPA.md
ARCHIVO: PLAN_2026-08-22.md
ARCHIVO: codigo/README.md
ARCHIVO: divulgacion/LA_LOGICA_DE_RAM.md
ARCHIVO: divulgacion/explicacion_en_prosa.md
ARCHIVO: documentos/GATE2_pendientes_2026-08-22.md
ARCHIVO: documentos/GATE3_cerrado_2026-08-22.md
ARCHIVO: documentos/GATE_iteracion_raices_2026-09-05.md
ARCHIVO: documentos/GATE_paperB_2026-08-21.md
ARCHIVO: documentos/R1_C3_ya_estaba_decidido_2026-08-17.md
ARCHIVO: documentos/integracion_RAM_2026-08-15.md
ARCHIVO: documentos/plan_iteraciones_2026-08-07.md
ARCHIVO: historia/claude_archivo_2026-08-21.md
ARCHIVO: review/README.md
ARCHIVO: review/enjambre/75_ruta_dicotomia_grados_distintos.md
ARCHIVO: review/factory/53b93a1e3d57-ola-2-enlaces.py
ARCHIVO: review/factory/17442acd12fd-ola-4-a.md
RESUMEN: documentos de entrada y secundarios al día con la prueba ajena de #82 y el paper A reescrito, hash y enlaces corregidos, sobrantes inventariados sin borrar nada
LOGRO: 1 | python review/factory/53b93a1e3d57-ola-2-enlaces.py .

ESTADO: cierre documental listo para integrar
