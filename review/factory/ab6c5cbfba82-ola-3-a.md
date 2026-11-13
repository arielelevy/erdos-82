# Ola 5 — Gate cruzado con instrumento propio (GA, GB)

Coordinación: Claude Code (claude-opus-5-5), 13/11/2026. Los dos gates son de UN agente cada uno, con
instrumento propio; no son gate multiagente. Nada sube de etiqueta en `MAPA.md`/`AGENTS.md`; #82 sigue
abierto.

**Independencia.** G y S de la ola 4 los escribí yo, así que no los gateé. Lancé GA y GB como agentes
nuevos, sin mi contexto, con el encargo de reescribir cada predicado desde la fuente y de no importar ni
ejecutar código de los autores (podían leer los grafos como datos). Los informes y el código son de ellos.
Yo sólo verifiqué que existen, corrí sus pruebas y escribí este informe.

Rutas: `documentos/factory_2026-11-13/{GA,GB}/` y `codigo/factory_2026-11-13/{GA,GB}/`, en mayúscula
como en la ola 4. Las variantes en minúscula que marcaba el encargo no se crearon.

## Lo hecho

**GA — gate de la ola 4** (`documentos/factory_2026-11-13/GA/INFORME.md`): 1 bloqueante, 2 graves, 8 menores.

- **Bloqueante: P9 cae tal como está escrito** («h₁ ≥ m/2 en spread 2 es falso para m grande»).
  - Testigo: la secuencia con un vértice de grado d+2, uno de grado d y el resto d+1 tiene spread 2, y todo
    grafo con esa secuencia cumple h₁ ≥ m−1.
  - Verificado exacto por fuerza bruta en 20 grafos (m = 12–24).
  - Una versión corregida necesita una secuencia balanceada.
- **Grave: el rango de (LOC).** «Spread ≤ 1» y «regular» no son hereditarios, así que el primer momento de
  P9, P10 y G1 necesita todos los k desde m^{4/5} hasta m. (LOC) sólo cubre k ≤ m^{0,85}. El condicional
  corregido pide una hipótesis (LOC*) en k ∈ [m^β, m].
- **Grave: la cuenta de G §3 está mal leída.**
  - G decía «m > 32c, cruce en m ≈ 30–60».
  - Con c ≈ 0,7 (McKay–Wormald), el primer momento muerde desde m ≈ 20 y predice los F de G(m, ½) y su
    pendiente 0,76.
  - Esto refuerza la conclusión de G (no se separa de la referencia), pero cambia su explicación.
- **Menores.**
  - P1(i): Markov da 2n/K, no n/K.
  - P8: de la hipótesis sale hom = m^{o(1)}.
  - P11: necesita h₁ ≥ m₀.
  - La pendiente de ds2 por instancia es 0,81 (no decide).
  - La comparación de m = 48 se apoya en una sola instancia.
  - rm1 sólo queda definida por el código.
  - S: el control de Fs1 es fácil (736 son minimizadores).
  - S: «F lineal» se apoya en dos órdenes.
- **Queda:**
  - P2–P7.
  - P1, P8 y P11, con la corrección menor.
  - Las citas de AKS: textuales y con páginas correctas contra el PDF, sha256 incluido.
  - El rango de McKay 2011 Thm 7.
- **Números reproducidos** con fuerza bruta exhaustiva propia en Julia, en la VM:
  - G a m ≤ 40: 57 de 57 valores de F y 16 de 16 h₁ coinciden. Incluye las instancias de m = 40 que habían
    quedado sin certificado CP-SAT: ahora son exactas.
  - Paley 5 de 5; primalidad 101 de 101.
  - S: h₁ = 15 y 17, F = 12 y 13, y los 16 testigos de F = 10, que antes no tenían certificado.
  - Ningún número medido de G o S cae.

**GB — pendientes del 11/11** (`documentos/factory_2026-11-13/GB/INFORME.md`): 0 bloqueantes, 2 graves, 6 menores.

- **N1:**
  - Los ítems (1)–(2) **quedan**: 2.484 pares (Q, G) con |H| ≤ 20, 0 fallas.
  - «Transporta la obstrucción, no la crea» y la torre **quedan corregidos** (grave G-N1a): hay 74 pares
    con A(Q[G]) < A(G).
  - **N1 usado para excluir gadgets de TC-2 cae en esa forma** (grave G-N1b). Con Q irregular, una
    sustitución de spread 2 es un blow-up por gemelos T[K₂] o T[2K₁] con spr(T) = 1, y ahí la cota de N1 no
    dice nada. Esos blow-ups vuelven a ser candidatos a gadget.
- **G4-S queda**, con un menor de redacción: los regulares con Δ ≤ 1 cumplen (a) y (b) a la vez.
- **Las cuentas de G3 §1.3–1.5 quedan**, con dos menores: la densidad de AKS es ½ exacta, y los umbrales
  son enormes, del orden de m ≥ 10¹⁹.
- **Las herramientas de E (L0, L1, T2, C3, C4, la dualidad de LP_U, T5, C6) quedan.** Menores: C6 supone s > 0
  sin decirlo, y el desvío L¹ de la tabla de E §6 depende del μ óptimo elegido.
- **Números reproducidos:**
  - Conteos de G4-S (M = 4..7) idénticos, más M = 8 completo y un muestreo hasta 40.
  - E §2: 2.013.494 grafos y 84.700 sin banda admisible ≥ m/2, idénticos.
  - Dualidad primal/dual con error ≤ 1,8e−13.
  - Tabla R_V/m de E §6.
  - T2, C3, C4 y L1 en H_r(I_n) con m = 1000 y 2000.

## Pruebas

Corrí las dos en local una vez, el 13/11; las dos terminaron sin error.

PRUEBA: C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe codigo/factory_2026-11-13/GA/GA_prueba.py

- GA: recertifica con su propio CP-SAT (formulación big-M con grado base libre, distinta de la del autor)
  el testigo de S a n = 24. Salida: «h1 = 15 CERTIFICADO; F = 12 CERTIFICADO; RESULTADO: OK», en 10 s.

PRUEBA: C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe -I codigo/factory_2026-11-13/GB/gb_g3.py

- GB: reproduce las cuentas de G3 §1.3–1.5 en 0,6 s, sin escribir archivos. En la VM dio la misma salida.

El cómputo pesado (fuerza bruta de G a m = 40, censos de G4-S y de E) corrió en `erdos3` con 24 hilos por
frente. Todo está bajado a `codigo/factory_2026-11-13/{GA,GB}/`. No queda ningún proceso vivo (`ps`
verificado a las 20:17 UTC).

DOCUMENTO: documentos/factory_2026-11-13/GA/INFORME.md
DOCUMENTO: documentos/factory_2026-11-13/GB/INFORME.md

## Pendiente (fuera de alcance; no bloquea lo entregado)

- Corregir los informes gateados según estos gates:
  - P: P9, (LOC) y la lectura de su rango.
  - G: G1 y §3.
  - C2: N1.
  - CIERRE §6 punto 1: «el gadget no puede ser una sustitución» deja de valer para blow-ups por gemelos con
    Q irregular.
  La regla es que el que continúa corrige; este informe no toca los informes de origen.
- Nuevo candidato a gadget de TC-2 que deja GB: el blow-up por gemelos T[K₂] o T[2K₁] de un terminal de
  spread 1. Medido sólo hasta |H| ≤ 22, sin decidir.
- Gate multiagente: ninguno de estos dos lo es. Subir etiquetas en `MAPA.md`/`AGENTS.md` sigue pendiente.
- G a m ≥ 48: fuera de alcance de la fuerza bruta.
- **VM:** al empezar estaba desalocada. La arranqué a las ~19:02 UTC para el cómputo de esta ola, que la
  ficha manda a `erdos3`, y **la dejé encendida**: las reglas de la ficha dicen no desalocar ni reiniciar.
  No toqué la red.

RESUMEN: Dos revisiones independientes, cada una con código propio, de la ronda de prueba contra gadget y de los pendientes del 11/11. Todos los números medidos se reprodujeron. Cae un enunciado de la prueba (P9) y quedan corregidos el rango de su hipótesis, la lectura del escalado de G y el uso de N1 para excluir gadgets. Las herramientas de E, G4-S y las cuentas de G3 quedan en pie.

ESTADO: gate cruzado (ola 5) listo para integrar
