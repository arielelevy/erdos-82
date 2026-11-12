# Frente C2 -- censo exacto del exponente de pareja variable
#     A(H) = max_{1<=D<s} [ 1 - ln(m/h_D(H)) / ln(s/D) ],   s = spr(H) >= 2,
# sobre TODOS los grafos etiquetados de orden n (n <= 7), estratificado por (n, s).
# A(H) <= 0  <=>  ningun inducido propio baja el spread por vertice (host "Psi-minimal").
# Tambien: F(H) = h_0, y para s = 2 el minimo de h_1/n (ahi toda pareja es halving).
#
# uso: julia -t 4 c2_censo_A.jl n
include(joinpath(@__DIR__, "c2_common.jl"))

function censo(n::Int)
    npairs = div(n * (n - 1), 2)
    total = 1 << npairs
    nt = Threads.nthreads()
    # por hilo: tablas indexadas por s (0..n-1)
    cnt = [zeros(Int, n) for _ in 1:nt]
    nle0 = [zeros(Int, n) for _ in 1:nt]
    minA = [fill(Inf, n) for _ in 1:nt]
    argA = [zeros(Int, n) for _ in 1:nt]
    # F minimo entre los Psi-minimales y F minimo global, por s
    minF_all = [fill(typemax(Int), n) for _ in 1:nt]
    minF_le0 = [fill(typemax(Int), n) for _ in 1:nt]
    chunk = cld(total, nt)
    Threads.@threads for t in 1:nt
        lo = (t - 1) * chunk; hi = min(total, t * chunk) - 1
        c = cnt[t]; l0 = nle0[t]; mA = minA[t]; aA = argA[t]; fa = minF_all[t]; f0 = minF_le0[t]
        for code in lo:hi
            G = grafo_de_codigo(code, n)
            s = spread_total(G, n)
            s < 2 && continue
            h = acumular(curva_exacta(G, n))
            A, _ = exponente_A(h, n, s)
            c[s+1] += 1
            F = h[1]
            if F < fa[s+1]; fa[s+1] = F; end
            if A <= 1e-12
                l0[s+1] += 1
                if F < f0[s+1]; f0[s+1] = F; end
            end
            if A < mA[s+1]; mA[s+1] = A; aA[s+1] = code; end
        end
    end
    println("== n=$n  (grafos etiquetados con s>=2)")
    println(" s | grafos | A<=0 | fraccion | min A | codigo del minimo | F min (todos) | F min (A<=0)")
    for s in 2:n-1
        C = sum(x[s+1] for x in cnt); L0 = sum(x[s+1] for x in nle0)
        C == 0 && continue
        m = Inf; a = 0
        for t in 1:nt
            if minA[t][s+1] < m; m = minA[t][s+1]; a = argA[t][s+1]; end
        end
        fa = minimum(x[s+1] for x in minF_all); f0 = minimum(x[s+1] for x in minF_le0)
        println(" $s | $C | $L0 | $(round(L0/C, digits=4)) | $(round(m, digits=4)) | $a | $fa | $(f0 == typemax(Int) ? "-" : f0)")
    end
    flush(stdout)
end

censo(parse(Int, ARGS[1]))
