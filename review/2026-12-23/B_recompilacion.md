# B · Recompilación con el kernel de Lean

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: PROBADO en máquina, con gate de un agente (`GATE_coordinadora.md`): pasa.**
Cuantificadores: para todo `C > 0` existe `N` tal que para todo `n ≥ N` y todo grafo `G` de `n` vértices hay un
inducido regular con al menos `C·log n` vértices.

## Resultado
**La prueba compila. Depende sólo de `propext`, `Classical.choice` y `Quot.sound`.**

| Control | Resultado |
|---|---|
| Huellas de las 38 fuentes en la VM | coinciden |
| `sorry`, `native_decide`, `axiom` en las fuentes | 0 apariciones |
| Compilación | `build_rc=0`, 4:04 min, 9,97 GB máx., 391 avisos, 0 errores |
| Puente a `formal-conjectures` (`Gate.lean`) | `gate_rc=0` |
| Axiomas de `FC82.erdos_82`, `Bounty.target`, `Conjectures.Erdos.P82` | los tres estándar |
| `leanchecker`, `Part000`–`Part036` | 37 de 37 con rc 0 |
| `leanchecker`, módulo tope con su nombre | **rc 139: se cae el proceso** |
| `leanchecker`, módulo tope copiado como `Tope` (idéntico, `cmp`) | rc 0 |
| `leanchecker`, `Gate` | rc 0 |
| Control negativo: teorema falso con `debug.skipKernelTC` | rechazado, rc 1 |

**Sobre el rc 139.** Es un fallo de segmentación, no un rechazo: el registro quedó vacío. También ocurre con pila
ilimitada. El mismo archivo con otro nombre pasa. Causa probable, no confirmada: `Conjectures.Erdos.P82` es prefijo de sus 37
submódulos y la herramienta los carga juntos.

## Entorno
- VM erdos4, Lean 4.36.0 (`611c117b…`).
- Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- Otras: batteries `b4b25a38`, aesop `66ff77cf`, Qq `ff055a2f`, plausible `054b228c`, proofwidgets `2f0f3520`,
  importGraph `8370c640`, LeanSearchClient `4fb58e74`, Cli `50810f72`.
- El caché de Mathlib falló al descomprimir 2.299 archivos; Lake recompiló lo que faltaba y terminó con rc 0.
- Huellas de registros: `build.log` `702f76a6…`, `gate.log` `c88360ce…`, `replay_par.log` `20aef792…`. Quedan en
  `/home/azureuser/howe82` de erdos4; la transcripción está en `registro_vm.md`.

## Límites
- `leanchecker` confía en los `.olean` de Mathlib. No se corrió un segundo kernel (por ejemplo, nanoda).
- Compila el **port**, no el original (informe A).
