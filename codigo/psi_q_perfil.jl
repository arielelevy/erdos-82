# Psi-q bajo el perfil, SOBRE LA CURVA — 2026-08-13.
# Criterio prefijado: documentos/Psiq_perfil_2026-08-13.md  (escrito ANTES que este archivo)
#
# Psi_q(H,y) = q^y * P_S[ todos los grados internos de S = 0 mod q ],  S uniforme de tamano y.
# La vara es 1, y para cada y finito la referencia es el valor EXACTO de G(y,1/2)
# (Psiq_resuelto_2026-08-13): 1.9133 (y=6), 1.0971 (7), 1.1038 (8), 0.9707 (9), 0.9618 (10),
# 0.9898 (11), 1.0060 (12), 1.0064 (13).  NO hay baseline B_q: se calibro mal dos veces y
# no hace falta.
#
# SOBRE LA CURVA: y = c*log2(m), c = 0.52  =>  m = 2^ceil(y/c). Host perezoso por hash
# (sigma_core.jl, validado bit a bit contra Python) => sin techo en m. psi_q.jl topaba en
# m <= 128 por las mascaras UInt128, que es FUERA de la curva para todo y >= 4.
#
# Uso: julia --threads=N psi_q_perfil.jl [aciertos_objetivo]

include(joinpath(@__DIR__, "sigma_core.jl"))

const C_CURVA = 0.52
const YS = (6, 7, 8, 9, 10, 11, 12)
const HOSTS = ((:gnp, "gnp   "), (:spread, "spread"), (:twin, "twin  "))

# Psi_3 y Psi_4 EXACTOS de G(y,1/2) (psi_q_exacto.jl, por caracteres sobre (Z_q)^y)
const EXACTO3 = Dict(5=>1.423828, 6=>1.913269, 7=>1.097071, 8=>1.103760, 9=>0.970696,
                     10=>0.961785, 11=>0.989810, 12=>1.006016, 13=>1.006365, 14=>1.001722)
const EXACTO4 = Dict(5=>2.0, 6=>2.75, 7=>4.625, 8=>5.75, 9=>5.375, 10=>3.953125,
                     11=>2.429687, 12=>1.507812, 13=>1.339844, 14=>1.651367)

m_de_y(y) = 1 << ceil(Int, y / C_CURVA)

"""
(Psi_q, aciertos, muestras). Rechazo directo: no hay atajo por caracteres — esa via tiene
cancelacion catastrofica (‖multinom‖_2/sqrt(N)) y sale PEOR que el rechazo.
"""
function psi_perfil(H::Host, y::Int, q::Int, objetivo::Int, tope::Int64, semilla::UInt64)
    nt = Threads.nthreads()
    hits = zeros(Int, nt)
    draws = zeros(Int64, nt)
    por = cld(tope, nt)
    lim = cld(objetivo, nt)
    Threads.@threads for t in 1:nt
        st = semilla ⊻ (UInt64(t) * 0x9E3779B97F4A7C15)
        S = Vector{Int}(undef, y)
        deg = Vector{Int}(undef, y)
        h = 0; d = 0
        m = H.m
        while h < lim && d < por
            d += 1
            # y-subconjunto uniforme sin reemplazo (y << m: rechazo)
            @inbounds for i in 1:y
                while true
                    st = mix(st + 0x9E3779B97F4A7C15)
                    v = Int(st % UInt64(m))
                    ok = true
                    for j in 1:(i-1)
                        S[j] == v && (ok = false; break)
                    end
                    if ok; S[i] = v; break; end
                end
            end
            fill!(deg, 0)
            todos = true
            @inbounds for i in 1:y
                for j in (i+1):y
                    if adj(H, S[i], S[j]) == 1
                        deg[i] += 1; deg[j] += 1
                    end
                end
            end
            @inbounds for i in 1:y
                if deg[i] % q != 0; todos = false; break; end
            end
            todos && (h += 1)
        end
        hits[t] = h; draws[t] = d
    end
    H_ = sum(hits); D_ = sum(draws)
    (Float64(q)^y * H_ / D_, H_, D_)
end

function main()
    objetivo = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 4000
    # q = 4 es descriptivo y cuesta (4/3)^y mas: presupuesto propio y tope de y
    obj4 = max(200, objetivo ÷ 8)
    YMAX4 = 10
    println("== Psi-q BAJO EL PERFIL, sobre la curva y = $C_CURVA*log2(m) ==")
    println("   criterio prefijado: documentos/Psiq_perfil_2026-08-13.md")
    println("   vara = 1; referencia por y = Psi_q EXACTO de G(y,1/2)")
    println("   aciertos objetivo por celda = $objetivo   |   threads = $(Threads.nthreads())\n")

    res = Dict{Tuple{Symbol,Int,Int},Float64}()
    for q in (3, 4)
        exa = q == 3 ? EXACTO3 : EXACTO4
        obj = q == 3 ? objetivo : obj4
        ys  = q == 3 ? YS : Tuple(y for y in YS if y <= YMAX4)
        println("q = $q   (aciertos objetivo = $obj)")
        println("  host     y    m        Psi_$q      exacto G(y,1/2)   desvio/sigma   |Psi-1|   aciertos/muestras  seg")
        for y in ys
            m = m_de_y(y)
            tope = Int64(obj) * Int64(q)^y * 4
            for (tipo, nom) in HOSTS
                Hh = Host(m, UInt64(7000 + y), tipo, 8)
                t0 = time()
                p, h, d = psi_perfil(Hh, y, q, obj, tope, UInt64(9000 + 31*y + q))
                dt = time() - t0
                res[(tipo, y, q)] = p
                e = get(exa, y, NaN)
                sig = h > 0 ? p / sqrt(h) : NaN          # error MC (Poisson en los aciertos)
                z = isnan(e) ? NaN : (p - e) / sig
                println("  ", nom, lpad(y,4), lpad("2^"*string(trailing_zeros(m)),7),
                        lpad(round(p, digits=4), 10), lpad(round(e, digits=4), 15),
                        lpad(round(z, digits=2), 14), lpad(round(abs(p-1), digits=4), 10),
                        lpad(string(h, "/", d), 20), lpad(round(Int, dt), 6))
                flush(stdout)
            end
        end
        println()
    end

    # -------- veredicto contra el criterio prefijado --------
    println("="^100)
    println("VEREDICTO (criterio prefijado, Psiq_perfil_2026-08-13.md §3)")
    ymax = maximum(YS)
    dev(tipo, y) = abs(res[(tipo, y, 3)] - 1)

    # (V) validacion: gnp reproduce el exacto dentro de 3 sigma  -> se imprime arriba (z)
    println("  (V) VALIDACION: mirar la columna desvio/sigma de gnp; |z| <= 3 en todo y.")
    zs = [abs((res[(:gnp,y,3)] - EXACTO3[y]) / (res[(:gnp,y,3)]/sqrt(max(1,1)))) for y in YS]
    println("      (los z estan en la tabla; aca solo el resumen de |Psi_3(gnp) - exacto|)")
    println("      ", join([string("y=", y, ":", round(abs(res[(:gnp,y,3)] - EXACTO3[y]), digits=4)) for y in YS], "  "))

    ys8 = [y for y in YS if y >= 8]
    c1 = all(dev(:spread, ys8[i]) >= dev(:spread, ys8[i+1]) for i in 1:length(ys8)-1)
    println("  (C1) |Psi_3(spread)-1| decreciente en y>=8 : ", c1 ? "CUMPLE" : "FALLA",
            "   [", join([string(y,":",round(dev(:spread,y),digits=4)) for y in ys8], " "), "]")
    c2 = dev(:spread, ymax) <= 0.10
    println("  (C2) |Psi_3(spread, y=$ymax)-1| <= 0.10     : ", c2 ? "CUMPLE" : "FALLA",
            "   (", round(dev(:spread, ymax), digits=4), ")")
    c3 = dev(:twin, ymax) >= 3 * dev(:spread, ymax)
    println("  (C3) twin NO converge (>= 3x spread)       : ", c3 ? "CUMPLE" : "FALLA",
            "   (", round(dev(:twin, ymax), digits=4), " vs 3*", round(dev(:spread, ymax), digits=4), ")")
    y4 = maximum(y for y in YS if y <= YMAX4)
    println("  (C4) q=4 descriptivo (y=$y4), prediccion Psi_4 -> 2:  gnp=",
            round(res[(:gnp,y4,4)], digits=3), "  spread=", round(res[(:spread,y4,4)], digits=3),
            "  twin=", round(res[(:twin,y4,4)], digits=3), "   (exacto G(y,1/2) = ",
            round(EXACTO4[y4], digits=3), ")")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
