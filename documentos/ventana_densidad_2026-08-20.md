# La VENTANA DE DENSIDAD worst-case: el adversario no la aplana (afeita una constante)

> **Qué es esto.** El ataque a la pieza compartida por los tres consumidores del 19–20/08
> (deslocalización §6, bloques-atómico, borrado dirigido): *¿puede un grafo de densidad `q`
> lejos de `½` tener `hom` de densidad `½`?* Medido con adversario de poder certificado:
> **no a `m = 64`** — el mejor adversario afeita ~2 puntos ADITIVOS en toda densidad y la
> estructura multiplicativa de la curva sobrevive (ratio `2,00`). Más el estado honesto de la
> versión probable del lema: la dicotomía elemental NO alcanza; la versión afilada es la
> envolvente biased-Ramsey = las curvas `K(q)` que (RAM) ya computa.
>
> Etiquetas: **Medido con poder certificado (criterios D-1..D-3 prefijados: pasan) / la
> derivación elemental DECLARADA INSUFICIENTE / el lema afilado: género K(q)/GNNW, Abierto.**

---

## 1. El experimento — y una falla de instrumento declarada

Recocido que **minimiza `hom` exacto** (CP-SAT, sólo ÓPTIMOS; re-certificación final a 120 s)
sobre grafos de `m = 64` con número de aristas FIJO.

⚠ **La v1 (swaps ciegos) NO tenía poder y no se leyó** — (D-1) prefijado la mató: `hom` es
una fitness de meseta (un swap ciego rara vez destruye todos los testigos máximos a la vez) y
en 250 pasos no bajó nada. Sus valores son la curva RANDOM (8/11/14/18 — que valida las
predicciones de primer momento 9,5/—/17/—).
✅ **La v2: movimientos dirigidos a testigos** — borrar una arista de adentro del clique
máximo Y agregar una dentro del independiente máximo (un movimiento, dos ataques, densidad
intacta). Con eso `q = ½` baja a **6**, cerca del mínimo de Ramsey (`R(7,7) ≫ 64` ⟹ ~5–6):
**(D-1) poder ✓.**

## 2. La curva, medida (`m = 64`, 800 pasos, testigos re-certificados)

```
q                    0,50    0,65    0,75    0,85
random (inicial)       8      11      14      19
min-hom adversarial    6       9      12      17       ← afeite ADITIVO ~2 en todas
(D-2) ratio 0,75/0,50 = 2,00   (criterio: ≥ 1,8 dientes · ≤ 1,2 alarma)  ✓ DIENTES
(D-3) monotonía ✓
```

**La lectura**: el adversario con poder certificado **no aplana la curva** — le resta una
constante aditiva (~2) uniforme en `q`. La estructura multiplicativa (la tasa
`~2log₂m/log₂(1/q̄)` del random) **sobrevive**; el ratio hasta sube (2,00 contra 1,75 del
random, porque el afeite pesa más en la base).

## 3. ⚠ Las dos salvedades que ordenan la lectura

1. **Dirección**: los valores adversariales son grafos-testigo certificados ⟹ son cotas
   SUPERIORES de `min-hom(q)`. «No pudo aplanar» es evidencia sobre este adversario, no
   prueba sobre todos. (El adversario sí demostró poder en el control.)
2. **La ventana es BLANDA a `m` chico**: el afeite aditivo `≈ 2 = 0,33·log₂64` mueve la
   constante efectiva — el testigo de densidad `¾` con `hom = 12 = 2,0·log₂64` **entra en la
   clase `C = 2,5` a este tamaño**. La evidencia de ventana fuerte asintótica es la FORMA
   (afeite aditivo ⟹ tasa → random); la confirmación cuantitativa pide `m ≥ 256` con
   UNSAT certificado = VM.

## 4. El lema, estado honesto

- **La dicotomía greedy elemental NO alcanza** (derivado hoy, y declarado): da
  `hom ≥ min(c·log s/log(1/q̂), ¼·log₂s)` y para `q` cerca de `1` gana la segunda rama —
  `¼·log₂s` está POR DEBAJO del `C·log₂m` que la ventana necesita. La derivación elemental
  prueba la estructura, no muerde.
- **El lema afilado es la envolvente biased-Ramsey** — exactamente el género `K(q)`/GNNW
  que el repo ya maneja del lado (RAM): la pieza es *leer las curvas `K(q)` al revés*
  (dado `hom ≤ C·log₂m`, qué `q̄` quedan permitidas). Trabajo de empalme con maquinaria
  propia existente, no idea nueva. **Abierto, con dueño.**

## 5. Quién cobra con esto

```
deslocalización (P-3)      el cap de κ en la ventana macroscópica     (R1_deloc_cuantificada §6)
bloques — caso atómico     la feasibility del bloque con átomos        (R1_PR_bloques)
borrado dirigido (retención) la feasibility del borrado entre átomos   (seleccion_cuadratica §3)
```

Tres consumidores, una pieza. La curva medida dice que la pieza está viva; el lema `K(q)`-al-revés
es el paso siguiente natural, y es de escritura sobre curvas ya computadas.

## 6. Código

```
codigo/ventana_densidad_adv.py       el recocido con testigos dirigidos (v2) + criterios
codigo/ventana_densidad_adv.json     la curva
```
