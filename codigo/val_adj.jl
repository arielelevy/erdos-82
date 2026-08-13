include(joinpath(@__DIR__, "sigma_core.jl"))
py = Dict(:gnp  => "001010111111000010000011001000011010111111100001110101101010010111110001010000100",
          :twin => "101010011111101011011001000100011001111000111010100100101000101111111001101010011")
for tipo in (:gnp, :twin)
    H = Host(4096, UInt64(4012), tipo, 8)
    v = join([string(adj(H,u,vv)) for u in 0:7:59 for vv in 1:11:89])
    ok = v == py[tipo]
    println(rpad(String(tipo),6), ok ? "  IDENTICO a Python  ✓" : "  MISMATCH  ✗")
    if !ok
        println("  jl: ", v); println("  py: ", py[tipo])
    end
end
