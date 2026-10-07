# O2_xor_lote.jl — lote secuencial de O2_xor.jl (una lista de configuraciones por proceso). O2, sin gate.
# uso: julia O2_xor_lote.jl modo(sa|azar)
include("O2_xor.jl")
modo = ARGS[1]
confs = [(obj, n, s, n <= 24 ? 4000 : 2500, init) for n in (24, 32) for obj in ("c1", "c2", "c0") for init in ("gnp", "sp") for s in (1, 2)]
for (obj, n, s, p, init) in confs
    correr(obj, n, s, p, init, modo); flush(stdout)
end
