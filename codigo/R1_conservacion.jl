# R1 — ¿hay una LEY DE CONSERVACION detras de la rigidez de escalas?
#
# El dato que la sugiere: el adversario que hunde y=7 por 41x SUBE y=9 (x2,6) y y=10
# (x4,0) en los conteos CRUDOS, no solo en el cociente. Si algun funcional del perfil de
# conteos {N_y} es (casi) invariante entre hosts, ese funcional ES el mecanismo de la
# rigidez — y probar la rigidez pasa a ser probar la invariancia.
#
# Candidatos a invariante (todos normalizados por el gnp del mismo m):
#   I1  sum_y  N_y / N_y^pred                      (suma de cocientes)
#   I2  sum_y  log(N_y / N_y^pred)                 (suma de logs = producto)
#   I3  max_y  N_y / N_y^pred                      (el observable de la rigidez)
#   I4  sum_y  N_y                                 (conteo total crudo)
#   I5  sum_y  N_y * 2^{-y}                        (pesado hacia escalas chicas)
#   I6  sum_y  N_y / C(m,y)                        (probabilidad total)
#
# CONTROL DE VERDAD: dos sorteos de gnp tienen que dar el mismo valor (dentro del ruido).
# CONTROL DE DIENTES: 2cliques y umbral tienen que ROMPER el invariante (si no, el
#   funcional es trivialmente constante y no dice nada).

include("R1_llt.jl")

function perfil_completo(adj, m, ys)
    N = Int[]
    P = Float64[]
    for y in ys
        push!(N, contar_regulares(adj, m, y))
        (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
        push!(P, pred_perfil(m, y, muv, s2v, rho, UInt64(12345 + y); muestras = 4000) *
                 binom(m, y))
    end
    (N, P)
end

function invariantes(N, P, m, ys)
    r = [P[i] > 0 ? N[i] / P[i] : 0.0 for i in eachindex(N)]
    I1 = sum(r)
    I2 = sum(x > 0 ? log(x) : -20.0 for x in r)
    I3 = maximum(r)
    I4 = float(sum(N))
    I5 = sum(N[i] * 2.0^(-ys[i]) for i in eachindex(N))
    I6 = sum(N[i] / binom(m, ys[i]) for i in eachindex(N))
    (I1, I2, I3, I4, I5, I6)
end

function main10()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 28
    ys = 4:10
    archivo = length(ARGS) >= 2 ? ARGS[2] : ""
    hosts = Tuple{String,Vector{UInt64}}[]
    for nb in ("gnp", "gnp2", "aks", "logi", "spike", "twin", "cascada", "2cliques", "umbral")
        sem = UInt64(hash((nb == "gnp2" ? "gnp" : nb, m, nb == "gnp2" ? 2 : 1)) | 1)
        push!(hosts, (nb, host(nb == "gnp2" ? "gnp" : nb, m, sem)))
    end
    if archivo != ""
        for ln in eachline(archivo)
            isempty(strip(ln)) && continue
            p = split(strip(ln))
            cod = parse(BigInt, String(p[2]), base = 16)
            adj = zeros(UInt64, m); k = 0
            for i in 1:m, j in (i+1):m
                if (cod >> k) & 1 == 1
                    adj[i] |= UInt64(1) << (j-1); adj[j] |= UInt64(1) << (i-1)
                end
                k += 1
            end
            push!(hosts, (String(p[1]), adj))
        end
    end
    println("R1 — busqueda de ley de conservacion.  m=$m  y=$(collect(ys))")
    println("todos los invariantes NORMALIZADOS por gnp (gnp = 1,000)\n")
    base = nothing
    filas = []
    for (nb, adj) in hosts
        (N, P) = perfil_completo(adj, m, ys)
        iv = invariantes(N, P, m, collect(ys))
        nb == "gnp" && (base = iv)
        push!(filas, (nb, N, iv))
    end
    println(rpad("host", 12), rpad("I1 suma", 10), rpad("I2 log", 10), rpad("I3 max", 10),
            rpad("I4 crudo", 10), rpad("I5 pesado", 11), rpad("I6 prob", 10), " N_y")
    for (nb, N, iv) in filas
        nrm = [base[k] != 0 ? iv[k] / base[k] : NaN for k in 1:6]
        # I2 es aditivo: se compara por diferencia, no por cociente
        nrm[2] = iv[2] - base[2]
        println(rpad(nb, 12),
                join([rpad(round(nrm[k], digits = 3), k == 5 ? 11 : 10) for k in 1:6]),
                " ", N)
        flush(stdout)
    end
    println("\nLECTURA: un invariante util debe dar ~1,000 en TODOS los C-Ramsey")
    println("(gnp2, aks, logi, spike, twin, cascada y los adversarios) y ROMPERSE en")
    println("2cliques y umbral. Si ninguno lo hace, no hay conservacion simple.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main10()
end
