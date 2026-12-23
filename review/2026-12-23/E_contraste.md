# Contraste de E · tasa que da la prueba de Howe · 23/12/2026

**Origen:** sesión de Claude en la nube, https://claude.ai/code/session_01MSTamXigyMWAbbhDd7bJZ7. Lo retransmitió la
supervisora y lo asentó la coordinadora. **Estado: PARCIAL**, lectura con cuenta a mano, sin gate.
La sesión declara no haber visto el trabajo de d40f637c (`L_tasa_umbrales.md`). El detalle, en 11 partes, no está acá:
la supervisora no pudo leerlo.

## Qué afirma
1. `F(n) ≥ g(n)·log n` para `n` grande, con `g(n) = c·(log₇ n)^{1/5}/(log₈ n)^{6/5}`. Equivale a
   `N(C) ≤ exp₇(O(C⁵ log⁶ C))`. `log_k` y `exp_k` son iterados `k` veces.
2. Umbral dominante: `tilt_window` (Part008:1032). Pide `(log L)^56 ≥ 6A/η`, con `L = log n` y `1/η` de altura 5 en `C`.
3. Donde más se pierde: `get_smalls` (Part014:1930). Encadena tres veces `ξ ≈ exp(−D/α)` y aporta 3 de las 7
   exponenciales.

Leyó el commit `dd81e2d79`; el sha256 de `P82.lean` coincide.

## Límites que declara
- No compiló el Lean ni auditó axiomas.
- No leyó las 69.348 líneas: siguió la cadena desde `target`.
- Comparó los umbrales a mano y una sola vez.
- Supone escalas mínimas admisibles donde el código usa elección clásica (Part035:1733 y 1753).
- `c` y `n₁` no tienen valor calculado.

## Comparación con L (coordinadora, sólo sobre los textos)
- Coinciden en los siete logaritmos iterados, en `tilt_window` como cuello y en las tres exponenciales de `get_smalls`.
- L deja el exponente sin calcular (`(log₇ n)^c`). El `1/5` y el factor `log₈` aparecen sólo acá.
- El punto 1 es coherente: invertir `C⁵ log⁶ C ≍ log₇ n` da esa `g`. No cotejé los exponentes 5 y 6 con el código.

**Pendiente:** contraste contra el código, a cargo de teorema-A. Dos lecturas a mano no la dan por probada.
