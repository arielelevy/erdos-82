# Ronda 3 — cuatro hijos Sol 6.1 y un Claude Fable

Pedido de Ariel: tres CLI locales, dos remotos; aclaró Claude CLI con Fable para diversidad.
La coordinadora no cuenta entre los cinco. E usa claude-fable-5-1; los otros cuatro, Sol 6.1.
Todas las tareas pendientes. Consultar RONDA.md para distinguir reparto previsto y lanzamientos verificados.

## Reglas comunes

Leer AGENTS.md, MAPA.md y sólo las fuentes del frente. No editar archivos ajenos ni documentos primarios.
No Git add/commit/stash/reset/push. No comunicarse entre frentes: informar a coordinadora por Lienzo.
No subir etiquetas ni declarar PASS. Distinguir prueba escrita, medición, reducción y abierto.
Para código, usar pruebas-agenticas (cinco roles secuenciales) y code-review; no aprobar baseline.
Primera entrega algebraica; pedir turno a coordinadora antes de cómputo pesado. No lanzar agentes adicionales.
Probar que el objeto medido coincide con el enunciado. Los ejemplos de F lineal no prueban disponibilidad bajo F chico.
Cada informe debe dar enunciado exacto, demostración o testigo, límites y siguiente paso concreto.

## A local — continuación de B §13

Reutiliza sus carpetas codigo/equipo_2026-10-08/B y documentos/equipo_2026-10-08/B.
Busca mecanismo de disponibilidad bajo F chico para perfiles X,Y; filtros primero.
No producir más ejemplos de F lineal como supuesto progreso a #82.

## B local — revisión independiente de reparación modular

Propiedad exclusiva: codigo/ronda3/B y documentos/ronda3/B.
Fuente: documentos/equipo_2026-10-08/A/INFORME.md, sus referencias F1/F2 y MAPA.
Verificar desde cero J_s(delta)<=delta H_s con H_s->0 uniforme al acercarse M a 1,
el -ln4 corregido, la inversión y el primo n^(1-o(1)). Escribir cuantificadores y dependencias.
No importar código del autor si después construís instrumento. Buscar primero un bloqueante
matemático real; si no aparece, informar alcance exacto de la revisión, sin autoelevar etiqueta.

## C local — filtro del halving entero

Propiedad exclusiva: codigo/ronda3/C y documentos/ronda3/C.
Leer MAPA, B/INFORME.md §§11–13 y referencias F5 del mapa. Elegir el halving óptimo,
no sólo banda de grados o selector simétrico. Derivar una cota válida para TODAS las selecciones
en Q_4[G], o una reducción que explique por qué no hay tal barrera. Comparar perfiles distintos
en cada módulo frente al selector X/Y. No confundir máximo de módulos completos con óptimo entero.
Preparar un experimento discriminante pequeño antes de solicitar turno de cómputo.

## D remoto — endgame con corpus

Propiedad exclusiva: D:/apps/Teorema/documentos/ronda3/D y codigo/ronda3/D.
Primero comprobar herramientas y recepción de fuentes. Sólo luego retomar endgame spread 1;
no repetir cotas voraces ni candidatos de abundancia sin mecanismo. El recorte puede costar n/2.

## E remoto — revisión independiente del filtro LP

Propiedad exclusiva: D:/apps/Teorema/documentos/ronda3/E y codigo/ronda3/E.
Recibir B/INFORME.md por Lienzo antes de revisar §§9–11. Rehacer dual firmado en Q_t[G],
F(H)<=2tF(G), déficit y cuantificadores L, t par, C fijo. Determinar si la contraposición
con L epsilon_L no acotado en la cola realmente implica #82. Separar LP de halving entero.
Sin resultados de código ni gate declarado hasta producir evidencia propia.
