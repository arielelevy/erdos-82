# Cierre documental del objetivo «Erdős #82: halving en hosts casi-extremales (EST_σ) y teorema de equivalencia»

**Procedencia:** Claude Code (claude-opus-5-5), 13/11/2026, ola de cierre documental. **Sin matemática
nueva, sin código de investigación nuevo y sin cómputo.** Ninguna etiqueta cambió. #82 sigue abierto.
Fuente estable: `FACTORY.md` e informes A–E de esta carpeta. Continuación: `documentos/factory_2026-11-13/`.

## 1. Estado de las piezas (sin cambios de etiqueta)

| pieza | estado vigente | dónde |
|---|---|---|
| Teorema de equivalencia (M1) | redactado y probado por A; **sin gate propio**; el lema `H_r` que usa tiene gate de un agente | `CIERRE.md` §1 |
| Reducción `EST_σ ∧ Q ⟹ #82` (M2, Teoremas U y A) | autor + gate de un agente (A2); sin gate multiagente | `CIERRE.md` §1 |
| EST_σ (M3) | abierta: ni probada en una clase ni refutada | `CIERRE.md` §5 |
| EST sin cláusula de spread | enterrada como insuficiente para la cadena; queda como plan histórico en `FACTORY.md` §2 | `CIERRE.md` §2 |
| Frente E (lado positivo) | **entregado** (`E/INFORME.md`); no queda pendiente de registro | `VERIFICACION_ola1_2026-11-13.md` |
| Ronda del 13/11 (olas 4–5) | P9 cae; N1 deja de excluir los gadgets por gemelos; el resto queda o queda corregido (gates de un agente) | `CIERRE.md` §8 |

## 2. Cambios de esta ola

Todos son anotaciones o correcciones de enlaces. No se borró ni se reescribió texto histórico.

- `FACTORY.md`: **aviso «HISTÓRICO»** al principio. Dice que EST (§2) ya no es el blanco y remite a
  EST_σ. También precisa la frase sobre `Q_t` de §4bis y marca §5 (VM sin definir) como superado.
- `CIERRE.md`:
  - Enlace en la cabecera a la continuación del 13/11 y a esta nota.
  - En §1, los estados de N1, G4-S y las herramientas de E pasan a «autor + gate GB (un agente)»:
    es lo que les dio la ola 5, no una subida a multiagente.
  - En §6.1, la corrección de N1 (gadgets por gemelos con `Q` irregular).
  - En §6.4, el estado de los gates al 13/11.
  - En §2, la frase sobre `FACTORY.md` actualizada.
  - En §7, una nota: «queda encendida» no es el estado vigente de la VM.
  - **§8 nueva**, con el resumen de las olas 4–5.
- `README.md`:
  - Fila «Núcleo abierto» y párrafo de entierros con la ronda del 13/11.
  - **9 enlaces rotos corregidos** en secciones históricas, 8 rutas distintas. Los archivos se habían
    movido: `paper/ram/` (esqueleto, GATE3, validaciones), `paper/publicados/` (el `.tex` y `paper/publicados/arxiv/`),
    `divulgacion/LA_LOGICA_DE_RAM.md`, `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`, y `CLAUDE.md`
    pasó a ser `AGENTS.md`. El texto histórico se conserva; sólo cambia el destino del enlace.
- `documentos/factory_2026-11-13/{P,G,S}/INFORME.md`: aviso al principio con el resultado del gate GA
  (bloqueante P9; graves de (LOC) y de G §3; menores). El cuerpo se conserva sin cambios. En S §5 se
  agregó a la lista de archivos `S_verifica.py`, que existía y faltaba.
- `docs/factory/olas/erdos82-ab6c5cbfba82/ola-0{4,5}-*.md`: línea de estado «ejecutada; plan histórico»,
  con remisión a los informes y la corrección de N1 en la ficha de la ola 4.
- Nuevo: esta nota, y `codigo/factory_2026-11-13/verifica_docs_cierre.py`, que verifica rutas y lista
  las menciones de EST.

## 3. Mediciones

- **Markdown revisados:** 30.
  - Los 28 de `documentos/factory_2026-11-11`, `documentos/factory_2026-11-13` y `docs/factory`, todas
    las cabeceras y lo que remite al estado vigente.
  - Más `README.md` (secciones vigentes y enlaces) y los informes `review/factory/ab6c5cbfba82-ola-*.md`.
- **Markdown tocados:** 8, más esta nota.
- **Rutas citadas en los MD tocados:** 98 revisadas por el verificador antes de escribir esta nota.
  - En la primera pasada hubo 26 marcadas. 17 eran rutas abreviadas que el texto contextualiza (por
    ejemplo `P/INFORME.md` dentro de `documentos/factory_2026-11-13/`) y resuelven.
  - **9 rotas de verdad, todas en `README.md`, corregidas.**
  - Pasada final, con esta nota incluida: 115 rutas, **0 rotas**.
- **Menciones de EST sin σ** en los MD tocados:
  - `FACTORY.md`: 18 líneas, todas dentro del plan histórico y bajo el aviso nuevo.
  - `CIERRE.md`: 3 líneas, en el entierro de §2.
  - `README.md`: 1 línea, en el entierro.
  - **Ninguna la presenta como vigente.**
- **Comandos documentados contra archivos reales:** 17 de 17 archivos de código citados en los informes
  de S, G, GA y GB existen. `S_busca_b.jl` corrió sólo en la VM; su contenido es el `S_busca.jl` del repo,
  como dice S §5.
- **Listado antes/después:** 818 archivos antes en las carpetas del objetivo. Después: los mismos 818
  más los 2 nuevos de esta ola, **0 borrados** (ver §5 y la prueba del informe de la ola).

## 4. Inventario de sobrantes propios (no se borró nada)

| sobrante | qué es | propuesta |
|---|---|---|
| 72 archivos vacíos (64 del 11/11, 8 del 13/11) | `.err` y `.out` de `nohup` sin salida (A, A2, B2, D, D2, E2, G4, G, GA, GB, S), `codigo/factory_2026-11-11/D2/datos/fmin_estricto/fmin.inst`, `codigo/factory_2026-11-11/B2/logs/fr_K4_mu20.log` | conservar: son evidencia de que la corrida no emitió errores. Si se limpian, que sea con decisión de la coordinadora |
| 4 copias idénticas de `D2_lib.jl` (md5 `ca222931…`) en `D2/`, `T/`, 13/11 `S/` y `G/` | snapshots por frente, a propósito (regla: no importar código de otro frente) | conservar |
| `T_certifica.py`: 3 copias idénticas (D2, T, S) y una variante en G | la de G arranca el ascenso en `0,35·m` e imprime cada decisión (documentado en G §5) | conservar |
| `codigo/factory_2026-11-11/B2/__pycache__/` | bytecode, sin versionar (ignorado) | puede borrarse; no afecta |
| `.temp/ola4/vm.py` | ayudante de `az vm run-command` (acceso a la VM sin SSH, usado en la ola 4) | conservar en `.temp`; si se quiere, pasarlo a `codigo/` como herramienta |
| `.temp/gb_g3_local.txt` | salida local de la prueba de GB | descartable |
| `.temp/ola-doc/antes.txt` | listado «antes» de esta ola | descartable después de aceptar la ola |
| `.temp/factory-verification/*.log`, `.temp/factory-oraculo/*.py` | de Factory, no del objetivo | no tocar |
| En la VM `erdos3`: `~/factory/up*.tgz`, `/tmp/ola4_SG.tgz`, `S_busca_ctl1.jl.bak`, `S_busca_b.jl` y las copias de trabajo de `codigo/factory_2026-11-13` | restos de transferencia; los datos ya están bajados al repo | fuera de alcance (esta ola no usa la VM); limpiar en la próxima sesión con VM |

No se encontró en el repo un inventario ni una limpieza en curso que duplicar.

## 5. Sugerencias para la coordinadora (`AGENTS.md`, `MAPA.md`; no tocados)

- `AGENTS.md`, cabecera:
  - Agregar la ronda del 13/11: P9 cae; N1 no excluye los gadgets por gemelos con `Q` irregular; G
    no se separa de `G(m,½)` hasta `m = 40`.
  - Agregar que la regla SSH del NSG admite dos IPs y que existe la alternativa `run-command`.
- `AGENTS.md`, «Infraestructura»: la ruta `python3.13.exe` sigue escrita como vigente (la cabecera ya
  avisa que no existe), y la sección de `erdos`/`erdos2` es histórica.
- `MAPA.md`: reflejar `CIERRE.md` §8. Revisar si dice «el gadget no puede ser una sustitución» sin la
  salvedad de GB.
