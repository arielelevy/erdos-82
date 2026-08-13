# BREAK-EVEN reparametrizado en gamma — 2026-08-13.
#
# robustez_conjunta.jl calcula el break-even con gam = 0.010 FIJO, o sea con el delta*
# MAS BAJO de los tres que circulan (0.0249). Pero `Hcola_layercake` §3 autoriza gamma -> 0
# pagando w3 = O(c/gamma) CONSTANTE, y el barrido (conjunta.jl gamma) da delta* -> 0.035596.
# Como el break-even es "el eta donde la vara alcanza a delta*", un delta* mayor lo corre
# hacia afuera: MAS vida util.
#
# CRITERIO PREFIJADO: reproducir eta_crit = 0.662 / B = 3.6719 con gam = 0.010 antes de
# leer cualquier otra fila.

include(joinpath(@__DIR__, "conjunta.jl"))

Ge(l, eta) = (1 + eta) * (-0.25l + 0.03l^2 + 0.08l^3) * exp(-l)
logh_e(l, eta) = -(l <= 1 ? Ge(l, eta) : l * Ge(1/l, eta)) + l*log(l) - (1+l)*log1p(l)
grid_eta(eta) = Grid(collect(0.01:0.01:40.0), 500) |> g ->
    Grid(g.lam, [logh_e(l, eta) for l in g.lam], 500)
vara_eta(eta) = 1 / log2(4 * exp(Ge(1.0, eta))) - 0.5

function dstar_eta(eta, gam, ns, nt)
    kc = KCache(grid_eta(eta))
    cubre(kc, 0.0, gam, ns, nt) || return 0.0
    lo, hi = 0.0, 0.9
    for _ in 1:40
        mid = (lo+hi)/2
        cubre(kc, mid, gam, ns, nt) ? (lo=mid) : (hi=mid)
    end
    lo
end

function breakeven(gam)
    lo, hi = 0.0, 4.0
    for _ in 1:20
        mid = (lo+hi)/2
        dstar_eta(mid, gam, 250, 1500) > vara_eta(mid) ? (lo=mid) : (hi=mid)
    end
    (lo+hi)/2
end

println("== CONTROL: gam = 0.010 debe dar eta_crit = 0.662, B = 3.6719 ==")
e0 = breakeven(0.010)
B0 = 4*exp(Ge(1.0, e0))
ok = abs(e0 - 0.662) < 0.01
println("  eta_crit = ", round(e0, digits=3), "  B = ", round(B0, digits=4), "  ",
        ok ? "OK" : "MISMATCH")
ok || error("control fallado")

println("\n== BREAK-EVEN vs gamma  (delta* sube al bajar gamma => el break-even se corre) ==")
println(rpad("gamma",9), lpad("delta*(eta=0)",15), lpad("eta_crit",10), lpad("B diag",10),
        lpad("margen s/ 3.7992",18))
for gam in (0.010, 0.005, 0.002, 0.001, 0.0)
    d0 = dstar_eta(0.0, gam, 400, 3000)
    e = breakeven(gam)
    B = 4*exp(Ge(1.0, e))
    println(rpad(gam,9), lpad(round(d0,digits=6),15), lpad(round(e,digits=3),10),
            lpad(round(B,digits=4),10),
            lpad(string(round(100*(B/3.7992 - 1), digits=2), " %"), 18))
    flush(stdout)
end
println("\n  (margen = cuanto puede MEJORAR la constante diagonal 3.7992 antes de que el")
println("   piso heredado alcance a delta* y (RAM) quede subsumido. teorema_RAM §0.16")
println("   declara 3.70-3.745 con delta* fijo; robustez_conjunta.jl da 3.6719 a gam=0.01.)")
println("  ⚠ ojo con el signo: B menor = mejor cota de Ramsey. El margen es hacia ABAJO.")
