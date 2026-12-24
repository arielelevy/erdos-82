# Enjambre de diez Claude Code en erdos4 · Erdős #82 · 23/12/2026

Objetivo `2f665948`. Lo pidió Ariel desde el celular el 23/12 («lanzá un enjambre de 10 Claude Code en Azure») y eligió
correrlo dentro de la VM `erdos4` (decisión `783974cde1b62a1d8eabc811`). **Nada de esto corrió todavía.**

## Reparto

| # | Encargo | Modelo | Salida en `review/enjambre/` |
|---|---|---|---|
| 01 | Tasa: escalas de `CBS.tilt_window` | `claude-fable-5-2` | `01_tasa_tilt_window.md` |
| 02 | Tasa: peso exponencial de `choose_width` | `claude-fable-5-2` | `02_tasa_choose_width.md` |
| 03 | Tasa: recursión de `get_smalls` | `claude-opus-5-6` | `03_tasa_get_smalls.md` |
| 04 | Tasa: piso del método (factorial y escalas `Tiny`) | `claude-opus-5-6` | `04_tasa_piso_del_metodo.md` |
| 05 | `F(n) ≥ n^c`: barrera de la prueba de Howe | `claude-fable-5-2` | `05_potencia_barrera_del_metodo.md` |
| 06 | `F(n) ≥ n^c`: estructura bajo `F(G) < n^c` | `claude-fable-5-2` | `06_potencia_estructura_bajo_F_chico.md` |
| 07 | Potencia en `F(R − v)` con `R` transitivo | `claude-opus-5-6` | `07_potencia_regular_menos_vertice.md` |
| 08 | Gate a ciegas de 4.1, K1 y 4.3 | `claude-fable-5-2` | `08_gate_ciego_H_K_43.md` |
| 09 | Gate a ciegas de N y del borrador v3 | `claude-fable-5-2` | `09_gate_ciego_N_v3.md` |
| 10 | Antecedentes publicados (único con web, y sin consola) | `claude-opus-5-6` | `10_antecedentes.md` |
| 11 | Gate a ciegas de los enunciados formales (P82 y Q₀) | `claude-opus-5-6` | `11_gate_ciego_enunciados_lean.md` |
| 12 | Cotejo de citas externas contra las fuentes (con web, sin consola) | `claude-fable-5-2` | `12_cotejo_de_citas.md` |
| 13 | El techo: qué impide bajar de `√n` | `claude-opus-5-6` | `13_techo_bajo_raiz_de_n.md` |

Los frentes 11 a 13 se sumaron el 24/12 a pedido de la supervisora, tras la orden de Ariel de lanzar ya: son trece.
La VM (80 núcleos) aguanta muchos más; el límite real es la cuota de la cuenta de Claude y que no hay más encargos
distintos que valgan la pena. Los encargos 11 a 13 y este cambio **no están commiteados en `main`**: mientras el otro
objetivo tenga push automático, el bundle se arma desde un clon temporal que sí los lleva.

Cada frente trabaja en su propio clon, escribe un solo archivo y no usa git. Las reglas comunes están en `comun.md` y
cada encargo en `encargos/`. Los encargos 01 a 04 no completan la tabla de umbrales: esa quedó parcial por decisión
del 23/12. Los gates van en Fable porque las notas las escribió Opus.

## Tope

- La VM cuesta unos 4,84 USD/h; el tope diario vigente es de 30 USD y no se amplía.
- Plazo de los frentes: 10800 s (3 h). El script no acepta más de 12600 s.
- Con instalación, login y recolección, la VM queda prendida a lo sumo 3 h 45 min: unos 18 USD.
- El script no desasigna la VM: lo hace la coordinadora desde la PC al terminar o al llegar al plazo, y verifica
  que diga «VM deallocated». Si no se lo permiten, avisa enseguida a la supervisora.
- **Apagado automático:** `erdos4` tiene uno diario a las 03:00 UTC (00:00 de Buenos Aires), dato de la supervisora
  del 23/12. Prendida esa noche, cortaría el enjambre; la supervisora le propuso a Ariel pasarlo a las 06:30 UTC
  (03:30). La coordinadora no lo cambia. Es el corte independiente: unas 4 h 10 min y unos 20 USD.
- **El plazo se calcula al arrancar:** `juntar` y la copia de resultados tienen que terminar 15 min antes del apagado
  automático vigente. Plazo = el menor entre 10800 s y lo que falte hasta 25 min antes de ese apagado.
- **Gasto previo, medido el 24/12 02:15 UTC** en el registro de actividad de Azure: el 23/12 estuvo prendida de
  19:24 a 19:49 y de 19:53 a 20:11 UTC, unos 44 min y 3,6 USD. Dos consultas al registro no devolvieron lo mismo
  (la primera omitió el encendido de las 19:24), así que se vuelve a medir justo antes de arrancar.
- Las diez sesiones consumen la cuota de Claude de la cuenta que haga el login; ese consumo no tiene tope acá.
- **Antes de arrancar, medir el cupo de 5 horas de esa cuenta** (pedido de la supervisora, 24/12). El enjambre del
  24/12 salió con el cupo al 97 %: trabajó unos 20 minutos, siete de trece frentes se cortaron por el límite y se
  pagaron 3 h 44 min de VM. Si el cupo no alcanza, no se arranca: se espera a que renueve con la VM apagada.
- **Desvío de la autorización del objetivo:** pide frentes visibles en Lienzo y estas sesiones no se ven ahí.
  Lo cubre la decisión de Ariel de correrlo en la VM (`783974cde1b62a1d8eabc811`).

## Pasos

1. **Ariel** prende `erdos4` (un agente no puede) y la supervisora confirma que está «VM running».
2. Desde la PC: `git bundle create <archivo> main` y copiarlo a la VM por `scp`. El bundle trae sólo archivos
   versionados. No se copia ninguna clave, token ni credencial de GitHub.
3. En la VM: `git clone -q -b main ~/erdos82.bundle ~/enjambre82/repo`. El script se usa desde ese clon, no copiado
   desde Windows, para que llegue con fin de línea LF.
4. En la VM, la coordinadora: `bash ~/enjambre82/repo/review/factory/enjambre-vm-2026-12-23/enjambre.sh instalar`.
5. **Ariel** hace el login de Claude en la VM, a mano.
6. En la VM: `bash …/enjambre.sh arrancar ~/erdos82.bundle <plazo>`, con el plazo calculado como dice «Tope».
   Sin login no lanza nada.
7. `bash …/enjambre.sh estado` cuando haga falta. `juntar` sirve a mitad de la corrida: se corre cada tanto y se trae
   `~/enjambre82/resultados.tgz`, así un corte no pierde los informes ya escritos. Al terminar, `juntar` otra vez.
8. Desasignar la VM y verificar «VM deallocated». La coordinadora lee los informes, los coteja y commitea sólo lo
   aceptado en `review/enjambre/`.

## Qué está probado y qué no

- `prueba_enjambre.sh` corre el script en local con `tmux` y `claude` simulados: valida plazos, bundle, doble
  arranque, los diez informes, el reparto de modelos, que sólo el frente 10 tiene web y que `juntar` trae lo que
  haya a mitad de la corrida. Pasa.
- **Sin verificar:** las opciones de `claude` en la versión que se instale en la VM y que `~/howe82` siga ahí con el
  proyecto Lean compilado.
- Los frentes 01 a 09 corren con consola y como `azureuser`: pueden leer lo que ese usuario lee, incluido el login
  de Claude. Las reglas se lo prohíben, pero no hay una barrera técnica. La VM no tiene otras claves. El frente 10,
  que lee páginas de terceros, va sin consola. Revisión del script: `review/2026-12-23/code-review-enjambre-vm.md`.
- Las sesiones no se ven en Lienzo.

## Pasada de cierre (24/12)

`cierre_vm.sh` se corre desde la PC con la VM ya prendida y sin modelo: compila en la VM el Lean de los frentes 02 y
03 (`review/enjambre/_gate_lean/`), trae los registros, la carpeta `_lean` del frente 03 y los informes de MAPO, y
desasigna la VM también si algo falla. No toca la sesión de Claude guardada en la VM.
`prueba_cierre_vm.sh` lo corre con `az`, `ssh` y `scp` simulados y pasa: desasigna en los cuatro casos, sale con 3
si la VM está apagada y con 9 si no logra desasignarla. **Sin verificar contra la VM real:** la ruta de los `.olean`
de `~/howe82` y sus paquetes, y cuánto tarda la compilación (tope de 15 minutos por archivo).
