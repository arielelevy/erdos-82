# El adversario PROPIO de (B): puede suprimirla 2 bits — pero sólo saliéndose de la clase

> **Qué es esto.** `R1_B_sobrevive` midió `(B)` contra hosts recocidos para **otro** objetivo. Acá
> está el adversario **propio**: un recocido que maximiza la supresión de `(B)`, con control de
> poder, `hom` certificado por CP-SAT en óptimo, y el observable **real** sobre los finalistas.
>
> > **Resultado: el adversario PUEDE suprimir `(B)` por `+2,06` bits — y con `hom ≤ 2log₂m` sólo
> > llega a `+0,19`. La restricción de clase es lo que lo frena, y el factor es `≈ 11×`.**
>
> Etiquetas: **Medido con poder demostrado / `hom` certificado en ÓPTIMO / ⚠ un solo recocido por
> tamaño (defecto declarado)**.

---

## 1. El diseño, y el sustituto que lo hace posible

El observable real (`d_min` sobre ternas `(S,v,r)` **factibles**) cuesta 40–330 s por host, así que
no entra en un recocido. Sustituto, en las **mismas unidades**:

```
D(G) = E_{R,τ}[ min_w Hamming(A_w|_R , τ) ]     R al azar de tamaño y−1, τ al azar de peso (y−1)/2
```

Es el mismo objeto promediado sobre **todos** los `τ` en vez del que el host determina. Y se le dan
**movimientos fuertes a propósito** —copia parcial y total de filas, o sea fabricar casi-gemelos—
porque ésa es la palanca real del adversario. Si con esos movimientos no puede, el «no encontró»
significa algo.

## 2. ⚠⚠ El greedy de `hom` mordió una CUARTA vez, y lo cazó el criterio

La primera versión usaba greedy de 2 reps dentro del loop. Resultado:

```
m=128 sin guardián:  D = +0,785 bits  pero  hom_greedy(80 reps) = 25 > k = 14   ✗ TRAMPA
m=256 sin guardián:  D = +0,274 bits  pero  hom_greedy(80 reps) = 21 > k = 16   ✗ TRAMPA
```

El optimizador explotó la cota inferior, exactamente como el repo tiene escrito (tres mordidas
previas el 17/08). ✅ **Arreglo: `HomGuard`, un plano de corte** que **recuerda los conjuntos
homogéneos ya encontrados** y los re-chequea en `O(|S|²)` antes de gastar greedy. Con él el
finalista queda **dentro** de la clase y lo confirma CP-SAT.

## 3. Los tres controles, y el veredicto

```
(Z-1) CONTROL DE PODER — recocido SIN restricción de hom
      D = 4,3725   subida = +2,0625 bits   (techo de 2cliques: +2,2083)   hom = 48
      ⟹ PASA: el instrumento SÍ puede suprimir (B) por 2 bits. Sin esto nada se leería.

(Z-2) hom CERTIFICADO POR CP-SAT, en ÓPTIMO, sobre los finalistas EN CLASE
      rec2_128_clase:  ω = 15 (ÓPTIMO)  α = 15 (ÓPTIMO)  hom = 15 ≤ 17,5   ✓ en clase
      rec2_256_clase:  ω = 17 (ÓPTIMO)  α = 16 (ÓPTIMO)  hom = 17 ≤ 20,0   ✓ en clase

(Z-3) VEREDICTO con el instrumento REAL sobre esos finalistas
      m=128 y=15   817 ternas   d_min = 2,6022   genérico 2,4124   delta = +0,1898   ρ = 1,047
      m=256 y=17   293 ternas   d_min = 2,7372   genérico 2,6204   delta = +0,1168   ρ = 4,986
      criterio fijado antes: delta < 0,3 ⟹ SOBREVIVE      ⟹ (B) SOBREVIVE

(Z-4) ESCALADO: +0,1898 → +0,1168 de m=128 a m=256. NO crece.

(Z-5) el sustituto CORRELACIONA:  gnp 0 · finalista +0,36 · 2cliques +2,21   (sustituto)
                                  gnp 0 · finalista +0,19 · 2cliques +5,38   (real)
      mismo orden, y el sustituto es CONSERVADOR (sobreestima al finalista).
```

> ★ **El número que importa**: libre `+2,0625` contra en clase `+0,3575` (sustituto) y `+0,19`
> (real). **El adversario tiene el poder de suprimir `(B)`, y la hipótesis `hom ≤ 2log₂m` es lo que
> se lo saca** — un factor `≈ 11×` en el real. Y encaja con el mecanismo predicho **antes de
> medir**: su palanca es fabricar casi-gemelos, y eso es exactamente lo que
> `(CASI-GEMELOS)`/`B_spec` controla.

## 4. ⚠ Defectos declarados

1. **Hay UN solo recocido por tamaño, no dos.** `rec2_128` y `rec2b_128` dan resultados idénticos
   porque la semilla está **fija en el código** (`seed=1234`): no son dos corridas independientes.
   ⟹ el veredicto se apoya en una corrida por tamaño.
2. **La celda `m=256` tiene 293 ternas** contra las 300 que el criterio de poder pedía: marginal.
3. El sustituto promedia sobre **todos** los `τ`, no sobre el que el host determina. Es
   conservador (§(Z-5)) pero no es el mismo objeto.
4. El recocido explora `~10⁵–10⁶` pasos desde `gnp`; un adversario que **arranque de una
   construcción estructurada** y baje `hom` podría llegar más lejos. Es el rediseño que el repo ya
   documentó una vez, y acá no se hizo.

## 5. Estado de (B)

```
(B) contra adversarios de OTRO objetivo   ✅ sobrevive, y AMPLIFICADA 56-260x
(B) contra su adversario PROPIO           ✅ sobrevive: +0,19 bits con poder demostrado (+2,06)
                                             y hom certificado en OPTIMO, DENTRO de la clase
(B) probada                               ✗ sigue abierta — y sigue siendo #82
```

⚠ Y el marco no cambia: **`(B)` implica `N_y ≥ 1`**. Lo que estos dos experimentos miden es si su
forma **cuantitativa** —la que la ruta de switchings necesita— resiste un ataque. Resiste, dos
veces, y la segunda con el adversario que tenía el poder de romperla.

## 6. Código

```
codigo/R1_B_recocido.py    el adversario: sustituto D, movimientos de copia de fila, HomGuard
codigo/R1_B_adversario2.py el instrumento real (acepta @archivo.txt como host)
codigo/certificar_hom.py   la certificación CP-SAT (ya existía)
```
