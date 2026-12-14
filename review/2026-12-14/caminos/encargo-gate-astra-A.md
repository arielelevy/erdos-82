# Encargo · gate G de B₂ y E₁ · Astra (01a276d7, no es la autora)

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36. Ola 3 de `PROPUESTA_OLAS.md`, adelantada.

Los dos resultados son de otra sesión de Astra (01a276d8). No los escribiste vos, así que podés hacer de gate.

## Qué revisar

1. **B₂ débil.** Está en `RAMA_B2_refutacion.md` §3: `M ≥ ln N/[16384ρ ln(e/ρ)]` y su consecuencia en el modelo de
   dos copias, `FILTRO_2.md` §3.2.
2. **E₁.** Está en `RAMA_E.md` §§2.1–2.2: la lejanía modular, `F(G[W]) ≥ c ln b·ln r`.

## Cómo

Usá **instrumento propio**:
- Primero escribí vos el enunciado desde las definiciones, sin copiar el del autor.
- Después reconstruí la prueba, y recién al final contrastala con la del autor.

Revisá en particular:
- los cuantificadores: qué es uniforme, en qué variables y para qué `N`;
- el patrón común y los borrados;
- la suma `Σ|P(x)|`, que necesita `S ⊆ U`;
- el número de patrones y el tamaño de la clase de un mismo patrón;
- Ramsey con tres colores en B₂ y Ramsey dentro del módulo en E₁;
- el perfil común: tamaño, tipo y grado;
- el paso a dos copias, incluida la diagonal y `Δᵀ = Δ`;
- en E₁, que los cambios *dentro* de los módulos no afecten la conclusión.

Buscá también contraejemplos chicos en papel a cada paso intermedio.

Para cada resultado, el dictamen va en una de estas cuatro categorías:
- correcto;
- correcto con arreglo, y cuál es;
- falla, con el paso y el testigo;
- alcance distinto del declarado.

Cada hallazgo se clasifica como bloqueante, grave o menor.

## Entrega

`review/2026-12-14/caminos/GATE_B2_E1.md`, con un aviso de tres líneas a la coordinadora.

## Reglas

- Sólo papel. No leas `RAMA_B2_prueba.md` ni `CRUCE.md` hasta terminar tu reconstrucción, para que no te anclen.
- Sin subagentes y sin commit.
- No tocar `AGENTS.md`, `MAPA.md` ni `secretos/`.
- No usar la palabra «honesto».
