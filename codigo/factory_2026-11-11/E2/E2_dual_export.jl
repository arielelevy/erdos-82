# E2_dual_export.jl — para cada (δ,s) exporta las filas (|C|, g_C(a)) de los cografos conexos C
# (y K_1 si δ=0) con grados en [δ,δ+s], a = δ−D..δ+s, D = ⌊s/2⌋, g_C(a) = Φ_C(a,a+D).
# Salida: dual_<δ>_<s>.txt   uso: julia E2_dual_export.jl N outdir smax dmax
include(joinpath(@__DIR__, "E2_lib.jl"))
function gen(N)
    Con = Vector{Vector{Matrix{Int8}}}(undef, N)
    Con[1] = [k1table()]
    for n in 2:N
        newcon = Matrix{Int8}[]
        function rec(rem, maxsz, maxidx, T, np)
            if rem == 0
                np >= 2 && push!(newcon, tcompl(T))
                return
            end
            for sz in min(rem, maxsz):-1:1
                top = (sz == maxsz) ? min(maxidx, length(Con[sz])) : length(Con[sz])
                for i in top:-1:1
                    T2 = T === nothing ? Con[sz][i] : tunion(T, Con[sz][i])
                    rec(rem - sz, sz, i, T2, np + 1)
                end
            end
        end
        rec(n, n - 1, typemax(Int), nothing, 0)
        Con[n] = newcon
    end
    Con
end
function main(N, outdir, smax, dmax)
    Con = gen(N)
    rows = Dict{Tuple{Int,Int},Set{Vector{Int}}}()
    for s in 2:smax, d in 0:dmax; rows[(d, s)] = Set{Vector{Int}}(); end
    for n in 1:N
        for T in Con[n]
            (dc, Dc) = degrange(T)
            for s in 2:smax, d in 0:min(dmax, dc)
                Dc <= d + s || continue
                D = fld(s, 2)
                row = Int[n]
                for a in d-D:d+s
                    push!(row, phi(T, a, a + D))
                end
                push!(rows[(d, s)], row)
            end
        end
        println("orden $n listo"); flush(stdout)
    end
    for s in 2:smax, d in 0:dmax
        open(joinpath(outdir, "dual_$(d)_$(s).txt"), "w") do io
            for r in rows[(d, s)]; println(io, join(r, " ")); end
        end
    end
    println("FIN")
end
main(parse(Int, ARGS[1]), ARGS[2], parse(Int, ARGS[3]), parse(Int, ARGS[4]))
