# Enjambre de erdos4 · dónde está cada dato

25/12/2026. Coordinadora. Índice de todo lo que produjo el enjambre del 24 y 25/12 y de dónde quedó guardado.

## En el repo (commiteado)

| Qué | Dónde | Cuánto |
|---|---|---|
| Informes de los frentes | `review/enjambre/NN_*.md` | 169 informes (01 a 169) |
| Lean de los recortes y de los gates, con su registro de compilación | `review/enjambre/_gate*/` (incluye `_gate_lean/`) | 29 carpetas |
| Registros de cada frente: salida, error, estado y fin | `review/enjambre/_logs/` | 676 archivos |
| Estado que declara cada autor, 20 a 169 | `ESTADOS_20_a_169.md` | 150 filas |
| Lectura completa de la coordinadora, 20 a 169 | `LECTURA_coordinadora.md` | 150 filas |
| Revisión de la coordinadora, 01 a 19 | `REVISION_coordinadora.md` | |
| Etiquetas aceptadas y abiertos | `LEEME.md` (24/12), `TANDAS_3_A_8.md` (25/12) | |
| Qué vale y dónde se aplicó | `APLICADO.md` | |
| Tabla de umbrales de la ola 2 | `M_umbrales.md` | |
| Scripts con los que se lanzó | `review/factory/enjambre-vm-2026-12-23/` | |

Comprobado el 25/12 contra el último paquete traído de la VM (`resultados_0308.tgz`, 1.076 archivos): están en el repo
todos los informes y los 676 registros. Diez informes difieren del paquete sólo porque acá llevan la línea de etiqueta
aceptada que agregó la coordinadora (03, 04, 05, 06, 07, 14, 15, 17, 19 y `LEEME.md`). Lo único del paquete que no se
commiteó son 32 archivos de trabajo de `_gate38/_tmp/` (3,8 MB de generadores y salidas intermedias).

Búsqueda de credenciales en `review/enjambre/` antes de commitear (claves de API, tokens de GitHub, claves privadas,
cabeceras `Bearer`, cadenas de conexión): cero coincidencias. Tampoco hay correos ni direcciones IP reales.

## Fuera del repo, en la PC

Carpeta `C:/Users/ArielLevy/respaldo-erdos4-2026-12-25/`. No se commitea: las transcripciones pueden traer datos
sensibles.

| Archivo | Tamaño | sha256 | Qué trae |
|---|---|---|---|
| `resultados_0301.tgz` | 3,6 MB | `01c874ca…3187870` | informes y registros a las 03:01 UTC |
| `resultados_0303.tgz` | 3,6 MB | `a8da2c87…abf97d` | igual contenido que el anterior |
| `resultados_0308.tgz` | 3,7 MB | `ebde42b5…737f2f` | el último: 440 archivos de informes y 676 registros |
| `traido-0406utc/transcripciones_teorema.tgz` | 90 MB | `f99b094f…1e6af2` | sesiones `.jsonl` de los 169 frentes |
| `traido-0406utc/frentes_teorema.tgz` | 138 MB | `18956316…24dfa5` | lo que cada frente creó o cambió en su clon (16.128 archivos, lista en `frentes_lista.txt`) |
| `traido-0406utc/gate_teorema.tgz` | 2,4 MB | `fd0bc649…3f478b` | `gate_enjambre`, `obj1311` y los textos del gate del 23/12 |

Los sha256 completos están en `traido-0406utc/sha256.txt`; se calcularon en la VM y se comprobaron en la PC. Los tres
`resultados_*.tgz` tienen copia idéntica (mismo sha256) en `.temp/enjambre-copia-2026-12-25/` del repo, sin rastrear.
En esa misma carpeta de `C:` hay paquetes de otro proyecto (MAPO), que no son de este repo.

## Sólo en la VM

`erdos4` quedó desasignada el 25/12 a las 04:09 UTC. Si se pierde, se pierde esto, que se puede rehacer:

- los clones completos de cada frente (14 GB) y el clon de la prueba con sus binarios de Lean (`~/howe82`);
- el proyecto de compilación del gate del 23/12 (12 GB) y `lean_t5.tgz` (171 MB).

Para rehacerlos alcanza con el repositorio público de la prueba, en el commit que cita
`review/2026-12-23/A_procedencia.md`, y los archivos Lean de `_gate*/`.

## Cuánto costó

24/12: unos USD 30,7 de VM. 25/12: unos USD 2,3 (tope de USD 30 por día). Los consumos de tokens por frente están en los
registros `*.salida` de `_logs/`.
