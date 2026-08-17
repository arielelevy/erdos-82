# R1 — ¿el mecanismo de la RIGIDEZ es aritmetico?
#
# HIPOTESIS (escrita antes de medir). Para un y-conjunto regular de grado r, el handshake
# obliga y*r par. El grado interno medio es (y-1)/2. Entonces:
#
#   y ≡ 1 (mod 4):  (y-1)/2 es PAR  y r par esta PERMITIDO ⟹ el blanco cae en el CENTRO
#   y ≡ 3 (mod 4):  (y-1)/2 es IMPAR y r debe ser par      ⟹ el blanco esta DESCENTRADO
#   y par:          todo r permitido                        ⟹ el blanco cae en el centro
#
# Consecuencia: las escalas y ≡ 3 (mod 4) viven de una COLA, y una cola es mucho mas
# sensible a la estructura del host que el grueso de la distribucion. Si eso es asi:
#
#   (a) la DISPERSION de log ϱ entre hosts debe ser MAYOR en y ≡ 3 (mod 4);
#   (b) el adversario solo puede hundir esas escalas, y las robustas sobreviven
#       ⟹ SIEMPRE queda una escala buena  ⟹  ESE es el mecanismo de la rigidez.
#
# ⚠ El factor de paridad en si CANCELA en ϱ (es universal, igual para todos los hosts al
# mismo y). Lo que no cancela es la SENSIBILIDAD: es lo que se mide aca.

include("R1_llt.jl")

function razon(adj, m, y, gref)
    N = contar_regulares(adj, m, y)
    N == 0 && return NaN
    (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
    P = pred_perfil(m, y, muv, s2v, rho, UInt64(12345 + y); muestras = 5000) * binom(m, y)
    Ng = contar_regulares(gref, m, y)
    (mg, s2g, rg, muvg, s2vg, ddg) = momentos(gref, m, y)
    Pg = pred_perfil(m, y, muvg, s2vg, rg, UInt64(12345 + y); muestras = 5000) * binom(m, y)
    (Ng == 0 || Pg <= 0 || P <= 0) ? NaN : (N / P) / (Ng / Pg)
end

function clase(y)
    iseven(y) && return "par"
    (y % 4 == 1) ? "1mod4" : "3mod4"
end

function main13()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 28
    archivo = length(ARGS) >= 2 ? ARGS[2] : ""
    ys = 4:11
    hosts = Tuple{String,Vector{UInt64}}[]
    for nb in ("gnp", "gnp2", "aks", "logi", "spike", "twin", "cascada")
        sem = UInt64(hash((nb == "gnp2" ? "gnp" : nb, m, nb == "gnp2" ? 2 : 1)) | 1)
        push!(hosts, (nb, host(nb == "gnp2" ? "gnp" : nb, m, sem)))
    end
    # varios sorteos mas de gnp, para medir la dispersion natural
    for s in 3:8
        push!(hosts, ("gnp$s", host("gnp", m, UInt64(hash(("gnp", m, s)) | 1))))
    end
    if archivo != ""
        for ln in eachline(archivo)
            isempty(strip(ln)) && continue
            pp = split(strip(ln))
            cod = parse(BigInt, String(pp[2]), base = 16)
            adj = zeros(UInt64, m); k = 0
            for i in 1:m, j in (i+1):m
                if (cod >> k) & 1 == 1
                    adj[i] |= UInt64(1) << (j-1); adj[j] |= UInt64(1) << (i-1)
                end
                k += 1
            end
            push!(hosts, (String(pp[1]), adj))
        end
    end
    gref = hosts[1][2]
    println("R1 — ¿la rigidez es aritmetica?  m=$m")
    println("hipotesis: y ≡ 3 (mod 4) son FRAGILES (blanco descentrado por el handshake)\n")
    print(rpad("host", 14))
    for y in ys
        print(rpad("y=$y($(clase(y)))", 13))
    end
    println()
    tabla = Dict{Int,Vector{Float64}}()
    for (nb, adj) in hosts
        print(rpad(nb, 14))
        for y in ys
            v = razon(adj, m, y, gref)
            print(rpad(isnan(v) ? "—" : string(round(v, digits = 3)), 13))
            isnan(v) || push!(get!(tabla, y, Float64[]), v)
        end
        println()
        flush(stdout)
    end
    println("\n=== DISPERSION de log ϱ entre hosts, por clase de y ===")
    println(rpad("y", 5), rpad("clase", 8), rpad("n", 4), rpad("sd(log ϱ)", 12),
            rpad("min ϱ", 10), "media ϱ")
    porclase = Dict("par" => Float64[], "1mod4" => Float64[], "3mod4" => Float64[])
    for y in ys
        haskey(tabla, y) || continue
        v = tabla[y]
        lv = [log(x) for x in v if x > 0]
        mu = sum(lv) / length(lv)
        sd = length(lv) > 1 ? sqrt(sum((x - mu)^2 for x in lv) / (length(lv) - 1)) : 0.0
        push!(porclase[clase(y)], sd)
        println(rpad(y, 5), rpad(clase(y), 8), rpad(length(v), 4),
                rpad(round(sd, digits = 3), 12), rpad(round(minimum(v), digits = 3), 10),
                round(exp(mu), digits = 3))
    end
    println()
    for c in ("par", "1mod4", "3mod4")
        isempty(porclase[c]) && continue
        println("  sd media en $c: ", round(sum(porclase[c]) / length(porclase[c]), digits = 3))
    end
    println("\nLECTURA: la hipotesis PASA si sd(3mod4) > sd(1mod4) y sd(par), con separacion")
    println("clara. Si pasa, la rigidez tiene MECANISMO: la mitad de las escalas son")
    println("robustas por aritmetica y el adversario no puede tocarlas.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main13()
end
