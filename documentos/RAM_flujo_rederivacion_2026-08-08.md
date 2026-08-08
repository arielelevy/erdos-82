# (RAM) Re-derivación en frío de la identidad del flujo — resiste, con dos costuras para M1

**2026-08-08 (noche).** Tercer y último ítem de la regla de re-derivación (consolidación
§5): el Lema E resistió, el Lema S2 quedó refutado, y la **identidad del flujo (pieza 7)
resiste** — pero la pasada en frío deja dos costuras de cuantificadores que la redacción
de M1 tiene que cerrar, una de ellas **medida** y no despreciable. Etiquetas:
**Probado / Medido / Costura**.

## 1. La identidad, re-derivada — Probado (exacta, sin letra chica)

Para dos niveles `𝒮_t`, `𝒮_{t'}` (`t' < t`) y el conjunto `E(t,t')` de aristas de switching
entre ellos, contar `E(t,t')` desde abajo y desde arriba:

```
Σ_{S∈𝒮_{t'}} #subidas(S → 𝒮_t)  =  |E(t,t')|  =  Σ_{S∈𝒮_t} #bajadas(S → 𝒮_{t'})
```

o sea `|𝒮_{t'}|·avg-subidas(𝒮_{t'}→𝒮_t) = |𝒮_t|·avg-bajadas(𝒮_t→𝒮_{t'})`. Es el handshake
bipartito: exacto para **cualquier** grafo de movimientos, cualquier potencial, cualquier
partición en niveles. También para switchings compuestos (caminos de largo ≤ 2 como
multigrafo: la multiplicidad —número de puntos medios— es la misma contada de los dos
lados). El cociente `|𝒮_{t'}| = |𝒮_t|·avg-baj/avg-sub` requiere sólo `|E(t,t')| > 0`.

Verificación en enteros (`codigo/medir_flujo_niveles.py`, 7 instancias `G(m,½)`,
`m = 12…14`, `y ∈ {4,5}`, todos los pares de niveles): **0 fallas**.

## 2. Costura (a) — los promedios son POR PAR, los insumos de M1 son agregados. **Medida**

La identidad usa `avg-bajadas(𝒮_t → 𝒮_{t'})` **hacia un nivel específico**. Los insumos
declarados para M1 (`E[Z | nivel]`, primer/segundo momento del número total de swaps) son
**agregados sobre todos los destinos**. El mapa agregado → por-par no es gratis: hay que
saber a qué nivel baja cada swap. Medido en las 7 instancias, la fracción de aristas
entre-niveles que **saltan** algún nivel ocupado (no van al consecutivo):

```
y = 4:  5–10 %          y = 5:  28–31 %
```

No es despreciable y crece con `y`. Salidas para la redacción de M1 (elegir una):
(i) niveles en **bandas** (`Φ ∈ [a, 2a)`) para que "bajar" sea "salir de la banda por
abajo" y el agregado alcance; (ii) en el último escalón (ventana 1 → 0, el que M2 usa) el
destino es único (`Φ = 0`) y la costura desaparece — el punto crítico no la sufre;
(iii) contabilidad explícita del salto (el flujo que salta niveles **ayuda**: baja más).
La opción (ii) + (i) parece la mínima.

## 3. Costura (b) — la cadena necesita arista entre cada par encadenado. **Medida: vacía**

El producto telescópico se corta si algún par consecutivo de niveles ocupados no tiene
aristas (mini-foso). En las 7 instancias: **cero mini-fosos** — todos los pares
consecutivos conectados. Consistente con la autopsia de `medir_fosos.py` (los únicos fosos
reales aparecen en `Φ = 2` con `c` en el borde del umbral, fuera de la ventana de (RAM)).
La costura ya tiene dueño: es exactamente **M2/no-foso**, no un hueco nuevo.

## 4. Estado de la regla de re-derivación — COMPLETADA

```
Lema E                    RESISTE    (nota de borde ζ = ½, cosmética)
Lema S2                   REFUTADO   (C₅/y=4; R2_S2_refutacion_2026-08-08.md)
Identidad del flujo       RESISTE    exacta; dos costuras para M1: por-par vs agregado
                                     (medida, 5–31 %) y no-foso (= M2, medida vacía)
```

**Lectura**: 2 de 3 piezas resistieron; la que cayó era la que iba a cargar el ensamblaje
de R2. La identidad del flujo puede cargar M1 — con la contabilidad por bandas y el último
escalón con destino único, que es donde de verdad se usa.
