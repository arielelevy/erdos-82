# ESQUELETO — Paper B: «Regular induced subgraphs of Ramsey graphs»

> ⛔⛔ **SUSPENDIDO POR EL GATE B (21/08) — `documentos/GATE_paperB_2026-08-21.md`.**
> 17 bloqueantes, 43 graves, 14/14 verificaciones confirmadas y ninguna refutada. **Lo que
> falla es el MARCO, no la redacción**: B2 está dominado por KSSS §4.1 (richness), B3 es
> falso como identificación (hay que reescribirlo sobre el preorden vicinal clásico, que no
> es nuestro), B5 sólo vale a `y=3`, B5' aplica KSSS 10.1 fuera de sus hipótesis, el `⟺` de
> B8 es falso, A1 confunde conteo con existencia, y «espacio de probabilidad idéntico» (A2)
> es falso en las dos coordenadas.
>
> **Lo que SOBREVIVE y podría ser un paper MUCHO más chico** (género «obstrucción
> identificada», 8–10 pp, y con reescrituras pendientes):
> ```
> la dualidad de momentos  Sigma T_j^p = Sigma T_p^j                      Probado (elemental)
> la descomposicion        Sigma T3^4 = matricial + D                      Probado (conteo)
>                          ⚠ la parte matricial hay que REESCRIBIRLA: la cadena
>                          |Sigma' rho^3| <= sigma_max^2 usa la matriz CRUDA
> (M4-j3) reducido         <== Sigma_{|W|=4} f_W^3 = O(m^2 polylog), UN lado
>                          ⚠ el <=> es FALSO (contraejemplo medido); queda <==
> Schur nivel 2            sigma_max(pares)^2 <= m sigma_max(filas)^2       Probado
> Lemas E1/E2              deslocalizacion gratis / sin hipotesis a lambda <= m^{3/4}
> EL HALLAZGO MEDIDO       el 2o momento es CIEGO a los adversariales de j=3 (2o exactamente
>                          generico, 4o inflado 21x) => ninguna herramienta espectral los ve
> el mapa negativo         los entierros con certificado que el gate NO tumbo
> ```
> **Antes de re-planear B, en orden**: (1) leer KSSS §4.1 completa —puede reordenar el mapa
> entero, porque `(ND-w)` en su forma de tamaño parece resuelto ahí—; (2) reescribir las
> piezas tumbadas; (3) recién entonces decidir si hay paper y sobre qué eje.
> **Mientras tanto el esfuerzo va al paper A (listo) y a la matemática abierta.**
> Lo que sigue queda como REGISTRO de lo que se planeaba antes del gate.

# (pre-gate) ESQUELETO — Paper B

> **Estado: esqueleto v0 (2026-08-20), construido del corpus R1 del 16–20/08.** ⚠ A
> diferencia del paper A, **B NO tiene gate de unidad todavía** (las notas fuente pasaron
> criterios prefijados y varios gates parciales, pero no la pasada enunciado-por-enunciado
> del formato A). **Obligatorio antes del LaTeX: gate B.** Política de solapamiento con A:
> la retención/selección cuadrática viven en A y acá se CITAN; B es el lado Ramsey.

---

## 0. El pitch y el posicionamiento

La línea «induced subgraphs of Ramsey graphs» (Erdős–Szemerédi; Prömel–Rödl; Shelah;
Bukh–Sudakov; Kwan–Sudakov; **KSSS/Erdős–McKay**) estudia la riqueza de los C-Ramsey.
**El capítulo de subgrafos REGULARES no existe** (chequeado 20/08: sólo el problema #82
en erdosproblems y el paper DM-2026 de números de Ramsey, que es otra pregunta). B lo
abre: por la dicotomía `F ≥ max(ω,α)`, **#82 es WLOG una pregunta sobre C-Ramsey** — y
todo el arsenal de esa línea (rango robusto, anticoncentración, switchings promediados)
es exactamente el que la pregunta pide. El paper aporta el marco, una familia de
resultados exactos y condicionales, los entierros con certificado, y el programa con sus
dos núcleos abiertos aislados.

## 1. La tabla de enunciados (el contrato — todo contra CLAUDE.md al 20/08)

```
#    enunciado                                                    etiqueta
B1   Dicotomía: F ≥ max(ω,α) ⟹ WLOG hom ≤ C·log₂n                Probado (trivial, marco)
B2   Lema Turán (w=1): min(d, m−1−d) = Ω(m/log m) salvo O(δm+s)   Probado
B3   N(u) ⊆ N(v) ⟹ u ≁ v; toda cadena de anidación es             Probado
     independiente ⟹ anticadena ≥ m/hom
B4   Identidad de clases de patrón (imagen lineal de un           Probado (verif. exacta)
     hipergeométrico multivariado)
B5   Degeneración mod 2 ⟺ clase de switching de ∅/K_n             hecho CLÁSICO (Seidel,
     (⟹ hom ≥ ⌈m/2⌉: la consecuencia para F)                      two-graphs) — CITAR;
                                                                   nuestra: la consecuencia
B5'  Versión ROBUSTA: C-Ramsey está Ω(m²)-lejos en edición de     Probado (aplicación de
     los degenerados rank-2                                        KSSS Lemma 10.1 + 10.4)
B6   La familia F₂: coef. de Fourier del perfil = m − 2wt(⊕r);    Probado
     paridad inducida (⊕r = 0 ⟹ G[W] par), j-paramétrica
B7   Dualidad de momentos Σ T_j^p = Σ T_p^j; descomposición       Probado (error 0, int64)
     ΣT₃⁴ = matricial(σ_max) + D, D = 24Σ_{|W|=4}(mf_W)³;
     Schur nivel 2 (σ_max(pares)² ≤ m·σ_max(filas)²)
B8   ⟹ (M4-j3) ⟺ Σ_{|W|=4} f_W³ = O(m²polylog), UN SOLO LADO     Probado (la reducción);
                                                                   el blanco: ABIERTO
B9   Deslocalización: E1 (λ²v(u)² ≤ (B²)_uu) y E2 (λ ≤ m^{3/4}    Probado
     ⟹ conteo de pares escondibles O(m·polylog) sin hipótesis)
B10  Cadena de casi-gemelos (modularidad + deflación + Markov     Probado CONDICIONAL a
     + tr(X⁴) ≤ λ²m²): #casi-gemelos = O(m)                       B_spec-defl + perfil + p₀
B11  Techo y ≲ 1,3·√m (el blanco de Fourier es no-vacío sólo      Derivado + verificado
     bajo el piso de fluctuación)                                  exacto
B12  Ventana débil de densidad: hom ≤ C log₂m ⟹ densidades en     Probado (aplicación
     [q̄₀(C), 1−q̄₀(C)], q̄₀(2,5) ≈ 3,5·10⁻⁴                        ES/Liu explícito)
B13  ENTIERROS con certificado: (P-2) por Fourier (4 rutas con    Probados (certificados
     pérdida exponencial); familia secuencial (pinch + holgura     en notas; van como
     y^{3/2} ⟹ pide N^{2/3}); no-hay-local (gadgets 2^{−ky});      sección de obstrucciones
     método polinomial (conteo de variables); K-al-revés vacía     — el mapa negativo es
     para C ≥ 0,76                                                 contribución)
B14  Contabilidad del switching: lema de patrón prescrito         Probado (tol 0) +
     (tol 0); sumas de columna ⟺ spread ≤ k (tol 0); ley del      Derivado+Medido (4 %)
     exponente 1 − ln N/ln C(m,y) ≈ ln2/ln(m/y) → 0
E1   Ley de intercambio Q(hom) (hundir el conteo cuesta hom       Medido (CP-SAT
     lineal); (B) sobrevive a su adversario propio; tensor j3     certificado, criterios
     (2º momento ciego, 4º inflado 21×); ventana adversarial      prefijados; TODAS las
     min-hom (afeite aditivo, no aplana)                          salvedades de las notas)
A1   Arquitectura de bloques P–R (sumas no bits, 100/100 vs       Esquema + Medido (nube,
     0/10; steering Θ(√ω); pipeline hasta spread 2)               steering, pared c_k)
A2   La conexión KSSS: espacio de probabilidad idéntico; las      lectura + Derivado
     seis correspondencias; los dos gaps (dimensión, escala)      (la tabla del mapa)
(P2) el abierto central: anti-alineación F₂ a j=4 (B8) /          ABIERTO = el programa
     (B)-conteo local / B_spec-defl / ventana fuerte
```

**Nada Medido se enuncia como teorema. B5 cita a Seidel. B10 lleva sus TRES condicionales
en el enunciado. La ventana FUERTE se presenta como hipótesis equivalente-en-dificultad a
mejorar tasas biased-Ramsey (con la prueba de esa equivalencia-de-género de
`ventana_Kq_alreves`).**

## 2. Estructura de secciones

1. **Intro**: #82; la dicotomía B1; el pitch (el capítulo regular de la línea Ramsey);
   resumen de contribuciones con etiquetas.
2. **El marco y los lemas exactos**: B2–B6 (con Seidel citado), la familia F₂ como el
   objeto único (`j=1` Turán / `j=2` gemelos / `j≥3` el hueco cualitativo — la relación
   de equivalencia que se pierde).
3. **La dualidad y el aislamiento del núcleo**: B7–B8 — momento⇄nivel una sola escalera;
   el 4º momento del 3-tensor aislado en anti-alineación `j=4` de un lado; los dientes
   medidos (los adversariales viven 100 % en `D`; la versión absoluta falsa hasta en gnp).
4. **Casi-gemelos y el espectro**: B9–B10 + `B_spec-defl` como el condicional (con el
   contraejemplo `2com` y la deflación); B5' (la anti-degeneración robusta vía KSSS).
5. **Los techos y las ventanas**: B11, B12, y la ventana fuerte como pared con nombre.
6. **Obstrucciones (el mapa negativo)**: B13 — por qué Fourier, secuencial, local y
   polinomial no pueden; el corolario estructural: sólo métodos globales.
7. **Los métodos globales**: B14 (switchings, con KSSS §1.2.4 como pariente probado del
   promediado) y A1 (bloques) como programa; la contabilidad y lo medido.
8. **La conexión KSSS** (A2): la tabla de correspondencias; qué transporta y qué falta
   (dimensión, escala).
9. **Evidencia computacional** (E1): metodología (criterios prefijados, CP-SAT sólo
   óptimos, controles de poder — y las cinco mordidas del greedy como lección de método,
   que es publicable en sí).
10. **El programa**: (P-2) en sus tres formas equivalentes; qué lo probaría.
11. Related work · Open problems · Declaración de IA · Datos/código.

## 3. Lo pendiente ANTES del LaTeX de B (en orden)

1. **GATE B** (formato A: referees por sección + verificadores; no negociable).
2. Barrido de prioridad restante: la identidad de clases (¿folklore hipergeométrico?),
   la dualidad (sin claim, pero buscar el nombre estándar si existe), B3 (folklore
   probable — sin claim), la ley de intercambio (nuestra).
3. Decisión de alcance (Ariel): ¿B lleva la arquitectura de bloques completa (§7) o la
   deja en 2 páginas como programa? (El pipeline medido es atractivo pero agranda la
   superficie de ataque.)
4. Los `hom` sin certificar que B cita (2com/4com a m ≥ 1024, mult2) — VM, o degradar
   esas celdas a «greedy-only» explícito en las tablas.
5. LaTeX → gate final de B → resumen → decisión.

## 4. Riesgos declarados

- B es paper-programa: la crítica «mucho mapa, poco teorema final» es esperable — la
  respuesta es la densidad de lemas exactos (B2–B12) + el mapa negativo con certificados
  (género que la comunidad valora: cf. la recepción de los entierros en anticoncentración).
- El solapamiento con KSSS hay que manejarlo con generosidad total de crédito (ellos
  probaron el escalar; nuestra tabla lo dice en cada fila).
- Varios Medidos dependen de la VM caída para su versión asintótica — las tablas van con
  los tamaños reales y sin extrapolar.
