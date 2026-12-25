# Traspaso de la coordinadora · objetivo c540774b · 14/12/2026, noche

Lo escribe la coordinadora de Teorema (sesión 2ea66f36).

## Estado

El objetivo está en modo research, con el alcance en la revisión 4. Factory no tiene olas registradas, PM está
apagado y no hay olas acreditadas.

Las olas 0–2 están commiteadas en local, sin push: `7222e8b` y `8bce02b`. Su nota es
`documentos/caminos_nuevos_2026-12-14.md`.

La ola 3 (análisis de caminos) quedó entregada en `review/2026-12-14/caminos/ANALISIS_CAMINOS.md`. La hizo Astra,
frente `01a27719`, que ya está cerrado. No se ejecutó nada y queda sin commit.

## Ranking del análisis

El blanco «primo lejano ⇒ F grande» equivale a #82. Por eso no se usa como paso intermedio.

| Orden | Camino | Pregunta que decide | Rondas | Corte sellado |
|---|---|---|---|---|
| 1 | T, B asimétrico con signos libres | ¿`M = L` para todo σ? ¿Y `hom(G) = O(ln n)` para algún σ? | 1–2 | Testigo con `\|I\| > L`, o las dos preguntas resueltas, o la tercera ronda. Si sólo sale la primera, se registra sin afirmar nada sobre hom. |
| 2 | P, patrones de B₂ dentro del primo | ¿La independencia local de H recupera `c ln b/(ρ ln(e/ρ))`? | 1–2 | Cortar si exige simetría global o pierde la ganancia en el régimen `ln b ≫ ρ ln(e/ρ) ln N`. |
| 3 | R, residuos de tamaño fijo | ¿Para casi toda k-tupla se realizan todos los residuos mod p con un `\|T\| = t` fijo? | 2–3 | Cortar si sólo se obtiene rango, cardinalidad variable o un único residuo. |
| 4 | V, diversidad cuantitativa | ¿`F ≥ c ln b·min{ln(αm/b), ln(α/θ)}`? | 1–2 | Cortar si no mejora el régimen de parámetros fijos de NST. |

**Límites.** Ninguno de los cuatro caminos refuta ni prueba #82, Q₀ o TR. T es la barrera de un método. Los tiempos
son estimaciones de Astra, no mediciones.

## Cómputo: propuesta, sin habilitar

Ariel todavía no respondió. No hay que preguntarle de nuevo.

- **G** (`codigo/objetivo_2026-11-13/G/gate_g.py`, modos liviano y `--pesado`) y **C** (`construct.py` + `audit.py`
  del host de 26 vértices) corren tal cual en `erdos4`, en minutos.
- **B** (`reverificar_qa` y el censo) queda afuera hasta recuperar la evidencia. Está atado a `erdos3` y a trazas
  originales que están en un disco de una suscripción deshabilitada.
- **T** se ataca primero en papel. La verificación de paridad (hasta 15 min, cuatro núcleos) se corre sólo si
  queda una duda que el papel no resuelve.

## Lo que no se hace sin respuesta de Ariel

- No se desasigna `erdos4`, que está ociosa y gasta crédito de la MPN.
- No se lanzan dos Astra sobre T y P.
- No se corre cómputo.
- En la PC no se lanzan procesos pesados: D: tiene 3,04 GiB libres.
