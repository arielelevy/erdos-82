import math
# El cuello secuencial: fijados v_1..v_{y-1}, el patron del ULTIMO vertice queda PINADO
# (a lo sumo ~y^2 patrones buenos de 2^{y-1}) ⟹ la libertad exponencial 2^{C(y,2)} y^{-y/2}
# se gasta ANTES del ultimo paso. La unica salida secuencial es HOLGURA: construir y+t
# vertices y borrar t al final, lo que da C(y+t,t) opciones.
# CRITERIO: hace falta  log2 C(y+t,t) >= (y/2) log2 y   (el deficit y^{-y/2}).
print(f"{'y':>5} {'deficit (y/2)log2 y':>20} {'t minimo':>9} {'t/y':>7} {'log2 y':>7} {'(t/y)/log2 y':>13}")
for y in (8,12,16,20,25,30,40,60,100,200,500,1000):
    defi = (y/2)*math.log2(y)
    t = 1
    while math.log2(math.comb(y+t,t)) < defi:
        t += 1
    print(f"{y:>5} {defi:>20.1f} {t:>9} {t/y:>7.3f} {math.log2(y):>7.3f} {(t/y)/math.log2(y):>13.4f}")
print("\ncontrol: si t/y fuera acotado, la holgura seria O(y) y el argumento secuencial")
print("cerraria. Si t/y ~ log2 y, la holgura es Theta(y log y) y el conjunto ampliado")
print("tiene tamano y+t ~ y log y ⟹ se vuelve el MISMO problema a escala mayor.")
