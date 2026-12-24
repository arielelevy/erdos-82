# Encargo 40 · Sacar el cuello de `prior_density` (la escala del banco)

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** Con los recortes de 02 y 03, `prior_density` (`Part013:235`) queda en `exp₄`: pide
`(log L)⁴ ≥ 8·2^{d+1}·a/δ`, con `d` la profundidad de `choose_depth` (`Part008:417`). El exponente 4 viene de la
escala `K ≤ exp(aL/(log L)⁴)` del banco (`Part013:236`). Ver `review/enjambre/04_tasa_piso_del_metodo.md` §4 y
`review/enjambre/16_umbral_con_los_dos_recortes.md`.

**Decidir.**
1. Dónde se elige esa escala y quién más la usa (`grep` de `prior_density` y de la cota sobre `K`).
2. Si se puede tomar otra escala (por ejemplo `K ≤ exp(aL/2^{d+2})`, o `d` más chica) de modo que el umbral en `n`
   baje a `exp₃`, y qué se rompe aguas abajo.
3. Si `2^{d+1}` es necesario o un artefacto de `choose_depth`: ¿la profundidad tiene que ser `≍ (1/l)·log(D'/δ)`?
4. Escribilo en Lean en `review/enjambre/_gate40/`, importando `Part036`: la variante de `prior_density` y, si
   llegás, el lema que la consume. Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`.

**Criterio.** `ESTADO: PROBADO` si el recorte compila al menos como lema local y nada aguas abajo se rompe por
lectura; `ESTADO: REFUTADO` si hay una obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/40_recorte_prior_density.md`.
