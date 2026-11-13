# Ola 4 — TC-2 y endgame Q: prueba contra gadget (P, G, S)

Frente único con tres sub-frentes: Claude Code (claude-opus-5-5), 13/11/2026. Cerrado a las 18:53 UTC por
decisión delegada de Ariel (venció el plazo de 120 min), con lo certificado hasta ese momento. Todo sin
gate. #82, TC-2, Q y EST_σ siguen abiertos; nada sube de etiqueta.

Rutas: las de la ficha con `<frente>` en mayúscula (`P`, `G`, `S`). Las variantes en minúscula que el
encargo marcaba como inexistentes no se crearon. No había código previo de la ola en otra ruta.

## Lo hecho

**P — Prueba** (`documentos/factory_2026-11-13/P/INFORME.md`; lo trabajó un subagente, sin cómputo).
- AKS (arXiv:0710.2106v2) leído del PDF. Citas textuales con página: Thm 1.2, 1.3, 1.4 y Prop 1.5 (p. 2;
  construcción en p. 11), Prop 2.1 (p. 3), Prop 2.2 con su prueba (p. 4; el PDF la encabeza por error
  «Proof of Proposition 2.1»), Lemas 2.3, 2.5 y 3.2, Remark 1 y 2, y §4 (pp. 11–12). El PDF está en la
  carpeta.
- Ninguna de las formas (a), (b) no trivial ni (c) cerró. Lo que quedó:
  - Probado: la técnica de AKS es un halving unilateral de Δ y no se traslada al spread, que es
    bilateral; la barrera es `H_r`.
  - Probado: el endgame en ventana multiplicativa equivale a la cota polinomial de EFS, y por Thm 1.4 es
    falso para γ > ½.
  - Probado: #82 equivale a la forma (a) aplicada a spread lineal.
  - Probado: clases con F ≥ m^γ (grafos sin estrellas inducidas, grafos de líneas, R ∪ M con R unión de
    cliques).
  - Hueco nombrado para (b): (H-b).
  - Secundario: «h₁ ≥ m/2 en spread 2» es **falso para m grande, condicional** a la hipótesis nombrada
    (LOC), con el cruce estimado en m ≈ 512.

**G — Gadget** (`documentos/factory_2026-11-13/G/INFORME.md`; código y datos en `codigo/factory_2026-11-13/G/`).
- Cinco familias definidas sin ambigüedad. Las cuatro de spread ≤ 2 son primas en todas las instancias,
  así que no son sustituciones.
- F certificado por CP-SAT en modo decisión, más el B&B de D2, a m = 16, 24, 32 y 40, con 4 instancias
  por orden. A m = 48 hay certificados parciales.
- Por el criterio fijado antes de medir, `ds1` (grados en {d, d+1}) es **candidata a F sublineal
  (Medido)**: pendiente log-log 0,70 y F/m de 0,59 a 0,45.
- **No se separa de G(m, ½)**: la referencia tiene pendiente 0,76 y F/m menor en cada orden.
- La ley asintótica es **Condicional** a (LOC) de P: F ≤ m^{4/5+o(1)}.
- Paley menos un matching queda descartada: F ≈ q/2.
- Segundo hito: h₁/m entre 0,81 y 0,67 en `ds2`.

**S — Buscador** (`documentos/factory_2026-11-13/S/INFORME.md`; código y datos en `codigo/factory_2026-11-13/S/`).
- Buscador nuevo: 2-swaps que preservan grados, siembra desde cuatro familias y 2000 pasos por arista.
- **Control de poder parcial.**
  - Pasa: reencuentra los mínimos exhaustivos de T a n = 10 y 11 y el del censo de D, en 7 u 8 de 8
    semillas.
  - **No pasa `Q_t`** a n = 16 y 20: queda en n/2 + 1, como D2. Probé tres variantes y las tres
    fallaron. Por eso todo lo medido es cota superior de búsqueda.
- Medido:
  - h₁ en spread 2: 15 a n = 24 y 17 a n = 28, con los testigos certificados por CP-SAT.
  - F en spread 2: 10 a n = 24; T tenía 9, así que acá el instrumento rinde peor.
  - F en spread ≤ 1: 10 a n = 24.
  - Los dos valores de F son exactos por B&B, sin certificado CP-SAT.
- Cortado: F a n = 28 y todo n = 32.

**Infraestructura.**
- La VM estaba desalocada al empezar. La arranqué una vez, a las 15:45 UTC.
- El SSH no entraba porque cambió la IP pública de la PC. Usé `az vm run-command` hasta que Ariel
  autorizó agregar la IP nueva a la regla del NSG; se aplicó una vez y no la volví a tocar.
- Todos mis procesos en la VM quedaron detenidos y verificados con `ps` a las 18:53 UTC. La VM no la
  desaloqué yo.
- Todos los datos y logs están bajados en `codigo/factory_2026-11-13/{G,S}/`.

## Pruebas

Recertificación CP-SAT de los dos testigos de S (n = 24 y 28), comparada con los certificados guardados. En
la PC local tarda unos 36 s (dos workers) y no escribe archivos.

PRUEBA: C:\Users\ArielLevy\AppData\Local\Python\pythoncore-3.14-64\python.exe codigo/factory_2026-11-13/S/S_verifica.py

Resultado local: código de salida 0. h₁ = 15 y F = 12 a n = 24, h₁ = 17 y F = 13 a n = 28; coinciden.

Los certificados de G (`codigo/factory_2026-11-13/G/datos/cert_*.csv`) se corrieron en la VM. A m = 32–48
cuestan de minutos a una hora por instancia, así que no se declaran como PRUEBA re-ejecutable.

DOCUMENTO: documentos/factory_2026-11-13/P/INFORME.md
DOCUMENTO: documentos/factory_2026-11-13/G/INFORME.md
DOCUMENTO: documentos/factory_2026-11-13/G/CRITERIO.md
DOCUMENTO: documentos/factory_2026-11-13/S/INFORME.md
DOCUMENTO: documentos/factory_2026-11-13/S/CRITERIO.md

## Pendiente (no bloquea lo entregado; detalle en «Falta para la próxima ronda» de G y S)

- G: F certificado a m = 48, 56 y 64. Quedaron cortados y no son valores; hay cotas inferiores por
  testigo: `ds1` ≥ 20, `rm1` ≥ 21, `ds2` ≥ 20, G(m, ½) ≥ 20. Falta certificar por CP-SAT `rm1` m = 40
  (s1, s2, s4), `ds1_m40_s3` y Paley.
- S: F en spread 2 y en spread ≤ 1 a n = 28, y los tres modos a n = 32 (unas 4 h por modo). Falta el
  certificado CP-SAT de los testigos de F a n = 24.
- S: el poder contra agujas (`Q_t`) sigue sin cumplirse. Hace falta otra energía u otra vecindad.
- P: (LOC) es el insumo que convertiría en teoremas P9 y P10 (y G1). Está fuera del rango de McKay
  2011 Thm 7.
- Nada de esta ola tiene gate. El gate cruzado es la ola siguiente (`ola-05-gate-cruzado.md`).
- `.temp/ola4/vm.py` es el ayudante de `run-command` usado para la VM. Queda como herramienta local, fuera
  del repo de código.

RESUMEN: Tres frentes contra el núcleo #82. La prueba (P) no cerró la cota inferior de F, pero dejó las citas exactas de AKS y una hipótesis nombrada que haría falso h₁ ≥ m/2 para m grande. El gadget (G) muestra familias de spread 1 y 2, no sustituciones, con F certificado hasta m = 40 que baja como m^0,70, aunque sin separarse todavía de un grafo aleatorio. El buscador (S) reencuentra los mínimos exhaustivos conocidos pero no la obstrucción Q_t, así que sus mínimos (h₁ = 17 a n = 28) quedan como cotas.

ESTADO: ola 4 (TC-2 y endgame Q) listo para integrar
