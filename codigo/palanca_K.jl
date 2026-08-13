include(joinpath(@__DIR__, "conjunta.jl"))
KC_FINO[] = KCache(G_FINO)
# bump ADITIVO UNIFORME de K para p >= pc (no rampa): aisla la palanca real
const PC = 0.6125
mutable struct Bump; e::Float64; end
const B = Bump(0.0)
# reemplazo de Kc con bump
Kb(p) = Kc(KC_FINO[], p) + (p >= PC ? B.e : 0.0)
cb2(t, delta) = begin
    p = 0.5 + t/2
    (p<=0||p>=1) && return -9.9
    k = Kb(p); 2*(k-0.5-delta)/k
end
function cubre2(delta, gam, ns, nt)
    c = 0.5+delta
    cbv = [cb2(j/nt, delta) for j in 1:(nt-1)]
    for i in 1:(ns-1), j in 1:(nt-1)
        cc = cake(i/ns, j/nt, c, gam); cc<=0 && continue
        cbv[j] < cc && return false
    end
    true
end
function ds2(gam, ns, nt)
    cubre2(0.0,gam,ns,nt) || return 0.0
    lo,hi=0.0,0.9
    for _ in 1:40; mid=(lo+hi)/2; cubre2(mid,gam,ns,nt) ? (lo=mid) : (hi=mid); end
    lo
end
println("BUMP ADITIVO UNIFORME de K en p >= $PC  (aisla la palanca, sin rampa)")
println(rpad("eps",10), lpad("K(0.6135)",12), lpad("delta*",10), lpad("d(delta*)/d(eps)",18))
base = ds2(0.010, 400, 3000)
for e in (0.0, 0.001, 0.002, 0.005, 0.010, 0.020)
    B.e = e
    d = ds2(0.010, 400, 3000)
    lev = e>0 ? (d-base)/e : NaN
    println(rpad(e,10), lpad(round(Kb(0.6135),digits=5),12), lpad(round(d,digits=5),10),
            lpad(isnan(lev) ? "-" : string(round(lev,digits=2)),18))
    flush(stdout)
end
