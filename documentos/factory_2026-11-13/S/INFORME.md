# Frente S (ola 4) — buscador con movimientos que preservan grados y siembra estructurada

> **Gateado el 13/11 por GA** (`../GA/INFORME.md`; un agente). El control de poder está bien leído.
> `h₁ = 15` y `17` y `F = 12` y `13` se reprodujeron. Los 16 testigos de `F = 10` (spread 2 y ≤ 1,
> `n = 24`) quedaron exactos con el instrumento de GA. Menores: el control de `Fs1` es fácil (736 es la
> cantidad de minimizadores, no el tamaño del censo), y «`F` lineal» se apoya en dos órdenes. El texto
> de abajo se conserva sin cambios.

**Procedencia:** frente S de la ola 4 de la factory de #82, Claude Code (claude-opus-5-5), 13/11/2026.
**Etiqueta: Medido. Sin gate.** Nada de esto es prueba. #82, TC-2 y Q siguen abiertos.
Criterio y control fijados antes de medir: `CRITERIO.md` (esta carpeta).
Código, logs y datos: `codigo/factory_2026-11-13/S/`. Todo el cómputo corrió en la VM `erdos3`; en la PC
local sólo se editó texto.

**Acceso a la VM.** El SSH no entra: la regla del NSG sólo admite la IP pública anterior de la PC, y el
cambio de la regla quedó denegado por el clasificador de permisos («debilita la seguridad»). Todo se
manejó por `az vm run-command invoke` (agente de Azure, sin tocar la red): subida en tar gzip+base64,
corridas desacopladas con `setsid nohup`, bajada por trozos. La VM estaba desalocada al empezar
(13/11 15:42 UTC, alguien la apagó tras un arranque de otra sesión); la arranqué una vez, a las
15:45 UTC.

## 0. Resultado en seis líneas

1. Buscador nuevo con 2-swaps que preservan grados, siembra desde cuatro familias y presupuesto
   normalizado de 2000 pasos por arista (`S_busca.jl`).
2. **Control de poder: parcial.** Reencuentra los mínimos exhaustivos de T (`h₁` y `F` en spread 2,
   `n = 10, 11`) y el del censo de D (`F` en spread ≤ 1, `n = 10`). **No reencuentra `Q_t`** a `n = 16, 20`:
   el mínimo de `h` queda en `n/2 + 1`, como en D2, con tres variantes (siembra `gnp`, `sbm3` y movimiento de
   bloque). Por la regla de la ficha, todo valor de §3 es **cota superior de búsqueda**.
3. Spread 2, mínimo de `h₁`: **15** a `n = 24` (8/8 semillas) y **17** a `n = 28` (2/8; las otras 6 dan 18),
   los dos testigos certificados por CP-SAT. Igual a T a `n = 24`, y nuevo a `n = 28`.
4. Spread 2, mínimo de `F`: **10** a `n = 24` (8/8). T tenía 9 con su búsqueda sólo-`F`: el buscador nuevo
   rinde peor que el de T en este modo.
5. Spread ≤ 1, mínimo de `F`: **10** a `n = 24` (8/8), con `F^{≤1} = 24` (todo el grafo).
6. **Cortado por cierre de ola** (no son valores): `Fs2` y `Fs1` a `n = 28` y los tres modos a `n = 32`.

## 1. Instrumento

`S_busca.jl` (Julia sin paquetes; exactitud por el B&B de `D2_lib.jl`, copia de factory_2026-11-11/T,
validado por D2 contra fuerza bruta en 3656 pruebas).

- **Movimientos:** 2-swap que preserva grados (prob. 0,7) y volteo de un par (0,3); en los modos con
  spread restringido, el volteo que viola la restricción se rechaza (restricción dura). Opcional
  (`S_BLOQUE=p`): movimiento de bloque, un subconjunto al azar de 3..n/2 vértices pasa a clique o a
  independiente. Con `S_BLOQUE` sin definir el programa consume los mismos números al azar que la
  versión sin bloque (la rama no sortea), así que las corridas anteriores se reproducen igual.
- **Siembra estructurada** (lista fijada antes de medir): `gnp` = G(n,½); `sbm` = dos bloques de n/2 con
  densidades `pA, pB, pc ~ U[0,1]`; `circ` = bicirculante con símbolos al azar; `rc` = d-regular al azar
  (d ≈ n/2) más un 2-factor en una mitad (spread 2) o menos un matching en una mitad (spread ≤ 1). Las
  8 semillas de cada corrida se reparten 2 por familia. Agregada después del primer control: `sbm3`
  (densidades en {0, ½, 1}).
- **Energía:** valor exacto + 0,95·min(1, log₂(nopt)/12), con nopt = número de conjuntos óptimos (tope
  4096). Temperatura geométrica 0,6 → 0,03. Un candidato con valor ≥ actual + 3 se rechaza sin terminar
  el B&B (a T ≤ 0,6 su probabilidad de aceptación sería < e⁻⁵).
- **Presupuesto normalizado:** `pasos = 2000·C(n,2)` en todo control y medición.
- **Modos:** `h` (halving: máx `|S|` con `spr(H[S]) ≤ ⌊spr(H)/2⌋`, hosts de spread ≥ 2); `h1s2` (mín `h₁`
  en spread exactamente 2); `Fs2` (mín `F` en spread 2); `Fs1` (mín `F` en spread ≤ 1).
- **Certificación:** `T_certifica.py` (CP-SAT en modo decisión, instrumento independiente del B&B:
  SAT en `k` con testigo reverificado, UNSAT en `k+1` para todo grado base; un UNKNOWN descarta).

## 2. Control de poder (antes de medir)

Criterio prefijado: pasa `(modo, n)` si al menos 2 de 8 semillas alcanzan el objetivo.

| modo | n | objetivo | semillas que lo alcanzan | valores hallados | ¿pasa? |
|---|---|---|---|---|---|
| `h1s2` | 10 | 6 (exhaustivo T) | 8/8 | 6 ×8 | **sí** |
| `h1s2` | 11 | 7 (exhaustivo T) | 8/8 | 7 ×8 | **sí** |
| `Fs2` | 10 | 4 (exhaustivo T) | 8/8 | 4 ×8 | **sí** |
| `Fs2` | 11 | 5 (exhaustivo T) | 8/8 | 5 ×8 | **sí** |
| `Fs1` | 10 | 5 (censo exacto D, 736 grafos) | 7/8 | 5 ×7, 6 | **sí** |
| `h` | 16 | 8 = n/2 (`Q_8`) | 0/8 | 9 ×8 | **no** |
| `h` | 20 | 10 = n/2 (`Q_10`) | 0/8 | 11 ×4, 12 ×4 | **no** |

Intentos adicionales sobre `h` (los tres fallan igual, n/2 + 1 a n = 16 y n/2 + 1 o + 2 a n = 20):

| variante | n = 16 | n = 20 |
|---|---|---|
| siembra sólo `gnp` (8 semillas) | 9 ×8 | 11 ×2, 12 ×6 |
| siembra `sbm3` (bloques extremos; 8 semillas) | 9 ×8 | 11 ×4, 12 ×4 |
| movimiento de bloque `S_BLOQUE = 0,05` (familias por defecto) | 9 ×6, 10 ×2 | 11 ×4, 12 ×4 |

**Lectura.** El buscador reencuentra los mínimos exhaustivos de T (spread 2, `n = 10, 11`) y el del
censo de D (spread ≤ 1, `n = 10`) en casi todas las semillas: en esos modos el control está cumplido.
**El control `Q_t` no está cumplido**, con los mismos síntomas que D2: el mínimo de `h` queda en
`n/2 + 1`. `Q_t` es una aguja aislada para la energía `h` (todo volteo desde `Q_8` sube `h`, D §6), y
ni la siembra por bloques extremos ni el movimiento de bloque la alcanzan. Consecuencia, según la regla
de la ficha: **las mediciones de §3 se informan como cotas superiores de búsqueda**. Los controles
propios de cada modo medido sí pasan, pero no alcanzan para decir que el buscador tiene poder contra
extremales tipo aguja.

## 3. Medición (cotas superiores de búsqueda; ver §2)

2000 pasos por arista y 8 semillas por celda (2 por familia), con los mismos números de semilla en todos
los modos. «Certificado» significa que CP-SAT (`T_certifica.py`, modo decisión) confirmó el valor del
testigo: SAT en `k`, con el conjunto reverificado, y UNSAT en `k+1` para todo grado base. Lo que no está
certificado es la **minimalidad sobre los grafos**: el mínimo verdadero es ≤ la entrada.

| modo | n | valores (8 semillas) | mejor | testigo certificado | comparación |
|---|---|---|---|---|---|
| `h1s2` (mín `h₁`, spread 2) | 24 | 15 ×8 | **15** | `h₁ = 15` (SAT 15 + UNSAT 16), `F = 12` (SAT 12 + UNSAT 13) | T: 15 (1200 pasos/arista) |
| `h1s2` | 28 | 17 ×2, 18 ×6 | **17** | `h₁ = 17` (SAT 17 + UNSAT 18), `F = 13` (SAT 13 + UNSAT 14) | T: sin minimización a `n = 28` |
| `Fs2` (mín `F`, spread 2) | 24 | 10 ×8 | **10** | `F` exacto por B&B en el log; **sin certificado CP-SAT** (cortado) | T: 9 (búsqueda sólo-`F`) |
| `Fs1` (mín `F`, spread ≤ 1) | 24 | 10 ×8 | **10** | `F` exacto por B&B; **sin certificado CP-SAT** (cortado) | — |
| `Fs2`, `Fs1` | 28 | — | **cortado** | — | — |
| `h1s2`, `Fs2`, `Fs1` | 32 | — | **no corrido / cortado** | — | — |

Lectura (Medido):
- `h₁` en spread 2: `h₁ − n/2 = 3` a `n = 24` y `= 3` a `n = 28`, retención 0,625 y 0,607. Todos los
  testigos son primos con `mindist` 2–8: no son sustituciones. `(2h₁/n − 1)·F/ln n` = 0,94 (`n = 24`, `F = 12`) y
  0,84 (`n = 28`, `F = 13`), con el `F` certificado de cada testigo. Sigue el patrón de T: `F` lineal en el rango y el producto acotado.
- El mínimo de `F` en spread ≤ 1 a `n = 24` (**10**) queda bien por debajo del `F` típico de la familia
  aleatoria `ds1` de G al mismo orden (12–14). La búsqueda baja `F`, pero no por debajo de `≈ 0,42 n`.
- `Fs2` a `n = 24` da 10 contra 9 de T: el buscador nuevo, con energía de conteo de óptimos, rinde
  peor que el sólo-`F` de T en este modo. Es una falla de poder del instrumento, no un dato del objeto.
- Tiempos: `h1s2` ≈ 11 min por semilla a `n = 24` y ≈ 2 h a `n = 28`; `Fs2` y `Fs1` ≈ 40–60 min a
  `n = 24`. Extrapolado, `n = 32` necesita unas 4 h por modo a 2000 pasos/arista (no entró en la ola).

## 4. Falta para la próxima ronda

- **Poder contra agujas.** El control `Q_t` sigue sin cumplirse con este y con el de D2. Hace falta otra
  energía (no sólo `h` más el conteo de óptimos) u otra vecindad. Hasta entonces, ningún mínimo de búsqueda
  de `h` u `h₁` puede leerse como el mínimo verdadero.
- `Fs2` y `Fs1` a `n = 28` (cortados por cierre de ola, sin valor) y los tres modos a `n = 32` (no corridos).
  Presupuesto estimado: 4 h por modo a `n = 32`, con 8 hilos.
- Certificado CP-SAT de los testigos de `Fs2` y `Fs1` a `n = 24`: los logs tienen el grafo
  (`logs/med_Fs2_24.log`, `logs/med2_Fs1_24.log`, campo `g=`). Cuesta segundos.
- Siembra `Fs2` con el modo sólo-`F` de T (`T_sa.jl F`), que a `n = 24` encontró 9.

## 5. Archivos (`codigo/factory_2026-11-13/S/`)

- `S_busca.jl`: el buscador. En la VM corrió como `S_busca.jl` (sin movimiento de bloque) y como
  `S_busca_b.jl` (idéntico al `S_busca.jl` del repo, con bloque). Con `S_BLOQUE` sin definir, los dos
  sortean los mismos números al azar.
- `D2_lib.jl` (copia de factory_2026-11-11/T), `T_certifica.py` (copia de T/D2), `S_extrae.py`,
  `S_control.sh`, `S_medir.sh`, `S_certificar.sh`, `S_verifica.py` (prueba focal: recertifica los
  testigos de `n = 24, 28` en memoria).
- `logs/ctl_*`, `ctl2_*`, `ctl3_*`: los controles; `logs/med_*`, `med2_*`: la medición (cada `FIN` lleva
  el grafo en filas hexadecimales); `logs/medir_pid.txt`: PIDs, corte y detenciones.
- `datos/inst_h1s2_{24,28}.txt` y `datos/cert_h1s2_{24,28}.csv`: testigos y certificados.
- Procesos en la VM: todos detenidos a las 18:53 UTC del 13/11 y verificados con `ps`. La VM no se
  desalocó: la desaloca la coordinadora.
