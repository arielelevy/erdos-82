# Estatus de los dos teoremas al cierre del 2026-08-16 — la tabla canónica

**Por qué esta nota.** Durante el día los dos teoremas cambiaron de etiqueta **tres veces**,
y las notas fechadas quedaron con estados de distintos momentos. Ésta fija el estado al
cierre. **Ninguna otra nota declara el estatus de los teoremas: apuntan acá.**
Estado global: `estado_2026-08-09.md`.

---

## 1. ⚠ Aclaración previa: **T1 nunca fue incondicional**

El que estuvo etiquetado como incondicional —y **mal**— fue **T2**: `CLAUDE.md` y `MAPA.md`
decían *"T2 = 0,5224 incondicional en host"* hasta que el gate lo refutó el 16/08, porque
**(H2) es una hipótesis de host** y quedaba en los dos teoremas.

**T1 siempre fue condicional.** La confusión es entendible porque los dos números se
parecen y porque las etiquetas se movieron mucho en un día — pero la asimetría real es la
contraria a la que sugiere la pregunta: **T2 es el que puede llegar a incondicional; T1 no,
y eso está probado.**

## 2. La tabla, al cierre del 16/08

```
                           T1 = 0,5356              T2 = 0,5224
─────────────────────────────────────────────────────────────────────────
(H1) gap de gemelos        HIPÓTESIS                eliminada por los bancos
                           y es PERMANENTE §4(d)    de books

(H2) clase espectral       cerrada 16/08 —          cerrada 16/08 — ídem
                           el corte la entrega
                           POR CONSTRUCCIÓN
                           ⚠ falta ESCRIBIRLO

tres ítems mecánicos       —                        cerrados 16/08
(anti-gemelos, DIC-B3.1,                            (Bloque B)
 re-entrada)

la vara                    Medido — margen 0,79 %   Medido — margen 2,45 %
                           (1,18× en δ)             (1,88× en δ)
─────────────────────────────────────────────────────────────────────────
⟹ ESTATUS                 Condicional a (H1)       Condicional a LA VARA
                           + la vara                 y a nada más
```

**Ninguno de los dos está Probado.** Lo que cambió el 16/08 no es el estatus: es **de
cuántas cosas cuelga cada uno**. T2 entró al día colgando de (H2) + tres mecánicos + la
vara, y sale colgando **sólo de la vara**.

## 3. Por qué T1 **no puede** ser incondicional — y T2 sí

`§4(d)` del esqueleto lo prueba: la vía estructural (bancos de books) **sí** elimina (H1),
pero **no conserva `δ`**:

```
con (H1) asumida    δ* = 0,0356  ⟹  0,5356      (T1)
eliminando (H1)     δ′ = 0,0224  ⟹  0,5224      (T2)
```

⟹ **"T1 sin (H1)" no es una meta pendiente: es T2.** El intercambio cuesta `0,0132`, y ése
es exactamente el motivo de que los dos teoremas tengan valores distintos — **no son dos
resultados independientes, son el mismo con y sin pagar el peaje**.

Y por arriba T1 tampoco se mueve: el techo `δ* = 0,0356` es **externo** (envolvente de
Ramsey off-diagonal), así que `0,5356` es el máximo de esta arquitectura.

⟹ **T1 va a ser siempre un teorema condicional.** Su mejor forma posible es un condicional
limpio: `(½+δ)log₂n` para todo `δ < 0,0356`, **condicional sólo a (H1)** — y eso se alcanza
probando la vara.

## 4. Qué es (H1), y por qué la condición es razonable

`⟨z_u, z_{u′}⟩/n ≤ 1 − 2ε₀`, **de un solo lado**. La violan exactamente los pares
**casi-gemelos**; los anti-gemelos la cumplen (§ `antigemelos_cerrado`). Los hosts medidos
la cumplen **con holgura grande** — el verificador del gate midió `0,19` contra el umbral
`0,91` sobre la población correcta.

⟹ T1 dice: **en hosts sin pares casi-gemelos, la constante sube a `0,5356`.** Es una clase
natural y verificable, no una condición artificial.

## 5. Y una asimetría que hay que tener presente: **T1 está más expuesto a la vara**

Como la vara depende de `δ` y T1 usa `δ*`, su vara es **más exigente**:

```
T1 (δ* = 0,0356)   vara 1,90995   medido 1,895   margen 0,79 %
T2 (δ′ = 0,0224)   vara 1,94143   medido 1,895   margen 2,45 %
```

**Si la vara cae, T1 cae primero** — su margen es tres veces más ajustado.

## 6. Lo que falta, separado por naturaleza

```
MATEMÁTICA (una sola cosa)
  la vara → (H_w-cond)        versión EN MEDIA ya probada incondicional;
                              medido en la franja media: ϱ_eff ≈ 0,087, plano
                              de k=12 a k=24 (BigFloat), contra la vara 0,910

ESCRITURA (sin ideas nuevas)
  (H2) por construcción en la Definición 3.1
  F.3c′ en banda ancha
  la tercera rama de la tricotomía
  la nota de re-entrada
  re-etiquetar B.2 de Medido a Probado
  el LaTeX: demostraciones de los 2 lemas centrales + referencias

CÓMPUTO (corriendo)
  A.1 en la VM: 5 de 21 corridas; entrega el margen (0,79 % → ~10,8 %)
                y la tabla de tendencia hasta k = 9
```
