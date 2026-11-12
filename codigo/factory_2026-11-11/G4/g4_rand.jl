# G4 — muestreo aleatorio/estructurado y adversario para el Lema G1-B, M = 12..40.
# uso: julia -t 4 g4_rand.jl MODO SEED
#   MODO = fam : familias (casi-regulares aleatorios, bipartitos, uniones, joins, estructurados), M=12..40
#               verifica el lema por TESTIGO (procedimiento propio + chequeo del testigo en T) y mide el defecto M-h2 (cota inferior de h2)
#   MODO = sa  : recocido con F y h2 EXACTOS (M = 12, 14, 16) buscando el peor caso de las constantes
include(joinpath(@__DIR__, "g4_common.jl"))
using Random

function havel_hakimi(degs::Vector{Int})
    M = length(degs); adj = zeros(UInt64, M); rem = copy(degs)
    while true
        idx = sortperm(rem, rev=true)
        v = idx[1]; rem[v] == 0 && return adj
        k = rem[v]; rem[v] = 0
        for t in 2:k+1
            t > M && return nothing
            w = idx[t]; rem[w] <= 0 && return nothing
            adj[v] |= bit(w); adj[w] |= bit(v); rem[w] -= 1
        end
    end
end

# 2-switch aleatorio (preserva grados): aristas ab, cd -> ad, cb. bip: lado de cada vertice (preserva bipartito)
function switch!(adj, M, rng; lado=nothing)
    for _ in 1:50
        a = rand(rng, 1:M); adj[a] == 0 && continue
        c = rand(rng, 1:M); (c == a || adj[c] == 0) && continue
        lado !== nothing && lado[a] != lado[c] && continue
        na = adj[a]; b = 0; r = rand(rng, 1:count_ones(na))
        for _ in 1:r; b = trailing_zeros(na) + 1; na &= na - 1; end
        nc = adj[c]; d = 0; r = rand(rng, 1:count_ones(nc))
        for _ in 1:r; d = trailing_zeros(nc) + 1; nc &= nc - 1; end
        (b == c || d == a || b == d) && continue
        (adj[a] & bit(d) != 0 || adj[c] & bit(b) != 0) && continue
        adj[a] &= ~bit(b); adj[b] &= ~bit(a); adj[c] &= ~bit(d); adj[d] &= ~bit(c)
        adj[a] |= bit(d); adj[d] |= bit(a); adj[c] |= bit(b); adj[b] |= bit(c)
        return true
    end
    return false
end

function casi_regular(M, d, j, rng)
    iseven((d + 1) * j + d * (M - j)) || return nothing
    adj = havel_hakimi([v <= j ? d + 1 : d for v in 1:M])
    adj === nothing && return nothing
    for _ in 1:20 * M * (d + 1); switch!(adj, M, rng); end
    return adj
end

function bip_casi_regular(p, q, dl, rng)
    M = p + q; adj = zeros(UInt64, M); r = 0
    for i in 1:p, t in 1:dl
        w = p + 1 + (r % q); r += 1
        adj[i] & bit(w) != 0 && return nothing
        adj[i] |= bit(w); adj[w] |= bit(i)
    end
    lado = [v <= p ? 1 : 2 for v in 1:M]
    for _ in 1:20 * M * dl; switch!(adj, M, rng; lado=lado); end
    return adj
end

function union_disj(A, MA, B, MB)
    adj = zeros(UInt64, MA + MB)
    for v in 1:MA; adj[v] = A[v]; end
    for v in 1:MB; adj[MA+v] = B[v] << MA; end
    return adj
end
function cliques(sizes)
    M = sum(sizes); adj = zeros(UInt64, M); o = 0
    for s in sizes
        blk = ((UInt64(1) << s) - 1) << o
        for v in o+1:o+s; adj[v] = blk & ~bit(v); end
        o += s
    end
    return adj
end
function circulante(M, S)
    adj = zeros(UInt64, M)
    for v in 0:M-1, s in S
        w = (v + s) % M
        w == v && continue
        adj[v+1] |= bit(w + 1); adj[w+1] |= bit(v + 1)
    end
    return adj
end
function borrar(adj, M, x)
    keep = [v for v in 1:M if v != x]; pos = Dict(v => i for (i, v) in enumerate(keep))
    out = zeros(UInt64, M - 1)
    for v in keep, w in keep
        adj[v] & bit(w) != 0 && (out[pos[v]] |= bit(pos[w]))
    end
    return out
end

degs_of(adj) = [count_ones(a) for a in adj]
spr_total(adj) = (g = degs_of(adj); maximum(g) - minimum(g))

# cota inferior de h2 por borrado de <= 3 vertices
function h2_lb(adj, M)
    full = fullmask(M)
    for v in 1:M
        spread(adj, full & ~bit(v)) == 2 && return M - 1
    end
    for v in 1:M, w in v+1:M
        spread(adj, full & ~bit(v) & ~bit(w)) == 2 && return M - 2
    end
    for v in 1:M, w in v+1:M, x in w+1:M
        spread(adj, full & ~bit(v) & ~bit(w) & ~bit(x)) == 2 && return M - 3
    end
    return 0
end

# verifica el lema por testigo con el procedimiento. Devuelve (ok, rama_vista_2, rama_vista_1, min_host, max_reg, saltomax)
function verificar_testigo(T, M, rng; nord=12)
    g = degs_of(T); d = minimum(g); D = maximum(g)
    D == d && return (true, 0, 0, M, M, 0)
    B = T; dB = d
    if 2d > M - 2
        B = complement(T, M); dB = M - 1 - D
    end
    @assert 2dB <= M - 2
    ok = true; r2 = 0; r1 = 0; minhost = M; maxreg = 0; smax = 0
    us = [u for u in 1:M if count_ones(B[u]) == dB]
    length(us) > 8 && (us = shuffle(rng, us)[1:8])
    for u in us
        nb = [w for w in 1:M if B[u] & bit(w) != 0]
        ords = [nb, reverse(nb)]
        for _ in 1:nord; push!(ords, shuffle(rng, nb)); end
        for ord in ords
            rama, k, ordh, mask, salto, okp = procedimiento(B, M, u, ord)
            smax = max(smax, salto)
            (salto <= 1 && okp) || (ok = false)
            if rama == 2
                r2 += 1; minhost = min(minhost, ordh)
                (spread(T, mask) == 2 && count_ones(mask) == ordh && 2 * ordh >= M + 2) || (ok = false)
            else
                r1 += 1
                a, b, ind, deg1 = matching_data(B, mask)
                (spread(T, ind) == 0 && count_ones(ind) == a + b && 4 * (a + b) >= M) || (ok = false)
                (3 * max(a + b, 2b) >= M + 2) || (ok = false)
                maxreg = max(maxreg, a + b, 2b)
            end
        end
    end
    return (ok, r2, r1, minhost, maxreg, smax)
end

function familia(nombre, M, rng)
    if nombre == "casireg"
        d = rand(rng, 0:M-2); j = rand(rng, 1:M-1)
        return casi_regular(M, d, j, rng)
    elseif nombre == "casireg_bajo"
        d = rand(rng, 1:3); j = rand(rng, 1:M-1)
        return casi_regular(M, d, j, rng)
    elseif nombre == "bip"
        p = rand(rng, 2:M-2); q = M - p; dl = rand(rng, 1:q)
        return bip_casi_regular(p, q, dl, rng)
    elseif nombre == "union" || nombre == "join"
        MA = rand(rng, 3:M-3); MB = M - MA
        d = rand(rng, 0:min(MA, MB)-2)
        A = casi_regular(MA, d, rand(rng, 0:MA), rng); A === nothing && return nothing
        B = casi_regular(MB, d, rand(rng, 0:MB), rng); B === nothing && return nothing
        U = union_disj(A, MA, B, MB)
        return nombre == "union" ? U : complement(U, M)
    elseif nombre == "union_reg"     # d-regular  +  (d+1)-regular
        MA = rand(rng, 3:M-3); MB = M - MA
        d = rand(rng, 0:min(MA - 1, MB - 2))
        A = casi_regular(MA, d, 0, rng); A === nothing && return nothing
        B = casi_regular(MB, d + 1, 0, rng); B === nothing && return nothing
        return union_disj(A, MA, B, MB)
    elseif nombre == "cliques"       # union de K_a y K_{a+1} (y su complemento multipartito, al azar)
        a = rand(rng, 1:M ÷ 2); sizes = Int[]; s = 0
        while s < M
            t = rand(rng, Bool) ? a : a + 1
            s + t > M && (t = M - s)
            push!(sizes, t); s += t
        end
        (maximum(sizes) - minimum(sizes) <= 1) || return nothing
        U = cliques(sizes)
        return rand(rng, Bool) ? U : complement(U, M)
    elseif nombre == "circ_menos1"   # circulante menos un vertice
        k = rand(rng, 1:(M ÷ 2)); S = shuffle(rng, collect(1:(M + 1) ÷ 2))[1:k]
        return borrar(circulante(M + 1, S), M + 1, rand(rng, 1:M + 1))
    elseif nombre == "caminos"       # union de caminos/ciclos + aislados? grados {1,2}
        return casi_regular(M, 1, rand(rng, 1:M-1), rng)
    end
    return nothing
end

function modo_fam(seed)
    rng = MersenneTwister(seed)
    noms = ["casireg", "casireg_bajo", "bip", "union", "join", "union_reg", "cliques", "circ_menos1", "caminos"]
    println("FAM seed=$seed"); flush(stdout)
    for M in 12:40
        for nom in noms
            n = 0; fallas = 0; r2 = 0; r1 = 0; minhost = M; smax = 0
            defect = Dict{Int,Int}(); peor = nothing; solo_r1 = 0
            intentos = 0
            while n < 300 && intentos < 3000
                intentos += 1
                T = familia(nom, M, rng)
                T === nothing && continue
                length(T) == M || continue
                spr_total(T) == 1 || continue
                n += 1
                ok, a2, a1, mh, mr, sm = verificar_testigo(T, M, rng)
                ok || (fallas += 1; println("FALLA $nom M=$M ", join(string.(T, base=16), ",")))
                r2 += a2; r1 += a1; minhost = min(minhost, mh); smax = max(smax, sm)
                a2 == 0 && (solo_r1 += 1)
                lb = h2_lb(T, M); df = lb == 0 ? -1 : M - lb
                defect[df] = get(defect, df, 0) + 1
            end
            println("F M=$M fam=$nom n=$n fallas=$fallas corridas_r2=$r2 corridas_r1=$r1 grafos_solo_r1=$solo_r1 min_host=$minhost (umbral $(M/2+1)) saltomax=$smax defecto(M-h2_lb; -1=sin testigo<=3)=$(sort(collect(defect)))")
            flush(stdout)
        end
    end
    println("FIN fam seed=$seed"); flush(stdout)
end

# ---------- recocido exacto ----------
function costo(adj, M, obj)
    F, h2 = F_h2(adj, M)
    return obj == 1 ? (100 * h2 + F, F, h2) : (100 * F + h2, F, h2)
end
function modo_sa(seed)
    rng = MersenneTwister(seed)
    println("SA seed=$seed (obj 1: min h2 luego F ; obj 2: min F luego h2 ; movimiento: 2-switch, grados fijos)"); flush(stdout)
    for M in (12, 14, 16)
        pasos = M == 16 ? 1500 : 4000
        for obj in (1, 2), d in 0:(M - 2) ÷ 2
            mejor = (typemax(Int), 0, 0); mejoradj = nothing; ini = nothing
            js = unique([1, 2, M ÷ 2, M ÷ 2 + 1, M - 2, M - 1])
            for j in js
                adj = casi_regular(M, d, j, rng); adj === nothing && continue
                c = costo(adj, M, obj); ini === nothing && (ini = c)
                c[1] < mejor[1] && (mejor = c; mejoradj = copy(adj))
                for p in 1:pasos
                    T = 3.0 * (1 - p / pasos) + 0.05
                    cand = copy(adj)
                    switch!(cand, M, rng) || continue
                    cc = costo(cand, M, obj)
                    if cc[1] <= c[1] || rand(rng) < exp(-(cc[1] - c[1]) / (obj == 1 ? 100T / 3 : 100T / 3))
                        adj = cand; c = cc
                        c[1] < mejor[1] && (mejor = c; mejoradj = copy(adj))
                    end
                end
            end
            mejoradj === nothing && continue
            println("S M=$M obj=$obj d=$d inicial(F,h2)=($(ini[2]),$(ini[3])) mejor(F,h2)=($(mejor[2]),$(mejor[3])) F/M=$(round(mejor[2]/M, digits=3)) M-h2=$(M-mejor[3]) lema=$(4*mejor[2] >= M || 2*mejor[3] >= M+2) adj=$(join(string.(mejoradj, base=16), ","))")
            flush(stdout)
        end
    end
    println("FIN sa seed=$seed"); flush(stdout)
end

function main()
    modo = ARGS[1]; seed = parse(Int, ARGS[2])
    modo == "fam" ? modo_fam(seed) : modo_sa(seed)
end
main()
