# El cociente modulado con la referencia del corte: la constante cambia, pero **decrece en `m`**

**2026-08-16 (noche).** Última pieza del ítem (a). No lo cierra —el trabajo de redacción
sigue— pero **elimina el riesgo que lo hacía peligroso** y deja la tarea con números.
Etiqueta: **Esquema-con-evidencia**, igual que antes, con la constante ahora medida.
Script: `codigo/rq_modulado_ventana.py`.

---

## 1. Qué asume F.3(c) y por qué el corte lo pone en duda

F.3(c) argumenta así: en el modelo modulado cada slot aporta un factor `q_uv/(1−q_uv)`,
con `q_uv ∈ [0,456, 0,544]`, de modo que los cocientes se apartan del homogéneo en
`(1±0,2)^{O(1)}` por corrimiento — **dentro del `poly(k)` que (SMOOTH) tolera**.

⚠ Esa banda `[0,456, 0,544]` es **angosta**, y la referencia del corte no tiene por qué
respetarla: `q_uv = q̄ + Σ_{i∈corte} λᵢwᵢ(u)wᵢ(v)` puede apartarse de `q̄` en `O(1)` cuando
el corte remueve un bloque estructurado. **Si el factor por slot creciera con `m`, F.3(c)
no se podría reparar cambiando una constante: se caería.** Ésa era la pregunta.

## 2. Primero: el corte casi nunca dispara sobre hosts en ventana

Con hosts **post-(P3)** (grados en `[0,43, 0,57]`):

```
          host      m   r | q_uv rango       en banda F.3 | factor por slot
           gnp    512   0 | [0,503, 0,503]        100,0 % |  1,000
           gnp   1024   0 | [0,500, 0,500]        100,0 % |  1,000
        perfil    512   0 | [0,501, 0,501]        100,0 % |  1,000
        perfil   1024   0 | [0,501, 0,501]        100,0 % |  1,000
       bimodal    512   0 | [0,503, 0,503]        100,0 % |  1,000
       bimodal   1024   2 | [0,224, 0,809]         40,4 % |  4,240   ← dispara
  twin_ventana    512   0 | [0,511, 0,511]        100,0 % |  1,000
  twin_ventana   1024   0 | [0,509, 0,509]        100,0 % |  1,000
```

**En 7 de 8 configuraciones el corte tiene `r = 0`**: no remueve nada, la referencia es
**exactamente `q̄`**, y F.3(c) se aplica **sin cambio alguno**. La carga del cociente
modulado sólo existe para los hosts que necesitan el corte.

## 3. Y cuando dispara, el factor **decrece** con `m`

```
     m   r   q_uv rango        factor por slot   en banda F.3
  1024   2   [0,224, 0,809]              4,240         40,4 %
  2048   2   [0,266, 0,759]              3,150         46,3 %
  4096   2   [0,290, 0,736]              2,785         49,2 %
```

**La banda se cierra y el factor baja** al crecer `m`: `4,24 → 3,15 → 2,79` sobre un
factor 4 en `m`. Y no es una realización — cinco semillas a `m = 2048` dan
`2,84 / 2,90 / 3,10 / 3,19 / 3,23`, media `3,05`, **sd `0,15`**.

⟹ **El factor está acotado y se mueve en la dirección favorable.** La distorsión por
corrimiento sigue siendo `O(1)^{O(1)} = O(1)`, o sea **dentro del `poly(k)` que (SMOOTH)
declara tolerar**. La estructura del argumento de F.3(c) **sobrevive**.

## 4. Lo que hay que reescribir, con los números

```
                           F.3(c) como está       con la referencia del corte
banda de q_uv              [0,456, 0,544]         [0,29, 0,74]  a m = 4096, cerrándose
factor por slot            1,193                  2,785         a m = 4096, decreciente
distorsión por corrimiento (1±0,2)^{O(1)}         (1±1,8)^{O(1)}
tolerancia de (SMOOTH)     poly(k)                poly(k)  ← sigue adentro
```

**Es un cambio de constante, no de argumento** — "el mismo movimiento que RQ2 verificó",
como ya decía `F_recentrado_cierre` §F.3(c). Lo nuevo es que ahora la constante está
**medida**, y que sabemos que **no explota con `m`**, que era el riesgo real.

⚠ **Esto NO cierra el ítem.** Queda escribir el cociente modulado como perturbación del
homogéneo con estas constantes. Lo que cambia es que dejó de ser un riesgo abierto para
ser trabajo acotado.

## 5. Estado del ítem (a), completo

```
[x] uniformidad en escala de la absorción      ✔ CERRADO (margen 9,1× en σ)
[x] precondición: la referencia en banda       ✔ VERIFICADO
[x] tamaño de la carga: rank r                 ✔ r = 2 medido, plano en m (no log³m)
[x] corte vs estimador                         ✔ DECIDIDO: el corte
[x] la constante del cociente modulado         ✔ MEDIDA: 2,8–4,2, DECRECIENTE en m
[x] convención de B_spec                       ✔ FIJADA en NOTACION (signos; vale 4×)
[ ] escribir F.3(c) con la constante nueva     ← lo único que queda de (a)
```

**Cuando eso se escriba, (H2) deja de ser hipótesis y T2 depende sólo de la vara.**
