# Revisión de código · script del enjambre en erdos4

**Proyecto:** Teorema · **Fecha:** 23/12/2026 · **Alcance:** revisión de cambios, dos archivos
(`review/factory/enjambre-vm-2026-12-23/enjambre.sh` y `prueba_enjambre.sh`).
**Quién:** la coordinadora (`claude-fable-5-2`), que también escribió el script. No es una revisión independiente.

| Severidad | Cantidad | Estado |
|---|---|---|
| Crítica | 0 | |
| Alta | 1 | corregida |
| Media | 2 | corregidas |
| Baja | 3 | aceptadas, anotadas |

## Alta
1. **El frente con web tenía consola.** El frente 10 lee páginas de terceros y corría con `Bash` en una máquina donde
   está el login de Claude: un texto ajeno podía pedirle que ejecutara comandos. **Corregido:** va con `WebSearch` y
   `WebFetch`, sin `Bash`. La prueba lo comprueba.

## Media
2. **`git status … || true` escondía la falla.** Un archivo de estado vacío se leía como «clon limpio».
   **Corregido:** si falla, el archivo dice `ERROR`.
3. **Faltaba probar que sin login no se lanza nada.** **Corregido:** la prueba exige salida 3 y ningún clon creado.

## Baja, aceptadas
4. Los frentes 01 a 09 tienen consola y pueden leer lo que lee `azureuser`. Es inherente a correr Claude Code dentro
   de la VM; queda dicho en `LEEME.md`. No leen contenido de terceros: sólo el repo.
5. `npm install -g @anthropic-ai/claude-code` no fija versión. Hay que mirar `claude --version` y las opciones antes
   de arrancar.
6. El script no puede desasignar la VM. El corte de gasto del lado de la VM es sólo el plazo; el resto se hace desde
   la PC.

## Métricas
Función más larga: `arrancar`, 32 líneas. Anidamiento máximo: 2. Sin código muerto ni duplicación relevante.

## Pruebas
`bash review/factory/enjambre-vm-2026-12-23/prueba_enjambre.sh`: pasa, con `tmux` y `claude` simulados.
No cubre `instalar`, `parar`, el corte por `timeout` ni nada en la VM real.
El recorrido de cinco roles de pruebas agénticas no se hizo: es un script operativo de una sola corrida.
