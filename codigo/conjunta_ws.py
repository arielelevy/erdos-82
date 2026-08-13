# -*- coding: utf-8 -*-
"""LA CONJUNTA (w,t) DE VERDAD — con el peso binomial C(y,w) atado al nivel del cake.

perfil_capas §4 la lista como PENDIENTE ("30 lineas + pesos de Psi; decide delta*") y
§5 la da por corrida, pero NI conjunta_centrada.py NI integrar_constantes.py tienen `w`:
las dos barren lratio = l/y como PARAMETRO LIBRE sobre {0.5, 0.75, 1.0}.

La relacion que faltaba (R2_Rcount_capa2: el termino w de Psi pesa C(y,w) y su cake
corre a exponente l = y-w). Con s = w/y y y = c*log2(m):

    C(y,w)   = 2^{y H(s)}          = m^{c H(s)}
    t^{y-w}  = m^{-c (1-s) log2(1/t)}
    F(t)     = m^{-C_boost(t)}
  cobertura:  c*H(s) - c*(1-s)*log2(1/t) - C_boost(t) <= -4*gamma
  =>  C_boost(t) >= c*[H(s) - (1-s)*log2(1/t)] + 4*gamma  =: C_cake(s,t)

El codigo viejo es H(s)=1 con (1-s) libre. Pero H(s)=1 SOLO en s=1/2, que fuerza
l/y = 1/2. O sea: el escenario "lratio=1.0" (delta*=0.0353) usa peso maximo con nivel
maximo a la vez, y eso es imposible. El escenario lratio=1/2 SI es consistente (s=1/2),
pero es UN punto de la conjunta: hay que maximizar sobre s.

CRITERIO PREFIJADO (antes de correr):
  A) control: en s=1/2 el C_cake nuevo debe COINCIDIR con el viejo con lratio=1/2.
  B) si el peor s es 1/2  -> delta* = 0.0249 queda CONFIRMADO y la conjunta cierra.
  C) si el peor s NO es 1/2 -> delta* BAJA, y ESE es el resultado (no se ajusta la barra).
"""
import importlib.util, io, contextlib, math, sys, json

spec = importlib.util.spec_from_file_location("cnp", "conjunta_np.py")
m = importlib.util.module_from_spec(spec)
sys.argv = ["x"]
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)

def H(s):
    if s <= 0 or s >= 1: return 0.0
    return -s*math.log2(s) - (1-s)*math.log2(1-s)

def cake_ws(s, t, c, gamma):
    # SIDE-SWAP (Hcola_layercake §2(i)): se condiciona en el LADO GRANDE, asi que el
    # nivel del cake es l = w* = max(w, y-w)  =>  l/y = max(s, 1-s) >= 1/2.
    # (Mi primera version uso l = y-w, que es el lado chico: por eso el rincon w->y
    #  la mataba. perfil_capas §2 escribe "l = y-w"; con side-swap es max(w,y-w).)
    lr = max(s, 1.0 - s)
    return c*(H(s) - lr*math.log2(1.0/t)) + 4.0*gamma

def cubre_ws(delta, gamma, ns=400, nt=2000):
    c = 0.5 + delta
    for i in range(1, ns):
        s = i/float(ns)
        for j in range(1, nt):
            t = j/float(nt)
            cc = cake_ws(s, t, c, gamma)
            if cc <= 0.0: continue
            if m.C_boost(t, delta) < cc: return False
    return True

def delta_star_ws(gamma, lo=0.0, hi=0.25):
    if not cubre_ws(lo, gamma): return 0.0
    for _ in range(40):
        mid=(lo+hi)/2
        if cubre_ws(mid, gamma): lo=mid
        else: hi=mid
    return lo

def peor(delta, gamma, ns=400, nt=2000):
    c=0.5+delta; best=1e9; arg=None
    for i in range(1,ns):
        s=i/float(ns)
        for j in range(1,nt):
            t=j/float(nt)
            cc=cake_ws(s,t,c,gamma)
            if cc<=0.0: continue
            g=m.C_boost(t,delta)-cc
            if g<best: best,arg=g,(s,t)
    return arg,best

if __name__ == "__main__":
    print("A) CONTROL en s=1/2 (debe coincidir con el C_cake viejo, lratio=1/2)")
    c=0.52489
    for t in (0.3,0.5,0.623,0.8):
        a=cake_ws(0.5,t,c,0.010); b=m.C_cake(t,c,0.010,0.5)
        print(f"   t={t:.3f}  nuevo {a:+.6f}   viejo {b:+.6f}   dif {a-b:+.1e}")
    print()
    out={}
    for gamma in (0.020,0.015,0.010,0.005):
        d=delta_star_ws(gamma)
        (s,t),g=peor(d,gamma)
        out[gamma]=dict(delta_star=round(d,5), s=round(s,4), t=round(t,4))
        viejo = m.delta_star(gamma,0.5)
        print(f"gamma={gamma:.3f}  delta*(conjunta w,t) = {d:.5f}   peor s={s:.3f} t={t:.3f}"
              f"   |  viejo (l/y=1/2 fijo) = {viejo:.5f}   dif {d-viejo:+.5f}")
    json.dump(out, open("resultados_funsearch/conjunta_ws.json","w"), indent=1)
    print("\nvara GNNW = 0.01929")
