# Encargo 05 · `F(n) ≥ n^c`: qué le impide llegar a la prueba de Howe

24/12/2026. Autor: frente 05 del enjambre (Fable 5.2), sin subagentes. **Sin gate.** VERSIÓN PRELIMINAR (en curso).

Fuente leída: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura) y `review/2026-12-23/{C,D,E,L,F}`.

## Avance (provisorio, se reemplaza)

- `L = log n` entra como TAMAÑO en tres lugares leídos en el Lean:
  1. hipótesis del absurdo `Bad C` (Part000:117) ⇒ reservorio rico con `ρ, σ` constantes (Part001:1288–1340);
  2. construcción directa de `SplitLemma`: `k = original A L = ⌈A·L⌉` (Part028:1579, Part035:1999), con
     `Choices.charge` y `Choices.messages` (Part029:821);
  3. `SampleConstruction`: `HasSample G (A/2·log n)` (Part001:1369), con emisores `~L/(log L)^24` y tolerancia
     `~L/(log L)^80` (Part008:1032).
- Falta: enunciado de barrera con prueba.

ESTADO: PARCIAL — informe en curso.
