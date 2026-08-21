# SUITE DE HUECOS v2 — HG1 EXACTO (sin Monte Carlo) y HG4 con hosts que SI tienen
# vertices fuera de ventana. 2026-08-16. PLAN_correcciones_gate_2026-08-15.md.
# Uso: julia --threads=16 huecos_vm2.jl
#
# POR QUE v2: en v1, HG1 usaba muestreo (ntup=2e4) cuyo piso de ruido es 1/sqrt(ntup)
# ~ 7e-3, MAYOR que la senal para j>=2 (~m^{-1} = 2e-4). Estaba midiendo ruido — la
# trampa "un barrido saturado no mide nada" del repo. Y HG4 corria sobre gnp, donde
# NINGUN vertice cae fuera de [0.40,0.60] (grados concentrados en 1/2 +- 1/sqrt m).
#
# HG1-EXACTO. Avg_U con los u_l iid uniformes FACTORIZA EXACTO:
#     Avg_U[prod_l prod_{v in T_l} z_v(u_l)] = prod_l beta_{T_l},   beta_T = (1/m) sum_u prod_{v in T} z_v(u)
# (sin reemplazo agrega O(j^2/m)). Cada beta_T es una suma sobre m: EXACTA y barata.
# CRITERIO PREFIJADO HG1: para cada (r,j), la pendiente log-log en m de |Avg_U| debe
#   ajustar a -j/2 (ley por VERTICES, gate) o a -r/4 (ley por ORDEN, Lema MX escrito).
#   Se declara ganadora la que este a <0.15; si ambas o ninguna, "ambiguo".
#   CONTROL OBLIGATORIO (sobre el caso probado): la factorizacion se verifica contra
#   enumeracion COMPLETA en m chico (j=2 => m^2 pares, exacto). Si el control falla,
#   el medidor esta mal y el resultado se descarta.
#
# HG4-v2. El peel corre sobre hosts CON perfil ancho (eta = 0.05, 0.10, 0.15), que son
#   los que tienen vertices fuera de ventana. Mide iteraciones, bits gastados y B_spec.
#   CRITERIO: (a) bits <= 0.0287 (presupuesto de T2); (b) B_spec del host peleado <= 10.

using LinearAlgebra, Random, Statistics, Printf

function host_gnp(m, seed)
    rng = MersenneTwister(seed); A = zeros(Int8, m, m)
    @inbounds for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5 ? Int8(1) : Int8(0); A[u,v]=e; A[v,u]=e
    end; A
end
function host_perfil(m, seed, eta)
    rng = MersenneTwister(seed)
    f = [0.5 + eta*(2*(i-1)/(m-1) - 1) for i in 1:m]; fb = sum(f)/m
    A = zeros(Int8, m, m)
    @inbounds for u in 1:m, v in (u+1):m
        p = clamp(f[u]*f[v]/fb, 0.0, 1.0)
        e = rand(rng) < p ? Int8(1) : Int8(0); A[u,v]=e; A[v,u]=e
    end; A
end
function zmat(A, m)
    deg = vec(sum(Int.(A), dims=1)); q = clamp.(deg ./ m, 1e-9, 1-1e-9)
    Z = zeros(Float64, m, m)
    @inbounds for v in 1:m, u in 1:m
        Z[u,v] = (Float64(A[u,v]) - q[v]) / sqrt(q[v]*(1-q[v]))
    end; Z
end
function bspec(A)
    m = size(A,1); X = 2.0 .* Float64.(A) .- 1.0
    for i in 1:m; X[i,i]=1.0; end
    maximum(abs.(eigvals(Symmetric(X))))^2 / m
end
function beta_T(Z, T, m)
    s = 0.0
    @inbounds for u in 1:m
        p = 1.0; for v in T; p *= Z[u,v]; end; s += p
    end
    s/m
end
function pendiente(xs, ys)
    lx = log.(Float64.(xs)); ly = log.(abs.(ys) .+ 1e-300)
    n = length(xs); sx = sum(lx); sy = sum(ly)
    (n*sum(lx.*ly) - sx*sy)/(n*sum(lx.^2) - sx^2)
end

# ---- CONTROL: la factorizacion contra enumeracion completa (j=2, m chico) ----
function control_factorizacion()
    println("\n== HG1-CONTROL (sobre el caso exacto): factorizacion vs enumeracion completa ==")
    peor = 0.0
    for m in [128, 256]
        A = host_gnp(m, 11); Z = zmat(A, m); rng = MersenneTwister(3)
        for _ in 1:6
            vs = randperm(rng, m)[1:4]
            T1 = vs[1:2]; T2 = vs[3:4]
            exacto = 0.0
            @inbounds for u1 in 1:m, u2 in 1:m
                exacto += Z[u1,T1[1]]*Z[u1,T1[2]]*Z[u2,T2[1]]*Z[u2,T2[2]]
            end
            exacto /= m^2
            fact = beta_T(Z,T1,m)*beta_T(Z,T2,m)
            peor = max(peor, abs(exacto-fact))
        end
    end
    @printf("   max |enumeracion completa - producto de betas| = %.3e  =>  %s\n",
            peor, peor < 1e-12 ? "OK (factorizacion EXACTA)" : "FALLA: medidor malo")
    peor < 1e-12
end

function HG1exacto(; ms=[512,1024,2048,4096,8192], nrep=400)
    println("\n===== HG1-EXACTO: la ley de MX — por orden r o por vertices corriendo j? =====")
    println(" (r,j)   pendiente     -r/4 (MX escrito)  -j/2 (gate)   veredicto")
    configs = [(2,1,[2]), (4,1,[4]), (4,2,[2,2]), (6,1,[6]), (6,2,[3,3]),
               (6,3,[2,2,2]), (8,2,[4,4]), (8,4,[2,2,2,2])]
    out = String[]
    for (r,j,sizes) in configs
        vals = Float64[]
        for m in ms
            A = host_gnp(m, 4242); Z = zmat(A, m); rng = MersenneTwister(9*m+r)
            acc = Vector{Float64}(undef, nrep)
            Threads.@threads for t in 1:nrep
                rl = MersenneTwister(9*m+r+t)
                vs = randperm(rl, m)[1:r]
                p = 1.0; k = 1
                for s in sizes
                    p *= beta_T(Z, vs[k:k+s-1], m); k += s
                end
                acc[t] = abs(p)
            end
            push!(vals, median(acc))
        end
        p = pendiente(ms, vals)
        gate = abs(p-(-j/2)) < 0.15; mx = abs(p-(-r/4)) < 0.15
        ver = gate && !mx ? "POR VERTICES (MX FALSO)" : (mx && !gate ? "por orden (MX ok)" : "ambiguo")
        @printf(" (%d,%d)   %+.3f        %+.3f            %+.3f       %s\n", r,j,p,-r/4,-j/2,ver)
        push!(out, ver)
    end
    out
end

function peel(A, qm, qp; maxit=500)
    m = size(A,1); viv = trues(m); its = 0
    while its < maxit
        its += 1
        idx = findall(viv); n = length(idx)
        n < 20 && break
        Asub = A[idx, idx]
        deg = vec(sum(Int.(Asub), dims=1))
        fuera = [ idx[k] for k in 1:n if !(qm*n <= deg[k] <= qp*n) ]
        isempty(fuera) && return viv, its-1, m-n
        for v in fuera; viv[v] = false; end
    end
    viv, its, m - count(viv)
end

function HG4v2()
    println("\n===== HG4-v2: el peel sobre hosts CON vertices fuera de ventana =====")
    println("  m    eta    ventana        its  borrados  bits     B_spec ini -> fin   presup 0.0287")
    for m in [1024, 2048]
        for eta in [0.05, 0.10, 0.15]
            A = host_perfil(m, 77, eta)
            Bi = bspec(A)
            for (qm,qp) in [(0.43,0.57), (0.40,0.60)]
                viv, its, bor = peel(A, qm, qp)
                n = count(viv)
                bits = n > 0 ? log2(m/n) : Inf
                Bf = n > 50 ? bspec(A[viv,viv]) : NaN
                @printf("  %4d  %.2f   [%.2f,%.2f]   %3d   %6d   %.5f  %7.2f -> %7.2f   %s\n",
                        m, eta, qm, qp, its, bor, bits, Bi, Bf,
                        bits <= 0.0287 ? "OK" : "EXCEDE")
            end
        end
    end
end

function main()
    println("SUITE DE HUECOS v2 — threads = ", Threads.nthreads())
    ok = control_factorizacion()
    if ok
        HG1exacto()
    else
        println("   >>> HG1 NO se corre: el control sobre el caso exacto fallo.")
    end
    HG4v2()
    println("\n== FIN v2 ==")
end

main()
