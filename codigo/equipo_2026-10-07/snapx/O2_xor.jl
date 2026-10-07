# O2_xor.jl — ataque adversarial a 6(T0+T1) <= n F^2 y a 6 T0 <= n alpha^2. O2 (Claude Opus 5.5), sin gate.
# T0/T1 = ternas {x,y,z} distintas con r_x xor r_y xor r_z = 0 (r_v = fila de adyacencia, r_v(v)=0),
# independientes / triangulos (las coordenadas x,y,z fuerzan una de las dos).
# Recocido que MAXIMIZA R0 = 6T0/(n alpha^2)  (obj "a")  o  R = 6(T0+T1)/(n F^2)  (obj "f"),
# con alpha y F EXACTOS (B&B de O2_F.jl). Arranques: gnp, sp (subconjunto de Sp(6,2)), blow, union.
# uso: julia O2_xor.jl obj(a|f|c<h>) n seed pasos init [modo(sa|azar)]
include("O2_F.jl")
using Random

function ternas(g::Grafo)
    n = g.n; cls = Dict{W,Vector{Int}}()
    for v in 1:n; push!(get!(cls, g.adj[v], Int[]), v); end
    T0 = 0; T1 = 0
    for x in 1:n, y in x+1:n
        tgt = g.adj[x] ⊻ g.adj[y]
        haskey(cls, tgt) || continue
        for z in cls[tgt]
            z > y || continue
            if (g.adj[x] >> (y - 1)) & 1 == 1; T1 += 1; else; T0 += 1; end
        end
    end
    T0, T1
end

# perfil: P[w+1] = #ternas {x,y,z} con |r_x xor r_y xor r_z| = w (todas las coordenadas de V)
function perfil(g::Grafo)
    n = g.n; P = zeros(Int, n + 1)
    for x in 1:n, y in x+1:n
        a = g.adj[x] ⊻ g.adj[y]
        for z in y+1:n
            P[pc(a ⊻ g.adj[z]) + 1] += 1
        end
    end
    P
end
C3(P, h) = sum(P[1:min(h, length(P) - 1) + 1])

function alpha(g::Grafo)
    n = g.n; todos = n == 64 ? ~W(0) : (W(1) << n) - 1
    best = [1]; bestS = [W(1)]; nodos = [0]
    maxrec!(g.adj, W(0), todos, 0, best, bestS, nodos)
    best[1]
end
complemento(g::Grafo) = (n = g.n; todos = (W(1) << n) - 1; Grafo(n, [(~g.adj[v]) & todos & ~bit(v) for v in 1:n]))

# Sp(6,2): puntos = vectores no nulos de F2^6, u~v sii B(u,v)=1, B simplectica estandar
function sp6()
    B(u, v) = isodd(count_ones(((u & 7) & (v >> 3)) ⊻ ((u >> 3) & (v & 7))))
    pts = collect(1:63)
    A = zeros(Int8, 63, 63)
    for a in 1:63, b in 1:63
        a != b && B(pts[a], pts[b]) && (A[a, b] = 1)
    end
    A
end
const SP6 = sp6()
inducido(A, U) = Grafo(A[U, U])

function inicial(init, n, rng)
    init == "gnp" && return gnp(n, 0.5, rng)
    init == "sp" && return inducido(SP6, sort(randperm(rng, 63)[1:n]))
    if init == "blow"      # blow-up de un cociente chico por clases independientes (twins) + aislados
        q = max(2, n ÷ 4); cls = [rand(rng, 1:q) for _ in 1:n]
        Q = gnp(q, 0.5, rng); g = Grafo(n, zeros(W, n))
        for i in 1:n, j in i+1:n
            (cls[i] != cls[j] && (Q.adj[cls[i]] >> (cls[j] - 1)) & 1 == 1) && flip!(g, i, j)
        end
        return g
    end
    if init == "union"     # Sp-inducido de n/2 union disjunta con gnp de n/2
        a = n ÷ 2; h = inducido(SP6, sort(randperm(rng, 63)[1:a])); r = gnp(n - a, 0.5, rng)
        g = Grafo(n, zeros(W, n))
        for i in 1:a; g.adj[i] = h.adj[i]; end
        for i in 1:n-a; g.adj[a + i] = r.adj[i] << a; end
        return g
    end
    error("init")
end

function medir(g, obj)
    T0, T1 = ternas(g)
    if startswith(obj, "c")     # obj c<h>: R = 6 C3(h) / (n F^2)
        h = parse(Int, obj[2:end]); P = perfil(g); F, _, _ = Fexacto(g)
        return 6C3(P, h) / (g.n * F^2), (C3 = C3(P, h), T0 = T0, T1 = T1, F = F)
    end
    if obj == "a"
        a = alpha(g); R = 6T0 / (g.n * a^2); return R, (T0 = T0, T1 = T1, alpha = a)
    else
        F, _, _ = Fexacto(g); R = 6(T0 + T1) / (g.n * F^2); return R, (T0 = T0, T1 = T1, F = F)
    end
end

function correr(obj, n, seed, pasos, init, modo)
    rng = MersenneTwister(seed)
    dir = "D:/Apps/Teorema/codigo/equipo_2026-10-07/O2_extremales/xor"
    mkpath(dir)
    tag = "xor_$(obj)_n$(n)_s$(seed)_$(init)_$(modo)"
    log = open(joinpath(dir, "log_$(tag).txt"), "w")
    g = inicial(init, n, rng)
    R, info = medir(g, obj)
    best = R; bestg = deepcopy(g); bestinfo = info
    println(log, "inicio R=$R $info"); flush(log)
    T0t, Tf = 0.05, 0.002; t0 = time()
    for t in 1:pasos
        if modo == "azar"   # CONTROL DE PODER: mismas evaluaciones exactas, muestreo puro del arranque
            h = inicial(init, n, rng); Rh, ih = medir(h, obj)
            if Rh > best
                best, bestg, bestinfo = Rh, h, ih
                println(log, "t=$t R=$best $ih"); flush(log)
            end
            continue
        end
        T = T0t * (Tf / T0t)^(t / pasos)
        i = rand(rng, 1:n); j = rand(rng, 1:n)
        while j == i; j = rand(rng, 1:n); end
        flip!(g, i, j)
        R2, i2 = medir(g, obj)
        if R2 >= R || rand(rng) < exp((R2 - R) / T)
            R, info = R2, i2
            if R > best
                best, bestg, bestinfo = R, deepcopy(g), info
                println(log, "t=$t R=$(round(best,digits=5)) $info T=$(round(T,digits=4)) $(round(time()-t0,digits=1))s"); flush(log)
            end
        else
            flip!(g, i, j)
        end
        t % 5000 == 0 && (println(log, "  t=$t R=$R best=$best $(round(time()-t0,digits=1))s"); flush(log))
    end
    path = joinpath(dir, "G_$(tag)_R$(round(best,digits=4)).edgelist")
    escribir_edgelist(path, bestg; cabecera = "O2 $tag R=$best $bestinfo")
    println(log, "FIN best=$best $bestinfo -> $path"); close(log)
    println("$tag best=$best $bestinfo")
end

if abspath(PROGRAM_FILE) == (@__FILE__) && length(ARGS) >= 5
    correr(ARGS[1], parse(Int, ARGS[2]), parse(Int, ARGS[3]), parse(Int, ARGS[4]), ARGS[5],
           length(ARGS) >= 6 ? ARGS[6] : "sa")
end
