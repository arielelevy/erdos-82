import io, re, math

s = io.open('paper/RAM_esqueleto_2026-08-16.md', encoding='utf-8').read()

print('COHERENCIA DE LOS NUMEROS DEL ESQUELETO')
print('=' * 60)

# 1. los numeros clave, cuantas veces y con que valor
claves = {
    'g (piso)':        [r'0,51929', r'0,5193'],
    'Delta':           [r'Δ = 0,0031', r'0,0031'],
    'g+Delta':         [r'0,5224'],
    'delta*':          [r'0,0356'],
    'delta prima':     [r'0,0224'],
    'b0':              [r'b₀ = 0,20', r'0,1424'],
    'eps0 gemelos':    [r'0,0440', r'0,068'],
    'vara':            [r'1,947', r'2,8 %', r'1,9554'],
    'umbral g-1/2':    [r'0,01929'],
}
for k, pats in claves.items():
    tot = sum(len(re.findall(p, s)) for p in pats)
    print(f'  {k:<18} {tot:>3} menciones')

print()
print('ARITMETICA (recalculada, no copiada del texto)')
print('=' * 60)
g = 1/math.log2(3.799202739615937)
d_star, d_prima, Delta = 0.0356, 0.0224, 0.0031
print(f'  g = 1/log2(3,7992...)            = {g:.7f}   texto: 0,51929   {"OK" if abs(g-0.51929)<1e-5 else "MAL"}')
print(f'  g + Delta                        = {g+Delta:.7f}   texto: 0,5224    {"OK" if abs(g+Delta-0.5224)<1e-4 else "MAL"}')
print(f'  1/2 + delta_prima                = {0.5+d_prima:.7f}   texto: 0,5224    {"OK" if abs(0.5+d_prima-0.5224)<1e-4 else "MAL"}')
print(f'  1/2 + delta* (T1)                = {0.5+d_star:.7f}   texto: 0,5356    {"OK" if abs(0.5+d_star-0.5356)<1e-4 else "MAL"}')
print(f'  g - 1/2                          = {g-0.5:.7f}   texto: 0,01929   {"OK" if abs(g-0.5-0.01929)<1e-5 else "MAL"}')
print(f'  intervalo util (g-1/2, delta*)   ancho {d_star-(g-0.5):.5f}   texto: 0,0163  {"OK" if abs(d_star-(g-0.5)-0.0163)<1e-4 else "MAL"}')
print(f'  comparacion (1/2+delta*-g)/Delta = {(0.5+d_star-g)/Delta:.3f}x  texto: 5,26x   {"OK" if abs((0.5+d_star-g)/Delta-5.26)<0.02 else "MAL"}')
print(f'  delta*/delta_prima               = {d_star/d_prima:.3f}x  texto: 1,59x   {"OK" if abs(d_star/d_prima-1.59)<0.01 else "MAL"}')
print(f'  b0 minimo = 4*delta*             = {4*d_star:.5f}   texto: 0,1424   {"OK" if abs(4*d_star-0.1424)<1e-5 else "MAL"}')
print(f'  kappa = b0/4 con b0=0,20         = {0.20/4:.5f}   > delta* = {d_star}  {"OK" if 0.05>d_star else "MAL"}')
B_break = 2**(1/(g+Delta))
print(f'  B_break = 2^(1/(g+Delta))        = {B_break:.5f}   texto: 3,7692   {"OK" if abs(B_break-3.7692)<1e-3 else "MAL"}')
print(f'  ventana T2 = (3,7992-B_break)/B  = {(3.7992-B_break)/3.7992*100:.3f}%  texto: 0,79%  {"OK" if abs((3.7992-B_break)/3.7992*100-0.79)<0.02 else "MAL"}')
print(f'  margen vara S2 = 1,94739/1,895   = {(1.94739/1.895-1)*100:.2f}%   texto: 2,8%    {"OK" if abs((1.94739/1.895-1)*100-2.8)<0.1 else "MAL"}')

print()
print('CONTRADICCIONES BUSCADAS EXPLICITAMENTE')
print('=' * 60)
chequeos = [
    ('dice todavia "un solo parametro" sin matizar', r'descansa en \*\*un solo parámetro\*\*\.'),
    ('dice todavia "direcciones opuestas"',           r'se mueven en direcciones opuestas'),
    ('dice todavia "margen 3×" para la vara',         r'vara.{0,40}margen 3×'),
    ('queda "- m³" como sustraendo',                  r'tr\(X⁴\) − m³'),
    ('queda eps0-prima',                              r'ε₀\''),
    ('T2 sin la clase C',                             r'liminf_\{n→∞\} f\(n\)/log₂ n'),
]
for nombre, pat in chequeos:
    hits = re.findall(pat, s)
    print(f'  {"LIMPIO" if not hits else "QUEDA ↯"}  {nombre}')
