# Revisión profunda del esqueleto (a mano) — 3 errores de hecho, 2 problemas estructurales, 7 mejoras

**2026-08-16.** Revisión en primera persona del `RAM_esqueleto_2026-08-16.md`, con el
criterio del gate: buscar lo que un revisor hostil cazaría primero.

---

## A. ERRORES DE HECHO (hay que corregirlos antes de cualquier cosa)

### A1. ⚠⚠ El rango de la vara EXCLUYE un valor medido

El esqueleto dice `Σ^{1/k} = 1,61–1,70`. Lo medido hoy en la VM:

```
gnp k=4: 1,7004  (noresu = {})
gnp k=5: 1,8114  (noresu = {2: 11/16})   ← FUERA del rango declarado
gnp k=6: 1,6549  (noresu = {})
```

**`1,8114` no está en `[1,61, 1,70]`.** El rango viene de corridas anteriores; la de hoy
lo rompe. **Corregir a `1,61–1,81`**, o declarar el rango **sólo sobre las celdas
resueltas** y decirlo explícitamente. *(Contra la vara de `1,947` el margen sigue
existiendo — `1,8114` da margen `1,075×` en vez de `1,18×` — pero el enunciado como está
es falso.)*

### A2. ⚠⚠ "con celdas resueltas" está SOBRE-DECLARADO

El Teorema 1 dice *"en la curva operativa … con celdas resueltas"*. La realidad: `k=4` y
`k=6` tienen `noresu = {}`; **`k=5` NO** (`{2: 11/16}`), y `spread`/`twin` todavía están
corriendo. **Escribir**: *"con celdas resueltas en `k = 4` y `k = 6`; `k = 5` con 11 de 16
plantillas sin resolver en `w=2`"*. Es exactamente la objeción que el gate le hizo a la
versión anterior de este mismo dato — no repetirla.

### A3. ⚠ "Toda cota inferior conocida para `f` es, en el fondo, una cota de Ramsey"

Afirmación fuerte **sobre la literatura**, no sobre nuestro trabajo, y **no la
verificamos**. El repo tiene una regla explícita contra especular sobre lo que la
comunidad sabe o tiene. **Dos salidas**: (i) verificarla con una búsqueda bibliográfica
seria antes de escribirla, o (ii) reformular a lo que sí sabemos: *"las cotas inferiores
que conocemos para `f` pasan por `F ≥ hom`"*. Recomiendo (ii) hasta tener (i).

---

## B. PROBLEMAS ESTRUCTURALES

### B1. ⚠⚠ La relación T1 ↔ T2 no está escrita, y sin ella T2 parece contradictorio

Tal como está, un lector ve: T1 **requiere el gap de gemelos**; T2 dice **"sin hipótesis
sobre el host"** y a la vez **"corolario de T1"** y **"requiere `δ ≥ 0,0273`"**. Leído
así, T2 parece heredar una hipótesis que dice no tener.

**La resolución existe pero hay que escribirla**: el mecanismo de bancos **se dispara
exactamente cuando el gap falla**, así que en las escalas donde corre T1 el gap vale **por
construcción**. Y el `δ ≥ 0,0273` no es una hipótesis nueva: es la instancia de T1 que hay
que usar para que el banco aporte.

⟹ **Escribir un párrafo puente entre los dos teoremas**, o T2 se lee como un error.

### B2. El `n₀` es astronómico y no figura en el enunciado

El `m₀` del ensamble es `≥ 2^45` y **domina el `n₀` del teorema**. Hoy eso vive en el
checklist. Un teorema con `n₀ ≥ 2^45` que no lo declara es exactamente el tipo de cosa
que erosiona la confianza del lector. **Declararlo en una nota inmediata al enunciado.**

---

## C. MEJORAS (ninguna bloquea, todas suman)

**C1. El título puede leerse como contradicción con §0.** Dice *"un aparato no-Ramsey"*, y
§0 dice que estamos encajados entre dos cotas de Ramsey. Es coherente —el **aparato** no
usa Ramsey, el **resultado** sí depende— pero conviene que el título no invite al
malentendido. Alternativa: *"…: un aparato de conteo por trazas, y los límites de lo que
puede ganar sobre Ramsey"*.

**C2. §1.4 dice "en dos de esas siete"** el defecto estaba dentro del lema que reparaba la
aparición anterior. **Tengo documentado uno solo** con claridad (L2.2′ reintroduciendo la
hipótesis de PL1). **Bajar a "una de esas siete"** salvo que el segundo caso se documente.
Es justo el tipo de exageración menor que le da munición a un revisor.

**C3. Falta definir "gap de gemelos" en §2.** Se usa en el enunciado del Teorema 1 sin
definirlo; está en la tabla de notación, pero el lector de la sección de resultados
necesita la definición ahí (una línea, y con la aclaración de que es **de un solo lado**).

**C4. §3 está muy esquemática** frente a §1 y §4, que ya tienen prosa. Queda un hueco de
tono en el medio del paper. Es la sección que falta escribir de verdad.

**C5. Falta trabajo relacionado.** No se ubica respecto de Alon–Krivelevich–Sudakov
(normalización casi-regular), Krivelevich–Sudakov–Wormald (`m^{2/3}` en aleatorios) ni
Dyson–McKay (la cota superior `√(2e)`), que son el contexto inmediato.

**C6. El título de la nota sobre cómo leer el número** era de nota interna, no de paper.
Convertirlo en **Observación** con el contenido intacto — el contenido es bueno y hay que
conservarlo. *(Ya aplicado.)*

**C7. §1.6 dice "no degrada al crecer `n`"** — lo medido es a `m = 1024` y `2048`, dos
puntos. Escribir *"no degrada entre `m = 1024` y `2048`"* o agregar una escala más.

---

## D. Lo que revisé y está BIEN (para no re-litigarlo)

- Los números de `+0,0031`, `0,5224`, `δ* = 0,0356`, `ε₀ ∈ [0,0440, 0,068]`, `q⁺ = 0,570`
  son **consistentes entre sí** y con `dicb_balance_corregido.py`.
- El "aparece tres veces" de §1.2 es correcto: L2.2′ (piso diagonal), E.2 (serie en `n_c`),
  `E_den`.
- El "siete veces" de §1.4 es consistente con el registro (quinta, sexta y séptima
  aparición documentadas en las notas del 15–16/08).
- §4 no tiene relleno: los cuatro entierros tienen certificado y el del adversario tiene la
  doble función (bloquea la ruta **y** certifica que la hipótesis espectral es ajustada),
  que es el mejor argumento del paper.
- El checklist de salida refleja el estado real.

---

## Orden sugerido

1. **A1, A2, A3** — errores de hecho, hoy.
2. **B1, B2** — sin el párrafo puente T1↔T2 el paper no se entiende.
3. **C2, C3, C6, C7** — media hora.
4. **C4, C5** — es escribir §3 y el trabajo relacionado: el grueso que falta.
5. **C1** — decisión de título.
