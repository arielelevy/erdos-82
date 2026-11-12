# G4 — verificacion exhaustiva del Lema G1-B.
# uso: julia -t 4 g4_exh.jl MODO M
#   MODO = lab : TODOS los grafos etiquetados de orden M (M <= 7), spr <= 1, no regulares
#   MODO = can : representantes: secuencia de grados ordenada (d+1)^j d^(M-j) y N(v1) canonico
#                (cubre toda clase de isomorfismo); con M >= 10 solo d <= (M-2)/2 (el resto por complemento)
include(joinpath(@__DIR__, "g4_common.jl"))

mutable struct Acc
    n::Int                                   # grafos evaluados
    hist::Dict{NTuple{4,Int},Int}            # (d, F, h2, cls) -> cuenta
    ej::Dict{NTuple{4,Int},Vector{UInt64}}   # un ejemplo por clave
    univ_fail::Int                           # falla del enunciado universal (1/4, 1/2+1)
    corridas::Int; salto_gt1::Int; no_exacto2::Int; host_chico::Int
    rama1::Int; rama1_bad::Int; reg_lt_quarter::Int; reg_lt_third::Int; testigo_bad::Int
    minhost::Dict{Int,Int}                   # exceso minimo 2*orden_host - (M+2) visto
    c1_corridas::Int; c1_fallas::Int         # control: sin pasar al complemento
    c2_corridas::Int; c2_fallas::Int         # control: u de grado maximo
end
Acc() = Acc(0, Dict(), Dict(), 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, Dict(), 0, 0, 0, 0)

function merge_acc!(a::Acc, b::Acc)
    a.n += b.n
    for (k, v) in b.hist; a.hist[k] = get(a.hist, k, 0) + v; end
    for (k, v) in b.ej; haskey(a.ej, k) || (a.ej[k] = v); end
    for (k, v) in b.minhost; a.minhost[k] = min(get(a.minhost, k, 99), v); end
    for f in (:univ_fail, :corridas, :salto_gt1, :no_exacto2, :host_chico, :rama1, :rama1_bad,
              :reg_lt_quarter, :reg_lt_third, :testigo_bad, :c1_corridas, :c1_fallas, :c2_corridas, :c2_fallas)
        setfield!(a, f, getfield(a, f) + getfield(b, f))
    end
end

function ordenes(nb::Vector{Int})
    k = length(nb)
    k <= 5 && return [nb[p] for p in PERMS[k+1]]
    return [nb, reverse(nb)]
end
nbrs(B, u) = [w for w in 1:length(B) if B[u] & bit(w) != 0]

# corre la prueba sobre B (T o complemento) con min grado dB <= (M-2)/2; T = original para validar testigos
function correr_prueba!(acc::Acc, T, B, M, dB)
    for u in 1:M
        count_ones(B[u]) == dB || continue
        for ord in ordenes(nbrs(B, u))
            acc.corridas += 1
            rama, k, ordh, mask, salto, ok = procedimiento(B, M, u, ord)
            salto > 1 && (acc.salto_gt1 += 1)
            if rama == 2
                ok || (acc.no_exacto2 += 1)
                2 * ordh >= M + 2 || (acc.host_chico += 1)
                exc = 2 * ordh - (M + 2)
                acc.minhost[M] = min(get(acc.minhost, M, 99), exc)
                # testigo en el grafo ORIGINAL
                spread(T, mask) == 2 || (acc.testigo_bad += 1)
            else
                acc.rama1 += 1
                ok || (acc.rama1_bad += 1)
                a, b, ind, deg1 = matching_data(B, mask)
                4 * (a + b) >= M || (acc.reg_lt_quarter += 1)
                best = max(a + b, 2b)
                3 * best >= M + 2 || (acc.reg_lt_third += 1)
                # testigos regulares en el ORIGINAL
                (spread(T, ind) == 0 && count_ones(ind) == a + b) || (acc.testigo_bad += 1)
                (b == 0 || (spread(T, deg1) == 0 && count_ones(deg1) == 2b)) || (acc.testigo_bad += 1)
            end
        end
    end
end

function evaluar!(acc::Acc, adj::Vector{UInt64}, M)
    degs = [count_ones(a) for a in adj]
    d = minimum(degs); D = maximum(degs)
    D - d == 1 || return
    acc.n += 1
    F, h2 = F_h2(adj, M)
    cls = D <= 1 ? 1 : (M - 1 - d <= 1 ? 2 : 0)
    key = (d, F, h2, cls)
    acc.hist[key] = get(acc.hist, key, 0) + 1
    haskey(acc.ej, key) || (acc.ej[key] = copy(adj))
    (4F >= M || 2 * h2 >= M + 2) || (acc.univ_fail += 1)
    C = complement(adj, M); dC = M - 1 - D
    2d <= M - 2 && correr_prueba!(acc, adj, adj, M, d)
    2dC <= M - 2 && correr_prueba!(acc, adj, C, M, dC)
    # control 1: sin pasar al complemento (d > (M-2)/2): la cota de orden debe fallar a veces
    if 2d > M - 2
        for u in 1:M
            degs[u] == d || continue
            for ord in ordenes(nbrs(adj, u))[1:1]
                acc.c1_corridas += 1
                rama, k, ordh, mask, salto, ok = procedimiento(adj, M, u, ord)
                if rama == 2
                    2 * ordh >= M + 2 || (acc.c1_fallas += 1)
                else
                    a, b, _, _ = matching_data(adj, mask)
                    4 * (a + b) >= M || (acc.c1_fallas += 1)
                end
            end
        end
    end
    # control 2: u de grado MAXIMO en vez de minimo (con 2d <= M-2): "u aislado al final" o la cota deben fallar a veces
    if 2d <= M - 2
        for u in 1:M
            degs[u] == D || continue
            ord = nbrs(adj, u)
            acc.c2_corridas += 1
            rama, k, ordh, mask, salto, ok = procedimiento(adj, M, u, ord)
            if rama == 2
                2 * ordh >= M + 2 || (acc.c2_fallas += 1)
            else
                ok || (acc.c2_fallas += 1)
            end
        end
    end
end

# ---------- enumeracion con secuencia de grados fija ----------
function filas!(f, adj, rem, i, M)
    if i == M
        rem[M] == 0 && f(adj)
        return
    end
    elegir!(f, adj, rem, i, i + 1, rem[i], M)
end
function elegir!(f, adj, rem, i, k, need, M)
    if need == 0
        filas!(f, adj, rem, i + 1, M)
        return
    end
    k > M && return
    av = 0
    for t in k:M; rem[t] > 0 && (av += 1); end
    av < need && return
    if rem[k] > 0
        adj[i] |= bit(k); adj[k] |= bit(i); rem[k] -= 1; rem[i] -= 1
        elegir!(f, adj, rem, i, k + 1, need - 1, M)
        adj[i] &= ~bit(k); adj[k] &= ~bit(i); rem[k] += 1; rem[i] += 1
    end
    elegir!(f, adj, rem, i, k + 1, need, M)
end

function tareas_can(M, dtope=99)
    ts = NTuple{4,Int}[]   # (d, j, a, b): v1 adyacente a los primeros a de 2..j y los primeros b de j+1..M
    dmax = min(dtope, M >= 10 ? (M - 2) ÷ 2 : M - 2)
    for d in 0:dmax, j in 1:M-1
        iseven((d + 1) * j + d * (M - j)) || continue
        for a in 0:min(d + 1, j - 1)
            b = d + 1 - a
            b <= M - j || continue
            push!(ts, (d, j, a, b))
        end
    end
    return ts
end

function correr_tarea_can(M, t)
    d, j, a, b = t
    acc = Acc()
    adj = zeros(UInt64, M)
    rem = [v <= j ? d + 1 : d for v in 1:M]
    for k in 2:1+a
        adj[1] |= bit(k); adj[k] |= bit(1); rem[k] -= 1; rem[1] -= 1
    end
    for k in j+1:j+b
        adj[1] |= bit(k); adj[k] |= bit(1); rem[k] -= 1; rem[1] -= 1
    end
    any(<(0), rem) && return acc
    filas!(g -> evaluar!(acc, g, M), adj, rem, 2, M)
    return acc
end

function correr_lab(M)
    pares = [(i, j) for i in 1:M for j in i+1:M]
    E = length(pares)
    nt = Threads.nthreads()
    accs = [Acc() for _ in 1:nt]
    tot_spr1 = zeros(Int, nt)   # incluye regulares
    Threads.@threads for tid in 1:nt
        adj = zeros(UInt64, M)
        for code in (tid-1):nt:(2^E-1)
            fill!(adj, 0)
            c = code; e = 1
            while c != 0
                if c & 1 == 1
                    i, j = pares[e]; adj[i] |= bit(j); adj[j] |= bit(i)
                end
                c >>= 1; e += 1
            end
            mn = 99; mx = -1
            for v in 1:M
                x = count_ones(adj[v]); mn = min(mn, x); mx = max(mx, x)
            end
            mx - mn <= 1 || continue
            tot_spr1[tid] += 1
            mx - mn == 1 && evaluar!(accs[tid], adj, M)
        end
    end
    acc = Acc()
    for a in accs; merge_acc!(acc, a); end
    println("LAB M=$M etiquetados_spr<=1=$(sum(tot_spr1)) no_regulares=$(acc.n)")
    return acc
end

function reportar(acc::Acc, M, modo)
    println("== RESUMEN modo=$modo M=$M grafos=$(acc.n)")
    println("univ_fail=$(acc.univ_fail)")
    println("prueba: corridas=$(acc.corridas) salto>1=$(acc.salto_gt1) primer_spr>=2_no_exacto=$(acc.no_exacto2) host<M/2+1=$(acc.host_chico) testigo_bad=$(acc.testigo_bad)")
    println("rama_regular: corridas=$(acc.rama1) final_malo=$(acc.rama1_bad) indep<M/4=$(acc.reg_lt_quarter) max(a+b,2b)<(M+2)/3=$(acc.reg_lt_third)")
    println("exceso_min 2|host|-(M+2) = $(get(acc.minhost, M, -1))")
    println("control1 (sin complemento, d>(M-2)/2): corridas=$(acc.c1_corridas) fallas=$(acc.c1_fallas)")
    println("control2 (u de grado maximo): corridas=$(acc.c2_corridas) fallas=$(acc.c2_fallas)")
    println("HIST (d,F,h2,cls) -> cuenta ; cls 1: Delta<=1, 2: coDelta<=1, 0: resto")
    for k in sort(collect(keys(acc.hist)))
        println("H M=$M d=$(k[1]) F=$(k[2]) h2=$(k[3]) cls=$(k[4]) n=$(acc.hist[k]) ej=$(join(string.(acc.ej[k], base=16), ","))")
    end
    # tabla de constantes: cuantas claves/grafos violan "F >= al*M o h2 >= be*M + c"
    println("CONST (al, be, c): grafos que violan 'F >= al*M  o  h2 >= be*M + c'")
    for (al, be, c) in [(1//4, 1//2, 1), (1//3, 1//2, 1), (1//2, 1//2, 1), (2//3, 1//2, 1), (3//4, 1//2, 1), (1//1, 1//2, 1),
                        (1//4, 3//4, 0), (1//4, 1//1, -2), (1//4, 1//1, -1), (1//4, 1//1, 0),
                        (2//3, 1//1, -2), (2//3, 1//1, -1), (1//2, 1//1, -1), (3//4, 1//1, -2)]
        viol = 0
        for (k, v) in acc.hist
            (k[2] >= al * M || k[3] >= be * M + c) || (viol += v)
        end
        println("C M=$M al=$al be=$be c=$c viol=$viol")
    end
    flush(stdout)
end

function main()
    modo = ARGS[1]; M = parse(Int, ARGS[2])
    t0 = time()
    if modo == "lab"
        acc = correr_lab(M)
        reportar(acc, M, modo)
    else
        dtope = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 99   # opcional: solo d <= dtope
        ts = tareas_can(M, dtope)
        println("CAN M=$M tareas=$(length(ts)) hilos=$(Threads.nthreads()) dtope=$dtope"); flush(stdout)
        acc = Acc(); lk = ReentrantLock(); nxt = Threads.Atomic{Int}(1)
        Threads.@threads for _ in 1:Threads.nthreads()
            while true
                i = Threads.atomic_add!(nxt, 1)
                i > length(ts) && break
                a = correr_tarea_can(M, ts[i])
                lock(lk) do
                    merge_acc!(acc, a)
                    println("tarea $i/$(length(ts)) $(ts[i]) grafos=$(a.n) acum=$(acc.n) univ_fail=$(acc.univ_fail) t=$(round(time()-t0, digits=1))s")
                    flush(stdout)
                end
            end
        end
        reportar(acc, M, modo)
    end
    println("FIN modo=$modo M=$M t=$(round(time()-t0, digits=1))s"); flush(stdout)
end
main()
