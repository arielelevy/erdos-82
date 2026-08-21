# HG9 — EL TEST DECISIVO DE E.2: como escala la serie con k (no con m).
# 2026-08-16. Documento: huecos_medidos_2026-08-16.md §3ter.
# Uso: julia --threads=16 e2_k_vm.jl
#
# POR QUE: la serie que el ensamble necesita o(1) es E_num ~ sum_T |lambda_T/lambda_0|*|corr_T|
# <= sum_s C(nb,s)*rho^s*corr_s, con nb = C(k1,2) + 2*k1 slots. Medir en m (a k fijo) NO
# decide: nb crece con k, y ahi esta el problema (el peso binomial). smooth_e2_test.jl
# tiene @assert k1==3 (k=4) y nb=9 cableados, asi que nunca se midio la dependencia en k.
#
# QUE MIDE: corr_T = Avg_{F0}[phi_T * dev^2]/Avg[dev^2] por enumeracion EXACTA de tuplas
# ordenadas de k1 vertices, con la MISMA estructura de slots que el test original
# (C(k1,2) pares internos + k1 bits-a + k1 bits-b) y combo FIJO (wp = ceil(k1/2), pb = 1).
# ⚠ El combo fijo (en vez del "mejor combo") cambia el objeto respecto del test original;
# lo que se compara aca es la TENDENCIA EN k medida consistentemente, no el valor absoluto.
#
# CRITERIO PREFIJADO (HG9):
#   S(k1) := sum_{s>=1} C(nb,s) * rho^s * rms_s   con rho = 1.092 (BK-W.1' bajo el perfil).
#   (a) Si S(k1=4)/S(k1=3) > 1 en los hosts sanos y a las dos escalas => la serie CRECE
#       con k => la cota de E.2 NO cierra en la curva operativa (k -> infinito). Ese es
#       el resultado, y E.2 queda REFUTADO como esta escrito.
#   (b) Si el cociente es < 1 => decrece, y la ruta de E.2 se sostiene en k.
#   CONTROL: el host twin debe dar S mucho mayor que los sanos en ambos k1 (discrimina).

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
    rng = MersenneTwister(seed); base = zeros(Int, m, m)
    nb_ = cld(m, t)
    filas = [ [rand(rng) < 0.5 ? 1 : 0 for _ in 1:m] for _ in 1:nb_ ]
    A = zeros(Int, m, m)
    for u in 1:m
        f = filas[cld(u,t)]
        for v in 1:m; A[u,v] = f[v]; end
    end
    for u in 1:m, v in (u+1):m
        e = A[u,v]; A[v,u] = e
    end
    for u in 1:m; A[u,u]=0; end
    A
end

"""corr_T exacto para k1 vertices corriendo. Devuelve (nb, rms_s, max_s)."""
function corridak(A::Matrix{Int}, m::Int, k1::Int; a=1, b=2)
    pares = [(i,j) for i in 1:k1 for j in (i+1):k1]
    nb = length(pares) + 2*k1
    NT = 1 << nb
    wp = cld(k1, 2); pb = 1
    # q por slot: pares internos -> densidad global; bits-a -> deg(a); bits-b -> deg(b)
    dens = sum(A)/ (m*(m-1))
    qa_ = sum(A[a,:])/m; qb_ = sum(A[b,:])/m
    qs = vcat(fill(dens, length(pares)), fill(qa_, k1), fill(qb_, k1))
    sig = [sqrt(max(x*(1-x), 1e-12)) for x in qs]
    cand = [v for v in 1:m if v != a && v != b]
    nc = length(cand)
    # ⚠ indexado por el INDICE DEL LOOP, no por threadid(): en Julia 1.12 las tareas
    # migran entre threads y threadid() como indice de array segfaultea.
    acc_num_t = [zeros(Float64, NT) for _ in 1:nc]
    acc_den_t = zeros(Float64, nc)
    # enumeracion ITERATIVA (sin recursion: la closure recursiva bajo @threads segfaultea)
    @threads for i1 in 1:nc
        tid = i1
        phis = zeros(Float64, nb); prodT = zeros(Float64, NT)
        tupbuf = zeros(Int, k1)
        rest = [j for j in 1:nc if j != i1]
        combos = Vector{Vector{Int}}()
        if k1 == 3
            for i2 in rest, i3 in rest
                i2 == i3 && continue
                push!(combos, [i1,i2,i3])
            end
        elseif k1 == 4
            for i2 in rest, i3 in rest, i4 in rest
                (i2==i3 || i2==i4 || i3==i4) && continue
                push!(combos, [i1,i2,i3,i4])
            end
        else
            error("k1 no soportado")
        end
        for cb in combos
            for t in 1:k1; tupbuf[t] = cand[cb[t]]; end
            p = 1
            for (x,y) in pares
                phis[p] = (A[tupbuf[x], tupbuf[y]] - qs[p])/sig[p]; p += 1
            end
            for t in 1:k1; phis[p] = (A[a, tupbuf[t]] - qs[p])/sig[p]; p += 1; end
            for t in 1:k1; phis[p] = (A[b, tupbuf[t]] - qs[p])/sig[p]; p += 1; end
            na = 0; ncand2 = 0
            for v in cand
                enT = false
                for t in 1:k1; if tupbuf[t]==v; enT=true; break; end; end
                enT && continue
                ncand2 += 1; na += A[a,v]
            end
            qav = na/max(ncand2,1)
            d = 0.0
            for v in cand
                enT = false
                for t in 1:k1; if tupbuf[t]==v; enT=true; break; end; end
                enT && continue
                A[b,v] == pb || continue
                ok = true
                for ii in 1:k1
                    quiere = ii <= wp ? 1 : 0
                    if A[v, tupbuf[ii]] != quiere; ok=false; break; end
                end
                ok || continue
                d += A[a,v] - qav
            end
            d2 = d*d
            d2 == 0.0 && continue
            prodT[1] = 1.0; len = 1
            for i in 1:nb
                for t in 0:(len-1); prodT[len+t+1] = prodT[t+1]*phis[i]; end
                len <<= 1
            end
            @inbounds for T in 1:NT
                acc_num_t[tid][T] += prodT[T]*d2
            end
            acc_den_t[tid] += d2
        end
    end
    acc_num = reduce(+, acc_num_t); acc_den = sum(acc_den_t)
    rms = zeros(Float64, nb); mxs = zeros(Float64, nb)
    for s in 1:nb
        ss = 0.0; cnt = 0; mx = 0.0
        for T in 1:(NT-1)
            count_ones(T) == s || continue
            c = acc_num[T+1]/acc_den
            ss += c^2; cnt += 1; abs(c) > mx && (mx = abs(c))
        end
        rms[s] = cnt > 0 ? sqrt(ss/cnt) : 0.0; mxs[s] = mx
    end
    nb, rms, mxs
end

serie(nb, xs; rho=1.092) = sum(binomial(nb,s)*rho^s*xs[s] for s in 1:nb)

function main()
    println("HG9 — la serie de E.2 en funcion de k. threads = ", nthreads())
    println("criterio prefijado: S(k1=4)/S(k1=3) > 1 en hosts sanos => E.2 NO cierra en k\n")
    resultados = Dict{Tuple{String,Int,Int},Float64}()
    for (nombre, mk) in [("gnp", gnp_host), ("bloques", (m,s)->gnp_host(m,s;bloques=true)),
                         ("twin", twin_host)]
        for m in [32, 40]
            for k1 in [3, 4]
                A = mk(m, 13)
                t0 = time()
                nb, rms, mxs = corridak(A, m, k1)
                S = serie(nb, rms); Smax = serie(nb, mxs)
                resultados[(nombre,m,k1)] = S
                @printf("  %-8s m=%2d k1=%d (k=%d, nb=%2d)  S(rms)=%10.3f  S(max)=%11.3f  [%.0fs]\n",
                        nombre, m, k1, k1+1, nb, S, Smax, time()-t0)
                flush(stdout)
            end
        end
    end
    println("\n  == VEREDICTO HG9 ==")
    for nombre in ["gnp","bloques","twin"]
        for m in [32,40]
            s3 = get(resultados,(nombre,m,3),NaN); s4 = get(resultados,(nombre,m,4),NaN)
            r = s4/s3
            @printf("  %-8s m=%2d:  S(k1=4)/S(k1=3) = %8.3f   => %s\n", nombre, m, r,
                    r > 1 ? "CRECE en k (E.2 NO cierra)" : "decrece en k")
        end
    end
end

main()
