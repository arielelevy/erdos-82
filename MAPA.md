# MAPA — Erdős #82 (mapa de decisión, SÓLO VIGENTE)

**Interno: orienta el trabajo.** Sólo estado vigente y decisiones abiertas. Se REESCRIBE
cuando cambia el estado; no se apila. El MAPA previo (591 líneas, con todo el detalle de
(RAM) y R1 hasta el 20/08) quedó verbatim en `historia/mapa_archivo_2026-08-21.md`; el
anterior en `historia/mapa_archivo_2026-08-15.md`.

**Orden de lectura**: `CLAUDE.md` → `paper/PLAN_unificado_2026-08-21.md` → esto →
`PARA_EL_QUE_SIGA.md` (los entierros con certificado) →
`historia/claude_jornada_2026-08-20_21.md`.

---

## 1. Dónde está el proyecto (2026-08-21)

```
LÍNEA               ESTADO                                        QUÉ FALTA
(RAM)               CERRADA 16/08 — capeada por hom <= 2log2 n    sólo la vara (VM) para T2
paper A (spread)    LISTO, gateado 2 veces, 11 pp                 decisión de envío de Ariel
paper B (R1/Ramsey) SUSPENDIDO por su gate (17 bloqueantes)        reescribir el marco
paper unificado     PLAN escrito, es el destino                   el paso 2 del lema ventana
R1 (marco C-Ramsey) vivo como fuente de material, no como paper    el BALANCE de clases
```

**La decisión del 21/08 (Ariel)**: unificar A y B en un solo paper e ir por lo inédito
aunque lleve más tiempo. El hilo: *el problema se reduce a una contracción de spread; la
contracción exige segundo orden; el segundo orden funciona en los extremales conocidos y
tiene una obstrucción identificada (matriz → tensor) en el caso general.*

## 2. El frente activo: el Lema L2.2-ventana

`documentos/L22ventana_paso1_2026-08-21.md`. Es el único abierto del paper A y **el de
mayor valor esperado del tablero**: si sale, el teorema de tipos deja de ser condicional
⟹ *«#82 vale con cota polinomial para toda la familia de construcciones extremales
conocidas»*, y además paga el condicional del paper type-based ya enviado.

```
PASO 1  el cambio de medida ventana -> homogéneo cuesta e^{O(L^2)}     PROBADO 21/08
        (kernel aditivo: de (f_u+f_v)^2 sólo 2 f_u f_v no es aditivo,
         y |sum A_uv f_u f_v| <= k^2 w^2/8 = L^2/8)
        verificado exhaustivo k=5,6: residuo/L^2 = 0,009-0,031, no crece con k
PASO 2  max_d [ e^{g(d)} Pr_q[deg=d] ] <= C k^{O(1)} p_k(q)            ABIERTO, aislado
        cuenta gruesa favorable: el exponente neto es cuadrático en ||delta||_2 con
        coeficiente principal NEGATIVO, máximo O(L^2) => debería ser lectura de LW + álgebra
ALCANCE vale para kernels ADITIVOS (= AKS, Dyson-McKay = el modelo del teorema de tipos);
        para W Lipschitz general el término no aditivo no es sólo f_u f_v
```

## 3. Los abiertos que SON el problema

```
(P)  el paso uniforme: existe rho > 1/2 constante tal que todo grafo con spread > 1
     admite un (rho, 1/2)-step?                      evidencia: r* >= 0,70 certificado
(Q)  el endgame: todo grafo de spread <= 1 en m vértices tiene F = omega(log m)?
     (= #82 localizado; con gamma > 0 polinomial la reducción da f >= n^c)
(bal) el BALANCE de clases de patrón: (M4-j3) <== sum_{|W|=4} f_W^3 = O(m^2 polylog),
     de un solo lado. Es el núcleo de R1 y el objeto que ninguna herramienta espectral ve
```

⚠ **`r*` está sin decidir**: a presupuesto normalizado (~1 paso/arista) la serie adversarial
es PLANA en `0,750 = ¾` (la aritmética del borrado dirigido); con `1,5–2×` más presupuesto
baja a `0,700`. La evidencia **no separa** `¾` de `2^{−1/2}`. Lo decide presupuesto `≥ 2`
pasos/arista a `m ≥ 32` (VM).

## 4. Correcciones del 21/08 — leer antes de usar el corpus R1

1. **`B_spec` global NO está refutada en clase**: el contraejemplo `2com` tenía bug de
   construcción y, bien construido, está fuera de clase con certificado (clique 26 vs cap
   25). La cadena de casi-gemelos vuelve a UNA hipótesis. `GATE_paperB_2026-08-21.md` §1a.
2. **`(ND-w)` de tamaño resuelto por richness de KSSS**; el Lema 2 (Turán) dominado. «El
   hueco `w≥3` es EL frente» RETIRADO: el frente es el balance.
   `KSSS_s41_richness_2026-08-21.md`.
3. **El WLOG C-Ramsey tiene cap potencial en `C`** (las constantes degradan: `κ_max` 0 →
   0,074 → 0,130 a `C` = 2 → 2,5 → 3 contra escape 0,237).

## 5. Enterrado con certificado — NO REABRIR

```
del proyecto viejo   cruce modular (techo rho ~ 1) · N_{>=7} >= 31 · Fourier L1 sobre Z4 ·
                     lift de Gallai · (H)/floor(m/2) · dicotomía métrica de T1 ·
                     ruta algorítmica · 13+2 herramientas clásicas
de (RAM)             DRC e incremento de densidad · cancelación de signos ·
                     pivotes+increment como palanca de techo · bancos para subir delta* ·
                     quitar gemelos de T1 vía bancos · matar a Schur · Chuffed ·
                     subir l/y (no alcanzable) · re-derivación barata de (TD) (tres rutas
                     -> m^{c-1/2}: delta y la cancelación son la misma moneda)
de R1                (P-2) por Fourier (4 rutas, pérdida exponencial en y) · familia
                     SECUENCIAL (pinch de bits + holgura y^{3/2} => pide f >= N^{2/3}) ·
                     no-hay-local (gadgets 2^{-ky}) · método polinomial (Chevalley-Warning:
                     falla por conteo de variables) · K(q)-al-revés (vacía para C >= 0,76) ·
                     Prömel-Rödl como caja negra (c2 <= c1)
del paper A/B        el paso suave no-graphon (Esquema: dos términos Theta(sigma sqrt m)) ·
                     B3 por anidación (falso: es el preorden vicinal clásico) ·
                     A1 como reemplazo de (A) (confunde conteo con existencia)
```

## 6. Otras líneas vivas (sin trabajo asignado)

- **La vara de (RAM)** (`(H_w-cond)`): lo único que reabriría T2 a incondicional. Cómputo:
  la DFT de la transferencia a `w ≥ 2`. VM.
- **La arquitectura de bloques P–R**: primitiva validada 100/100 (sumas vs bits), steering
  `Θ(√ω)` medido, pipeline hasta spread 2. Su abierto es (B), el mismo de siempre.
  ⚠ El gate B mostró que no reemplaza (A) (conteo vs existencia). `R1_PR_*`.
- **`k`-swaps / C4**: el descenso local sobrevive a la banda (`k=3` da 100 % a `m=256,
  y=17`); la enumeración completa topa en `k=4`.
- **(BOOT′ v2) / T1-RLCD**: retomables. Archivo del MAPA §4octies/§5.

## 7. Reglas de este archivo

- Sólo lo vigente; se reescribe al cambiar el estado.
- Cada afirmación apunta a la nota donde vive su prueba o medición.
- Las jornadas van a `historia/`; el plan de paper manda en `paper/PLAN_unificado_*`.
