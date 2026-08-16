# HG13 — REVALIDACION de E.2 con la OMEGA REAL de S1.1 (el unico item que bloquea).
# 2026-08-16. Documentos: E2_acople_2026-08-16.md, RAM_simplificacion_v2_2026-08-16.md.
# julia --threads=16 hg13_omega_real.jl
#
# POR QUE: HG10/HG11 midieron E_rel con una omega SIMPLIFICADA (e(F0) = w fijo) y el
# control twin NO discrimino => la validacion quedo incompleta. La omega REAL de S1.1
# (leida de smooth_e2_test.jl: mejor_combo) es la condicion de VENTANA:
#     para cada i: dt_i := deg_int(i) + [i <= wp] + A[a,u_i] + A[b,u_i]  in {q, q+1},  q = wp+pb
# ⚠ Nota estructural: la omega real lee aristas internas Y las aristas de los u_i hacia
# a,b. dev^2 lee A[v,u_i] y A[a,v], A[b,v] con v fuera de F0 => las familias siguen siendo
# DISJUNTAS (v != u_i) => el Lema D se sostiene con la omega real.
#
# CRITERIOS PREFIJADOS (HG13):
#  (a) NO CRECE EN k: E_rel(k1=4)/E_rel(k1=3) <= 1.5 en los hosts sanos, a las dos escalas.
#  (b) ★ EL TWIN DISCRIMINA: E_rel(twin) >= 3 * max(E_rel(gnp), E_rel(bloques)) en algun k1.
#      Este es el criterio que FALLO con la omega simplificada. Si vuelve a fallar, el
#      estadistico E_rel no es el correcto y hay que repensar la validacion.
#  (c) DECAE EN m en los sanos (pendiente negativa).

using Random, Statistics, Printf, Base.Threads

function gnp_host(m, seed; bloques=false)
    rng = MersenneTwister(seed); A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        pv = 0.5
        if bloques
            pu_ = u <= m÷2 ? 0.50 : 0.544; pv_ = v <= m÷2 ? 0.50 : 0.544
            pv = (pu_+pv_)/2
        end
        e = rand(rng) < pv ? 1 : 0; A[u,v]=e; A[v,u]=e
    end; A
end
function twin_host(m, seed; t=4)
    rng = MersenneTwister(seed); nb_=cld(m,t)
    filas = [[rand(rng)<0.5 ? 1 : 0 for _ in 1:m] for _ in 1:nb_]
    A = zeros(Int,m,m)
    for u in 1:m; f=filas[cld(u,t)]; for v in 1:m; A[u,v]=f[v]; end; end
    for u in 1:m, v in (u+1):m; A[v,u]=A[u,v]; end
    for u in 1:m; A[u,u]=0; end; A
end

"""E_rel con la OMEGA REAL de S1.1 (condicion de ventana), enumeracion exacta de tuplas."""
function erel_omega_real(A::Matrix{Int}, m::Int, k1::Int, wp::Int, pb::Int; a=1, b=2)
    q = wp + pb
    cand = [v for v in 1:m if v != a && v != b]; nc = length(cand)
    accw = zeros(Float64, nc); accwd = zeros(Float64, nc)
    accd = zeros(Float64, nc); accn = zeros(Float64, nc)
    @threads for i1 in 1:nc
        tup = zeros(Int, k1); rest = [j for j in 1:nc if j != i1]
        combos = Vector{Vector{Int}}()
        if k1 == 3
            for i2 in rest, i3 in rest; i2==i3 && continue; push!(combos,[i1,i2,i3]); end
        else
            for i2 in rest, i3 in rest, i4 in rest
                (i2==i3||i2==i4||i3==i4) && continue; push!(combos,[i1,i2,i3,i4]); end
        end
        for cb in combos
            for t in 1:k1; tup[t] = cand[cb[t]]; end
            # ---- OMEGA REAL: condicion de ventana de S1.1 ----
            okw = true
            for i in 1:k1
                deg = 0
                for j in 1:k1
                    j == i && continue
                    deg += A[tup[i], tup[j]]
                end
                dt = deg + (i <= wp ? 1 : 0) + A[a,tup[i]] + A[b,tup[i]]
                if dt != q && dt != q+1; okw = false; break; end
            end
            om = okw ? 1.0 : 0.0
            # ---- dev^2 (identico al test original) ----
            na = 0; nc2 = 0
            for v in cand
                inT=false; for t in 1:k1; if tup[t]==v; inT=true; break; end; end
                inT && continue; nc2 += 1; na += A[a,v]
            end
            qav = na/max(nc2,1); d = 0.0
            for v in cand
                inT=false; for t in 1:k1; if tup[t]==v; inT=true; break; end; end
                inT && continue
                A[b,v] == pb || continue
                ok = true
                for ii in 1:k1
                    quiere = ii <= wp ? 1 : 0
                    if A[v,tup[ii]] != quiere; ok=false; break; end
                end
                ok || continue
                d += A[a,v] - qav
            end
            d2 = d*d
            accn[i1] += 1.0; accd[i1] += d2
            accw[i1] += om; accwd[i1] += om*d2
        end
    end
    W = sum(accw); WD = sum(accwd); D = sum(accd); N = sum(accn)
    (W == 0 || D == 0) && return (NaN, W/N)
    (abs((WD/W)/(D/N) - 1), W/N)
end

function main()
    println("HG13 — E_rel con la OMEGA REAL de S1.1. threads=", nthreads())
    println("criterio (b) es el que fallo con la omega simplificada: el twin debe discriminar\n")
    println(" host      m   k1  wp pb   masa(omega)   E_rel")
    R = Dict{Tuple{String,Int,Int},Float64}()
    for (nom,mk) in [("gnp",(m,s)->gnp_host(m,s)),
                     ("bloques",(m,s)->gnp_host(m,s;bloques=true)),
                     ("twin",(m,s)->twin_host(m,s))]
        for m in [28, 34, 40]
            for k1 in [3,4]
                (k1==4 && m>34) && continue
                A = mk(m,13)
                # elegir (wp,pb) de masa maxima, como hace mejor_combo
                best = (0,0,-1.0,NaN)
                for wp in 0:k1, pb in 0:1
                    er, masa = erel_omega_real(A,m,k1,wp,pb)
                    if masa > best[3] && !isnan(er); best = (wp,pb,masa,er); end
                end
                wp,pb,masa,er = best
                R[(nom,m,k1)] = er
                @printf(" %-8s %2d   %d   %d  %d    %.5f      %.5f\n", nom,m,k1,wp,pb,masa,er)
                flush(stdout)
            end
        end
    end
    println("\n == VEREDICTOS ==")
    for m in [28,34]
        g=get(R,("gnp",m,3),NaN); b=get(R,("bloques",m,3),NaN); t=get(R,("twin",m,3),NaN)
        san = max(g,b)
        @printf(" (b) m=%2d k1=3: sanos max=%.5f  twin=%.5f  ratio=%.2f  => %s\n",
                m, san, t, t/san, t >= 3*san ? "DISCRIMINA (criterio PASA)" : "no discrimina")
    end
    for nom in ["gnp","bloques"]
        a3=get(R,(nom,28,3),NaN); a4=get(R,(nom,28,4),NaN)
        @printf(" (a) %-8s m=28: E_rel(k1=4)/E_rel(k1=3) = %.3f => %s\n", nom, a4/a3,
                a4/a3 <= 1.5 ? "NO crece en k" : "crece en k")
    end
    for nom in ["gnp","bloques","twin"]
        v=[get(R,(nom,m,3),NaN) for m in [28,34,40]]
        @printf(" (c) %-8s k1=3 en m: %.5f -> %.5f -> %.5f\n", nom, v[1],v[2],v[3])
    end
end
main()
