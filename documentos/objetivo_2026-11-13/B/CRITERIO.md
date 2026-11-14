# Camino B — criterio anterior al cómputo

Fecha: 2026-11-13. Procedencia: Codex, encargo Factory y aclaraciones de la coordinadora recibidas a las 19:53 y 19:55. Etiqueta: plan y cuentas candidatas, sin gate.

Se verificó con `git ls-files` que no había implementación B versionada. Se usan las rutas B que asigna el objetivo, sin duplicar el frente A. La excepción expresa de OBJETIVO §4 y el play confirmado por la coordinadora sustituyen los impedimentos del primer informe.

## Filtro, antes de medir

Definir q(m)=min_{R regular, |R|=m} min_v F(R−v). #82 implica q(m)/log m→∞ porque q(m)≥f(m−1). La recíproca necesita una reducción adicional: no se deduce de esa desigualdad.

El candidato con matriz por bloques [A,J−I−A;J−I−A,A] no sirve: cualquier conjunto de t índices, elegido en las dos copias, induce un (t−1)-regular de orden 2t. Evitando cualquier v, t=n−1 da 2n−2. No se reutiliza como reducción. No encontrar otra inmersión no demuestra que Q₀ sea estrictamente más débil. Si no aparece una prueba en ninguna dirección adicional, se entrega el hueco preciso como abierto; no se afirma una decisión del filtro.

## Clases que se contrastarán

- Fuertemente regulares: N(v) es λ-regular y V\(N(v)∪{v}) es (d−μ)-regular. Cota ≥(m−1)/2.
- Arco-transitivos: N(v) es regular; combinar orden d con independencia por grado máximo en R−v.
- Cayley abelianos de orden compuesto: una coclase de un subgrupo propio de índice primo mínimo evita v y tiene orden ≥√m. No requiere balance de conexiones entre coclases. El caso de orden primo no queda cubierto.
- Vértice-transitivos: distinguir órbitas propias de subgrupos, rango del estabilizador y el caso general; no afirmar que quitar un vértice preserve transitividad.

## Pregunta y cobertura del censo

Pregunta fijada por OBJETIVO §3.2: ¿min_v F(R−v)/m<1/2 para algún circulante de orden primo ≤31? Control Paley para p≡1 (mod 4): F(R−v)≥(p−1)/2.

Observación previa a las mediciones: C₅−v=P₄ tiene F=2 (no hay regular de orden 3 ni 4), luego la pregunta literal ya tiene respuesta afirmativa 2/5<1/2.

**Pregunta NUEVA, no original:** ¿existe en el censo un circulante primo con F(R−v)<(p−1)/2? Se fijó en este archivo el 13/11/2026 a las **20:05:07 ART (23:05:07 UTC)**, según la marca LastWriteTimeUtc conservada antes de esta aclaración. Al fijarla **no se habían visto resultados de F(R−v) para p>5**: las primeras pruebas remotas se lanzaron a las 23:11 UTC y el censo después. Sí se conocía la cota teórica de Paley (p−1)/2 del objetivo. Es una pregunta adicional que usa el mismo censo; no reemplaza ni se presenta como refinamiento de la pregunta original.

Cobertura vigente, aclaración de la coordinadora de las 19:55:

1. Todos los regulares simples, sin exigir conexión, hasta orden 13, y orden 14 en grados d≤5; completar los otros grados por complemento.
2. Orden 14, d=6, sólo si la estimación medida con hasta 24 hilos es menor que tres horas de pared. Si no, declarar explícitamente esa celda no cubierta; ninguna muestra sustituye su censo.
3. Todos los circulantes primos hasta 31, salvo isomorfismo y usando complemento con multiplicidad declarada. Por transitividad basta borrar 0.

Desvío de instrumento autorizado: enumeración exacta de subconjuntos para los regulares pequeños; CP-SAT en modo decisión para los circulantes. Se valida el complemento y se contrasta CP-SAT con enumeración independiente en los chicos. Sólo INFEASIBLE certifica ausencia; UNKNOWN/MODEL_INVALID nunca dan un máximo exacto. Todo test y generación de grafos se ejecuta en erdos3, nunca en la PC.

## Corte y evidencia

Tope global de 24 hilos: procesos de censo y workers del solver incluidos. No superponer baterías con censos que ya ocupen ese tope. Guardar conteos terminados del generador, histogramas, testigos extremos, estados de decisión y comandos. Un shard interrumpido no es completo. El criterio matemático de OBJETIVO §3.2 sólo cierra por equivalencia si esa equivalencia fue demostrada: no aplicarlo si el filtro queda abierto.

Las pruebas y la revisión son del autor en cinco roles secuenciales, no un gate independiente. M4 queda para otro frente. No se cambia ninguna etiqueta del corpus ni se declara #82 resuelto.
