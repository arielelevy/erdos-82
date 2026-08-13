include(joinpath(@__DIR__, "sigma_core.jl"))
pint(s) = isempty(s) ? Int[] : [parse(Int,x) for x in split(s,",")]

function num(json::AbstractString, key::AbstractString)
    m = match(Regex("\"" * key * "\":" * raw"\s*(-?\d+)"), json)
    m === nothing ? nothing : parse(Int, m.captures[1])
end
function vec4(json::AbstractString, key::AbstractString)
    m = match(Regex("\"" * key * "\":" * raw"\s*\[([^\]]*)\]"), json)
    m === nothing ? nothing : [parse(Int,strip(x)) for x in split(m.captures[1],",")]
end

function correr()
    ok = 0; mal = 0
    for ln in eachline(joinpath(@__DIR__,"resultados_funsearch","val_draws.txt"))
        isempty(strip(ln)) && continue
        t = split(ln, "|")
        tipo = Symbol(t[1]); seed = parse(Int,t[2]); m = parse(Int,t[3])
        k = parse(Int,t[4]); z = parse(Int,t[5]); J0 = pint(t[6])
        draws = pint(t[7]); js = String(t[8])
        H = Host(m, UInt64(seed), tipo, 8)
        r = muestrea_J0(H, 1, 2, 3, k, z, J0, Replay(draws), 120, 200000)
        if startswith(strip(js), "null")
            veredicto = r === nothing
            println(rpad(String(tipo)*" m=$m",16), veredicto ? "nothing == nothing  ✓" : "DISCREPA ✗")
            veredicto ? (ok += 1) : (mal += 1); continue
        end
        r === nothing && (println("jl dio nothing y py no ✗"); mal += 1; continue)
        campos = Bool[]
        for key in ("TpA","TpB","nA","nB","ncomp","ndraw","w_in","s_alpha","s_pb","s_npi")
            push!(campos, getfield(r, Symbol(key)) == num(js, key))
        end
        for key in ("SA","SB","T","Q")
            push!(campos, getfield(r, Symbol(key)) == vec4(js, key))
        end
        todo = all(campos)
        println(rpad(String(tipo)*" m=$m",16),
                todo ? "14/14 campos IDENTICOS  ✓" : "DISCREPA ✗  ($(count(campos))/14)")
        if !todo
            println("   jl SA=", r.SA, " T=", r.T, " ncomp=", r.ncomp)
            println("   py SA=", vec4(js,"SA"), " T=", vec4(js,"T"), " ncomp=", num(js,"ncomp"))
        end
        todo ? (ok += 1) : (mal += 1)
    end
    println("\nmuestrea_J0: $ok casos identicos, $mal discrepancias")
    println(mal == 0 ? "NIVEL 2 VALIDADO (tolerancia 0, misma secuencia de sorteos)" : "NIVEL 2 FALLA")
end
correr()
