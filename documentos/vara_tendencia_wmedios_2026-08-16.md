# La pregunta decisiva, contestada con los datos que ya estaban: en los `w` medios `ϱ_eff` **decrece** con `k`

**2026-08-16 (noche).** La pregunta que quedó planteada —si en los `w` que sostienen la
vara la tasa también crece hacia 1, como en `w = 1`— se puede contestar **sin cómputo
nuevo**: los perfiles `Λ_w` están impresos por cada `k` en los logs de la vara.
Etiqueta: **Medido**, `k = 3..7`, dos hosts. Script:
`codigo/vara_tendencia_wmedios.py`. Estado global: `estado_2026-08-09.md`.

---

## 1. `ϱ_eff(w,k) = Λ_w^{1/(2(k−w))}`, peso por peso

```
gnp
  k |     w=0     w=1     w=2     w=3     w=4     w=5     w=6
  3 |  0,7989  0,4162  0,7550
  4 |  0,8409  0,6070  0,6849  0,8062
  5 |  0,8740  0,6132  0,4642  0,5886  0,8000
  6 |  0,8938  0,6762  0,6132  0,6070  0,6925  0,8124
  7 |  0,9083  0,6813  0,5887  0,5157  0,5210  0,6769  0,8185
```

*(spread da el mismo patrón, valores `0,01–0,03` más altos.)*

## 2. ★ El signo de la tendencia **se da vuelta** entre los extremos y el medio

```
                     k=3     k=4     k=5     k=6     k=7    pendiente
w = 0      gnp     0,799   0,841   0,874   0,894   0,908     +0,027
w = 1      gnp     0,416   0,607   0,613   0,676   0,681     +0,062
w = k/2    gnp     0,755   0,685   0,464   0,607   0,521     −0,055
w = k/2+1  gnp             0,806   0,589   0,693   0,677     −0,028
w = k/2    spread  0,800   0,707   0,464   0,626   0,585     −0,051
w = k/2+1  spread          0,843   0,642   0,727   0,727     −0,026
```

**En los `w` extremos crece; en los `w` medios DECRECE.** Y el patrón es idéntico en los
dos hosts, con pendientes que coinciden a dos cifras (`−0,055` / `−0,051` y `−0,028` /
`−0,026`). No es ruido de una realización.

⟹ **la respuesta a la pregunta decisiva, en el rango disponible, es que NO**: en los `w`
que sostienen la vara la tasa **no** crece hacia 1. Se mueve en la dirección contraria.

## 3. Y el crecimiento queda confinado exactamente a la zona regalable

```
w = 1   crece (+0,062 acá; +0,0011/k en la DFT hasta k=80, hasta 0,945)   REGALABLE
w = 0   crece (+0,027) y a k = 7 ya vale 0,9083 contra la vara 0,90995    REGALABLE
                                          ↑ cruza esencialmente YA
w medios  decrecen                                                        hay que probar
w = k−1   crece despacio y aplana en ~0,82, debajo de 0,91                hay que probar
```

⚠ **`w = 0` cruza la vara de T1 prácticamente a `k = 7`** (`0,9083` contra `0,90995`,
pendiente `+0,027`). Eso **hay que decirlo explícitamente en el manuscrito**: la prueba
tiene que **regalar `w = 0` de forma explícita** —usando `Λ_w ≤ 1`, que está probado, y el
hecho de que `C(k,0) = 1`— y no dejarlo dentro de una cota uniforme, porque **ahí la cota
uniforme es falsa desde `k = 7`**.

## 4. Alcance, dicho con precisión

- **Lo que esto establece**: en `k = 3..7`, en dos hosts, la tasa en los `w` medios decrece
  con `k`, con pendientes consistentes entre hosts.
- **Lo que NO establece**: nada sobre `k` grande. Cinco puntos son cinco puntos, y la
  lección del proyecto es exactamente que a `k ≤ 8` una ley `1/k` se disfraza de
  geométrica. **Sigue haciendo falta la DFT a `w ≥ 2`.**
- **Lo que sí cambia**: la presunción. Antes de mirar, la extrapolación natural desde
  `w = 1` era que la tasa crece en todos lados y la vara falla. **Los datos dicen que el
  crecimiento es un fenómeno de los `w` extremos**, y los extremos son justamente los que
  no hay que probar.
- ⚠ *Detalle a favor*: los `Λ_w` de `w = 2,3` a `k = 7` figuran como `0,0` en el log
  (debajo de la resolución de impresión); usé `0,005`, que es una **cota superior**. Los
  `ϱ_eff` reales son **más bajos**, así que la pendiente negativa está, si acaso,
  subestimada.

## 5. Dónde queda la vara

```
la alarma (tasa → 1)     confinada a w = 0 y w = 1: la zona REGALABLE
los w que sostienen      tendencia NEGATIVA, consistente en dos hosts
w = 0                    ⚠ cruza la vara a k ≈ 7 — regalarlo EXPLICITAMENTE
lo que falta             la DFT a w ≥ 2 para confirmar a k grande
```
