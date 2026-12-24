# Encargo 75 · Ruta hacia `n^c`: Dicotomía: muchos grados distintos o un regular grande

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Núcleo de la ruta (es lo que hay que probar o matar).** Las pruebas de «todo grafo con `hom` chico tiene un inducido con muchos grados distintos» (Bukh–Sudakov; Narayanan–Sahasrabudhe–Tomon; Jenssen–Keevash–Long–Yepremyan) dan una dicotomía cuantitativa: o hay un inducido de orden `m` con `m^{1−ε}` grados distintos, o hay un regular inducido de orden `n^c`; y la primera rama también lleva a un regular.

**Antes de empezar.** Buscá en el repo si ya se intentó (`MAPA.md`, `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`,
`review/enjambre/06_…`, `07_…`, `13_…`). Si es un entierro, citalo y proponé la variante mínima que lo esquiva.

**Entregar.** (1) El enunciado preciso del primer lema, con cuantificadores y el exponente que daría. (2) Su
prueba, o el primer paso que no cierra como sublema. (3) Los testigos que tiene que sobrevivir, uno por uno:
`G(n,½)`, `G ⊔ Ḡ`, sustituciones `Q_t[G]`, Paley y circulantes primos, el host «código-ventana». (4) Un control
chico hecho. Otro agente, de otro modelo, ataca este mismo núcleo en paralelo.

**Criterio.** `ESTADO: PROBADO` sólo si el primer lema queda probado; `ESTADO: REFUTADO` si lo refutás vos; `ESTADO: PARCIAL` con el sublema que falta; `ESTADO: CORTADO` si la ruta repite un entierro, con la cita.

**Salida.** `review/enjambre/75_ruta_dicotomia_grados_distintos.md`.
