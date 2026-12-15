# Gate G y auditoría de C en erdos4 · 14/12/2026

La corrió la coordinadora de Teorema (sesión 2ea66f36), a pedido de Ariel desde el celular («dale»).

**Máquina.** VM `erdos4`: Ubuntu 24.04, Python 3.12.3, 80 núcleos. La corrida terminó el 15/12 a las 00:47 UTC.

**Scripts.** Se copiaron del repo a la VM y las huellas SHA-256 coinciden en los dos lados.

| Script | SHA-256 |
|---|---|
| `G/gate_g.py` | `90b3b41f…dfe56e3` |
| `C/construct.py` | `93930fcd…a54982` |
| `C/audit.py` | `beafdeb9…a28a` |

**Resultados.**
- `gate_g.py` sin `--pesado` (`liviano.log`): 36 OK, `FALLAS: 0`, `exit=0`.
- `gate_g.py --pesado` (`pesado.log`): 38 OK, `FALLAS: 0`, `exit=0`. Agrega `q_circ(17) = 8` y `q_circ(19) = 8`.
- `C/construct.py` y `C/audit.py` (`host26.json`, `audit.log`): `exit=0`.
  - El grafo tiene orden 26, 156 aristas y todos los grados iguales a 12.
  - `extension_pairs` está vacío.
  - Hay 31 caracteres constantes no triviales y todos los `Q` tienen tamaño par.
  - `W5` y `W6` no tienen pares balanceados.

Las huellas de los registros están en `huellas.txt`.

**Alcance.**
- G es el instrumento propio del gate: lo escribió el frente G, no las autoras de las olas.
- C usa el constructor y el auditor del autor. Es una reproducción, no un gate independiente de C.
- La corrida no prueba el Teorema A, los mínimos generales `q(13)` y `q(14)` ni los circulantes 23, 29 y 31.
- El QA y el censo de B (`reverificar_qa`) quedan pendientes: dependen de trazas que están en `erdos3`.
- Con esto se levanta el PENDIENTE-VM de `gate_g.py`, pero no el de B.
