# Encargos para sesiones en la nube · Teorema · 23/12/2026

Los lanza la supervisora. Repo privado `arielelevy/erdos-82`, commit `2bd65b8`. Son tres gates independientes y una
búsqueda opcional. **Orden de prioridad: 1, 2, 3, 4.** No dependen entre sí: cada uno da por supuesto lo que revisa otro.

Con 1, 2 y 3 más los gates locales, cada resultado queda con al menos dos revisores que no lo escribieron. Si el gate
multiagente exige más, se repite el mismo encargo en otra sesión sin mostrarle el dictamen anterior.

## Reglas comunes (pegar al comienzo de los cuatro)

> Trabajás solo, sin subagentes, sobre una copia de `arielelevy/erdos-82` en el commit `2bd65b8`. Respondé en español.
> - **Lectura ciega.** No abras `review/2026-12-23/GATE_*.md`, `review/2026-12-23/gate_*.py` ni la sección de gates de
>   ningún informe. `AGENTS.md`, `MAPA.md` y varias cabeceras dicen «pasa» o «PROBADO»: ignoralo, es lo que vas a poner
>   a prueba. Si leíste alguno antes de terminar, declaralo.
> - **Buscá el error.** Rehacé cada cuenta. Por paso: pasa, falla o no se pudo decidir, con el motivo. Si algo falla,
>   da el primer paso que falla y, si podés, un contraejemplo. No arregles la prueba en silencio.
> - Escribí los cuantificadores completos de lo que queda probado y de qué depende cada constante.
> - Un control numérico chico es optativo. No prueba órdenes ni asintótica; no lo presentes como prueba.
> - Separá lo que leíste en la fuente de lo que das por bueno.
> - **No podés:** tocar `main`, abrir o fusionar PR, editar archivos existentes, cambiar permisos o configuración,
>   publicar, escribirle a nadie ni mencionar el proyecto, a Ariel o a Charroin en un servicio externo.
> - **Entrega:** un único archivo nuevo, en la ruta indicada, subido a la rama indicada. Poné también el dictamen
>   completo en tu último mensaje, sin repartirlo en partes. Última línea: `ESTADO: PASA`, `ESTADO: FALLA en <paso>`
>   o `ESTADO: NO DECIDIDO por <motivo>`.

La v2 del paper es `paper/publicados/regular_induced_typebased.tex`. Los informes citan otra copia con seis líneas
menos y textos en `.temp/`, que no están en el repo. Los PDF están en `documentos/objetivo_2026-11-13/A/pdf/`.

## Encargo 1 · Hipótesis 4.1 y LLT de una copia
**Por qué:** es el insumo más pesado. Todo lo demás se apoya acá.

- **Leer:** v2, Definición 1.2 (l. 89) e Hipótesis 4.1 (l. 508); `review/2026-12-23/H_hipotesis_4_1.md`;
  `review/2026-12-23/K_llt_una_copia.md`, convenciones y sección 1; `BarvinokHartigan2013_1003.0356.pdf`, Teorema 1.4;
  `IsaevMcKay2018_1604.08305.pdf`, Teorema 4.4, Observación 4.5 y Lema 4.9.
- **Decidir:**
  1. si H prueba `P(A_{S,t} | x) ≥ (2πy)^{−(y−1)/2}` en su rango, y si también vale con `w = ωy^{−1/2}` y
     `ω² ≤ v₀/(8L²)`;
  2. si se cumplen todas las hipótesis de Isaev–McKay para `K_y − E_I` con `κ ≤ y/32`, uniformes en `I`, `p` y `d`;
  3. si la cola fuera de la caja (1.3) está completa: la elección de `ρ_s`, el mínimo de `q` en `θ_N` y la suma sobre `M`;
  4. si los dos picos son los únicos y el factor 2 está bien;
  5. si el error `C(log y)⁹/√y` sale con `C` dependiente sólo de `p₀`.
- **Entregar:** `review/nube/GATE2_H_K1.md`, rama `nube/gate-h-k1`.
- **No toca:** la hipótesis 4.3 ni la nota N.

## Encargo 2 · Hipótesis 4.3
**Por qué:** es la otra hipótesis que la v2 dejaba sin probar. **Dar por supuestas** H y la Proposición K1.

- **Leer:** v2, Hipótesis 4.3 (l. 532) y su contexto (l. 487–700); `review/2026-12-23/I_hipotesis_4_3.md`;
  `review/2026-12-23/K_llt_una_copia.md`, enunciado de K1 y secciones 2, 3 y 4.
- **Decidir:**
  1. si la identidad por aristas comunes es exacta y vale para toda inclinación;
  2. si `|Ξ − Ξ'| ≤ Cκ/y`, fila por fila de la tabla de K2;
  3. si las dos inclinaciones existen, con el tamaño dicho y uniformes en `H` y en los grados;
  4. si el cociente de determinantes usa la concavidad en el sentido correcto;
  5. si la suma sobre grados cierra en los tres tramos, incluido `|Σ_u η⁰_u| ≤ C`;
  6. si el enunciado final vale para toda `x`, todos `S, S'` y todo `2 ≤ κ ≤ y/√log n`, y cubre lo que pide la v2.
- **Entregar:** `review/nube/GATE2_4_3.md`, rama `nube/gate-4-3`.
- **No toca:** la prueba de K1 ni la nota N.

## Encargo 3 · Nota N, `F(G) ≥ c√n` en el modelo aleatorio
**Por qué:** va a ser el teorema principal del borrador v3. **Dar por supuestas** H, K1 y la prueba de I y K en su rango.

- **Leer:** `review/2026-12-23/N_solapamiento_lineal.md`; `K_llt_una_copia.md`, secciones 2 a 4;
  `I_hipotesis_4_3.md`; v2, Lemas 4.8 y 4.9 (l. 631 y 657); `v3_propuesta.tex`, Partes 2 y 3 y Apéndice A.
- **Decidir:**
  1. si H, K2, K3 y la suma sobre grados sobreviven con `κ = Θ(y)` y `yw² = ω²`, que ya no tienden a 0;
  2. si `c₀`, `C₀` y `K₀` dependen sólo de `p₀`, y si el orden `c₀ → C₂ → c` no es circular;
  3. si los `ln y` se cancelan de verdad en `c₀y < κ ≤ y`, donde un factor chico perdido rompe el teorema;
  4. los rangos medios del segundo momento;
  5. la independencia entre ventanas dado `x`, y que `m = Θ(n^{1/4})` dé la probabilidad enunciada;
  6. si `v3_propuesta.tex` enuncia y prueba lo mismo que N, sin escalas ni constantes cambiadas.
- **Entregar:** `review/nube/GATE2_N.md`, rama `nube/gate-n`.
- **No toca:** la atribución. Un borrador ajeno ya reclama ese orden, y eso está resuelto aparte. No afirmar novedad.

## Encargo 4 · Antecedentes publicados (opcional)
**Por qué:** ningún frente buscó fuera de lo ya citado, y la v3 no puede sugerir una novedad que no revisamos.

- **Leer:** los enunciados de `N_solapamiento_lineal.md`, `ramas_RV/RAMA_R.md` y `ramas_RV/RAMA_V.md`, y la introducción
  y la bibliografía de la v2.
- **Buscar** en arXiv y en revistas: subgrafos inducidos regulares en grafos aleatorios inhomogéneos o de bloques;
  enumeración por grados con inclinación exponencial; residuos módulo `p` de grados en grafos Ramsey; casi gemelos en
  grafos Ramsey. Con términos matemáticos genéricos, sin pegar texto de las notas ni nombrar el proyecto.
- **Entregar:** `review/nube/ANTECEDENTES.md`, rama `nube/antecedentes`: por resultado, referencia exacta, enunciado leído
  en la fuente y si lo implica, lo roza o es otro tema. `ESTADO` pasa a ser `CON ANTECEDENTE` o `SIN ANTECEDENTE
  ENCONTRADO`, que no prueba novedad.
- **No toca:** la corrección de las pruebas.

## Después
- La coordinadora lee las ramas, coteja cada dictamen con las notas e integra a `main` sólo lo aceptado.
- El texto nuevo del v3 entra en el encargo 3. La tasa de la prueba de Howe no se manda: es una lectura candidata y
  falta leer parte de los umbrales (`GATE_L.md`).
- Aun con todo en verde, nada sale a arXiv ni a Charroin sin que Ariel lo pida.
