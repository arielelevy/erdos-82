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

Cada frente trabaja en su propio clon, escribe un solo archivo y no usa git. Las reglas comunes están en `comun.md` y
cada encargo en `encargos/`. Los encargos 01 a 04 no completan la tabla de umbrales: esa quedó parcial por decisión
del 23/12. Los gates van en Fable porque las notas las escribió Opus.

## Tope

- La VM cuesta unos 4,84 USD/h; el tope diario vigente es de 30 USD y no se amplía.
- Plazo de los frentes: 10800 s (3 h). El script no acepta más de 12600 s.
- Con instalación, login y recolección, la VM queda prendida a lo sumo 3 h 45 min: unos 18 USD.
- La VM no se desasigna sola. Conviene fijarle un apagado automático al prenderla, como segundo corte.
- Las diez sesiones consumen la cuota de Claude de la cuenta que haga el login; ese consumo no tiene tope acá.

## Pasos

1. **Ariel** prende `erdos4` (un agente no puede) y la supervisora confirma que está «VM running».
2. Desde la PC: `git bundle create <archivo> main` y copiarlo a la VM por `scp`. El bundle trae sólo archivos
   versionados. No se copia ninguna clave, token ni credencial de GitHub.
3. En la VM: `git clone -q -b main ~/erdos82.bundle ~/enjambre82/repo`. El script se usa desde ese clon, no copiado
   desde Windows, para que llegue con fin de línea LF.
4. En la VM: `bash ~/enjambre82/repo/review/factory/enjambre-vm-2026-12-23/enjambre.sh instalar`.
5. **Ariel** hace el login de Claude en la VM, a mano.
6. En la VM: `bash …/enjambre.sh arrancar ~/erdos82.bundle 10800`. Sin login no lanza nada.
7. `bash …/enjambre.sh estado` cuando haga falta; al terminar, `juntar`, y traer `~/enjambre82/resultados.tgz`.
8. Desasignar la VM. La coordinadora lee los informes, los coteja y commitea sólo lo aceptado en `review/enjambre/`.

## Qué está probado y qué no

- `prueba_enjambre.sh` corre el script en local con `tmux` y `claude` simulados: valida plazos, bundle, doble
  arranque, los diez informes, el reparto de modelos y que sólo el frente 10 tiene web. Pasa.
- **Sin verificar:** las opciones de `claude` en la versión que se instale en la VM, que `~/howe82` siga ahí con el
  proyecto Lean compilado, y el saldo del tope diario ya gastado hoy en `erdos4`.
- Los frentes 01 a 09 corren con consola y como `azureuser`: pueden leer lo que ese usuario lee, incluido el login
  de Claude. Las reglas se lo prohíben, pero no hay una barrera técnica. La VM no tiene otras claves. El frente 10,
  que lee páginas de terceros, va sin consola. Revisión del script: `review/2026-12-23/code-review-enjambre-vm.md`.
- Las sesiones no se ven en Lienzo.
