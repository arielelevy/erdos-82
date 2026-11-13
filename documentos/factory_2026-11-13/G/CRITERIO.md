# Frente G — criterio de corte, fijado ANTES de medir (13/11/2026, 16:05 UTC)

Procedencia: frente G de la ola 4 (Claude Code, claude-opus-5-5). Sin gate.

Para cada familia y cada orden `m` se certifica `F` por CP-SAT en modo decisión (SAT en `k`, UNSAT en
`k+1` para todo grado base `c`; un UNKNOWN descarta el punto). Con las medianas certificadas por orden:

1. **Candidata a «F sublineal» (Medido)** si hay al menos 4 órdenes certificados, `F/m` decrece en todo el
   rango, y la pendiente log-log de `F` contra `m` (mínimos cuadrados) es `≤ 0,80` (o sea `c ≥ 0,2`).
2. **Rechazada** si la pendiente es `≥ 0,90` o si `F/m` no decrece.
3. Entre `0,80` y `0,90`: **no decide**.
4. Control obligatorio: la referencia `G(m,½)` (cuyo `F` es `Θ̃(m^{2/3})` en la literatura asintótica,
   pero que a estos órdenes puede verse más empinada) se mide con el mismo instrumento y en los mismos
   órdenes. Si la familia no queda por debajo o al nivel de la referencia, se declara.
5. Trampa del `m` chico: una pendiente medida a `m ≤ 64` **no es** una ley asintótica. La ley se informa
   con su rango y nada más; el enunciado asintótico sólo puede ser Condicional (con la hipótesis
   nombrada) o Abierto.
6. No sustitución: cada instancia se chequea primo (clausura modular de todo par); una instancia con
   módulo no trivial se informa aparte.
