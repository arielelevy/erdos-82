include(joinpath(@__DIR__, "conjunta.jl"))
# Cuanto tendria que MEJORAR la cota de Ramsey off-diagonal R(k, lambda*k) para que
# delta* llegue a un objetivo. Se parametriza con un factor multiplicativo f >= 1 sobre
# h(lambda) (h = 1/tasa de crecimiento; h mas grande = cota de Ramsey MEJOR).
const PC = 0.6125
mk(f) = Grid(collect(0.01:0.01:40.0), 500)   # placeholder, se reemplaza logh abajo

function grid_mejorado(f)
    lam = collect(0.01:0.01:40.0)
    Grid(lam, [logh(l) + log(f) for l in lam], 500)
end

function dstar_con(f, gam, ns, nt)
    kc = KCache(grid_mejorado(f))
    cubre(kc, 0.0, gam, ns, nt) || return (0.0, kc)
    lo, hi = 0.0, 0.9
    for _ in 1:40
        mid = (lo+hi)/2
        cubre(kc, mid, gam, ns, nt) ? (lo=mid) : (hi=mid)
    end
    (lo, kc)
end

println("== Cuanto Ramsey off-diagonal hace falta ==")
println("binding: lambda* = 3.60, y hoy R(k,3.6k) <= 9.304^k  (Erdos-Szekeres 11.12 / 1.195)")
println()
println(rpad("f (mejora en h)",17), lpad("tasa R(k,3.6k)",16), lpad("K(0.6135)",11),
        lpad("delta*",10), lpad("vs vara",9))
for f in (1.0, 1.02, 1.05, 1.10, 1.20, 1.40)
    d, kc = dstar_con(f, 0.010, 400, 3000)
    tasa = exp(-(logh(3.60) + log(f)))
    println(rpad(round(f,digits=3),17), lpad(round(tasa,digits=4),16),
            lpad(round(Kc(kc,0.6135),digits=5),11), lpad(round(d,digits=5),10),
            lpad(string(round(d/0.01929,digits=2),"x"),9))
    flush(stdout)
end
println()
for obj in (0.030, 0.050)
    lo, hi = 1.0, 2.0
    for _ in 1:22
        mid=(lo+hi)/2
        first(dstar_con(mid, 0.010, 250, 1500)) >= obj ? (hi=mid) : (lo=mid)
    end
    println("delta* = $obj  =>  f = ", round(hi,digits=4),
            "   o sea R(k,3.6k) <= ", round(exp(-(logh(3.60)+log(hi))),digits=4), "^k",
            "  (hoy 9.304, ES 11.12)")
    flush(stdout)
end
