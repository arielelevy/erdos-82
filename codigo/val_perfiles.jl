include(joinpath(@__DIR__, "sigma_core.jl"))
pint(s) = isempty(s) ? Int[] : [parse(Int,x) for x in split(s,",")]
function correr()
    ok = 0; mal = 0; nz = 0
    for ln in eachline(joinpath(@__DIR__,"resultados_funsearch","val_perfiles_core.txt"))
        isempty(strip(ln)) && continue
        t = split(ln, "|")
        tipo = Symbol(t[1]); J0 = pint(t[2]); R = pint(t[3])
        a = parse(Int,t[4]); b = parse(Int,t[5])
        esperado = String(t[6])
        H = Host(4096, UInt64(4012), tipo, 8)
        w = length(J0); degJ = zeros(Int,w)
        for i in 1:w, j in (i+1):w
            adj(H,J0[i],J0[j]) == 1 && (degJ[i]+=1; degJ[j]+=1)
        end
        ua0 = [adj(H,u,a) for u in J0]; ub0 = [adj(H,u,b) for u in J0]
        Pi = perfiles_core(H, J0, degJ, ua0, ub0, R, a, b)
        got = join([join(string.(p[1]),",")*"/"*string(p[2])*"/"*string(p[3])*"/"*string(p[4]) for p in Pi], ";")
        !isempty(esperado) && (nz += 1)
        got == esperado ? (ok += 1) : (mal += 1; mal <= 3 && println("MISMATCH\n  py: ", esperado, "\n  jl: ", got))
    end
    println("\nperfiles_core: $ok identicos, $mal mismatches  (de los cuales $nz con Pi no vacio)")
    println(mal == 0 ? "NIVEL 1 VALIDADO (tolerancia 0)" : "NIVEL 1 FALLA")
end
correr()
