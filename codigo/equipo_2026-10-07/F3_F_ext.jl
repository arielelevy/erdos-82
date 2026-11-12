# F3 (Claude Fable 5.1, tanda 2) — F exacto de las extensiones primas de los extremales de O2. SIN GATE.
# Usa O2_F.jl (validado por O2) como caja negra para F; la extension la escribio F3_primos.py.
include(joinpath(@__DIR__, "O2_F.jl"))

function main()
    dir = joinpath(@__DIR__, "F3_resultados")
    for f in sort(filter(x -> occursin("_ext_k", x) && endswith(x, ".edgelist"), readdir(dir)))
        m = match(r"_ext_k(\d+)\.edgelist", f); k = parse(Int, m.captures[1])
        mF = match(r"_F(\d+)_ext", f); F0 = parse(Int, mF.captures[1])
        g = leer_edgelist(joinpath(dir, f))
        n = g.n - k
        t = @elapsed (F, S, d) = Fexacto(g)
        # cuantos vertices del gadget W (los ultimos k) usa el testigo
        enW = count(i -> (S >> (i - 1)) & 1 == 1, n+1:g.n)
        # F del subgrafo original (control: debe dar F0)
        g0 = Grafo(matriz(g)[1:n, 1:n])
        F0c, _, _ = Fexacto(g0)
        println("{\"archivo\":\"$f\",\"n\":$n,\"k\":$k,\"F_G\":$F0c,\"F_G_decl\":$F0,\"F_ext\":$F,\"d\":$d,\"W_en_testigo\":$enW,\"seg\":$(round(t,digits=2))}")
        flush(stdout)
    end
end
main()
