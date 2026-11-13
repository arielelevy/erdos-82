# Ola 4 (cierre documental y orden del objetivo)

Claude Code (claude-opus-5-5), 13/11/2026. Sin matemática nueva, sin código de investigación ni cómputo, sin VM y
sin escrituras de git. No toqué `AGENTS.md` ni `MAPA.md`. Ninguna etiqueta cambió; #82 sigue abierto.
El detalle está en `documentos/factory_2026-11-11/CIERRE_documental_2026-11-13.md`.

## Lo hecho

- **EST pasa a EST_σ en la documentación:**
  - `FACTORY.md` lleva un aviso «HISTÓRICO»: EST (§2) ya no es el blanco y remite a EST_σ. El plan
    original queda intacto.
  - `CIERRE.md` §2 actualiza la frase que decía que FACTORY seguía sin tocar.
  - Ningún MD tocado presenta EST sin σ como vigente.
- **Historia frente a estado vigente:** las fichas de las olas 4 y 5 (`docs/factory/...`) llevan la
  marca «ejecutada; plan histórico». El §7 de CIERRE aclara que «la VM queda encendida» no es el
  estado actual.
- **Estado de los gates reflejado sin subir etiquetas:**
  - `CIERRE.md` §1 registra el gate de un agente de GB sobre N1, G4-S y las herramientas de E.
  - §6.1 corrige N1 (los gadgets por gemelos con cociente irregular siguen siendo candidatos).
  - §6.4 dice qué sigue sin gate.
  - §8 (nueva) resume las olas del 13/11.
  - Los informes P, G y S llevan un aviso con el veredicto de GA (P9 cae; graves de (LOC) y de G §3);
    el cuerpo de cada informe no cambió.
- **El frente E está entregado.** No queda pendiente de registro.
- **README:**
  - El núcleo abierto y los entierros, puestos al 13/11.
  - **9 enlaces rotos corregidos** en sus secciones históricas: los archivos se habían movido a
    `paper/ram/`, `paper/publicados/`, `divulgacion/`, `historia/`, y `CLAUDE.md` pasó a ser `AGENTS.md`.
- **Inventario de sobrantes** en el MD de cierre, §4: 72 archivos vacíos de `nohup`, copias deliberadas de
  `D2_lib.jl` y `T_certifica.py`, `__pycache__` sin versionar, temporales en `.temp/` y restos de
  transferencia en la VM. **No se borró nada.** No había una limpieza previa en curso.

## Pruebas

PRUEBA: C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe codigo/factory_2026-11-13/verifica_docs_cierre.py

- Verifica enlaces y rutas entre backticks de los 9 Markdown tocados, y lista las menciones de EST sin σ.
- Resultado local: **115 rutas, 0 rotas**, código de salida 0. En la primera pasada eran 26; 17 resultaron
  abreviaturas que resuelven por contexto y 9 eran rotas reales del README, ya corregidas.
- Las menciones de EST sin σ quedan sólo en el plan histórico bajo aviso y en los entierros.

Comprobaciones a mano, sin línea PRUEBA porque dependen de un temporal:
- **Listado antes/después** (`find` sobre `documentos/factory_2026-11-1{1,3}`, `codigo/factory_2026-11-1{1,3}`,
  `docs/factory`, `review/factory`): 818 archivos antes y 820 después. 0 borrados; 2 nuevos, la nota de
  cierre y el verificador.
- **Archivos de código citados** en los informes de S, G, GA y GB: 17 de 17 existen.
- **Diff del README:** sólo las líneas previstas.

DOCUMENTO: documentos/factory_2026-11-11/CIERRE_documental_2026-11-13.md

ARCHIVO: documentos/factory_2026-11-11/CIERRE_documental_2026-11-13.md
ARCHIVO: codigo/factory_2026-11-13/verifica_docs_cierre.py
ARCHIVO: documentos/factory_2026-11-11/CIERRE.md
ARCHIVO: documentos/factory_2026-11-11/FACTORY.md
ARCHIVO: README.md
ARCHIVO: documentos/factory_2026-11-13/P/INFORME.md
ARCHIVO: documentos/factory_2026-11-13/G/INFORME.md
ARCHIVO: documentos/factory_2026-11-13/S/INFORME.md
ARCHIVO: docs/factory/olas/erdos82-ab6c5cbfba82/ola-04-tc2-endgame-prueba-contra-gadget.md
ARCHIVO: docs/factory/olas/erdos82-ab6c5cbfba82/ola-05-gate-cruzado.md

## Pendiente (fuera de alcance)

- `AGENTS.md` y `MAPA.md` (los actualiza la coordinadora). Sugerencias en el §5 del MD de cierre:
  - agregar la ronda del 13/11 (P9, N1 y el resultado de G);
  - la ruta `python3.13.exe` sigue escrita como vigente en «Infraestructura»;
  - el acceso a la VM (dos IPs en el NSG y la alternativa `run-command`).
- Limpiar los restos de transferencia en la VM `erdos3` cuando haya sesión con VM.
- Opcional: decidir si se borran los 72 vacíos y `B2/__pycache__/`. Se conservan por defecto.
- Gate multiagente de M1 y M2, y EST_σ (M3): siguen abiertos con el estado que les dieron las olas previas.
  El objetivo no se marca completado.

RESUMEN: Dejé la documentación del objetivo coherente con lo construido. EST quedó marcada como plan histórico con remisión a EST_σ, CIERRE y README llegan al 13/11, P, G y S muestran el veredicto de su revisión, y arreglé 9 enlaces rotos del README. Los sobrantes quedaron inventariados y no se borró ningún archivo.

ESTADO: cierre documental del objetivo listo para integrar
