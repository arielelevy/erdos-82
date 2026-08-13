include(joinpath(@__DIR__, "conjunta.jl"))
# ROBUSTEZ CONJUNTA: la vara y delta* salen de la MISMA G de GNNW, en papeles opuestos.
#   diagonal:  B = 4*e^{G(1)} = 3.7992  =>  vara = 1/log2(B)      (mejor G => vara SUBE)
#   nuestro:   h(3.6) via lambda*G(1/lambda)  =>  delta*           (mejor G => delta* SUBE)
# Si el metodo mejora (G -> (1+eta)G, mas negativa), quien gana?
# CRITERIO PREFIJADO: si delta* - vara DECRECE con eta, el teorema es FRAGIL al progreso
# futuro en Ramsey y hay que enunciarlo parametricamente ya. Si CRECE, es robusto.

Ge(l, eta) = (1 + eta) * (-0.25l + 0.03l^2 + 0.08l^3) * exp(-l)
logh_e(l, eta) = -(l <= 1 ? Ge(l, eta) : l * Ge(1/l, eta)) + l*log(l) - (1+l)*log1p(l)

function grid_eta(eta)
    lam = collect(0.01:0.01:40.0)
    Grid(lam, [logh_e(l, eta) for l in lam], 500)
end

# vara EN UNIDADES DE delta: el piso heredado es (1/log2 B)*log2 n, y delta es el
# exceso sobre 1/2, asi que la vara para delta es 1/log2(B) - 1/2.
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

println("== ROBUSTEZ CONJUNTA: la vara y delta* bajo una mejora del metodo (G -> (1+eta)G) ==")
println(rpad("eta",7), lpad("B diag",9), lpad("vara",9), lpad("R(k,3.6k)",11),
        lpad("delta*",10), lpad("margen",10), lpad("cociente",10), "  veredicto")
for eta in (0.0, 0.25, 0.5, 1.0, 2.0, 4.0)
    v = vara_eta(eta)
    d = dstar_eta(eta, 0.010, 400, 3000)
    B = 4*exp(Ge(1.0, eta))
    tasa = exp(-logh_e(3.60, eta))
    println(rpad(eta,7), lpad(round(B,digits=4),9), lpad(round(v,digits=5),9),
            lpad(round(tasa,digits=4),11), lpad(round(d,digits=5),10),
            lpad(round(d-v,digits=5),10), lpad(round(d/v,digits=3),10),
            d > v ? "  VIVE" : "  MUERTO")
    flush(stdout)
end

# break-even: el eta donde la vara alcanza a delta*
function breakeven()
    lo, hi = 0.0, 3.0
    for _ in 1:18
        mid = (lo+hi)/2
        dstar_eta(mid, 0.010, 250, 1500) > vara_eta(mid) ? (lo=mid) : (hi=mid)
    end
    (lo+hi)/2
end
etac = breakeven()
println()
println("BREAK-EVEN: eta_crit = ", round(etac, digits=3),
        "  =>  B diagonal = ", round(4*exp(Ge(1.0, etac)), digits=4),
        "  (teorema_RAM §0.16 declara 3.70-3.745)")
println("O sea: si el metodo CGMS/GNNW mejora mas de ", round(100etac, digits=0),
        " %, la vara pasa a delta* y (RAM) queda subsumido.")
