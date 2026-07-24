# Verificación de novedad — Erdős Problem #82

## Pregunta

¿Es novedosa la observación "F(G) ≥ Ω(√(n log n)) para grafos triangle-free vía AKS+Shearer"?

## Conclusión

**Probablemente es folklore conocido por expertos, pero no documentado explícitamente conectado al Problema #82.**

## Evidencia

### A favor de "es novedoso (no documentado)":

Revisé los papers principales del Problema #82:

- Alon, Krivelevich, Sudakov 2008 ("Large nearly regular induced subgraphs")
- Krivelevich, Sudakov, Wormald 2008 ("Regular induced subgraphs of a random graph")
- Caro, Yuster 2018 ("Induced subgraphs with many repeated degrees")
- Dyson, McKay 2026 ("Ramsey numbers for regular induced subgraphs")
- Comentarios del thread erdosproblems.com/82 (Bloom, Hunter, Tao, McKay, Alexeev, Sept 2025)

**Ninguno menciona el caso triangle-free como trivial.** El thread del foro discute valores chicos de F(n) y variantes débiles (módulo 3), no menciona K_r-free como caso resuelto.

### En contra de "es novedoso":

La observación es matemáticamente equivalente a un caso de la función de Erdős–Rogers:

$$f_{K_2, K_3}(n) = \Theta(\sqrt{n \log n})$$

establecido por Kim (1995). Esta es la independence number de grafos triangle-free.

Papers recientes que estudian sistemáticamente esto:

- Mubayi, Verstraëte 2024 (arXiv:2407.03121) — Erdős-Rogers para pares arbitrarios
- Gishboliner, Janzer, Sudakov 2025 (arXiv:2409.06650) — Induced subgraphs de K_r-free graphs
- Balogh, Chen, Luo 2024 — versión paralela

Es decir: la matemática está en la literatura, lo que falta es la **conexión explícita con el Problema #82**.

## Por qué probablemente es folklore

Krivelevich y Sudakov son autores tanto de AKS sobre #82 como de varios papers en Erdős-Rogers. Es altamente improbable que no hayan visto la conexión. La observación más plausible es que la consideraron demasiado trivial para mencionar.

## Plan recomendado

### Paso 1: confirmar antes de publicar

Mandar mail privado a uno de:

- **Thomas Bloom** (admin de erdosproblems.com): mail vía su sitio
- **Zach Hunter** (activo en el thread del problema): contacto vía su perfil
- **Michael Krivelevich** (autor de AKS): krivelev@tauex.tau.ac.il

Mensaje sugerido (en inglés):

> Hi [Name], quick question on Erdős Problem #82. Combining Shearer's independence number bound for triangle-free graphs with the standard Ramsey reduction gives F(G) ≥ Ω(√(n log n)) for triangle-free G, and analogous polynomial bounds for K_r-free graphs for any fixed r. Hence the conjecture F(n)/log n → ∞ holds restricted to K_r-free graphs.
>
> Is this observation documented somewhere I should cite, or is it folklore that hasn't been written down explicitly? I want to avoid posting something redundant on the forum.
>
> Thanks,
> Ariel

### Paso 2: según la respuesta

**Si responden "está en X paper"**: archivar, aprender, mover al siguiente problema.

**Si responden "es folklore, nunca lo escribimos"**: posibles acciones:
1. Subir comentario corto al foro de erdosproblems.com mencionando la observación con tu nombre
2. Escribir nota expositiva en arXiv (3-5 páginas, sección math.CO) si querés algo más sustantivo
3. Conectar con Mubayi/Verstraëte/Gishboliner para ver si tienen interés en una nota colaborativa

**Si no responden en una semana**: probablemente es trivial; no perseguir más.

## Datos de contacto y referencias clave

- erdosproblems.com forum: https://www.erdosproblems.com/forum/thread/82
- arXiv del documento principal (donde armamos el argumento): el .md que tenés
- Paper Mubayi-Verstraëte 2024: arXiv:2407.03121
- Paper Gishboliner-Janzer-Sudakov 2025: arXiv:2409.06650
- Paper Kim 1995 (R(3,t)): Random Structures Algorithms 7, 173–207
- Paper Shearer 1983: Discrete Math 46, 83–87

## Notas finales

Esta verificación tomó ~30 minutos de búsqueda. Es decisión tuya si querés confiar en que es folklore (riesgo: el comentario en el foro queda como "ah sí, eso ya se sabía") o invertir un día más en confirmar antes de publicar.

Tampoco hay urgencia. El problema lleva 70 años abierto, una semana más no cambia nada.
