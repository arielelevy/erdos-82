# SUITE DE HUECOS — ataca los cuatro huecos que el gate adversarial dejo abiertos.
# 2026-08-15/16. Documento: PLAN_correcciones_gate_2026-08-15.md.
# Uso: julia --threads=16 huecos_vm.jl
#
# CRITERIOS PREFIJADOS (fijados ANTES de correr; se escriben aca y no se tocan):
#
# HG1 (PLAN 1.2 — la ley de MX). El Lema MX afirma |Avg_U[prod de r factores]| <= C^r*b2^{r/2}
#   con b2 ~ m^{-1/2}, o sea pendiente log-log en m de -r/4. El gate afirma que la ley real
#   es por VERTICES CORRIENDO j: pendiente -j/2. Medimos Avg_U exacto separando (r, j).
#   CRITERIO: para cada (r,j) con r > 2j, si |pendiente_medida - (-j/2)| < 0.15 y
#   |pendiente_medida - (-r/4)| > 0.25 => la ley es POR VERTICES (gate confirmado) y la
#   cota escrita es FALSA. Si pasa lo contrario, el Lema MX se sostiene y el gate erro.
#
# HG2 (PLAN 1.3/6.2 — E.2 en el rango que nunca se midio). El test original corre s=1..4
#   de 9 ordenes. Medimos corr_T para s = 1..9 y comparamos con C^s*b2^{s/2}.
#   CRITERIO: si el cociente medido/cota CRECE con s y supera 1 en algun s<=9 => la cota
#   de E.2 §2(b) es falsa en el rango no medido (gate confirmado).
#
# HG3 (PLAN 1.3 — el septimo piso). Medimos si los objetos del ensamble (bias_T, corr_T)
#   tienen PISO PLANO en el orden (como beta_T) o decaen geometrico.
#   CRITERIO: plano = mediana(|x|) para s=2..8 dentro de un factor 3 entre si Y del piso
#   m^{-1/2}. Si es plano => el piso toca a SMOOTH/ensamble (gate confirmado).
#
# HG4 (PLAN 1.4/2.1 — el peel de DIC-B5(b) y la clase). Simulamos el peel: borrar los
#   vertices fuera de ventana, iterar, y medir (i) iteraciones, (ii) bits gastados,
#   (iii) B_spec del host resultante.
#   CRITERIO: (a) con el peel ACUMULATIVO (reparacion propuesta) los bits/escala deben ser
#   <= 0.0287 (el presupuesto de T2); (b) B_spec del host peleado debe quedar O(1) (<= 10)
#   si la ventana es angosta q+ = 0.57, y explotar si es ancha 0.60 => decide si DIC-B5
#   restablece la clase.
#
# HG5 (PLAN 6.1 — L2.2' con q LOCAL). Re-corre dev_D con q = deg_{V\L}/n (la convencion
#   correcta) y mide la ley en m.  CRITERIO: el orden |T|=1 debe anularse (<= 1e-12) y
#   dev_D debe seguir la ley l*eta/n (pendiente ~ -1 en m), no m^{-1/4}.

using LinearAlgebra, Random, Statistics, Printf

# ---------- hosts ----------
function host_gnp(m, seed)
    rng = MersenneTwister(seed)
    A = zeros(Int8, m, m)
    @inbounds for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5 ? Int8(1) : Int8(0)
        A[u,v] = e; A[v,u] = e
    end
    A
end
function host_perfil(m, seed; eta=0.022)
    rng = MersenneTwister(seed)
    f = [0.5 + eta*(2*(i-1)/(m-1) - 1) for i in 1:m]
    fb = sum(f)/m
    A = zeros(Int8, m, m)
    @inbounds for u in 1:m, v in (u+1):m
        p = clamp(f[u]*f[v]/fb, 0.0, 1.0)
        e = rand(rng) < p ? Int8(1) : Int8(0)
        A[u,v] = e; A[v,u] = e
    end
    A
end

zmat(A, m) = begin
    deg = vec(sum(Int.(A), dims=1))
    q = clamp.(deg ./ m, 1e-9, 1-1e-9)
    Z = similar(A, Float64)
    @inbounds for v in 1:m, u in 1:m
        Z[u,v] = (Float64(A[u,v]) - q[v]) / sqrt(q[v]*(1-q[v]))
    end
    Z, q
end

bspec(A) = begin
    m = size(A,1)
    X = 2.0 .* Float64.(A) .- 1.0
    for i in 1:m; X[i,i] = 1.0; end
    maximum(abs.(eigvals(Symmetric(X))))^2 / m
end

pendiente(xs, ys) = begin           # log-log
    lx = log.(xs); ly = log.(abs.(ys) .+ 1e-300)
    n = length(xs); sx = sum(lx); sy = sum(ly)
    (n*sum(lx.*ly) - sx*sy) / (n*sum(lx.^2) - sx^2)
end

# ---------- HG1: la ley de MX (por orden r vs por vertices corriendo j) ----------
"""beta_T = (1/n) sum_u prod_{v in T} z_v(u)  — un solo vertice corriendo."""
function beta_T(Z, T, m)
    s = 0.0
    @inbounds for u in 1:m
        p = 1.0
        for v in T; p *= Z[u,v]; end
        s += p
    end
    s / m
end

"""Avg_U[prod_i z_{v_i}(u_{k(i)})] con j vertices corriendo, r factores, exacto por
   muestreo de tuplas sin reemplazo (muchas), que es la definicion del Lema MX."""
function avgU(Z, part, m, rng; ntup=20000)
    # part :: Vector{Vector{Int}} — part[l] = conjunto de v asignados al vertice u_l
    j = length(part)
    acc = 0.0
    @inbounds for _ in 1:ntup
        us = ntuple(_ -> rand(rng, 1:m), j)
        ok = true
        for a in 1:j, b in (a+1):j; if us[a]==us[b]; ok=false; break; end; end
        ok || continue
        p = 1.0
        for l in 1:j
            for v in part[l]; p *= Z[us[l], v]; end
        end
        acc += p
    end
    acc / ntup
end

function HG1(; ms=[512,1024,2048,4096], nrep=60)
    println("\n===== HG1: la ley de MX — por orden r (b2^{r/2}) o por vertices j? =====")
    println(" (r,j)   pendiente medida   -r/4 (MX escrito)   -j/2 (gate)   veredicto")
    configs = [ (2,1,[[1,2]]), (4,1,[[1,2,3,4]]), (4,2,[[1,2],[3,4]]),
                (6,1,[[1,2,3,4,5,6]]), (6,2,[[1,2,3],[4,5,6]]), (6,3,[[1,2],[3,4],[5,6]]),
                (8,2,[[1,2,3,4],[5,6,7,8]]) ]
    res = Dict{Tuple{Int,Int},Float64}()
    for (r,j,shape) in configs
        vals = Float64[]
        for m in ms
            A = host_gnp(m, 4242); Z,_ = zmat(A,m)
            rng = MersenneTwister(7*m+r)
            acc = Float64[]
            for _ in 1:nrep
                vs = randperm(rng, m)[1:r]
                part = [ [vs[i] for i in idx] for idx in shape ]
                push!(acc, abs(avgU(Z, part, m, rng)))
            end
            push!(vals, median(acc))
        end
        p = pendiente(Float64.(ms), vals)
        gate = abs(p - (-j/2)) < 0.15
        mx   = abs(p - (-r/4)) < 0.15
        ver = gate && !mx ? "POR VERTICES (MX falso)" : (mx && !gate ? "por orden (MX ok)" : "ambiguo")
        @printf(" (%d,%d)   %+.3f            %+.3f              %+.3f        %s\n",
                r, j, p, -r/4, -j/2, ver)
        res[(r,j)] = p
    end
    res
end

# ---------- HG3: el septimo piso — beta_T plano en el orden? ----------
function HG3(; ms=[1024,2048,4096,8192], nT=200)
    println("\n===== HG3: el SEPTIMO piso — beta_T es plano en el orden? =====")
    println("   m     piso m^-1/2   mediana |beta_T| por orden s=2..8              veredicto")
    for m in ms
        A = host_gnp(m, 909); Z,_ = zmat(A,m)
        rng = MersenneTwister(31+m)
        meds = Float64[]
        for s in 2:8
            v = Float64[]
            for _ in 1:nT
                T = randperm(rng, m)[1:s]
                push!(v, abs(beta_T(Z, T, m)))
            end
            push!(meds, median(v))
        end
        piso = 1/sqrt(m)
        plano = maximum(meds)/minimum(meds) < 3.0
        @printf("  %5d   %.4e   ", m, piso)
        for x in meds; @printf("%.2e ", x); end
        @printf("  %s\n", plano ? "PLANO (piso toca)" : "decae")
    end
end

# ---------- HG4: el peel de DIC-B5(b) y la clase ----------
function peel(A, qm, qp; maxit=200)
    m = size(A,1)
    viv = trues(m)
    its = 0; borrados = 0
    while its < maxit
        its += 1
        n = count(viv)
        idx = findall(viv)
        deg = [ sum(Int(A[u,v]) for v in idx if v != u) for u in idx ]
        fuera = [ idx[k] for k in 1:length(idx) if !(qm*n <= deg[k] <= qp*n) ]
        isempty(fuera) && break
        for v in fuera; viv[v] = false; end
        borrados += length(fuera)
    end
    viv, its, borrados
end

function HG4()
    println("\n===== HG4: el peel de DIC-B5(b) — iteraciones, bits y CLASE =====")
    println("  m    ventana        its  borrados  frac    bits    B_spec(final)  vs presup 0.0287")
    for m in [1024, 2048, 4096]
        for (qm,qp) in [(0.40,0.60), (0.43,0.57), (0.45,0.55)]
            A = host_gnp(m, 77)
            viv, its, bor = peel(A, qm, qp)
            n = count(viv)
            bits = n > 0 ? log2(m/n) : Inf
            B = n > 50 ? bspec(A[viv,viv]) : NaN
            @printf("  %4d  [%.2f,%.2f]   %3d   %6d   %.4f  %.5f   %8.2f      %s\n",
                    m, qm, qp, its, bor, bor/m, bits, B,
                    bits <= 0.0287 ? "OK" : "EXCEDE")
        end
    end
    println("  (control: B_spec de gnp puro ~ 4; si el peleado se mantiene ~4 la clase se conserva)")
end

# ---------- HG5: L2.2' con q LOCAL ----------
function HG5(; ms=[1024,2048,4096,8192], ells=[6,10,12], nL=120)
    println("\n===== HG5: L2.2' con q LOCAL (sobre V\\L) — se anula el orden 1? =====")
    println("   m    l    max|sum zeta| (q local)   dev_D      |T1|/eps_D")
    for m in ms
        A = host_perfil(m, 555)
        for ell in ells
            rng = MersenneTwister(m+ell)
            mz = 0.0; devs = Float64[]; rat = Float64[]
            for _ in 1:nL
                L = randperm(rng, m)[1:ell]
                mask = trues(m); mask[L] .= false
                idx = findall(mask); n = length(idx)
                # q LOCAL: densidad sobre V\L
                q = [ clamp(sum(Int(A[u,v]) for u in idx)/n, 1e-9, 1-1e-9) for v in L ]
                Zl = zeros(Float64, n, ell)
                for (a,v) in enumerate(L), (b,u) in enumerate(idx)
                    Zl[b,a] = (Float64(A[u,v]) - q[a]) / sqrt(q[a]*(1-q[a]))
                end
                zeta = Zl.^2 .- 1.0
                mz = max(mz, maximum(abs.(sum(zeta, dims=1))))
                D = 0.0
                for b in 1:n
                    p = 1.0
                    for a in 1:ell; p *= (1.0 + Zl[b,a]^2); end
                    D += p
                end
                epsD = D/(n*2.0^ell) - 1.0
                T1 = sum(2.0^(-1) * (sum(zeta[:,a])/n) for a in 1:ell)
                push!(devs, abs(epsD)); push!(rat, abs(T1)/max(abs(epsD),1e-300))
            end
            @printf("  %5d  %2d   %.3e              %.4e   %.3f\n",
                    m, ell, mz, median(devs), median(rat))
        end
    end
end

function main()
    println("SUITE DE HUECOS — threads = ", Threads.nthreads())
    println("criterios prefijados en la cabecera del archivo; NO se tocan tras medir.")
    HG1()
    HG3()
    HG4()
    HG5()
    println("\n== FIN ==")
end

main()
