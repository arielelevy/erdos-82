# Encargo 16 · ¿Qué umbral queda con los recortes de 02 y 03 juntos?

**Plazo: 60 minutos.** Creá el informe a los 10 minutos y actualizalo. Segunda tanda del enjambre, 24/12.

**Tarea.** Los frentes 02 y 03 proponen dos recortes independientes de la prueba de Howe y otros; los dos compilan
(`review/enjambre/_gate_lean/`). Sumando sus informes y el 04, la coordinadora lee que el umbral candidato bajaría de
`exp₇` a `exp₄`, con `tilt_window` y `prior_density` como cuellos. **Esa suma no la escribió ni la verificó nadie.**
Decidila.

**Leer.** `review/enjambre/01_…`, `02_…`, `03_…` y `04_…`; `review/enjambre/REVISION_coordinadora.md`;
`review/2026-12-23/L_tasa_umbrales.md` y `L_contraste.md`; y en `~/howe82/Conjectures/Erdos/P82/` cada `∀ᶠ` que esas
notas nombran.

**Decidir.**
1. Con los dos recortes aplicados a la vez, la altura de torre de cada cantidad de la cadena
   (`1/ξ`, `m`, `1/δ`, `g`, `T`, `1/η`, y el umbral en `n` de `tilt_window` y de `prior_density`). Una tabla, cada
   fila con archivo y línea de Lean leídos por vos.
2. Si los dos recortes son compatibles: ¿el de 03 cambia los datos que el de 02 supone, o al revés?
3. Si el recorte que el frente 01 propone para `tilt_window` (`b = b(C)`) se suma a los otros dos y qué quedaría.
4. Qué otros `∀ᶠ` del proyecto podrían superar `exp₄`. No hace falta la lista completa: buscá los candidatos más
   altos (los que tienen una exponencial de una cantidad ya exponencial) y descartalos o confirmalos uno por uno.
5. La tasa que resultaría para `F(n)`, con la forma `c·log n·(log_k n)^a/(log_{k+1} n)^b`, y de qué depende `c`.

**Criterio.** Todo es lectura: la etiqueta más alta posible es PARCIAL, «lectura candidata con tabla verificada
línea por línea», salvo que encuentres un error en 02, 03 o 04, que va como REFUTADO con la línea.

**Salida.** `review/enjambre/16_umbral_con_los_dos_recortes.md`.
