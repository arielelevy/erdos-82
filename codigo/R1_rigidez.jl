# R1 — el experimento que puede MATAR la rama: buscar un contraejemplo de
#
#   (RIGIDEZ DE ESCALAS)  para todo G C-Ramsey existe y en la banda con
#                         N_y(G) >= c * N_y^{CLT}(G),  c > 0 absoluta.
#
# Es lo que quedo en pie despues de que la medicion mostrara que (LLT) UNIFORME en la
# escala es falsa (hay hosts C-Ramsey que hunden una escala 100x) pero que la banda
# entera resiste. Objetivo del recocido: MINIMIZAR EL MAXIMO sobre la banda, o sea
# "no dejar ninguna escala buena". Si alguien lo logra dentro de la clase, R1 muere.
#
# Uso:  julia R1_rigidez.jl <m> <pasos> <semilla> <modo>      modo = libre | cramsey
#
# Un proceso = una celda. Escribe CHECKPOINT cada 200 pasos (el 2026-08-16 se perdieron
# 38 CPU-horas en esta VM por escribir solo al final, con el auto-shutdown de las 19:00).

include("R1_llt.jl")

# La banda es configurable: R1_YS=5,9 restringe a las escalas y ≡ 1 (mod 4), que es
# donde el Lema 7 NO refuto nada (refuto en y=7, la fragil). Si el adversario no puede
# hundir esas, el enunciado "lambda chico ⟹ el conteo anda" se REPARA restringido a ellas.
const YS = haskey(ENV, "R1_YS") ? parse.(Int, split(ENV["R1_YS"], ",")) : [4, 5, 6, 7, 8]

# AGREGADO 2026-08-16: la forma ADITIVA de la rigidez. El adversario que hunde una
# escala 41x igual SUBE la suma (1,56 contra 1,00 de gnp), asi que la pregunta pasa a ser
# si la SUMA se puede bajar. Importa porque una suma es atacable por primer/segundo
# momento y un maximo no. OBJ = "max" (la vieja) o "suma".
const OBJ = get(ENV, "R1_OBJ", "max")

function banda(adj, m, ys)
    peor = -Inf
    suma = 0.0
    detalle = Float64[]
    for y in ys
        N = contar_regulares(adj, m, y)
        if N == 0
            push!(detalle, -Inf)
            continue
        end
        (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
        P = pred_perfil(m, y, muv, s2v, rho, UInt64(999 + y); muestras = 800) * binom(m, y)
        v = log(N / P)
        push!(detalle, v)
        peor = max(peor, v)
        suma += N / P
    end
    if OBJ == "suma"
        return (suma <= 0 ? 0.0 : log(suma), detalle)
    end
    (peor == -Inf ? 0.0 : peor, detalle)
end

function omega_greedy(adj, m, r::RNG; arranques = 40)
    mejor = 0
    for _ in 1:arranques
        v0 = 1 + Int(nextu(r) % UInt64(m))
        cand = adj[v0]; n = 1
        while cand != 0
            k = count_ones(cand)
            pick = 1 + Int(nextu(r) % UInt64(k))
            c = 0; v = 0
            for w in 1:m
                if (cand >> (w-1)) & 1 == 1
                    c += 1
                    if c == pick
                        v = w
                        break
                    end
                end
            end
            n += 1
            cand &= adj[v]
        end
        n > mejor && (mejor = n)
    end
    mejor
end

function hom_greedy(adj, m, r::RNG)
    comp = [(~adj[v]) & ((UInt64(1) << m) - 1) & ~(UInt64(1) << (v-1)) for v in 1:m]
    max(omega_greedy(adj, m, r), omega_greedy(comp, m, r))
end

function guardar(ruta, m, semilla, modo, paso, pasos, Lref, mejorL, det, homg, hexmejor)
    open(ruta, "w") do io
        println(io, "{\"m\":", m, ",\"semilla\":", semilla, ",\"modo\":\"", modo, "\",",
                "\"paso\":", paso, ",\"pasos\":", pasos, ",\"Lref_gnp\":", Lref, ",",
                "\"mejorL\":", mejorL, ",\"log_varrho\":", mejorL - Lref, ",",
                "\"hom_greedy\":", homg, ",\"banda\":[",
                join([isfinite(d) ? string(round(d, digits = 4)) : "null" for d in det], ","),
                "],\"ys\":[", join(YS, ","), "],\"hex\":\"", hexmejor, "\"}")
    end
end

function main7()
    m = parse(Int, ARGS[1])
    pasos = parse(Int, ARGS[2])
    semilla = parse(Int, ARGS[3])
    modo = length(ARGS) >= 4 ? ARGS[4] : "cramsey"
    con = modo == "cramsey"
    etq = "m$(m)_s$(semilla)_$(modo)"
    ruta = "resultados_funsearch/R1_rigidez_$(etq).json"

    r = RNG(UInt64(semilla) * 2654435761 + 1)
    gref = host("gnp", m, UInt64(hash(("gnp", m, 1)) | 1))
    (Lref, _) = banda(gref, m, YS)
    umbral = 2.5 * log2(m)
    println("R1/rigidez  m=$m pasos=$pasos semilla=$semilla modo=$modo")
    println("  Lref(gnp) = $(round(Lref, digits=4))   umbral C-Ramsey: hom <= $(round(umbral, digits=2))")
    flush(stdout)

    adj = host("gnp", m, UInt64(semilla) * 7919 + 3)
    (L, det) = banda(adj, m, YS)
    pen = con ? max(0.0, hom_greedy(adj, m, r) - umbral) : 0.0
    E = L + 3.0 * pen
    mejorE = E; mejorL = L; mejorDet = det; mejor = copy(adj)
    T0, T1 = 0.03, 0.0008
    for t in 1:pasos
        T = T0 * (T1 / T0)^(t / pasos)
        i = 1 + Int(nextu(r) % UInt64(m)); j = 1 + Int(nextu(r) % UInt64(m))
        i == j && continue
        bi = UInt64(1) << (j-1); bj = UInt64(1) << (i-1)
        adj[i] ⊻= bi; adj[j] ⊻= bj
        (L2, det2) = banda(adj, m, YS)
        pen2 = con ? max(0.0, hom_greedy(adj, m, r) - umbral) : 0.0
        E2 = L2 + 3.0 * pen2
        if E2 <= E || rnd(r) < exp(-(E2 - E) / T)
            E = E2; L = L2; det = det2
            if E < mejorE
                mejorE = E; mejorL = L; mejorDet = det; mejor = copy(adj)
            end
        else
            adj[i] ⊻= bi; adj[j] ⊻= bj
        end
        if t % 200 == 0
            hg = hom_greedy(mejor, m, r)
            guardar(ruta, m, semilla, modo, t, pasos, Lref, mejorL, mejorDet, hg,
                    a_hex(mejor, m))
            println("  paso $t/$pasos T=$(round(T,digits=4)) L=$(round(L,digits=3)) ",
                    "mejor=$(round(mejorL,digits=3)) logϱ=$(round(mejorL-Lref,digits=3)) hom=$hg")
            flush(stdout)
        end
    end
    hg = hom_greedy(mejor, m, r)
    guardar(ruta, m, semilla, modo, pasos, pasos, Lref, mejorL, mejorDet, hg, a_hex(mejor, m))
    println("FIN  mejorL=$(round(mejorL,digits=4))  log varrho = $(round(mejorL-Lref,digits=4))",
            "  hom_greedy=$hg")
    println("banda del mejor: ", [round(d, digits = 3) for d in mejorDet])
end

if abspath(PROGRAM_FILE) == @__FILE__
    main7()
end
