# K2 (02/09): el EXPONENTE de la fluctuacion de muestreo de E.2-B, fijado con datos.
# E2_acople §3 dejo: "pendiente cruda -5,4 vs -k1/2 = -1,5 predicho; 4 puntos ruidosos; test que lo
# fijaria: k1 = 3 con m en {48, 64, 96} y varias semillas por punto". Nunca se corrio. Aca se corre.
# E_rel := |Avg[omega*dev^2]/(Avg[omega]*Avg[dev^2]) - 1| con la OMEGA REAL de S1.1 (copiada literal
# de hg13_omega_real.jl), enumeracion exacta de tuplas, (wp,pb) de masa maxima como mejor_combo.
#
# CRITERIOS PREFIJADOS (K2):
#  (K2-1) gnp, k1=3, >= 5 semillas por m, m in {32,48,64,96,128}: pendiente log-log de la MEDIA de
#         E_rel contra m.  <= -1,0  => consistente con la ley O(m^{-k1/2}) (el -1,5 declarado o mas).
#         en (-1,0, -0,3]  => decae pero mas lento que lo declarado: E_rel sigue siendo o(1), se
#                             declara el exponente medido y la cadena lo consume igual (solo pide o(1)).
#         > -0,3            => NO decae: E.2-B NO cierra por muestreo. MATA el nucleo analitico.
#  (K2-2) bloques (0,50/0,544, en clase) misma lectura que gnp.
#  (K2-3) control twin a m=48: E_rel(twin) >= 3 * max(gnp, bloques) (el estadistico discrimina).
#  (K2-4) dispersion: sd/media por punto reportada; si > 1 el punto no se lee.
# julia --threads=8 k2_exponente_e2b.jl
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

"""E_rel con la OMEGA REAL de S1.1 (condicion de ventana), enumeracion exacta de tuplas, k1 = 3."""
function erel_omega_real(A::Matrix{Int}, m::Int, wp::Int, pb::Int; a=1, b=2)
    k1 = 3
    q = wp + pb
    cand = [v for v in 1:m if v != a && v != b]; nc = length(cand)
    accw = zeros(Float64, nc); accwd = zeros(Float64, nc)
    accd = zeros(Float64, nc); accn = zeros(Float64, nc)
    @threads for i1 in 1:nc
        tup = zeros(Int, k1)
        for i2 in 1:nc, i3 in 1:nc
            (i2 == i1 || i3 == i1 || i2 == i3) && continue
            tup[1] = cand[i1]; tup[2] = cand[i2]; tup[3] = cand[i3]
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
            na = 0; nc2 = 0
            for v in cand
                (v == tup[1] || v == tup[2] || v == tup[3]) && continue
                nc2 += 1; na += A[a,v]
            end
            qav = na/max(nc2,1); d = 0.0
            for v in cand
                (v == tup[1] || v == tup[2] || v == tup[3]) && continue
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

function erel_mejor(A, m)
    best = (0,0,-1.0,NaN)
    for wp in 0:3, pb in 0:1
        er, masa = erel_omega_real(A, m, wp, pb)
        if masa > best[3] && !isnan(er); best = (wp,pb,masa,er); end
    end
    best
end

function pendiente(xs, ys)
    lx = log.(xs); ly = log.(ys)
    mx = mean(lx); my = mean(ly)
    sum((lx .- mx) .* (ly .- my)) / sum((lx .- mx).^2)
end

function main()
    println("K2 — exponente de E_rel (omega REAL de S1.1), k1 = 3. threads=", nthreads())
    ms = [32, 48, 64, 96, 128]
    seeds = 1:5
    R = Dict{Tuple{String,Int},Vector{Float64}}()
    println(" host      m   seed  wp pb   masa      E_rel")
    for (nom, mk) in [("gnp", (m,s)->gnp_host(m,s)), ("bloques", (m,s)->gnp_host(m,s;bloques=true))]
        for m in ms
            vals = Float64[]
            for s in seeds
                A = mk(m, 100 + s)
                wp,pb,masa,er = erel_mejor(A, m)
                push!(vals, er)
                @printf(" %-8s %3d   %2d    %d  %d   %.5f   %.5f\n", nom, m, s, wp, pb, masa, er); flush(stdout)
            end
            R[(nom,m)] = vals
        end
    end
    for s in 1:3
        A = twin_host(48, 100 + s)
        wp,pb,masa,er = erel_mejor(A, 48)
        push!(get!(R, ("twin",48), Float64[]), er)
        @printf(" %-8s %3d   %2d    %d  %d   %.5f   %.5f\n", "twin", 48, s, wp, pb, masa, er); flush(stdout)
    end
    println("\n == VEREDICTOS ==")
    for nom in ["gnp", "bloques"]
        med = [mean(R[(nom,m)]) for m in ms]
        cv = [std(R[(nom,m)])/mean(R[(nom,m)]) for m in ms]
        p = pendiente(Float64.(ms), med)
        ver = p <= -1.0 ? "CONSISTENTE con O(m^{-k1/2}) (K2-1 pasa)" : (p <= -0.3 ? "decae MAS LENTO que -1,5: o(1) igual, exponente medido" : "NO DECAE => E.2-B no cierra por muestreo (MATA)")
        @printf(" %-8s media E_rel por m: %s\n", nom, join([@sprintf("%.5f", x) for x in med], "  "))
        @printf(" %-8s cv por m:          %s   (K2-4: > 1 no se lee)\n", nom, join([@sprintf("%.2f", x) for x in cv], "  "))
        @printf(" %-8s PENDIENTE log-log = %+.3f  => %s\n\n", nom, p, ver)
    end
    t = mean(R[("twin",48)]); san = max(mean(R[("gnp",48)]), mean(R[("bloques",48)]))
    @printf(" (K2-3) twin m=48: %.5f vs sanos %.5f  ratio %.2f => %s\n", t, san, t/san, t >= 3*san ? "DISCRIMINA" : "no discrimina")
end
main()
