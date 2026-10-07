# Equipo 2026-10-07 — 5 CLIs coordinados (coordinador: Claude Code / Opus, sesión principal)

Erdős #82. Repo `D:\Apps\Teorema`. Antes de empezar leé `AGENTS.md` (reglas, etiquetas,
trampas de infraestructura), y lo que tu rama necesite de `MAPA.md`, `PARA_EL_QUE_SIGA.md`,
`documentos/F_dens_dilucion_2026-09-05.md`, `documentos/ensamblaje_biseccion_2026-09-06.md`.

Estado de partida (decisión de Ariel 05/09): **RAM congelada**; pensar #82 con la hipótesis
fuerte `F(G) ≤ K log n` (F chico). F-DENS ∀K ≡ #82 (dilución G ⊔ Ḡ). Ensamblaje por
interfaces regulares: costo Θ(s log s), no cubre todos los regulares; disponibilidad bajo
F chico: Abierta. Ninguna ruta heredada de Ramsey puede resolver #82 (hom ≤ 2log₂n).

## Equipo

| id | CLI / modelo | rama |
|----|--------------|------|
| C1 | Codex gpt-6.1-sol | Ensamblaje bajo F chico (continúa el turno de Codex del 06/09) |
| C2 | Codex gpt-6.1-sol | Auditoría de RENOVACIÓN: qué entierros/pasos reviven bajo F chico |
| C3 | Codex gpt-6.1-sol | Paper A bajo F chico: (P) paso uniforme r>½ y (Q) endgame spread ≤ 1 |
| O1 | Claude Opus 5.5   | Literatura 2023–2026 + rutas fuera de Ramsey (cruce modular M_q, etc.) |
| O2 | Claude Opus 5.5   | Extremales computacionales: grafos con F mínimo, estructura, test de lemas |

## Coordinación — PIZARRA

`documentos/equipo_2026-10-07/PIZARRA.md` es **append-only** y compartida.
- **Leela al empezar y antes de cada paso grande** (cada ~20–30 min de trabajo).
- Escribí entradas cortas con cabecera `## [ID] AAAA-MM-DD HH:MM — título` y una de estas
  etiquetas: `HALLAZGO` (con etiqueta Probado/Reducción/Abierto/Condicional/Medido),
  `ENTIERRO` (algo que muere, con certificado), `PIDO a <ID>` (pregunta o test que otro
  puede hacer mejor), `RESPUESTA a <ID>`, `RECLAMO` (tomo esta sub-pregunta, nadie más la toma).
- Si otro pide algo que tu rama puede contestar barato, contestalo. Si una entrada ajena
  refuta o mejora lo tuyo, decilo en la pizarra y ajustá.
- Para agregar, usá append (p. ej. `>>` con heredoc, o leer y reescribir agregando al final
  sin tocar lo de otros). Nunca borres entradas ajenas.

## Reglas

- Tu nota técnica: `documentos/equipo_2026-10-07/<ID>_<tema>.md`, con cabecera de procedencia
  (autor, modelo, **sin gate**). Código en `codigo/equipo_2026-10-07/<ID>_*.{jl,py}`.
- **NO editar** `AGENTS.md`, `MAPA.md`, `PLAN_*`, `PARA_EL_QUE_SIGA.md`, ni notas de otros.
  **NO commitear ni pushear**: el coordinador consolida y commitea.
- Cómputo local: máquina de 16 cores compartida por 5 agentes ⟹ **≤ 3 hilos por agente**,
  corridas de ≤ 15 min, salida incremental con flush, logs en `codigo/equipo_2026-10-07/`.
  Python con numpy/ortools: `C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe`
  (con `PYTHONIOENCODING=utf-8`). Julia: `C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe` (sin paquetes).
- Rigor: fijar el criterio de corte ANTES de medir; verificar que el objeto medido sea el
  del enunciado; trampa del m chico; un detector cota-inferior no es detector de restricción.
  «Es elemental / está en la literatura» se testea escribiéndolo o leyéndolo.
- Intrépido: buscá lo inédito, atacá de frente. Nunca uses «honesto/honestidad».
- Idioma: español; términos técnicos en inglés cuando corresponda.
- Al terminar: entrada final `## [ID] ... — CIERRE` en la pizarra con 5–10 líneas:
  qué quedó (con etiqueta), qué murió, y el próximo paso concreto que recomendás.
  Presupuesto: trabajá a fondo pero cerrá en ~2–3 horas de reloj como máximo.

## Regla agregada el 2026-10-07 (después del taskkill de O2)
- **Nunca matar procesos por nombre de imagen** (`taskkill /IM julia.exe`, `Stop-Process -Name`):
  la máquina es compartida y mata las corridas de los otros frentes. Sólo por PID propio, guardado
  al lanzar.
