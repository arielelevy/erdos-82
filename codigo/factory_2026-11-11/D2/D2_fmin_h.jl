# Frente D2 -- h de los minimizadores de F hallados por las corridas de solo-F (no optimizados en h).
#   julia D2_fmin_h.jl <fmin.inst> <salida.csv>
include(joinpath(@__DIR__, "D2_lib.jl"))
function main()
    io = open(ARGS[2], "w")
    println(io, "id,n,F,spread,D,h,ret,exceso,F1,primo")
    for ln in eachline(ARGS[1])
        t = split(ln); adj = parse_hexrows(t[5]); n = parse(Int, t[2])
        s, D, h, c, _ = halving(adj, n)
        F = Fmax(adj, n); F == parse(Int, t[4]) || error("F no coincide en $(t[1])")
        println(io, "$(t[1]),$n,$F,$s,$D,$h,$(round(h / n, digits=3)),$(h - n / 2),$(F1max(adj, n)),$(is_prime(adj, n)[1] ? 1 : 0)")
    end
    close(io)
end
main()
