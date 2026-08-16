# HG10 — E.2 CON TODO: el objeto REAL (con signo) vs la COTA (valor absoluto), en k.
# 2026-08-16. Documento: huecos_medidos_2026-08-16.md §3quinquies.
# Uso: julia --threads=16 e2_cancelacion_vm.jl
#
# POR QUE: HG9 midio S = sum_s C(nb,s) rho^s |corr_s| — LA COTA — y crece ~8x de k=4 a
# k=5. Pero el ensamble no necesita la cota: necesita E_num = sum_T (lambda_T/lambda_0)
# corr_T CON SIGNO, y el objeto observable equivalente es
#     E_rel = |Avg_adm[dev^2]/Avg[dev^2] - 1|
# que SC2 midio CHICO (0,030 gnp / 0,011 bloques / 0,493 twin) a k=4. Si E_rel se mantiene
# chico al crecer k, el TEOREMA del ensamble se sostiene y lo que falla es solo la RUTA de
# prueba (la expansion por valor absoluto tira la cancelacion). Si E_rel crece, el ensamble
# esta roto de verdad.
#
# CRITERIOS PREFIJADOS (HG10):
#  (a) OBJETO REAL: E_rel(k) para k1 = 3,4,5 en hosts sanos. Si E_rel NO crece con k
#      (cociente E_rel(k1+1)/E_rel(k1) <= 1.5 en los sanos) => el ensamble SE SOSTIENE y
#      E.2 necesita otra RUTA (cancelacion), no otra cota. Si crece >2x sistematico =>
#      el ensamble esta roto.
#  (b) CANCELACION: medir R := |sum_T lambda_T corr_T| / sum_T |lambda_T corr_T| (razon
#      con-signo / valor-absoluto). Si R decae con k (R ~ c^{-k}) => la cancelacion es el
#      mecanismo, y esta cuantificada: ESA es la magnitud que la prueba tiene que capturar.
#  CONTROL: twin debe dar E_rel grande (>= 0.3) en todos los k => el estadistico discrimina.

using Random, Statistics, Printf, Base.Threads

function gnp_host(m, seed; bloques=false)
    rng = MersenneTwister(seed); A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        pv = 0.5
        if bloques
            pu_ = u <= m÷2 ? 0.50 : 0.544
            pv_ = v <= m÷2 ? 0.50 : 0.544
            pv = (pu_+pv_)/2
        end
        e = rand(rng) < pv ? 1 : 0; A[u,v]=e; A[v,u]=e
    end; A
end
function twin_host(m, seed; t=4)
    rng = MersenneTwister(seed)
    nb_ = cld(m,t); filas = [[rand(rng) < 0.5 ? 1 : 0 for _ in 1:m] for _ in 1:nb_]
    A = zeros(Int,m,m)
    for u in 1:m; f = filas[cld(u,t)]; for v in 1:m; A[u,v]=f[v]; end; end
    for u in 1:m, v in (u+1):m; A[v,u]=A[u,v]; end
    for u in 1:m; A[u,u]=0; end
    A
end

"""Enumera tuplas ordenadas de k1 candidatos y devuelve, por tupla:
   (bits internos e(F0), dev^2).  Ademas acumula lambda_T y corr_T por T."""
function corrida(A::Matrix{Int}, m::Int, k1::Int; a=1, b=2, wadm=nothing)
    pares = [(i,j) for i in 1:k1 for j in (i+1):k1]
    nb = length(pares) + 2*k1
    NT = 1 << nb
    wp = cld(k1,2); pb = 1
    dens = sum(A)/(m*(m-1)); qa_ = sum(A[a,:])/m; qb_ = sum(A[b,:])/m
    qs = vcat(fill(dens, length(pares)), fill(qa_,k1), fill(qb_,k1))
    sig = [sqrt(max(x*(1-x),1e-12)) for x in qs]
    cand = [v for v in 1:m if v != a && v != b]
    nc = length(cand)
    # acumuladores por indice del loop externo (NO threadid: migra en 1.12)
    accnum = [zeros(Float64, NT) for _ in 1:nc]   # sum phi_T * dev^2
    acclam = [zeros(Float64, NT) for _ in 1:nc]   # sum phi_T * omega
    accden = zeros(Float64, nc)                   # sum dev^2
    accw   = zeros(Float64, nc)                   # sum omega
    accwd  = zeros(Float64, nc)                   # sum omega * dev^2
    accn   = zeros(Float64, nc)                   # #tuplas
    @threads for i1 in 1:nc
        phis = zeros(Float64, nb); prodT = zeros(Float64, NT); tup = zeros(Int,k1)
        rest = [j for j in 1:nc if j != i1]
        combos = Vector{Vector{Int}}()
        if k1 == 3
            for i2 in rest, i3 in rest; i2==i3 && continue; push!(combos,[i1,i2,i3]); end
        elseif k1 == 4
            for i2 in rest, i3 in rest, i4 in rest
                (i2==i3||i2==i4||i3==i4) && continue; push!(combos,[i1,i2,i3,i4]); end
        elseif k1 == 5
            for i2 in rest, i3 in rest, i4 in rest, i5 in rest
                (i2==i3||i2==i4||i2==i5||i3==i4||i3==i5||i4==i5) && continue
                push!(combos,[i1,i2,i3,i4,i5]); end
        else; error("k1 no soportado"); end
        for cb in combos
            for t in 1:k1; tup[t] = cand[cb[t]]; end
            p = 1; eint = 0
            for (x,y) in pares
                eint += A[tup[x],tup[y]]
                phis[p] = (A[tup[x],tup[y]] - qs[p])/sig[p]; p += 1
            end
            for t in 1:k1; phis[p] = (A[a,tup[t]] - qs[p])/sig[p]; p += 1; end
            for t in 1:k1; phis[p] = (A[b,tup[t]] - qs[p])/sig[p]; p += 1; end
            # omega = admisibilidad de VENTANA: e(F0) == wadm (la forma de S1.1)
            om = (eint == wadm) ? 1.0 : 0.0
            na=0; nc2=0
            for v in cand
                inT=false; for t in 1:k1; if tup[t]==v; inT=true; break; end; end
                inT && continue; nc2 += 1; na += A[a,v]
            end
            qav = na/max(nc2,1); d = 0.0
            for v in cand
                inT=false; for t in 1:k1; if tup[t]==v; inT=true; break; end; end
                inT && continue
                A[b,v]==pb || continue
                ok=true
                for ii in 1:k1
                    q_ = ii <= wp ? 1 : 0
                    if A[v,tup[ii]] != q_; ok=false; break; end
                end
                ok || continue
                d += A[a,v] - qav
            end
            d2 = d*d
            accn[i1] += 1.0; accden[i1] += d2; accw[i1] += om; accwd[i1] += om*d2
            (d2 == 0.0 && om == 0.0) && continue
            prodT[1]=1.0; len=1
            for i in 1:nb
                for t in 0:(len-1); prodT[len+t+1]=prodT[t+1]*phis[i]; end
                len <<= 1
            end
            @inbounds for T in 1:NT
                accnum[i1][T] += prodT[T]*d2
                acclam[i1][T] += prodT[T]*om
            end
        end
    end
    num = reduce(+, accnum); lam = reduce(+, acclam)
    den = sum(accden); W = sum(accw); WD = sum(accwd); N = sum(accn)
    nb, num, lam, den, W, WD, N
end

function main()
    println("HG10 — E.2: el objeto REAL (con signo) vs la COTA, en funcion de k")
    println("threads = ", nthreads())
    println("criterios prefijados en la cabecera.\n")
    println(" host      m  k1  k   nb   E_rel        R=|sum|/sum|.|   Scota")
    res = Dict{Tuple{String,Int,Int},Tuple{Float64,Float64}}()
    for (nombre, mk) in [("gnp",(m,s)->gnp_host(m,s)),
                         ("bloques",(m,s)->gnp_host(m,s;bloques=true)),
                         ("twin",(m,s)->twin_host(m,s))]
        for m in [28, 34]
            for k1 in [3,4,5]
                A = mk(m,13)
                wadm = max(1, div(binomial(k1,2), 2))   # ventana: mitad de las aristas
                t0 = time()
                nb, num, lam, den, W, WD, N = corrida(A, m, k1; wadm=wadm)
                W == 0 && (println("  (sin tuplas admisibles: k1=$k1 m=$m)"); continue)
                E_rel = abs((WD/W)/(den/N) - 1)
                lam0 = lam[1]; con = 0.0; abso = 0.0
                if lam0 != 0 && den != 0
                    for T in 2:(1<<nb)
                        c = num[T]/den; l = lam[T]/lam0
                        con += l*c; abso += abs(l*c)
                    end
                end
                R = abso > 0 ? abs(con)/abso : NaN
                res[(nombre,m,k1)] = (E_rel, R)
                @printf(" %-8s %2d  %d  %d  %2d   %.5f      %.5f        %.3f   [%.0fs]\n",
                        nombre, m, k1, k1+1, nb, E_rel, R, abso, time()-t0)
                flush(stdout)
            end
        end
    end
    println("\n == VEREDICTO HG10 ==")
    for nombre in ["gnp","bloques","twin"]
        for m in [28,34]
            v = [get(res,(nombre,m,k),(NaN,NaN)) for k in 3:5]
            e = [x[1] for x in v]; r = [x[2] for x in v]
            @printf(" %-8s m=%2d  E_rel: %.4f -> %.4f -> %.4f   R: %.4f -> %.4f -> %.4f\n",
                    nombre, m, e[1],e[2],e[3], r[1],r[2],r[3])
        end
    end
    println("\n (a) si E_rel NO crece en los sanos => el ENSAMBLE se sostiene; falla la RUTA")
    println(" (b) si R decae con k => la CANCELACION es el mecanismo, y esta cuantificada")
end

main()
