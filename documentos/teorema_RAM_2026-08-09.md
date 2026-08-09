# Teorema (RAM) — el enunciado completo, condicional, con todas las dependencias

**2026-08-09 (noche).** La redacción de cierre que el plan pedía "si M1+M2 cierran"
(`RAM_switching_flow` §5.3). M1 cerró hoy (sin abierto propio), M2-min quedó
condicional a (H̄-final)+B_spec vía R1/(TD)/TD-X. Este documento fija el enunciado, la
cadena de dependencias con su estatus, y la lista **exhaustiva** de pasadas pendientes.
Etiquetas: **Teorema condicional / dependencias etiquetadas**.

## 1. El enunciado

> **Teorema (RAM) [condicional].** Existen `δ ∈ (0.02, 0.131)` y `m₀` tales que, si
> todo host `(1+ε₀)`-casi-regular denso de orden `m ≥ m₀` satisface
> **(H̄-final)** (`P(β̃_J > m^{−γ'}) ≤ m^{−C}` a órdenes constantes, con `C > c+¼`) y
> **B_spec = O(1)**, entonces
> ```
> f(n) ≥ (½+δ)·log₂ n − O(1)   para todo n.
> ```
> Primera cota inferior de `f` cuyo mecanismo no es Ramsey; supera el piso heredado
> `0.5192·log₂n` (GNNW 2024) para todo `δ > 0.0192`.

## 2. La cadena, pieza por pieza

```
 1. Normalización (N1/N2): WLOG casi-regular denso        PROBADO   (AKS Teor 1.2 + complemento)
 2. Cuatricotomía de host → tricotomía                    PROBADO/CITADO/VALIDADO
    · d ≤ m/y: Turán                                      PROBADO (2 líneas)
    · rendija: 𝓗-conteo                                   CITADO (MW 1991) + kernel (Q); CR2' ✓
    · CLT-ralo: umbral yd/m ≥ ln y/2                      PROBADO (dado W1); cadena idéntica
    · denso balanceado: la cadena principal ↓             el caso central
 3. Umbral de swaps + álgebra (retículo de suma par)      PROBADO Y MEDIDO
 4. Teorema T v2: A1 (F ≥ ηm, listo) ∨ E[Z] = Ω(y²)       PROBADO
 5. Clausura: Lemas P/E/E1 + dirección por unión          PROBADO (excepción → A1)
 6. Flujo: identidad + telescopio destino-agregado (M1)   PROBADO; presupuesto cierra con
                                                          subidas triviales (K < 2/(1−ν'))
 7. M1-desc (bajadas por nivel)                           REDUCCIÓN a 5 + (Q) con
                                                          multiplicidad Θ(t²); ley medida
 8. Último escalón (M2-min): Σ N₁(S) sobre 𝒲              la pieza central ↓
 8a. Reducción a cocientes (Q) host/sub-host              PROBADA (identidad, ensamblaje §1)
 8b. (Q) capas mod-2 y mod-q                              PROBADAS cond. (H̄-final)
                                                          (Ψ, W1-q, H-cola layer-cake)
 8c. (Q) gaussiano ⟸ (TD)                                 PROBADO (R1: switching de
                                                          gemelos-sobre-core, sin residuo)
 8d. (TD) ⟸ energía (H_w) + H-cola                        PROBADO cond. (TD-X exacto 0/200;
                                                          intercambio de sumas + C-S por peso;
                                                          ε = O(m^{−½}))
 8e. S1 (parámetros del sub-host)                         PROBADO (Lema S1, todo par, 0/2400)
 9. (H̄-final) + B_spec = O(1)                             LAS HIPÓTESIS — medidas a favor
                                                          (C_emp 3.2–3.8 vs 0.8; B_spec ≤ 1.0)
10. Paridad / factibilidad de targets                     PROBADO (única degeneración; la
                                                          ventana-1 la evade)
```

**Respaldo empírico transversal** (criterios prefijados, todos CUMPLEN): (Q) = 1
exhaustivo (CQ1/CQ2 10/10) · (TD) z² ≈ 1 con contraejemplo separado 3× · tilt = 1 ·
ley de bajadas 0.3(t/y)² universal · fosos sólo en Φ=2/c≳1 (fuera de ventana) ·
𝓗-conteo 1.014 · S1 margen 100× · escalamiento (H̄-final) acelerando.

## 3. Lo que falta para quitar el "[condicional]" o publicarlo — exhaustivo

**Las hipótesis (ideas):**
- **(H̄-final)**: probarla (candidata: no-step/P27b, tipo Frieze–Kannan) **o** publicar
  condicional. Es LA hipótesis; todo lo demás es técnica.
- **B_spec = O(1)**: hoy es hipótesis medida; la rama `B_spec` grande debería caer en
  estructura (A1/N5) — costura declarada, no escrita.

**Las pasadas (molienda, sin ideas nuevas):**
- (TD): constantes de §2 de `TD_formal` (bordes de universo, estratos, variación |Π|).
- Energía (H_w) en el piso: cerrar `Σ_{|J|=w} S_J² ≤ C(m,w)·O(1)` desde
  `Hw_cuantificada` (momentos + B_spec).
- S2 (a ∼ b, pasos dobles) y S3 (arcos menores/Q₀): plantillas declaradas.
- Suma sobre plantillas (margen η, Lema E/E1): escribir la cuenta agregada.
- Entrada blanda `P(Φ ≤ Ky)` (Berry–Esseen por coordenada) y cola Warnke de M1.
- `λ ↔ B_spec` (rango ≤ 3): cálculo corto.
- Pasada final de constantes del telescopio (K = 1.5) y del balance `ν, ν', c*`.
- Banda rala: patrón-pesos del 𝓗-conteo en host determinístico (mismo kernel (Q)).

## 4. Cómo se publica

Encuadre (nota `piso_GNNW`): *primera cota inferior de `f(n)` cuyo mecanismo no es
Ramsey* — comparación explícita contra `0.5192·log₂n` (GNNW) y contra el techo
`(2+o(1))·log₂n` de toda la ruta Ramsey (Erdős 1947): #82 **requiere** un mecanismo
no-Ramsey y éste es el primero. La versión condicional es publicable por sí misma si
(H̄-final) se enuncia como conjetura con su evidencia de escalamiento (el patrón
Alexeev–Mixon de declaración de IA aplica). El núcleo (M2-min/(TD)) es el caso base de
T1-débil: el mismo teorema, fortalecido, es el camino a #82.
