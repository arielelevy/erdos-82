# Frente GA (ola 5), instrumento propio (no importa codigo de G/S).
# 1) Lee las instancias de G (datos/inst_*.txt) y los testigos de S (datos/inst_h1s2_*.txt y lineas FIN
#    de logs/*.log, campo g=), deduplica por (id, grafo) y avisa si un mismo id tiene dos grafos.
# 2) Chequea simetria, secuencia de grados, spread, y PRIMALIDAD (sin modulo no trivial) con una
#    implementacion propia: para cada par {u,v}, clausura por «separadores» (z fuera de M con
#    vecinos en M distintos de 0 y de M); el grafo es primo sii toda clausura de par es V.
# 3) Escribe listas id<TAB>hex por orden n para GA_bruto.jl.
# Uso: python GA_prep.py <dir_G> <dir_S> <dir_salida>
import sys, os, glob, re, collections

def leer(hx):
    rows = hx.strip().split('.')
    n = len(rows)
    adj = [int(r, 16) for r in rows]
    for u in range(n):
        assert not (adj[u] >> u) & 1
        assert adj[u] >> n == 0
        for v in range(n):
            assert ((adj[u] >> v) & 1) == ((adj[v] >> u) & 1)
    return adj, n

def primo(adj, n):
    V = (1 << n) - 1
    if n < 3:
        return True, None
    for u in range(n):
        for v in range(u + 1, n):
            M = (1 << u) | (1 << v)
            cambio = True
            while cambio:
                cambio = False
                fuera = V & ~M
                z = fuera
                while z:
                    b = z & -z
                    w = b.bit_length() - 1
                    x = adj[w] & M
                    if x != 0 and x != M:
                        M |= b
                        cambio = True
                    z ^= b
            if M != V:
                return False, M
    return True, None

def main():
    dG, dS, out = sys.argv[1], sys.argv[2], sys.argv[3]
    inst = collections.OrderedDict()   # id -> hex
    meta = {}
    conflictos = []
    def agregar(i, hx, origen, extra):
        if i in inst and inst[i] != hx:
            conflictos.append((i, origen))
            i = i + '@' + os.path.basename(origen)
        if i not in inst:
            inst[i] = hx
            meta[i] = (origen, extra)
    for f in sorted(glob.glob(os.path.join(dG, 'inst_*.txt'))):
        for ln in open(f):
            p = ln.split()
            if len(p) < 5:
                continue
            agregar(p[0], p[-1], f, 'h=%s F=%s' % (p[2], p[3]))
    for f in sorted(glob.glob(os.path.join(dS, 'datos', 'inst_*.txt'))):
        for ln in open(f):
            p = ln.split()
            if len(p) < 5:
                continue
            agregar(p[0], p[-1], f, 'h=%s F=%s' % (p[2], p[3]))
    for f in sorted(glob.glob(os.path.join(dS, 'logs', 'med*.log'))):
        for ln in open(f):
            if not ln.startswith('FIN'):
                continue
            kv = dict(re.findall(r'(\w+)=(\S+)', ln))
            i = 'S_%s_n%s_%s_seed%s' % (kv['modo'], kv['n'], kv['fam'], kv['seed'])
            agregar(i, kv['g'], f, 'val=%s spread=%s F=%s F1=%s primo=%s' % (kv['val'], kv['spread'], kv['F'], kv['F1'], kv['primo']))
    os.makedirs(out, exist_ok=True)
    porn = collections.defaultdict(list)
    with open(os.path.join(out, 'GA_prep.tsv'), 'w') as fo:
        fo.write('id\tn\tdmin\tdmax\tspread\tgrados\tprimo\tmodulo\torigen\tautor\n')
        for i, hx in inst.items():
            adj, n = leer(hx)
            deg = [bin(a).count('1') for a in adj]
            cnt = collections.Counter(deg)
            pr, M = primo(adj, n)
            mod = '' if pr else format(M, 'x')
            fo.write('%s\t%d\t%d\t%d\t%d\t%s\t%s\t%s\t%s\t%s\n' % (
                i, n, min(deg), max(deg), max(deg) - min(deg),
                ','.join('%d:%d' % kv for kv in sorted(cnt.items())), pr, mod,
                os.path.basename(meta[i][0]), meta[i][1]))
            porn[n].append((i, hx))
    for n, L in porn.items():
        with open(os.path.join(out, 'lista_n%d.tsv' % n), 'w') as fo:
            for i, hx in L:
                fo.write('%s\t%s\n' % (i, hx))
    print('instancias', len(inst), 'conflictos de id', conflictos)
    print({n: len(L) for n, L in sorted(porn.items())})

main()
