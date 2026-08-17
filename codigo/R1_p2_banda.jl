# (P-2) A LO LARGO DE LA BANDA — el instrumento S(G) corrido donde la banda VIVE.
#
# POR QUE. R1_p2_offdiag.jl mide S(G) = max_{theta lejos de los duales} |Phi|/Phi(0) por MC
# sobre TUPLAS (asi que corre a m grande), pero lo corre a y = 2*log2(m) — que es justo
# donde y ~ hom, o sea el borde INFERIOR de la banda, donde F >= y ya lo da hom y la
# conclusion es vacua. La banda operativa es
#
#     y  en  [ C*log2 m ,  1,3*sqrt(m) ]          (el techo derivado el 17/08)
#
# y NADIE midio ahi. Este barrido lo hace: mismo instrumento, mismos muestras/pasos (para
# que los numeros sean comparables con los de la jornada del 16-17/08), barriendo y.
#
# ⚠ ESTA ETAPA NO TIENE ADVERSARIO. Son hosts CONSTRUIDOS. Es la etapa de PODER: si el
# instrumento no tiene dientes dentro de la banda, un "el adversario no encontro nada"
# dentro de la banda no significaria nada. Recien si pasa se disena el adversario.
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#
#  (E-1) VERDAD / SOBREAJUSTE — el control que faltaba. El recocido en theta MAXIMIZA un
#        estimador ruidoso, asi que fabrica senal: el max de ~300 evaluaciones con ruido
#        1/sqrt(muestras) vale ~3x el piso por construccion. Por eso se mide TAMBIEN
#        S_rand = max sobre el MISMO numero de theta INDEPENDIENTES (sin recocido). La
#        senal real es S_anneal/S_rand, no S/piso.
#        Si para gnp S_anneal/S_rand ~ 1 a todo y ⟹ el recocido no fabrica nada y se lee.
#        Si crece con y ⟹ el instrumento pierde resolucion al subir y, y hay que decirlo
#        (y es de esperar: y es la DIMENSION de theta, o sea los grados de libertad del
#        sobreajuste).
#  (E-2) DIENTES — 2cliques y bipartito tienen que dar S >= 10x piso en CADA y que se lea.
#        Si se caen al piso a y grande, el instrumento esta CIEGO ahi y no se lee nada de
#        esa fila. ⚠ Y hay razon teorica para que la paridad de y importe: el Lema 10 dice
#        que a y PAR solo el completo/vacio degenera, asi que el dual espurio exacto de
#        2cliques vive en y IMPAR. Se barren las dos paridades.
#  (E-3) LECTURA — con (E-1) y (E-2) pasando: si clique3log (DENTRO de la clase) se queda
#        en el piso a lo largo de toda la banda, es evidencia de que no hay falla GRUESA de
#        (P-2) a escala fija dentro de la clase. Si separa en algun y, ese y es el objetivo
#        del adversario y la linea cambia de forma.
#  (E-4) LO QUE ESTE INSTRUMENTO NO PUEDE HACER, dicho antes: el piso de MC (1/sqrt(muestras)
#        = 0,005) esta MUY por encima del blanco de (P-2) (que es ~1/sqrt(C(m,y)),
#        astronomicamente chico). ⟹ esto detecta fallas GRUESAS, nunca verifica (P-2). Y S
#        es COTA INFERIOR (el max en theta es por recocido). Las dos cosas empujan hacia
#        "no encontro", asi que un negativo vale poco y un positivo vale mucho.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random, Base.Threads

const SALIDA = get(ENV, "SALIDA", "p2_banda_res.txt")

function host_g(nombre::String, m::Int, semilla::Int)
    rng = MersenneTwister(semilla)
    A = zeros(Bool, m, m)
    k_pl = max(2, round(Int, 3 * log2(m)))
    k_gr = max(2, round(Int, sqrt(m)))
    for i in 1:m, j in (i+1):m
        e = if nombre == "gnp"
                rand(rng) < 0.5
            elseif nombre == "2cliques"
                (i <= m ÷ 2) == (j <= m ÷ 2)
            elseif nombre == "bipartito"
                (i <= m ÷ 2) != (j <= m ÷ 2)
            elseif nombre == "clique3log"
                (i <= k_pl && j <= k_pl) ? true : rand(rng) < 0.5
            elseif nombre == "cliqueSqrt"
                (i <= k_gr && j <= k_gr) ? true : rand(rng) < 0.5
            elseif nombre == "indepSqrt"
                (i <= k_gr && j <= k_gr) ? false : rand(rng) < 0.5
            elseif nombre == "umbral"
                i + j > m
            else
                error("host $nombre")
            end
        A[i, j] = e; A[j, i] = e
    end
    A
end

"""|Phi(theta)|/Phi(0) por MC sobre tuplas. Identico a R1_p2_offdiag.phi_mc."""
function phi_mc(A::Matrix{Bool}, m::Int, y::Int, th::Vector{Float64},
                muestras::Int, rng, idx::Vector{Int})
    accr = 0.0; acci = 0.0
    @inbounds for _ in 1:muestras
        for i in 1:y
            while true
                v = rand(rng, 1:m)
                rep = false
                for j in 1:(i-1)
                    if idx[j] == v
                        rep = true; break
                    end
                end
                if !rep
                    idx[i] = v; break
                end
            end
        end
        s = 0.0
        for i in 1:y, j in (i+1):y
            A[idx[i], idx[j]] && (s += th[i] + th[j])
        end
        a = 2π * s
        accr += cos(a); acci += sin(a)
    end
    sqrt(accr^2 + acci^2) / muestras
end

function lejos_de_duales(th)
    d0 = maximum(min(abs(t), abs(t - 1.0)) for t in th)
    dh = maximum(abs(t - 0.5) for t in th)
    max(min(d0, dh), 0.0) >= 0.08
end

function theta_lejos(y, rng)
    th = [rand(rng) for _ in 1:y]
    while !lejos_de_duales(th)
        th = [rand(rng) for _ in 1:y]
    end
    th
end

"""S por recocido en theta (S_anneal) — igual que R1_p2_offdiag.S_de."""
function S_anneal(A, m, y, muestras, pasos, rng)
    idx = zeros(Int, y)
    th = theta_lejos(y, rng)
    v = phi_mc(A, m, y, th, muestras, rng, idx)
    mejor = v
    T0, T1 = 0.15, 0.005
    for t in 1:pasos
        T = T0 * (T1 / T0)^(t / pasos)
        i = rand(rng, 1:y)
        old = th[i]
        th[i] = mod(th[i] + T * randn(rng), 1.0)
        if !lejos_de_duales(th)
            th[i] = old; continue
        end
        v2 = phi_mc(A, m, y, th, muestras, rng, idx)
        if v2 >= v || rand(rng) < exp((v2 - v) / (0.02 * T / T0))
            v = v2
            v > mejor && (mejor = v)
        else
            th[i] = old
        end
    end
    mejor
end

"""(E-1) el NULO: max sobre el mismo numero de theta independientes, sin recocido."""
function S_rand(A, m, y, muestras, pasos, rng)
    idx = zeros(Int, y)
    mejor = 0.0
    for _ in 1:(pasos + 1)
        th = theta_lejos(y, rng)
        v = phi_mc(A, m, y, th, muestras, rng, idx)
        v > mejor && (mejor = v)
    end
    mejor
end

"""las escalas: la banda, mas los dos bordes, mas el control historico y = 2log2 m."""
function escalas(m::Int)
    l = log2(m); s = sqrt(m)
    cand = [(round(Int, 2l), "2log2m (control historico, ~hom)"),
            (round(Int, 3l), "3log2m (DENTRO)"),
            (round(Int, 4l), "4log2m (DENTRO)"),
            (round(Int, s),  "sqrt m (DENTRO)"),
            (round(Int, 1.3s), "1,3sqrt m (TECHO derivado)"),
            (round(Int, 1.3s) + 1, "techo+1 (paridad opuesta)")]
    vistos = Set{Int}(); out = Tuple{Int,String}[]
    for (y, et) in cand
        if 6 <= y <= m ÷ 3 && !(y in vistos)
            push!(vistos, y); push!(out, (y, et))
        end
    end
    sort!(out, by = x -> x[1])
    out
end

function main()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [128, 256, 512, 1024, 2048, 4096]
    muestras = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 40_000
    pasos = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 300
    nombres = ["gnp", "clique3log", "cliqueSqrt", "indepSqrt", "2cliques", "bipartito", "umbral"]
    piso = 1 / sqrt(muestras)
    io = open(SALIDA, "a")
    cab = @sprintf("(P-2) EN LA BANDA — muestras=%d pasos=%d piso=%.5f hilos=%d",
                   muestras, pasos, piso, nthreads())
    println(cab); println(io, cab); flush(io)
    lk = ReentrantLock()
    for m in ms
        esc = escalas(m)
        @printf("\n=== m = %d   log2m = %.1f   sqrt m = %.1f   escalas: %s ===\n",
                m, log2(m), sqrt(m), join([string(e[1]) for e in esc], ","))
        @printf(" %-11s %5s %7s %8s %8s %8s %9s  %s\n",
                "host", "y", "y/log2m", "S_anneal", "S_rand", "S/piso", "anneal/rand", "escala")
        flush(stdout)
        As = Dict(nb => host_g(nb, m, 11) for nb in nombres)
        trabajos = [(nb, y, et) for (y, et) in esc for nb in nombres]
        res = Vector{Any}(undef, length(trabajos))
        @threads for t in 1:length(trabajos)
            (nb, y, et) = trabajos[t]
            rng1 = MersenneTwister(hash((nb, m, y, 1)) % 100000000)
            rng2 = MersenneTwister(hash((nb, m, y, 2)) % 100000000)
            sa = S_anneal(As[nb], m, y, muestras, pasos, rng1)
            sr = S_rand(As[nb], m, y, muestras, pasos, rng2)
            res[t] = (nb, y, et, sa, sr)
            lock(lk) do
                @printf(io, "%d\t%s\t%d\t%.6f\t%.6f\t%s\n", m, nb, y, sa, sr, et)
                flush(io)
            end
        end
        for (y, et) in esc
            for nb in nombres
                for r in res
                    if r[1] == nb && r[2] == y
                        @printf(" %-11s %5d %7.2f %8.4f %8.4f %8.1f %9.2f  %s\n",
                                r[1], r[2], r[2] / log2(m), r[4], r[5], r[4] / piso,
                                r[5] > 0 ? r[4] / r[5] : NaN, r[3])
                    end
                end
            end
            println()
        end
        flush(stdout)
    end
    close(io)
    println("LECTURA: (E-1) gnp con anneal/rand ~ 1 ⟹ el recocido no fabrica senal.")
    println("         (E-2) 2cliques/bipartito >= 10x piso ⟹ el instrumento ve dentro de la banda.")
    println("         (E-3) clique3log en el piso a lo largo de la banda ⟹ sin falla gruesa.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
