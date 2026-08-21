# Segunda revisión: validación del esqueleto contra las fuentes internas — 2 errores nuevos, 11 afirmaciones confirmadas

**2026-08-16.** Auditoría enunciado-por-enunciado del `RAM_esqueleto_2026-08-16.md`
**contra los `.md` del repo y los resultados numéricos**, como pide la regla del proyecto
antes de cualquier envío. Método: para cada afirmación cuantitativa, buscar su fuente y
comparar.

---

## A. ERRORES NUEVOS (los dos son de conteo propio, el género más fácil de exagerar)

### A4. ⚠⚠ "Siete veces" los pisos de fluctuación — NO se puede enumerar

§1.4 afirma: *"Siete veces en este trabajo una cota resultó insatisfacible por estar
debajo de un piso de fluctuación"*. **Al buscar las siete, el conteo no cierra**, y peor:
**mis propios documentos se contradicen** sobre el número.

```
L22_ventana §5 (línea 330):   "La lección, CUARTA vez"
L22_ventana encabezado:        "QUINTA vez"        ← lo edité después, sin re-contar
L22_ventana §2quater(c):       "la SEXTA aparición"
huecos_medidos (HG3):          "el SÉPTIMO piso"
```

**Lo que sí puedo documentar con precisión — cuatro:**

1. **PL1**: la hipótesis por-instancia `β_c ≤ β₂^{|c|/2}` del rebanado, insatisfacible
   porque el piso CLT es plano en el orden (`integracion_RAM` §1; el propio documento dice
   *"PL1 fue el primero"*).
2. **El apretón de L2.2** aplicado a `Q`: por debajo del piso **diagonal** `2^ℓ/n`
   (`L22_ventana` §1).
3. **`γ_T` en el paso (2) de L2.2′**: re-importó exactamente la hipótesis de PL1 — **y es
   el caso "dentro del lema que reparaba la anterior"** (`L22_ventana` §2quater(c)).
4. **La exención de (SMOOTH)/E.2/ensamble**: suponía decaimiento donde hay piso (HG3,
   medido plano en cuatro escalas).

Las numeraciones "quinta/sexta/séptima" de mis notas **cuentan también criterios mal
calibrados**, que son **otro género** (una barra mal puesta no es una cota debajo de un
piso). ⟹ **Corregir §1.4 a "cuatro veces", con la lista.** Cuatro con nombre y fuente es
más fuerte que siete sin poder enumerarlas.

### A5. ⚠ El rango "el objeto decrece 6–12×" no cubre lo medido

§1.2 dice que el objeto real decrece `6–12×` mientras la cota crece `8×`. Lo medido:

```
HG10 (ω simplificada, m=28):   0,047 → 0,010     4,6×
HG11 (ω simplificada, m=30):   0,0426 → 0,0036  11,8×   gnp
HG11 (ω simplificada, m=30):   0,0605 → 0,0102   5,9×   bloques
HG13 (ω REAL, m=28):           0,104 → 0,024     4,4×   gnp
HG13 (ω REAL, m=28):           0,093 → 0,0001  ~930×    bloques
```

El rango real va de **4,4× a ~930×** según la medición y el host. **Escribir "el objeto
decrece (4–12× en las celdas comparables, y más en algunas)"**, o citar una medición
concreta. Como está, el rango es a la vez **demasiado angosto por abajo** (hay 4,4×) y
**arbitrariamente recortado por arriba**.

---

## B. Afirmaciones CONFIRMADAS contra fuente (11)

| afirmación del esqueleto | fuente verificada |
|---|---|
| piso `0,5193` de GNNW vía `R(k,k) ≤ 3,7992^k` | `GNNW_lema11_blindaje` §4(B): `1/h(1) = 3,799202739…`, vara `0,5192925756` |
| `δ* = 0,0356` (sup en `γ`) | `estado` §0bis(D): `sup_γ δ* = 0,035596` |
| `T2 = 0,5224`, excedente `+0,0031` | `dicb_balance_corregido.py`: piso `0,52238`, `−g = 0,00309` |
| `q⁺ = 0,570` y que el óptimo **no** es interior | misma corrida: el piso crece al angostar; lo fija `K(q⁺) ≥ ½+δ` |
| `ε₀ ∈ [0,0440, 0,068]` | `NOTACION` §1, derivado de `δ ≤ 2γ₀` y de la tasa del banco |
| `n₀ ≥ 2^45` dominado por el ensamble | `RAM_cierre` §2 (fila del ensamble) |
| `λ = 2,5` a `0,01 %`; `2,6 %` en toda la banda | `estado` §0bis(D), líneas 516–522 |
| el piso sube `1,7×` más rápido que `δ*`; ventana `8,2 %`; salto CGMS→GNNW `4,8 %` | `teorema_RAM` §0.16 y `estado` §0bis(E) |
| adversario con `B_spec = Ω(m^{0,45})` (fuera de clase) | `ramas_Hfinal` Rama A §1 |
| Schur pierde `√m` (`‖H‖_F/λ_max = √m/3`, 4 escalas) | `RAM_simplificacion` §2 |
| pedido externo `R(k, 2,56k) ≤ 7,106^k` | `estado` §0bis(D) |
| P1-puro exacto hasta `k = 8` | `estado` §0ter |
| la cota `ρ^{|T|}` pierde `27–255×` | `e2_reparacion_vm.jl`, columna "factor" |
| re-centrado por pares `19×` (75,78 → 3,99) | `hg12.log` |

## C. Consistencia interna del esqueleto

- Los números de la §2 (Resultados) y los de la §4 (límites) **no se contradicen**.
- Las etiquetas de cada lema coinciden con las del `RAM_cierre` §2 actualizado.
- El checklist de salida coincide con el estado real de los ítems.
- ⚠ **Salvo A4 y A5**, no encontré ninguna afirmación sin fuente.

---

## Veredicto

El esqueleto **está sustancialmente validado**: 14 afirmaciones cuantitativas verificadas
contra su fuente, y dos errores de conteo propio. Los dos son del mismo género —
**exagerar un recuento de nuestro propio trabajo** — que es justamente lo que un revisor
verifica primero porque es barato de chequear. Ambos se corrigen bajando el número a lo
enumerable.
