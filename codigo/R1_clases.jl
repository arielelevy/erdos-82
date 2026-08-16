# R1 / G4 — la reduccion que hace (LLT-c) MEDIBLE a escala asintotica.
#
# LA REDUCCION (Cuenta, escrita antes de medir):
#   Condicionado a que v_1..v_w esten en S, el resto de S es un (y-w)-subconjunto
#   uniforme T, y
#         deg_S(v_i) = sum_{u in T} A_{v_i u}  + (aristas entre los v)
#   El vector a_u = (A_{v_1 u},...,A_{v_w u}) in {0,1}^w toma 2^w valores, asi que
#         (deg_S(v_i))_i  =  sum_c |T ∩ clase_c| * c
#   donde clase_c = {u : a_u = c}. El vector de grados es una combinacion ENTERA de
#   los tamanos de las 2^w clases de patron, con pesos hipergeometricos multivariados.
#
#   ⟹ (LLT-c) vale sii el reticulo generado por {c : |clase_c| grande} es COMPLETO.
#      LA DEGENERACION DE RETICULO ES LA DEGENERACION DE LAS CLASES DE PATRON.
#
# CRITERIOS, fijados antes de correr:
#   (V) verdad    gnp debe dar min_c |clase_c|/m -> 2^{-w} (0.5, 0.25, 0.125), p_deg ~ 0
#   (D) dientes   umbral (vecindades anidadas) debe dar min_c -> 0 y p_deg -> 1 en w=2
#   (P) MATA R1   un host C-Ramsey con min_c |clase_c|/m que DECAE con m para algun
#                 w <= 3, y cuya degeneracion NO sea de tipo gemelo (los gemelos son
#                 BENIGNOS: el Lema A1 da F >= tau, ahi la degeneracion regala F).
#   (P) PASA      min_c |clase_c|/m acotado inferiormente en m para todo host C-Ramsey.
#
# ⚠ Representacion propia (BitMatrix): R1_llt.jl usa UInt64 y por eso NO sirve arriba de
#   m = 64 — el control (V) lo cazo (gnp daba 0.25/0.125/... en vez de 0.5).

# ---------- RNG reproducible ----------
mutable struct RNG2; s::UInt64; end
function nextu2(r::RNG2)
    x = r.s; x ⊻= x << 13; x ⊻= x >> 7; x ⊻= x << 17; r.s = x; return x
end
rnd2(r::RNG2) = Float64(nextu2(r) >> 11) * (1.0 / 9007199254740992.0)

# ---------- hosts, en BitMatrix (m arbitrario) ----------
function desde_p2(m::Int, pfun, r::RNG2)
    A = falses(m, m)
    for i in 1:m, j in (i+1):m
        if rnd2(r) < pfun(i, j)
            A[i, j] = true; A[j, i] = true
        end
    end
    A
end

function host2(nombre::String, m::Int, semilla::UInt64)
    r = RNG2(semilla)
    if nombre == "gnp"
        return desde_p2(m, (i, j) -> 0.5, r)
    elseif nombre == "aks"
        p = [0.25 + i / (2m) for i in 1:m]
        return desde_p2(m, (i, j) -> (p[i] + p[j]) / 2, r)
    elseif nombre == "logi"
        p = [0.15 + 0.70 / (1 + exp(-(i - m/2) / (m/8))) for i in 1:m]
        return desde_p2(m, (i, j) -> (p[i] + p[j]) / 2, r)
    elseif nombre == "spike"
        v = [rnd2(r) < 0.5 ? -1.0 : 1.0 for _ in 1:m]
        return desde_p2(m, (i, j) -> 0.5 + 0.15 * v[i] * v[j], r)
    elseif nombre == "twin"
        A = desde_p2(m, (i, j) -> 0.5, r)
        t = max(2, round(Int, sqrt(m)))
        for k in 2:t
            for w in 1:m
                (w == k || w == 1) && continue
                q = A[1, w]
                rnd2(r) < 0.03 && (q = !q)
                A[k, w] = q; A[w, k] = q
            end
        end
        return A
    elseif nombre == "cascada"
        p = [0.05 + 0.90 * (i - 1) / (m - 1) for i in 1:m]
        return desde_p2(m, (i, j) -> sqrt(p[i] * p[j]), r)
    elseif nombre == "2cliques"
        A = falses(m, m); h = m ÷ 2
        for i in 1:m, j in (i+1):m
            if (i <= h) == (j <= h)
                A[i, j] = true; A[j, i] = true
            end
        end
        return A
    elseif nombre == "umbral"
        A = falses(m, m)
        for i in 1:m, j in (i+1):m
            if i + j > m
                A[i, j] = true; A[j, i] = true
            end
        end
        return A
    end
    error("host desconocido: $nombre")
end

function clases_patron(A, m::Int, vs::Vector{Int})
    w = length(vs)
    tam = zeros(Int, 1 << w)
    @inbounds for u in 1:m
        rep = false
        for i in 1:w
            vs[i] == u && (rep = true)
        end
        rep && continue
        c = 0
        for i in 1:w
            c = (c << 1) | (A[vs[i], u] ? 1 : 0)
        end
        tam[c + 1] += 1
    end
    tam
end

"""distancia de Hamming normalizada entre vecindades: detecta el caso GEMELO."""
function hamming2(A, m, u, v)
    d = 0
    @inbounds for w in 1:m
        (w == u || w == v) && continue
        A[u, w] != A[v, w] && (d += 1)
    end
    d / m
end

function medir(A, m, w, muestras, r::RNG2)
    mins = Float64[]
    ndeg = 0
    dham_deg = Float64[]
    vs = zeros(Int, w)
    for _ in 1:muestras
        for i in 1:w
            while true
                v = 1 + Int(nextu2(r) % UInt64(m))
                rep = false
                for j in 1:(i-1)
                    if vs[j] == v
                        rep = true
                        break
                    end
                end
                if !rep
                    vs[i] = v
                    break
                end
            end
        end
        tam = clases_patron(A, m, vs)
        mn = minimum(tam) / m
        push!(mins, mn)
        if mn < 0.01
            ndeg += 1
            if w >= 2
                dm = Inf
                for i in 1:w, j in (i+1):w
                    dm = min(dm, hamming2(A, m, vs[i], vs[j]))
                end
                push!(dham_deg, dm)
            end
        end
    end
    sort!(mins)
    mediana = mins[max(1, length(mins) ÷ 2)]
    (mediana, ndeg / muestras,
     isempty(dham_deg) ? NaN : sum(dham_deg) / length(dham_deg))
end

function main4()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [128, 256, 512, 1024, 2048]
    nombres = length(ARGS) >= 2 ? String.(split(ARGS[2], ",")) :
        ["gnp", "aks", "logi", "spike", "twin", "cascada", "2cliques", "umbral"]
    muestras = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 1500
    ws = [1, 2, 3]
    println("R1/G4 — degeneracion de CLASES DE PATRON (= degeneracion de reticulo).")
    println("m = $ms   hosts = $nombres   $muestras w-conjuntos por celda")
    println("formato: mediana de min_c|clase_c|/m  /  % degenerados (<1% de m)")
    println("(V): gnp debe dar 2^-w = 0.5 / 0.25 / 0.125 y 0% degenerados\n")
    r = RNG2(UInt64(82))
    for w in ws
        println("========== w = $w   (referencia 2^-w = $(round(2.0^-w, digits=3))) ==========")
        print(rpad("host", 10))
        for m in ms
            print(rpad("m=$m", 16))
        end
        println()
        for nb in nombres
            print(rpad(nb, 10))
            for m in ms
                A = host2(nb, m, UInt64(hash((nb, m, 1)) | 1))
                (med, pdeg, dh) = medir(A, m, w, muestras, r)
                extra = (w >= 2 && pdeg > 0.02 && !isnan(dh)) ? "|h$(round(dh, digits=2))" : ""
                print(rpad("$(round(med, digits=4))/$(round(100*pdeg, digits=1))%$extra", 16))
            end
            println()
            flush(stdout)
        end
        println()
    end
    println("h = distancia de Hamming media entre las vecindades de los w-conjuntos")
    println("degenerados: h ~ 0 significa GEMELOS (degeneracion BENIGNA, Lema A1).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main4()
end
