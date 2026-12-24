# Encargo 04 · Tasa: el piso del método

**Pregunta.** Si los tres recortes de `L_tasa_umbrales.md` fueran posibles, ¿el umbral baja de verdad a `exp₃`, y es
ése el piso de la prueba? La nota lo afirma sin calcular los exponentes de las escalas `Tiny`.

**Leer.** `review/2026-12-23/L_tasa_umbrales.md` («El factorial que señalaba E», «Otros umbrales leídos» y «De `N(C)`
a la tasa»), `E_tasa.md`, `L_contraste.md` y `GATE_L.md`. En el Lean: `Part034:481` (`fixedUnit = ∏(2d_i)!`) y los
cuerpos de `Part028` a `Part030` (escalas `Tiny` y selección con `H = divisor`), que nadie leyó enteros.

**Decidir.**
1. El tamaño exacto de `fixedUnit` y de `divisor` en función de `C`, y el umbral en `n` que imponen las condiciones
   `Tiny`, con sus exponentes.
2. Si el factorial es necesario o se puede reemplazar por algo de tamaño `exp(C^{O(1)})`.
3. La tasa que saldría en cada escenario, escrita como `F(n) ≥ c·log n·g(n)`: sólo con el factorial, y con los tres
   recortes hechos. Dejá claro que es una lectura condicional, no un teorema.
4. Si en `Part028`–`030` aparece algún umbral mayor que `exp₃`, decilo con archivo y línea: cambia el cuello.

**Criterio.** PROBADO para las cuentas de tamaño que rehagas línea por línea; el resto, PARCIAL.

**No es tu tarea** la tabla completa de las 1119 líneas de `m_listado.txt`.

**Salida.** `review/enjambre/04_tasa_piso_del_metodo.md`.
