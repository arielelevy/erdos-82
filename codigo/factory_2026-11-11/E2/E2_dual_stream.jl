# E2_dual_stream.jl — filas del juego dual con componentes conexas hasta orden N−1, con un cotree
# representante por fila.  Para cada par (δ,s) pedido: filas (|C|, g_C(a)), a = lo..δ+s con
# lo = min(δ−D,0), D = ⌊s/2⌋, g_C(a) = Φ_C(a,a+D), sobre conexos C con grados en [δ,δ+s].
# (Ventanas con a < 0 están dominadas por a = 0; con lo = min(δ−D,0) no se omite ninguna útil.)
# Salida por par: dualS_<δ>_<s>.txt con líneas "n g... | cotree".
# uso: julia E2_dual_stream.jl N outdir "d1,s1;d2,s2;..."
include(joinpath(@__DIR__, "E2_lib.jl"))
const Parts = Vector{Tuple{Int8,Int32}}
function strcon(j, i, P, flip::Bool)
    j == 1 && return "1"
    inner = [strcon(Int(s), Int(q), P, !flip) for (s, q) in P[j][i]]
    (flip ? "U(" : "J(") * join(inner, ",") * ")"
end
strjoin(parts, P) = "J(" * join([strcon(Int(s), Int(q), P, true) for (s, q) in parts], ",") * ")"

function main(N, outdir, pairs)
    Con = Vector{Vector{Matrix{Int8}}}(undef, N)
    P = Vector{Vector{Parts}}(undef, N)
    Con[1] = [k1table()]; P[1] = [Parts()]
    rows = Dict{Tuple{Int,Int},Dict{Vector{Int},String}}()
    for pr in pairs; rows[pr] = Dict{Vector{Int},String}(); end
    function addrows(T, descr)
        n = size(T, 2)
        (dc, Dc) = degrange(T)
        for (d, s) in pairs
            (dc >= d && Dc <= d + s) || continue
            D = fld(s, 2)
            row = Int[n]
            for a in min(d - D, 0):d+s
                push!(row, phi(T, a, a + D))
            end
            R = rows[(d, s)]
            if !haskey(R, row); R[row] = descr(); end
        end
    end
    addrows(k1table(), () -> "1")
    for n in 2:N-1
        store = n <= N - 2
        newcon = Matrix{Int8}[]; newP = Parts[]
        parts = Parts()
        function rec(rem, maxsz, maxidx, T)
            if rem == 0
                if length(parts) >= 2
                    Tc = tcompl(T)
                    addrows(Tc, () -> strjoin(parts, P))
                    if store; push!(newcon, Tc); push!(newP, copy(parts)); end
                end
                return
            end
            for sz in min(rem, maxsz):-1:1
                top = (sz == maxsz) ? min(maxidx, length(Con[sz])) : length(Con[sz])
                for i in top:-1:1
                    push!(parts, (Int8(sz), Int32(i)))
                    T2 = T === nothing ? Con[sz][i] : tunion(T, Con[sz][i])
                    rec(rem - sz, sz, i, T2)
                    pop!(parts)
                end
            end
        end
        rec(n, n - 1, typemax(Int), nothing)
        if store; Con[n] = newcon; P[n] = newP; end
        println("orden $n listo"); flush(stdout)
        for (d, s) in pairs
            open(joinpath(outdir, "dualS_$(d)_$(s).txt"), "w") do io
                for (r, de) in rows[(d, s)]; println(io, join(r, " "), " | ", de); end
            end
        end
    end
    println("FIN")
end
pairs = [(parse(Int, split(x, ",")[1]), parse(Int, split(x, ",")[2])) for x in split(ARGS[3], ";")]
main(parse(Int, ARGS[1]), ARGS[2], pairs)
