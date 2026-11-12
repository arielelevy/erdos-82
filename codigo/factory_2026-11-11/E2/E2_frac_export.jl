# E2_frac_export.jl — versión de grilla (cografones escalonados con átomos de igual peso).
# (1) valida el DP con lazos contra fuerza bruta en órdenes chicos (tolerancia cero);
# (2) enumera todos los cotrees con hojas 'o'/'l' hasta orden N y exporta, para cada (δ,s) con
#     s PAR, las filas (|C|, g_C(a)), a = δ−D..δ+s, D = s/2, de los objetos "tipo conexo"
#     (nodos join y hojas) con grados en [δ,δ+s].
# uso: julia E2_frac_export.jl N outdir smax dmax
include(joinpath(@__DIR__, "E2_lib_loop.jl"))
using Random

# --- validación ---
function randobj(n, rng, isjoin)
    if n == 1
        l = rand(rng, Bool)
        return (l ? leaf_l() : leaf_o()), reshape([l], 1, 1)
    end
    parts = Int[]; rem = n
    while rem > 0
        p = rand(rng, 1:min(rem, n - 1)); push!(parts, p); rem -= p
    end
    T = nothing; A = zeros(Bool, 0, 0)
    for p in parts
        (Tp, Ap) = randobj(p, rng, !isjoin)
        if T === nothing
            T = Tp; A = Ap
        else
            T = tcomb(T, Tp, isjoin)
            m = size(A, 1)
            B = fill(isjoin, m + p, m + p)
            B[1:m, 1:m] = A; B[m+1:end, m+1:end] = Ap
            A = B
        end
    end
    T, A
end
function valida()
    rng = MersenneTwister(7)
    nb = 0; nt = 0
    for n in 1:11, r in 1:(n <= 9 ? 300 : 60)
        (T, A) = randobj(n, rng, rand(rng, Bool))
        nt += 1
        if T != brutetable(A); nb += 1; end
        if n <= 9
            Ac = .!A
            if tcompl(T) != brutetable(Ac); nb += 1; end
        end
    end
    println("VALIDACION lazos: $nt objetos, $nb diferencias"); flush(stdout)
end

const Parts = Vector{Tuple{Int8,Int32}}
# descripción: objeto (j,i) de P; flip=false ⇒ nodo join de los complementos de sus partes
function strobj(j, i, PP, flip::Bool)
    if j == 1
        return (i == 1) != flip ? "o" : "l"
    end
    inner = [strobj(Int(s), Int(q), PP, !flip) for (s, q) in PP[j][i]]
    (flip ? "U(" : "J(") * join(inner, ",") * ")"
end
function main(N, outdir, smax, dmax)
    valida()
    P = Vector{Vector{Matrix{Int8}}}(undef, N)
    PP = Vector{Vector{Parts}}(undef, N)
    P[1] = [leaf_o(), leaf_l()]; PP[1] = [Parts(), Parts()]
    rows = Dict{Tuple{Int,Int},Dict{Vector{Int},String}}()
    for s in 2:2:smax, d in 0:dmax; rows[(d, s)] = Dict{Vector{Int},String}(); end
    function addrows(T, descr)
        n = size(T, 1) - 1
        (dc, Dc) = degrange(T)
        for s in 2:2:smax, d in 0:min(dmax, dc)
            Dc <= d + s || continue
            D = div(s, 2)
            row = Int[n]
            for a in min(d - D, 0):d+s
                push!(row, phi(T, a, a + D))
            end
            R = rows[(d, s)]
            if !haskey(R, row); R[row] = descr(); end
        end
    end
    addrows(leaf_o(), () -> "o"); addrows(leaf_l(), () -> "l")
    for n in 2:N
        newp = Matrix{Int8}[]; newpp = Parts[]
        parts = Parts()
        function rec(rem, maxsz, maxidx, T)
            if rem == 0
                if length(parts) >= 2
                    Tc = tcompl(T)
                    push!(newp, Tc); push!(newpp, copy(parts))
                end
                return
            end
            for sz in min(rem, maxsz):-1:1
                top = (sz == maxsz) ? min(maxidx, length(P[sz])) : length(P[sz])
                for i in top:-1:1
                    push!(parts, (Int8(sz), Int32(i)))
                    T2 = T === nothing ? P[sz][i] : tcomb(T, P[sz][i], false)
                    rec(rem - sz, sz, i, T2)
                    pop!(parts)
                end
            end
        end
        rec(n, n - 1, typemax(Int), nothing)
        P[n] = newp; PP[n] = newpp
        for i in 1:length(newp)
            addrows(newp[i], () -> strobj(n, i, PP, false))
        end
        println("orden $n: $(length(newp)) nodos join"); flush(stdout)
    end
    for s in 2:2:smax, d in 0:dmax
        open(joinpath(outdir, "dualS_$(d)_$(s).txt"), "w") do io
            for (r, de) in rows[(d, s)]; println(io, join(r, " "), " | ", de); end
        end
    end
    println("FIN")
end
main(parse(Int, ARGS[1]), ARGS[2], parse(Int, ARGS[3]), parse(Int, ARGS[4]))
