# CLAUDE.md — Erdős #82 (operativo)

> Se lee en **cada** request: **mantenerlo corto**. Nada de narrativa de jornada acá — eso
> va a `historia/`. El detalle vive en documentos que se leen **sólo cuando hacen falta**:
>
> - **`documentos/estado_2026-08-09.md` ← EL ESTADO. Leer PRIMERO, siempre.**
>   ⚠ Regla adoptada: **ninguna nota declara el estado global**, sólo el suyo, y apunta acá.
>   (El 2026-08-09 se declararon tres estados incompatibles el mismo día.)
> - **`MAPA.md`** — mapa de decisión: logrado / vigente / cerrado / retomable.
> - **`documentos/consolidacion_RAM_2026-08-08.md`** — la cadena (RAM) completa con
>   cuantificadores. Pruebas en detalle: `sintesis_RAM_2026-08-08.md`.
> - **Línea `k`-swaps**: `kswaps_plan_2026-08-11.md` (plan y criterios prefijados) →
>   `kswaps_B1_clausura`, `kswaps_B2_A1A2`, `kswaps_julia_2026-08-11.md` (medición).
> - Paper: **enviado a arXiv el 2026-08-08** (`submit/7926821`; endorsement de McKay).
>   `paper/arxiv/`, checklist en `ENVIO_arxiv.md`.
> - Herramientas descartadas (13+2): `nota_structural_intractability_draft_v0.md`,
>   `sintesis_RAM` §7. **No reabrir.**
> - **Histórico**: `historia/` — incluye `claude_jornada_2026-08-08_09.md`, que es el
>   registro narrativo que antes vivía inline acá.
>
> Repo: https://github.com/arielelevy/erdos-82 (privado).

## El problema

**Erdős #82** (Erdős–Fajtlowicz–Staton, ~1980). `F(G) = max{|U| : G[U] regular}` (inducido),
`f(n) = min{F(G) : |V|=n}`. Probar `f(n)/log n → ∞`. Abierto desde ~1980 (~46 años).
Es **#82**, no #81.

Idioma de trabajo: español, términos técnicos en inglés cuando corresponda.

## Estado en cinco líneas — el detalle en `estado_2026-08-09.md`

- **(RAM) `f(n) ≥ (½+δ)log₂n` NO está probada.** Arquitectura completa, `δ ∈ (0,02, ~0,03)`.
  Piso heredado a batir: **0,5192** (GNNW 2024), no ½. Abiertos: **(TD)** —cancelación— y
  **(EB-Ψ)**.
- **(TD) no admite abaratamiento** (2026-08-11, tres rutas independientes: `TD_leyk` §6,
  `CVc_ataque` §6, R1). **`δ` y la cancelación son la misma moneda: el teorema *es* la
  cancelación.** Ninguna técnica la regala.
- **Línea `k`-swaps**: viva pero de **prioridad baja**. `c*_k < c_k → ∞` derivado (clausura
  acotada por disponibilidad), falsificador C2 **sin activar**; cae por el **hueco de
  `log m`** en la única rama estructural disponible a escala `ω(log m)` (`kswaps_B2_A1A2`).
- **★ El margen que nadie está usando** (`kswaps_B2_A1A2` §4). La vara es
  `Σ^{1/k} ≤ 2^{1−δ/c}` con `δ = c−½`, o sea `c = ½/log₂Σ^{1/k}`. Con lo **medido**:

  | `Σ^{1/k}` | `δ` que soporta | vs `δ* = 0,0249` | vs vara GNNW 0,0192 |
  |---|---|---|---|
  | 1,787 (**peor** host duro) | 0,097 | **3,9×** | 5,1× |
  | 1,678 (mejor host) | 0,170 | 6,8× | 8,8× |
  | 1,846 (control elevado) | 0,065 | 2,6× | 3,4× |

  **La cancelación no es la restricción activa: le sobra un factor 4–8× en `δ`.**
  El que ata no es (TD) ni la clausura: **es la conjunta (boost vs cake)**.
- Grilla: **104/108 certificados** (faltan 4, todos `m=48`).

## Reglas de trabajo

**Matemática**
- **Rigor antes que envión.** Toda idea se testea con código antes de creerla.
- Etiquetar todo: **Probado / Reducción / Abierto / Condicional**. No mezclar.
- **Dirección del solver**: un ILP con timeout entrega una cota, nunca optimalidad. Para
  **maximizar** `F` un testigo alcanza; para **minimizar** `F` hace falta infactibilidad
  certificada, y un timeout debe **descartar** el candidato.
- Verificar a mano la propiedad del conjunto que devuelve el solver, siempre.
- **Fijar el criterio de corte ANTES de medir.** Es lo que salvó la lectura de `m=64` (tres
  veces: 16 → 20 → 24, siempre era saturación de búsqueda, no decaimiento).
- **Nunca inferir `f(n)` exacto desde un `F(G)`**: un `F(G)` chico es sólo testigo de cota
  superior. Y siempre tomar el **mínimo sobre `d`**, no una muestra favorable.
- ⚠ **Antes de leer un barrido, verificar que no esté saturado por el techo del host.**
  El 2026-08-12 cuatro secciones seguidas leyeron `F` creyendo leer `k`. Regla: medir `F`
  exacto primero y correr sólo donde quede holgura (`≥ 3` vértices).
- ⚠ **Un objeto medido y uno teórico con el mismo nombre no son el mismo objeto.** Antes de
  comparar, escribir de dónde sale cada uno (`kswaps_julia` §7octies).
- Si algo se va a mandar bajo mi nombre (mail, post, paper), resumen antes.

**Cómo trabajamos**
- **Una decisión a la vez.** Si pido "atacá A, B y C en paralelo", parar y proponer una bien.
- **Nunca usar la palabra "honesto"/"honestidad"** ni variantes. **Preferí ser intrépido**:
  ideas audaces, atacar de frente, arriesgar. La precisión se muestra testeando.
- No mencionar errores ya arreglados como advertencias; arreglar y seguir.
- **Nunca correr un solver o experimento largo en una llamada interactiva.** Siempre en
  segundo plano, con logs, guardado incremental y PID verificado vivo.
- **No commitear en cada cambio.** Commit cuando yo lo pida o al cerrar algo — y
  **después de cada commit, push**.
- Al publicar: declaración explícita de uso de IA en agradecimientos (estilo Alexeev–Mixon).
- **Commitear los JSON que respaldan un paper.** El dataset de los 106 certificados se perdió
  por no estar en git ni en el blob, con el paper ya escrito y enviado.

## Infraestructura — trampas ya pagadas

- El proceso de Python acá se llama **`python3.13`**, no `python`.
- El `python3.13` del PATH de Git Bash **no tiene numpy**: usar la ruta completa
  `C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe`.
- **Julia**: `C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe`.
  `medir_kswaps.jl` no necesita paquetes. Es **139×** más rápido que Python en conteo
  exhaustivo y 700–800× en la dinámica ⟹ habilita enumeración exhaustiva donde Python
  muestreaba. No perseguir `ORTools.jl` (el wrapper y el JLL mingw están rotos).
- **`pkill` no existe** en este Git Bash: usar `Stop-Process -Id <pid> -Force` (PowerShell).
  Y si se usa `pkill -f` en la VM, **poner el patrón entre corchetes** (`certify[_]boot64`) o
  el comando se mata a sí mismo.
- **`secretos/storage.txt` tiene BOM**: `az` falla con `Failed to parse: https://\ufeff...`.
  Limpiar con `tr -d '\357\273\277\r'`.
- Para procesos que **sobrevivan** a la shell: `Invoke-CimMethod -ClassName Win32_Process
  -MethodName Create` con `cmd /c ... > log 2> err`. `nohup` no sobrevive a que suspenda.
- `rng.integers(0, 1 << C(m,2))` **crashea** en `m ≥ 12`. Usar moneda por par.
- Grafos casi-regulares son el **peor caso** del ILP de `F`.
- `F` exacto barato: preguntar **"¿existe inducido `d`-regular de tamaño ≥ k?"** (`Σx ≥ k`) en
  vez de maximizar. `exact_F_fast.py`.
- **CP-SAT (OR-Tools) es el backend más rápido, validado 10/10** (`exact_F_cpsat.py`): 2.5× en
  probar infactibilidad y 10–300× en encontrar testigos vs Gurobi. Paraleliza solo
  (`workers=`). Gurobi queda para `computeIIS`. HiGHS se queda sin RAM antes que sin tiempo.
  Chuffed le gana 1,47× en UNSAT pero pierde 3,16× en SAT.
- ⚠ **Al validar contra resultados guardados**: `refute_half` se detiene en la primera
  instancia que refuta, así que su índice no es el 0. Comparar **índice por índice**.
- **Nunca editar un script bash mientras bash lo ejecuta** (lee por offset). Matar y relanzar.
- **VM Azure `erdos2`** (80 cores) vive en **`ERDOS_WUS2`**, no en `ERDOS_GROUP`. `erdos`
  (16 cores) sí en `ERDOS_GROUP`. Chequear con
  `az vm list -d --query "[].{n:name,g:resourceGroup,estado:powerState}" -o table`.
  Clave en `secretos/erdos_key.pem`, usuario `azureuser`, setup en `~/erdos` (venv, ortools,
  gurobipy). Resultados al blob `erdosres5121/resultados` (credenciales en `secretos/`).
- **Bajar los resultados de la VM antes de apagarla**, uno por uno con `scp` (el `scp` con
  varias rutas remotas entre comillas falla).

## Estructura

```
README.md                ← documentación completa (ES); §15 = estado y plan
CLAUDE.md                ← este archivo (operativo, corto)
MAPA.md                  ← mapa de decisión vigente
documentos/              ← estado_2026-08-09 (entrada), notas técnicas
historia/                ← archivado, NO se carga en contexto
codigo/                  ← solver, pipeline, experimentos
codigo/resultados_funsearch/  ← datos (JSON + logs)
paper/arxiv/             ← paquete de envío + checklist
```
