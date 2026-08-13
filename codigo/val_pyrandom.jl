# Nivel 0b: el MT19937 de Julia == random.Random de Python, tolerancia 0.
include(joinpath(@__DIR__, "pyrandom.jl"))

const SCR = "C:/Users/ARIELL~1/AppData/Local/Temp/claude/D--Apps-Teorema/7c4ef191-4ac6-4641-a36d-1d5f12264b7d/scratchpad"
ref = read(joinpath(SCR, "ref_rng.json"), String)

# parser minimo del JSON de referencia (solo enteros y listas anidadas)
function parse_ints(s::AbstractString)
    out = Int[]
    for mm in eachmatch(r"-?\d+", s); push!(out, parse(Int, mm.match)); end
    out
end

fallas = 0; total = 0
for seed in (31771031, 12345, 0, 1, 4020*7919+7)
    # extraer el bloque de este seed
    key = "\"$seed\": {"
    i = findfirst(key, ref); i === nothing && (println("no encontrado $seed"); continue)
    j = findnext("}}", ref, last(i)); j === nothing && (j = findnext("}\n", ref, last(i)))
    blk = ref[last(i):(j === nothing ? lastindex(ref) : last(j))]
    function campo(nom)
        a = findfirst("\"$nom\": [", blk)
        a === nothing && return ""
        d = 0; p = last(a)
        while true
            c = blk[p]
            c == '[' && (d += 1); c == ']' && (d -= 1)
            d == 0 && break
            p = nextind(blk, p)
        end
        blk[last(a):p]
    end
    r = PyRandom(seed)
    e1 = parse_ints(campo("rr4096")); g1 = [randrange(r, 4096) for _ in 1:20]
    e2 = parse_ints(campo("rr262144")); g2 = [randrange(r, 262144) for _ in 1:20]
    e3 = parse_ints(campo("sample"))
    g3 = Int[]; for w in (0,1,2,3,5,6); append!(g3, pysample(r, 65536, w)); end
    e4 = parse_ints(campo("rr_after")); g4 = [randrange(r, 4096) for _ in 1:5]
    for (nom, e, g) in (("randrange 4096", e1, g1), ("randrange 262144", e2, g2),
                        ("sample", e3, g3), ("randrange post-sample", e4, g4))
        total += 1
        if e != g
            fallas += 1
            println("  FALLA seed=$seed $nom")
            println("    py: ", e); println("    jl: ", g)
        end
    end
end
println("val_pyrandom: $(total - fallas)/$total bloques identicos  ",
        fallas == 0 ? "OK (tolerancia 0)" : "FALLA")
