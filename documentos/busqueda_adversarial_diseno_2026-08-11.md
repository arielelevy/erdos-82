# Búsqueda adversarial de hosts: diseño y criterios, fijados ANTES de encender la VM

**2026-08-11.** Documento de diseño para los ~6 días de 80 cores. Se escribe **antes** de
lanzar nada: el proyecto lleva siete falsos negativos por barras mal calibradas, y una
búsqueda de seis días con la barra mal puesta son seis días perdidos. Estado global:
`estado_2026-08-09.md`.

## 0. Por qué una búsqueda y no más medición

Toda la base empírica del programa es *«criterio prefijado, medido en 5–7 hosts»*
(`G(m,½)`, `spread`, `twin`, algún minimizador). Eso es **medición**, no búsqueda. El
2026-08-11 quedó claro el precio: el «margen 4–6×» de (TD) era una foto a `k = 5–8`
(`TD_lambda_deriva_2026-08-11.md`). Con 80 cores la afirmación cambia de categoría:

> de *«el criterio se cumple en los 7 hosts que miré»*
> a *«optimicé sobre `10^7` hosts para romperlo y no pude»*.

Y las dos salidas sirven: si la búsqueda **encuentra** el host, (TD) muere en un día en vez
de en un mes.

## 1. ⚠ La decisión que define el valor de la búsqueda

**Buscar hosts que maximicen `ρ_typ` no alcanza.** Un host de gemelos rompe (TD) y no
prueba nada: activa la **rama boost**, que está probada. Lo mismo un host con un
independiente grande (rama A1/A2) o con `B̂_σ` grande (rama RES/Frieze–Kannan).

> **Un contraejemplo sólo cuenta si evade TODAS las ramas simultáneamente.** El fitness de
> la búsqueda no es `ρ_typ`: es `ρ_typ` **sujeto a las condiciones de escape**.

### Condiciones de escape (todas verificables en el mismo host, baratas)

```
E-dens   densidad q ∈ [0.500, 0.544]              (D1: WLOG q ≥ ½ + reducción del boost)
E-A1     F(G) < (½+δ)log₂m  — sin independiente ni clique grandes
E-esp    B̂_σ = ‖P^{-1/2}(A − p𝟙ᵀ)‖²_op/m ≤ m^{1−ρ}   (si no, corre RES: Lema RES)
E-boost  ningún XOR de ≤ y+1 filas con sesgo t ≥ t_boost(δ) = 0.11   (si no, corre boost)
E-Hw     (H_w) a orden constante: max_{0<|J|≤2k} |β_J| bajo la vara de la dicotomía
```

`ρ_typ > 0.947` **con las cinco condiciones cumplidas** = refutación de (TD) tal como está
enunciada. `ρ_typ > 0.947` violando alguna = el host cae en una rama probada y **no es
noticia** (pero sí es control: ver §4).

## 2. Espacio de búsqueda

Hosts de `m = 2^{16}` no se representan explícitamente. Pero los hosts peligrosos conocidos
son todos **estructurados** (gemelos, módulos, XOR-módulos, blow-ups), así que se busca
sobre la semilla, no sobre el grafo:

```
genotipo = ( ncl , base[ncl×ncl] ∈ {0,1} , tamaños de clase , ruido η ∈ [0,½] ,
             densidad intra-clase , perturbación por vértice )
```

y el host se instancia **perezosamente por hash** (`verificar_TD_curva.py`: memoria `O(1)`,
consulta `O(1)`), de modo que `m = 2^{16}` cuesta lo mismo que `m = 40`. El genotipo es
chico ⟹ mutación/cruce baratos, y el espacio contiene por construcción: `G(m,½)` (`ncl=1`),
`twin` (`ncl` chico, ruido 0), `spread` (dos clases con densidades distintas), blow-ups de
cualquier grafo semilla, y los casi-módulos que (R-mod)/N5 identificaron como el objeto
estructural.

## 3. Fitness y presupuesto

```
fitness(genotipo) = ρ_typ(k=5, m=2^16, 6 plantillas)  +  Σ penalizaciones de escape
```

Costo medido acá: `≈ 1 s` por host con 6 plantillas y 200k muestras. Con 80 cores × 6 días
= `4·10⁷` core-segundos ⟹ **~10⁷ evaluaciones de host**, contra las 7 de hoy.

Modelo de islas (FunSearch, ya en el repo): 8 islas × 10 procesos, migración cada 10 min,
guardado incremental del mejor por isla. Los mejores 100 genotipos se re-evalúan al final
con `k = 6,7` y 20 plantillas (evaluación cara, sólo sobre los finalistas).

## 4. ★ Control positivo de la búsqueda (sin esto, el resultado no vale)

Antes de creer un «no encontró nada», hay que probar que **la búsqueda sabe encontrar**:

> **C-búsqueda**: partiendo de `ncl` aleatorio y ruido alto, la búsqueda debe **redescubrir
> sola** un host tipo gemelos (`ρ_typ ≥ 0.86`, que es lo que `twin` da a `k=5`) en menos de
> `10⁵` evaluaciones, **sin** que el genotipo de gemelos esté sembrado en la población
> inicial.

Si no lo logra, el resultado negativo no significa nada y hay que arreglar la búsqueda
(operadores de mutación, presión selectiva) antes de gastar los seis días.

## 5. Criterios de corte, fijados antes de medir

```
V1  REFUTACIÓN: existe genotipo con ρ_typ(k=5, m=2^16) > 0.947 y las cinco condiciones de
    escape cumplidas ⟹ (TD) refutada. Se re-verifica el finalista con enumeración exacta a
    m chico y con k = 6,7, y se publica como certificado.
V2  RESISTENCIA: si tras 10^7 evaluaciones el máximo con escapes cumplidos queda
    ≤ 0.85 (o sea 10 % bajo la vara), (TD) queda con soporte adversarial y el margen deja
    de ser una foto.
V3  ZONA GRIS: máximo en (0.85, 0.947] ⟹ ni refutada ni sostenida; el siguiente bloque es
    la ley de escala en k sobre los finalistas, no más búsqueda.
V4  ESCALA: el mejor genotipo debe re-evaluarse en m = 2^12, 2^16, 2^20 a k fijo. Si su
    ρ_typ CRECE con m, es el candidato serio aunque no cruce a m = 2^16.
```

## 6. Qué corre en qué orden (asignación de los 10 días)

```
día 1     los 4 certificados m=48 que faltan (104/108)  → gist + mail a McKay
          [ya corriendo local: 3 en paralelo + el serial; puede estar listo antes de la VM]
día 2     ley de escala E[s²](k,m) a escala grande: la curva operativa con 200 plantillas
          por celda en vez de 12-24, más k = 8,9 fuera de curva
días 3-8  búsqueda adversarial: C-búsqueda primero (§4), después las 10^7 evaluaciones
día 9     re-evaluación cara de los 100 finalistas (k=6,7; m=2^12..2^20) + V4
día 10    buffer, bajada de resultados
```

## 7. Infraestructura — trampas ya pagadas (no re-descubrir)

- **Nunca** correr el solver o la búsqueda en una llamada interactiva: segundo plano, log,
  guardado incremental, PID verificado vivo.
- **Bajar los resultados antes de apagar la VM**, uno por uno con `scp` (varias rutas
  remotas entre comillas falla).
- `erdos2` (80 cores) vive en **`ERDOS_WUS2`**, no en `ERDOS_GROUP`.
  ⚠ **Desactualizado (2026-08-18)**: ése era el `erdos2` de la suscripción anterior. El
  nombre se **reusó** para una VM nueva —`Standard_F80as_v7` en `ERDOS_SCUS`/`southcentralus`,
  suscripción `MPN - Azure PC 6 (Ariel)`—, así que "`erdos2`" en notas de agosto de 2026
  puede ser cualquiera de las dos. Ver `CLAUDE.md` §Infraestructura.
- Ray **sólo** si se va a multi-nodo: para tareas independientes alcanza una cola + `N`
  procesos, y CP-SAT ya paraleliza solo con `workers=`. El modelo de islas de §3 es el
  único componente que justifica Ray, y sólo si hay más de una VM.
- Escribir cada resultado a un **sidecar por tarea** y mergear después
  (`repesca_punto.py` + `merge_repesca.py`): dos procesos sobre el mismo JSON se pisan.
```
