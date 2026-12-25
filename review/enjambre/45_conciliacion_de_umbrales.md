# Encargo 45 · Conciliación de las catorce tablas de umbrales

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. **Sin gate.** Tanda 4, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura). Todo lo de abajo es **lectura del código, no
teorema**. Tabla única: `review/enjambre/M_umbrales.md` (249 filas, generada por el script del final).

## Veredicto corto

- **Con los recortes 02 y 03, ninguna de las 244 filas con altura supera `exp₄`** (PARCIAL: lectura). Ningún lector
  de ningún rango reporta una fila `> exp₄`, y yo no encontré ninguna.
- **Quedan 5 filas sin altura acordada**, todas fuera del camino con el recorte 03: Part014:1200 (`Extraction`),
  1865 (`get_blocks`), 1931 y 1933 (`get_smalls`) y Part015:1540 (`fixed_piece_rate`). Por eso el estado es PARCIAL.
- No es PROBADO además por tres salvedades que ninguna tabla cierra (§«Qué no»).

## 1. Conteo (punto 1)

`grep -c "∀ᶠ"` por archivo: 000:6, 001:4, 002:3, 003:18, 004:4, 007:1, 008:28, 009:11, 011:1, 012:26, 013:10,
014:16, 015:6, 017:1, 028:22, 029:17, 030:28, 032:5, 033:8, 034:15, 035:19; el resto 0. **249 líneas, 257
apariciones** (ocho líneas traen dos).

| Rango | `grep` | lector a | lector b |
|---|---|---|---|
| 000–007 | 36 | 36 | 36 |
| 008–009 | 39 | 39 | 39 |
| 010–013 | 37 | 37 | 37 |
| 014–017, 032, 033 | 36 | 36 | 36 |
| 028–029 | 39 | 39 | 39 |
| 030–031 | 28 | 28 | 28 |
| 034–036 | 34 | 34 | 34 |

El script casó cada fila de cada lector con una línea real del `grep`: 249 de 249 en los dos lectores, sin sobrantes
(31 b trae además cinco filas de umbrales que el `grep` no cuenta; quedan fuera de la tabla).

## 2. Discrepancias y decisiones (punto 2)

Clases de la tabla: `≤ exp₂`, `exp₃`, `exp₄`, «no es umbral en `n`». De las 249 filas:
**165 con la misma clase en los dos lectores**; **38 compatibles** (un lector rotula «hipótesis / no es umbral
propio» y el otro la acota: 35 en `≤ exp₂`, 3 en `exp₃`); **46 decididas por mí** (5 de ellas son las de §2.4, que dejo SIN DECIDIR; listadas en `M_umbrales.md`,
columna «Quién»). Ninguna discrepancia es de la forma «uno dice `≤ exp₄` y el otro más».

### 2.1 Rama `SplitLemma`/`Tiny`: 32 filas que un lector `a` deja SIN DECIDIR y `b` da en `exp₃` (o `≤ exp₂`)

Son Part014:1147, Part015:65, Part017:516, Part032:1708, once de Part028–029, doce de Part030, tres de Part035 y la
definición Part000:547. Los lectores 26 a, 28 a, 30 a y 32 a dan el mismo motivo: no decidieron la altura de
`divisor = ∏(2d_q)!`, de `D`, ni de `M`, `t`, `b`, elegidos fuera de su rango. 28 a deja la regla escrita: sus filas
quedan en `exp₃` si las constantes `K` (polinomios en `divisor`, `D`, `1/ρ`, `A`) tienen altura ≤ 2 y los exponentes
de `log L` son absolutos.

Decisión: **`exp₃`**. Cuenta:
1. `d_q` es de altura 1. Leído por mí: `packet_log` (Part033:445–461) pide `d^α > 2(a log 3+b)/c` y
   `log d ≤ (c/2a)d^α`; `residue_scale` (Part033:513) lo llama con `α/2`, `a = C(A+4)`, `c = 1/(128·2^α)`;
   `eventual_fixed_test` (Part034:98–124) filtra `d` por `prefix_packet` y `d^{−α/2} ≤ σ`. Con `1/α ≍ q³`
   (32 a y 29 b lo leen en Part005:603–606; **no lo releí**) y `q ≤ Q = O(C log C)`: `d_q = exp(poly(C))`. La cuenta
   aguanta aunque `a`, `b`, `1/c` fueran `exp(poly C)`.
2. `divisor = ∏_q (2d_q)!` (`fixedUnit`, Part034:481, leído) sobre a lo sumo `Q` primos (`choose_fixed`,
   Part035:1749–1757, leído): `log divisor ≤ Σ 2d_q log 2d_q = exp(poly C)`. Altura 2.
3. Los umbrales en `L` son polinomiales en `H ≍ divisor·b⁶` con exponentes absolutos (`Tiny` con `a` absoluto;
   29 b §«La cuenta que fija `exp₃`», 32 a §2(c), 33 b): `log L ≥ O(log divisor)`, o sea `n ≥ exp₃`.
4. `M = 1102`, `B = 83`, exponente 87: absolutos (leído por 32 a y 29 b en Part015:69–70 y `Flat03`:355).
   `D` binaria: altura 1 (32 a, Part035:1795 y 1846).
Lo que cada `a` no leyó lo leyó otro lector: los cuerpos de Part029 que 32 a no abrió los leyeron 28 a y 29 b; el
factorial que 28 a y 30 a no siguieron lo leyeron 32 a, 33 b y 27 b. **Salvedad:** los `d_q`, `d₁`, `D` salen de
`.exists` sobre filtros (`choose_prime_scale`, Part035:1733); la altura es la del testigo mínimo. Es la convención
del informe 16, no una propiedad del término Lean.

### 2.2 Part014:1634 `eventually_matrix` (26 a SIN DECIDIR, 27 b `exp₃`)

Hereda `eventually_condition` (Part013:562), que 24 a y 25 b dan en `exp₃` los dos, y `scaled_words (1/16)`,
absoluto. Decisión: **`exp₃`**.

### 2.3 Diferencias de rótulo, sin diferencia de cuenta

- Part003:995 `log_power_large`: 20 a `≤ exp₂` «en su rango» y `exp₄` por las llamadas de fuera; 21 b `exp₄`. Misma
  cuenta: `log L ≥ max(x,1)`, altura de `x` más 2; `x = 6A/η` y `8·2^{d+1}a/δ` son de altura 2. **`exp₄`**.
- Part012:952 `even_rounds`: leí la prueba (`rounds (α/2)`; `L ≥ c/α`, `α = ξ'/16`, `1/ξ` de altura 1). **`≤ exp₂`**.
- Part012:51 `eventually_qe` y Part034:232: sin usos según los dos.
- Part015:1838, Part033:1654, 2014, 2046: `a` escribe `≤ exp₃` y `b` `exp₂(poly C)`. Es `exp₂` de un polinomio en `C`
  de grado mayor que el de `X`; tomé **`exp₃`** como cota.
- Part032:1983: 26 a «sin uso», 27 b `exp₃`. Tomé `exp₃`.

### 2.4 Las cinco filas del camino original

Verifiqué con `grep` en `_gate_lean/Flat03.lean`: `get_smalls`, `Extraction`, `get_blocks`, `fixed_piece_rate` y
`extraction_of_ggmt` aparecen sólo en dos comentarios (l. 387 y 565). Con el recorte 03 no están en el camino.
Para la prueba original: 26 a no calculó su altura («torre de `ξ`, la fuente conocida del `exp₇`») y 27 b pone
`≤ exp₄` «por fila». No es un acuerdo, y la cota de 27 b para Part014:1933 (tres extracciones encadenadas) no cuadra
a simple vista con la lectura `exp₇` del informe L sin el recorte. **No la decidí: SIN DECIDIR.**

### 2.5 Definiciones (los dos lectores SIN DECIDIR)

- Part001:1371 `SampleConstruction` = `bank_preparation` (`exp₃`, 26 a y 27 b) ∩ `eventually_matrix` (`exp₃`, §2.2)
  ∩ `Post.parameters` (`exp₄`, los dos). **`exp₄`.**
- Part000:557 `PoolLemma`, con 03: `local_splits` (`exp₃`), `piece_dichotomy` (`≤ exp₂`), `get_ordinary` (`exp₃`),
  `reassembly_budget`. **`exp₃`**, con la salvedad de que los filtros propios de `Flat03` no están entre las 249
  filas y no los releí (los cubre el informe 16 y el gate 14).
- Part000:142 `Exclusion` = máximo de las dos; `N ≥ n₀²` no cambia la altura (20 a, 21 b nota C). **`exp₄`.**

## 3. Listas finales (punto 3)

- **`> exp₄`: ninguna.**
- **`exp₄` (19):** Part000:142; Part001:1371; Part003:995; Part008:946, 1033, 1340, 1356; Part009:653, 1834, 1890,
  1904; Part013:22, 236, 249, 266, 274, 399, 414; Part014:1526. Todas cuelgan de los tres cuellos ya conocidos
  (`tilt_window`, `prior_density`, `pattern_uniform`); 22 a/23 b y 24 a/25 b coinciden fila por fila.
- **SIN DECIDIR por los dos (4):** las definiciones de §2.5, decididas ahí.
- **SIN DECIDIR al cierre (5):** las de §2.4.

## 4. Veredicto (punto 4)

PARCIAL (lectura conciliada, sin gate): con los recortes 02 y 03, ningún `∀ᶠ` de los 249 en el camino a `target`
pide `n` por encima de `exp₄(O(X))`, `X = C⁵log⁶C`. La rama `SplitLemma` queda en `exp₃`; el máximo sigue en los
tres cuellos de `Post.parameters`.

## Qué queda probado

Nada sube a PROBADO. Como lectura: el conteo (249 = 249 en los catorce informes, exacto); 203 filas con altura
coincidente o compatible entre dos lectores de modelos distintos; 41 decididas acá con la cuenta de §2.

## Qué no

1. Las cinco filas de §2.4 en la prueba original.
2. Las alturas de los parámetros de `Post.parameters` (`1/η`, `1/ρ`, `a`, `u`, `1/δ`) las toman 22–27 del informe 16;
   no las releí. Si alguna fuera de altura 3, las 19 filas `exp₄` subirían.
3. Los `∀ᶠ` de `Flat03.lean` y `Sparse02.lean` no están entre las 249 filas.
4. `1/α ≍ q³` (Part005:603–606) y los cuerpos de `Tiny.mul/add/pow` no los releí; me apoyo en dos lectores cada uno.
5. Convención de testigo mínimo en los `.exists`; constantes absolutas enormes cuentan como altura 0.
6. La regla del script para «compatibles» y «cota mayor» es mecánica sobre la celda de altura; revisé a mano las 46
   mías y los casos de celda rota, no las 165 coincidentes una por una contra el Lean.

## Primer paso que falla o falta

Para PROBADO según el criterio: una altura acordada de Part014:1933 en el camino original (cuánto sube `1/ξ` en
cada una de las tres extracciones). Para el veredicto con recortes: releer la tabla de parámetros del informe 16.

## Siguiente paso concreto

Un lector que tabule los `∀ᶠ` de `Flat03.lean` y `Sparse02.lean` con el mismo formato, y un gate del otro modelo
sobre §2.1 (pasos 1 a 3) contra Part005:603–606 y Part028:1508–1601.

## Script (genera `M_umbrales.md`; segundos, un núcleo)

```python
import re,glob,os
E=os.path.expanduser('~/enjambre82/frentes/45_conciliacion_de_umbrales/review/enjambre/')
H=os.path.expanduser('~/howe82/Conjectures/Erdos/P82/')
ranges={ '000_007':range(0,8),'008_009':[8,9],'010_013':range(10,14),'014_017_032_033':[14,15,16,17,32,33],'028_029':[28,29],'030_031':[30,31],'034_036':[34,35,36]}
order=['000_007','008_009','010_013','014_017_032_033','028_029','030_031','034_036']
actual={}
for k,ps in ranges.items():
    L=[]
    for p in ps:
        for i,l in enumerate(open(H+'Part%03d.lean'%p),1):
            if '∀ᶠ' in l: L.append((p,i))
    actual[k]=L
out={};cnt={}
for f in sorted(glob.glob(E+'[23][0-9]_umbrales_*.md')):
    b=os.path.basename(f); num=int(b[:2])
    if num<20 or num>33: continue
    k=b[12:-5]; rd=b[-4]
    rows=[];hdr=None
    lines=open(f).read().split('\n')
    for i,l in enumerate(lines):
        if not l.startswith('|'): hdr=None; continue
        cells=[c.strip() for c in re.split(r'(?<!\\)\|',l)[1:-1]]
        if i+1<len(lines) and re.match(r'^\|[-|: ]+$',lines[i+1]): hdr=cells; continue
        if re.match(r'^\|[-|: ]+$',l) or hdr is None: continue
        if not any('Línea' in h for h in hdr) or not any('Altura' in h for h in hdr): continue
        li=[j for j,h in enumerate(hdr) if 'Línea' in h][0]
        ai=[j for j,h in enumerate(hdr) if 'Altura' in h][-1]
        ci=[j for j,h in enumerate(hdr) if 'Camino' in h]
        c=cells[li].replace('*',''); m=re.match(r'(?:\d{3}:|Part\d+:)?(\d+)',c)
        if not m: continue
        ln=int(m.group(1))
        lem=re.findall(r'`([^`]+)`',c+' '+(cells[li+1] if 'Lema' in hdr[li+1] else ''))
        rows.append((ln,lem[0] if lem else c,cells[ai-len(hdr)],cells[ci[0]-len(hdr)] if ci else ''))
    A=actual[k]; ptr=0; res={}
    for r in rows:
        j=ptr
        while j<len(A) and A[j][1]!=r[0]: j+=1
        if j==len(A):
            j=0
            while j<len(A) and (A[j][1]!=r[0] or A[j] in res): j+=1
        if j==len(A): continue
        res[A[j]]=r; ptr=j+1
    out[(k,rd)]=res; cnt[(k,rd)]=(len(res),len(A))
def norm(a):
    a=a.replace('*','')
    if re.match(r'^3\\?$',a.strip()) or a.strip().startswith('3\\'): return 3
    if 'SIN DECIDIR' in a or re.match(r'^SD',a) or 'SD' in a[:40] and 'exp' not in a[:10]: return 'SD'
    if re.search(r'[Nn]o es (un )?umbral|sin umbral|sin objeto|no llega al teorema|no decidido: sin consumidores|no instanciado',a): return 'NU'
    m=re.search(r'exp([₀-₉])',a)
    if not m: return '?'
    return '₀₁₂₃₄₅₆₇₈₉'.index(m.group(1))
OFF={(14,1200),(14,1865),(14,1931),(14,1933),(15,1540)}
OV={ # mis decisiones: (altura, nota)
(0,142):('exp₄','45, §2.5: máximo de 557 y 1371'),
(0,547):('exp₃','45, §2.1'),
(0,557):('exp₃','45, §2.5 (con 03; filtros propios de `Flat03` no releídos)'),
(1,1371):('exp₄','45, §2.5: hereda Part014:1526'),
(3,995):('exp₄','a y b (paramétrica: `exp₄` por las llamadas de `tilt_window` y `prior_density`; propia `≤ exp₂`)'),
(12,51):('sin uso','a y b (0 usos; instanciada daría `exp₃`)'),
(12,952):('≤ exp₂','a y b en la cuenta (`L ≥ c/ξ`, `1/ξ` de altura 1); b rotula `exp₃` por la cota del lema 943'),
(14,1634):('exp₃','45, §2.2: hereda Part013:562'),
(32,1983):('exp₃','45: a la da sin uso, b `exp₃`; tomo la cota de b'),
(29,857):('≤ exp₂','45: fuera del camino (`choices`); cota de b'),
(30,426):('≤ exp₂','45: hereda la fila `hd`; cota de b'),
(34,232):('sin uso','a y b (0 usos; b: instanciada `exp₃`)'),
}
SD1={(14,1147),(15,65),(17,516),(32,1708)}
lab={2:'≤ exp₂',3:'exp₃',4:'exp₄'}
T=[];stats={}
for k in order:
    a=out[(k,'a')];b=out[(k,'b')]
    for key in actual[k]:
        ra=a.get(key);rb=b.get(key)
        na=norm(ra[2]) if ra else 'FALTA'; nb=norm(rb[2]) if rb else 'FALTA'
        lem=(ra or rb)[1]
        if len(lem)<4 or lem.isdigit() or 'ídem' in lem: lem=(rb or ra)[1]
        if key in OFF: alt,who='fuera del camino con 03; original SIN DECIDIR','45, §2.4 (a: no calculada; b: `≤ exp₄` por fila)'
        elif key in OV: alt,who=OV[key]
        elif isinstance(na,int) and isinstance(nb,int):
            if max(na,2)==max(nb,2): alt,who=lab[max(na,2)],'a y b'
            else: alt,who=lab[max(na,nb,2)],'45: cota mayor de las dos (a `%s`, b `%s`)'%(lab[max(na,2)],lab[max(nb,2)])
        elif na=='NU' and nb=='NU': alt,who='no es umbral en `n`','a y b'
        elif 'NU' in (na,nb) and isinstance(na if nb=='NU' else nb,int):
            v=na if nb=='NU' else nb
            alt,who=lab[max(v,2)]+' (hipótesis o filtro heredado)','a y b compatibles: uno la rotula «no es umbral propio», el otro la acota'
        elif 'SD' in (na,nb) and isinstance(na if nb=='SD' else nb,int):
            v=na if nb=='SD' else nb
            alt,who=lab[max(v,2)],'45, §2.1 (%s SIN DECIDIR; %s la decide)'%(('a','b') if na=='SD' else ('b','a'))
        elif {na,nb}=={'SD','NU'} or {na,nb}=={'?','NU'}: alt,who='no es umbral en `n`','45: sin uso o hipótesis'
        else: alt,who='REVISAR %s/%s'%(na,nb),'—'
        sa=ra[2][:70].replace('|','¦') if ra else '—'; sb=rb[2][:70].replace('|','¦') if rb else '—'
        T.append((key,lem,alt,who,str(na),str(nb)))
        stats[alt]=stats.get(alt,0)+1
with open(E+'M_umbrales.md','w') as o:
    o.write('# M_umbrales · Tabla única de los 249 `∀ᶠ` de `~/howe82/Conjectures/Erdos/P82/`\n\n')
    o.write('24/12/2026. Encargo 45 (`claude-fable-5-2`, un agente). **Sin gate. Lectura, no teorema.** Generada por script desde las tablas 20–33; cuentas y salvedades en `45_conciliacion_de_umbrales.md`.\n')
    o.write('«Altura» es cota superior en la convención del informe 16 (`exp_k(O(X))`, `X = C⁵log⁶C`; `≤ exp₂` incluye umbrales absolutos), con los recortes 02 y 03 y testigos mínimos en los `.exists`. Columnas a/b: clase leída por cada lector (2, 3, 4 = `exp_k`; NU = no es umbral propio en `n`; SD = sin decidir; ? = celda sin altura explícita).\n\n')
    o.write('| # | Archivo | Línea | Lema | Altura acordada | a | b | Quién la decidió |\n|---|---|---|---|---|---|---|---|\n')
    for i,(key,lem,alt,who,na,nb) in enumerate(T,1):
        o.write('| %d | Part%03d | %d | `%s` | %s | %s | %s | %s |\n'%(i,key[0],key[1],lem.replace('|','¦'),alt,na,nb,who))
    o.write('\n## Recuento\n\n')
    for s,v in sorted(stats.items(),key=lambda x:-x[1]): o.write('- %s: %d\n'%(s,v))
print(cnt); print(len(T)); print(stats)
for t in T:
    if 'REVISAR' in t[2] or t[3].startswith('45'): print(t)
```

ESTADO: PARCIAL — con los recortes 02 y 03 ninguna de las 244 filas con altura supera `exp₄`; quedan sin decidir Part014:1200, 1865, 1931, 1933 y Part015:1540, que sólo están en el camino original.
