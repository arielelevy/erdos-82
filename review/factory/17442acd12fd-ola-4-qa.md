# QA de la ola 4 («Cierre documental y orden del objetivo»), objetivo `17442acd`

25/12/2026. Claude Opus 5.6, una sola sesión, sin subagentes. Diff revisado: `ab48d62` (19 archivos; el único código son
dos líneas de `53b93a1e3d57-ola-2-enlaces.py`). Skill `code-audit`, una pasada, alcance: sólo el diff.

## Requisitos de la ficha

| Requisito | Veredicto | Con qué se comprobó |
|---|---|---|
| Documentación de uso actual al día | Cumple | #82 ya no figura como abierto en `codigo/README.md` ni sin aviso en `divulgacion/`; la cota de Dyson–McKay coincide con la de `README.es.md` |
| Lo obsoleto no se presenta como vigente | Cumple tras corregir | Faltaban dos README archivados en `historia/` |
| Enlaces y referencias | Cumple tras corregir | Verificador en 0 problemas; cuatro sha seguían muertos |
| Evidencia histórica conservada | Cumple | El diff no borra archivos; las notas viejas conservan su texto |
| Sobrantes inventariados | Cumple | El borrador `83_…md.tmp.30702.ec9182899161` y los archivos ajenos sin versionar existen como dice el informe |
| Sin etiquetas subidas | Cumple | «Gate en curso, sin resultado»: la sesión del gate figura «corriendo» en Lienzo y no hay ningún `GATE_*` en `review/2026-12-25/` |

## Hallazgos

HALLAZGO: cuatro sha marcados «anterior a la reescritura» eran identificables por contenido → corregido
HALLAZGO: `historia/readme_archivo_2026-08-21.md` y `historia/readme_archivo_2026-12-25.md` se titulan «estado vigente», sin aviso de archivo → corregido
HALLAZGO: los enlaces relativos de esos dos README y de `historia/mapa_archivo_2026-08-15.md` parten de la raíz y están rotos desde `historia/` → aceptado
HALLAZGO: el verificador podría no detectar un enlace roto en los documentos que sumó la ola → descartado
HALLAZGO: los cinco sha reemplazados por el frente podrían apuntar a otro commit → descartado
HALLAZGO: `RESUMEN_envio_2026-08-21.md` y `PLAN_unificado_2026-08-22.md` sin aviso, anotado por el frente → descartado
HALLAZGO: `ola-4-a.md` dice que cuatro sha quedaron «sin identificar», y ya no es así → aceptado

### Motivos

- **Sha identificados:**
  - `5776204` → `ba2a8a6`: es el commit que agrega «la v1 no cerró ni un intervalo» a `CLAUDE.md`; `f5bee29` lo retira.
  - `512aa16` → `7d9fa74`: agrega «experimento de mayor valor» a `CLAUDE.md`, `MAPA.md`, `README.md` y el índice; `ea6d072` lo corrige.
  - `a2381e6` → `a8fe018`: 14/08, su mensaje dice «CIRCULARIDAD: PASA». La frase entre comillas de la nota no es textual.
  - `0a2aa40` → `24190c6`: único commit anterior al gate que toca la nota gateada, `CLAUDE.md` y `MAPA.md`.
- **Prueba roja de los sha:** `git cat-file -e` sobre cada «commit `sha`» de `documentos/`, `historia/`, `codigo/`, `paper/`,
  `divulgacion/` y los documentos de entrada. Antes, 4 muertos; después, 0.
- **Enlaces de `historia/`:** son copias literales. El aviso nuevo dice desde dónde se leen; reescribir unos 80 enlaces
  cambiaría el registro. `mapa_archivo` ya tenía su aviso de archivo.
- **Verificador:** probado en una carpeta temporal con un enlace roto en `README.es.md`, `PLAN_2026-08-22.md`,
  `codigo/README.md` y `divulgacion/`, de a uno. Detectó los cuatro.
- **Cinco sha del frente:** existen, están en `HEAD` y coinciden por contenido. `ccdae7d` tiene el mensaje cortado en «MEDIDO a 2»;
  `69b33bb` tiene el `\rceil` y el `\tfrac` rotos en `main.tex`.
- **Avisos en `paper/`:** ya los puso la coordinadora en `a7cd2bb`.
- **Informe del frente:** no se edita. Este informe es la corrección.

## Orden y README

- Los informes de la ola están en `review/factory/`, sin duplicados. `review/README.md` ya los describe.
- Los README de la raíz no necesitan cambios por esta ola. No hay app de celular.
- El repo no tiene configuración de lint ni de formato. `git diff --check` de la ola: sin problemas.

## Qué no se hizo

- No se releyeron enteros `AGENTS.md`, los manuscritos ni los informes citados.
- No se corrieron pruebas agénticas ni la global, por pedido del encargo.
- El verificador no cubre `documentos/`, `paper/` ni `historia/`. En un barrido aparte, `paper/` no tiene enlaces rotos y en
  `documentos/` sólo aparecen fórmulas con forma de enlace.
- Otra sesión está editando `docs/img/` (`figuras.py`, `cercania*.svg`) y `review/2026-12-25/encargo-cercania.md`. No se tocaron.

PRUEBA: python review/factory/53b93a1e3d57-ola-2-enlaces.py .

Resultado en el árbol: `archivos=513 enlaces=241 problemas=0`, salida 0. En una copia limpia el número de archivos cambia,
porque acá hay `.md` sin versionar.

FALLA: review/factory/53b93a1e3d57-ola-2-enlaces.py | un enlace relativo roto, o a un archivo sin versionar, en los documentos de entrada, `divulgacion/`, `docs/` o `review/`

ARCHIVO: documentos/GATE3_cerrado_2026-08-22.md
ARCHIVO: documentos/GATE_iteracion_raices_2026-09-05.md
ARCHIVO: documentos/R1_C3_ya_estaba_decidido_2026-08-17.md
ARCHIVO: documentos/integracion_RAM_2026-08-15.md
ARCHIVO: historia/readme_archivo_2026-08-21.md
ARCHIVO: historia/readme_archivo_2026-12-25.md
ARCHIVO: review/factory/17442acd12fd-ola-4-qa.md

RESUMEN: la ola cumple su ficha; se identificaron los cuatro sha pendientes y se avisó que dos README de `historia/` son archivo

ESTADO: QA ola 4 listo para integrar
