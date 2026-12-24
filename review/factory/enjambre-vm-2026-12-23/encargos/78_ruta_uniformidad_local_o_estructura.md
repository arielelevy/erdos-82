# Encargo 78 · Ruta hacia `n^c`: Uniformidad local o estructura, con cotas polinomiales

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Núcleo de la ruta (es lo que hay que probar o matar).** Para todo grafo de `m` vértices y `k = m^c`: o los conteos de patrones sobre `k`-conjuntos son los del modelo producto a `1 + o(1)` (y el segundo momento da un regular inducido de orden `k`), o hay un subgrafo inducido de orden `m^{c'}` con un grupo de automorfismos transitivo en una parte grande (y las órbitas dan un regular). Ojo con (HEAVY)/(IND-D) del repo.

**Antes de empezar.** Buscá en el repo si ya se intentó (`MAPA.md`, `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`,
`review/enjambre/06_…`, `07_…`, `13_…`). Si es un entierro, citalo y proponé la variante mínima que lo esquiva.

**Entregar.** (1) El enunciado preciso del primer lema, con cuantificadores y el exponente que daría. (2) Su
prueba, o el primer paso que no cierra como sublema. (3) Los testigos que tiene que sobrevivir, uno por uno:
`G(n,½)`, `G ⊔ Ḡ`, sustituciones `Q_t[G]`, Paley y circulantes primos, el host «código-ventana». (4) Un control
chico hecho. Otro agente, de otro modelo, ataca este mismo núcleo en paralelo.

**Criterio.** `ESTADO: PROBADO` sólo si el primer lema queda probado; `ESTADO: REFUTADO` si lo refutás vos; `ESTADO: PARCIAL` con el sublema que falta; `ESTADO: CORTADO` si la ruta repite un entierro, con la cita.

**Salida.** `review/enjambre/78_ruta_uniformidad_local_o_estructura.md`.
