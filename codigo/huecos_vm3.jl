# SUITE DE HUECOS v3 — los huecos ANALITICOS que quedan tras HG1-HG4.
# 2026-08-16. PLAN_correcciones_gate_2026-08-15.md. Uso: julia --threads=16 huecos_vm3.jl
#
# CRITERIOS PREFIJADOS (antes de correr):
#
# HG5 (PLAN 6.1) — L2.2' con q LOCAL a escala. Con q = deg_{V\L}/n el orden |T|=1 debe
#   anularse (<= 1e-11) y dev_D debe seguir la ley l*eta/n.
#   CRITERIO: (a) |sum_u zeta_v(u)| <= 1e-11 en TODAS las celdas; (b) la pendiente log-log
#   de dev_D en m debe estar en [-1.3, -0.7] (ley 1/n), NO en -0.25 (la m^{-1/4} declarada).
#
# HG6 (PLAN 1.1) — el CIERRE DE LA CUADRATICA de L2.2'. La C-S deja |eps_D| <= kappa_L*sqrt(Q)
#   y Q = piso + (2^l/n)*eps_D + Delta/n^2 => cuadratica en sqrt(Q). Cerrarla exige
#   kappa_L * 2^l/n < 1/2 (para que la raiz exista y sea la chica).
#   CRITERIO: medir kappa_L := sqrt(prod_v (1+theta_v^2/4) - 1) y verificar
#   kappa_L * 2^l / n <= 0.5 en todas las celdas con l <= c*log2(m), c = 0.5356.
#   Si falla, el cierre no es automatico y hay que acotar kappa_L aparte.
#
# HG7 (PLAN 2.3) — el PUENTE de eps2 = Q en el arbol. La afirmacion es que
#   Q(L union F) se descompone por celda de forma exacta. Verificamos la identidad
#   candidata:  Q(L∪F) + 1 = sum_{celdas tau de L} p_tau * (Q_tau(F) + 1) * (N_tau/(n p_tau))^2
#   donde Q_tau(F) es el chi2 de F restringido a la celda tau.
#   CRITERIO: error relativo <= 1e-10 en todas las celdas => el puente EXISTE y es exacto.
#
# HG8 (PLAN 2.1) — la SALIDA del trade-off clase/bits. Medimos, para hosts con perfil eta,
#   si RE-CENTRAR (en vez de pelar) restablece la clase SIN gastar bits.
#   CRITERIO: B_spec del host re-centrado por columna <= 1.5 * B_spec(gnp) para eta hasta
#   0.15 => el preprocesamiento correcto es re-centrado, no peel, y cuesta 0 bits.

using LinearAlgebra, Random, Statistics, Printf

function host_perfil(m, seed, eta)
    rng = MersenneTwister(seed)
    f = [0.5 + eta*(2*(i-1)/(m-1) - 1) for i in 1:m]; fb = sum(f)/m
    A = zeros(Int8, m, m)
    @inbounds for u in 1:m, v in (u+1):m
        p = clamp(f[u]*f[v]/fb, 0.0, 1.0)
        e = rand(rng) < p ? Int8(1) : Int8(0); A[u,v]=e; A[v,u]=e
    end; A
end
host_gnp(m,seed) = host_perfil(m,seed,0.0)

function bspec_pm1(A)
    m = size(A,1); X = 2.0.*Float64.(A) .- 1.0
    for i in 1:m; X[i,i]=1.0; end
    maximum(abs.(eigvals(Symmetric(X))))^2/m
end
"""B_spec del host RE-CENTRADO por columna: X_uv = (A_uv - q_v)/sqrt(q_v(1-q_v))."""
function bspec_recentrado(A)
    m = size(A,1)
    deg = vec(sum(Int.(A), dims=1)); q = clamp.(deg./m, 1e-9, 1-1e-9)
    X = zeros(Float64,m,m)
    @inbounds for v in 1:m, u in 1:m
        X[u,v] = (Float64(A[u,v]) - q[v])/sqrt(q[v]*(1-q[v]))
    end
    S = (X + X')/2
    maximum(abs.(eigvals(Symmetric(S))))^2/m
end

pend(xs,ys) = begin
    lx=log.(Float64.(xs)); ly=log.(abs.(ys).+1e-300); n=length(xs)
    (n*sum(lx.*ly)-sum(lx)*sum(ly))/(n*sum(lx.^2)-sum(lx)^2)
end

# ---------------- HG5 + HG6 ----------------
function HG5_HG6(; ms=[1024,2048,4096,8192], eta=0.022, nL=80)
    println("\n===== HG5 (q local) + HG6 (cierre de la cuadratica) =====")
    println("   m    l    max|sum zeta|   dev_D       |T1|/eps_D   kappa_L    kappa_L*2^l/n")
    devs_by_m = Dict{Int,Float64}()
    peor_kappa = 0.0; peor_zeta = 0.0
    for m in ms
        A = host_perfil(m, 555, eta)
        c = 0.5356; lmax = max(4, min(12, floor(Int, c*log2(m))))
        for ell in unique([6, lmax])
            rng = MersenneTwister(m+ell)
            mz=0.0; devs=Float64[]; rats=Float64[]; kaps=Float64[]; kapraw=Float64[]
            for _ in 1:nL
                L = randperm(rng,m)[1:ell]
                mask = trues(m); mask[L] .= false
                idx = findall(mask); n = length(idx)
                q = [ clamp(sum(Int(A[u,v]) for u in idx)/n, 1e-9,1-1e-9) for v in L ]
                Zl = zeros(Float64,n,ell)
                @inbounds for a in 1:ell, b in 1:n
                    Zl[b,a] = (Float64(A[idx[b],L[a]]) - q[a])/sqrt(q[a]*(1-q[a]))
                end
                zeta = Zl.^2 .- 1.0
                mz = max(mz, maximum(abs.(vec(sum(zeta,dims=1)))))
                D = 0.0
                @inbounds for b in 1:n
                    p=1.0; for a in 1:ell; p *= (1.0+Zl[b,a]^2); end; D += p
                end
                epsD = D/(n*2.0^ell) - 1.0
                T1 = sum((sum(zeta[:,a])/n)/2 for a in 1:ell)
                theta = [ (1-2q[a])/sqrt(q[a]*(1-q[a])) for a in 1:ell ]
                kap = sqrt(max(prod(1 .+ theta.^2 ./ 4) - 1, 0.0))
                push!(devs, abs(epsD)); push!(rats, abs(T1)/max(abs(epsD),1e-300))
                push!(kaps, kap*2.0^ell/n); push!(kapraw, kap)
            end
            peor_zeta = max(peor_zeta, mz); peor_kappa = max(peor_kappa, maximum(kaps))
            @printf("  %5d  %2d   %.2e      %.4e   %.3f       %.4f    %.4f %s\n",
                    m, ell, mz, median(devs), median(rats),
                    median(kaps)*n/2.0^ell, median(kaps),
                    maximum(kaps) <= 0.5 ? "OK" : "EXCEDE")
            ell == 6 && (devs_by_m[m] = median(devs))
        end
    end
    p = pend(sort(collect(keys(devs_by_m))), [devs_by_m[k] for k in sort(collect(keys(devs_by_m)))])
    @printf("\n  HG5(a) max|sum zeta| global = %.2e  => %s\n", peor_zeta,
            peor_zeta <= 1e-11 ? "OK (el orden |T|=1 SE ANULA con q local)" : "FALLA")
    @printf("  HG5(b) pendiente de dev_D en m (l=6) = %+.3f  => %s\n", p,
            (-1.3 <= p <= -0.7) ? "OK (ley l*eta/n)" : "fuera de la banda [-1.3,-0.7]")
    @printf("  HG6    max kappa_L*2^l/n = %.4f  => %s\n", peor_kappa,
            peor_kappa <= 0.5 ? "OK (la cuadratica CIERRA)" : "FALLA: acotar kappa_L aparte")
end

# ---------------- HG7: el puente del arbol ----------------
function HG7(; ms=[512,1024], pares=[(4,3),(5,3),(6,4)], nrep=40)
    println("\n===== HG7: el PUENTE Q(L∪F) por celda — identidad exacta? =====")
    println("   m   |L| |F|   max err rel      veredicto")
    for m in ms
        A = host_gnp(m, 202)
        for (ell, kf) in pares
            rng = MersenneTwister(m+ell+kf); peor = 0.0
            for _ in 1:nrep
                P = randperm(rng, m)
                L = P[1:ell]; F = P[ell+1:ell+kf]
                LF = vcat(L,F)
                mask = trues(m); mask[LF] .= false
                idx = findall(mask); n = length(idx)
                qq(v) = clamp(sum(Int(A[u,v]) for u in idx)/n, 1e-9, 1-1e-9)
                qL = [qq(v) for v in L]; qF = [qq(v) for v in F]
                # Q(L∪F) directo
                code(u, S, qs) = sum( (Int(A[u,S[a]])) << (a-1) for a in 1:length(S) )
                NLF = zeros(Float64, 1<<(ell+kf))
                for u in idx; NLF[code(u,LF,nothing)+1] += 1.0; end
                pLF = ones(Float64, 1<<(ell+kf))
                qall = vcat(qL,qF)
                for t in 0:(1<<(ell+kf))-1
                    pr = 1.0
                    for a in 1:(ell+kf); pr *= ((t>>(a-1))&1)==1 ? qall[a] : (1-qall[a]); end
                    pLF[t+1] = pr
                end
                Qdir = sum( pLF[t+1] > 0 ? NLF[t+1]^2/pLF[t+1] : 0.0 for t in 1:(1<<(ell+kf)) )/n^2 - 1
                # descomposicion por celda de L
                NL = zeros(Float64, 1<<ell); cellu = [Int[] for _ in 1:(1<<ell)]
                for u in idx
                    cl = code(u,L,nothing); NL[cl+1] += 1.0; push!(cellu[cl+1], u)
                end
                acc = 0.0
                for cl in 0:(1<<ell)-1
                    NLc = NL[cl+1]; NLc == 0 && continue
                    pL = 1.0
                    for a in 1:ell; pL *= ((cl>>(a-1))&1)==1 ? qL[a] : (1-qL[a]); end
                    NF = zeros(Float64, 1<<kf)
                    for u in cellu[cl+1]; NF[code(u,F,nothing)+1] += 1.0; end
                    inner = 0.0
                    for tf in 0:(1<<kf)-1
                        pf = 1.0
                        for a in 1:kf; pf *= ((tf>>(a-1))&1)==1 ? qF[a] : (1-qF[a]); end
                        pf > 0 && (inner += NF[tf+1]^2/pf)
                    end
                    acc += inner/pL
                end
                Qdes = acc/n^2 - 1
                peor = max(peor, abs(Qdir-Qdes)/max(abs(Qdir),1e-12))
            end
            @printf("  %4d   %d   %d    %.3e      %s\n", m, ell, kf, peor,
                    peor <= 1e-10 ? "EXACTA (el puente EXISTE)" : "NO exacta")
        end
    end
end

# ---------------- HG8: re-centrar en vez de pelar ----------------
function HG8()
    println("\n===== HG8: re-centrar (0 bits) vs pelar — restablece la CLASE? =====")
    println("   m    eta     B_spec(±1)   B_spec(re-centrado)   vs 1.5x gnp    veredicto")
    for m in [1024, 2048]
        Bg = bspec_recentrado(host_gnp(m, 5))
        for eta in [0.0, 0.05, 0.10, 0.15, 0.22]
            A = host_perfil(m, 77, eta)
            b1 = bspec_pm1(A); b2 = bspec_recentrado(A)
            @printf("  %4d  %.2f    %8.2f     %10.2f          %6.2f       %s\n",
                    m, eta, b1, b2, 1.5*Bg, b2 <= 1.5*Bg ? "OK (clase restablecida)" : "NO")
        end
    end
    println("  (si el re-centrado por columna basta, DIC-B5 no necesita pelar para la CLASE:")
    println("   el peel queda solo para la VENTANA, y el preprocesamiento cuesta 0 bits)")
end

function main()
    println("SUITE v3 — threads = ", Threads.nthreads())
    HG5_HG6(); HG7(); HG8()
    println("\n== FIN v3 ==")
end
main()
