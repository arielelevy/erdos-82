# ADVERSARIO contra (LOW-W) a j = 3, sobre la CLASE entera (no una familia de construcciones).
#
# R1_ley_j3 midio el extremo de UNA familia (etiquetas lineales): conteo/m <= 11 en los tres
# tamanios, con el m^2/6 certificado FUERA de la clase. Falta cubrir la clase: un recocido
# SOBRE EL GRAFO que maximice
#     N3 = #{ triples {a,b,c} : wt(r_a XOR r_b XOR r_c) <= theta },   theta = m/y
# sujeto a hom <= 2,5 log2 m.
#
# EL TRUCO que lo hace barato: al voltear (u,v), para un triple T que contiene a u pero no a v
# el XOR de sus filas solo cambia en el bit v, y ese bit es A_av XOR A_bv XOR A_cv (TRES
# lookups). O sea que el peso cambia en +-1 y no hay que recalcular ningun popcount.
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (N-1) PODER, obligatorio: SIN restriccion de hom el recocido tiene que llegar a
#        N3 >= m^2/12 (mitad del maximo conocido m^2/6 que alcanza la construccion lineal).
#        Si no llega, el instrumento no tiene poder y un "no encontro" no significa NADA.
#  (N-2) VERDAD: gnp de arranque da N3 = 0. Si no, theta esta mal.
#  (N-3) VEREDICTO sobre el ESCALADO: con hom CERTIFICADO <= 2,5 log2 m, si max N3 escala
#        como m^2 ⟹ (LOW-W) a j=3 es FALSA. Si queda O(m polylog) ⟹ se sostiene sobre la clase.
#  (N-4) El greedy de hom es SOLO empujador; el ganador va a certificar_hom.py y solo la
#        direccion REFUTATORIA cuenta (maximizar con timeout da cota inferior).
#  (N-5) CONTROL DE CONSISTENCIA: cada 5000 pasos se recalcula N3 de cero y tiene que coincidir
#        con el incremental. Si difiere, el update esta mal y no se lee nada.
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random

const W64 = 64
nwords(m) = cld(m, W64)
@inline bit(A, i, v) = (A[(v-1)÷W64+1, i] >> ((v-1) % W64)) & UInt64(1)
@inline function flip!(A, u, v)
    A[(v-1)÷W64+1, u] ⊻= UInt64(1) << ((v-1) % W64)
    A[(u-1)÷W64+1, v] ⊻= UInt64(1) << ((u-1) % W64)
end

function gnp_bits(m, rng)
    A = zeros(UInt64, nwords(m), m)
    for i in 1:m, j in (i+1):m
        rand(rng) < 0.5 && flip!(A, i, j)
    end
    A
end

function wt3(A, a, b, c, nw)
    s = 0
    @inbounds for w in 1:nw
        s += count_ones(A[w, a] ⊻ A[w, b] ⊻ A[w, c])
    end
    s
end

"""tabla completa de pesos de triples (Int16) y N3."""
function tabla(A, m, nw, θ)
    Wt = zeros(Int16, m, m, m)
    N3 = 0
    @inbounds for a in 1:m-2, b in (a+1):m-1, c in (b+1):m
        w = wt3(A, a, b, c, nw)
        Wt[a, b, c] = Int16(w)
        w <= θ && (N3 += 1)
    end
    (Wt, N3)
end

"""update LOCAL despues de un flip(u,v) ya aplicado. Devuelve dN3. Es su propia inversa."""
@inline function actualizar!(Wt, A, m, u, v, θ, λ)
    dN = 0; dS = 0.0
    @inbounds for (x, o) in ((u, v), (v, u))
        for a in 1:m-1
            (a == x || a == o) && continue
            for b in (a+1):m
                (b == x || b == o) && continue
                p, q, r = x < a ? (x, a, b) : (a < x ? (a, min(x, b), max(x, b)) : (a, x, b))
                nb = bit(A, p, o) ⊻ bit(A, q, o) ⊻ bit(A, r, o)
                w0 = Int(Wt[p, q, r])
                w1 = w0 + (nb == 1 ? 1 : -1)
                Wt[p, q, r] = Int16(w1)
                dS += exp(-Float64(w1)/λ) - exp(-Float64(w0)/λ)
                (w1 <= θ) && (w0 > θ) && (dN += 1)
                (w1 > θ) && (w0 <= θ) && (dN -= 1)
            end
        end
    end
    # los triples que contienen a los DOS extremos: el XOR cambia en el bit u Y en el bit v
    @inbounds for z in 1:m
        (z == u || z == v) && continue
        p, q, r = z < u ? (z, u, v) : (z < v ? (u, z, v) : (u, v, z))
        du = bit(A, p, u) ⊻ bit(A, q, u) ⊻ bit(A, r, u)
        dv = bit(A, p, v) ⊻ bit(A, q, v) ⊻ bit(A, r, v)
        w0 = Int(Wt[p, q, r])
        w1 = w0 + (du == 1 ? 1 : -1) + (dv == 1 ? 1 : -1)
        Wt[p, q, r] = Int16(w1)
        dS += exp(-Float64(w1)/λ) - exp(-Float64(w0)/λ)
        (w1 <= θ) && (w0 > θ) && (dN += 1)
        (w1 > θ) && (w0 <= θ) && (dN -= 1)
    end
    (dN, dS)
end

"""hom por greedy — SOLO empujador (N-4)."""
function hom_greedy(A, m, reps, rng)
    best = 0
    for comp in (false, true)
        for _ in 1:reps
            S = Int[]
            for v in randperm(rng, m)
                ok = true
                for u in S
                    ((bit(A, u, v) == 1) != comp) && (ok = false; break)
                end
                ok && push!(S, v)
            end
            best = max(best, length(S))
        end
    end
    best
end

function correr(m, pasos, pen, semilla)
    rng = MersenneTwister(semilla)
    nw = nwords(m)
    y = round(Int, 2.125 * log2(m)); θ = m ÷ y; umb = 2.5 * log2(m)
    A = gnp_bits(m, rng)
    (Wt, N3) = tabla(A, m, nw, θ)
    λ = max(2.0, m / 24)                  # escala del objetivo SUAVE
    S = 0.0
    @inbounds for a in 1:m-2, b in (a+1):m-1, c in (b+1):m
        S += exp(-Float64(Wt[a, b, c]) / λ)
    end
    @printf(" m=%d y=%d theta=%d umbral_hom=%.1f  N3 inicial=%d  (N-2: debe ser 0)\n",
            m, y, θ, umb, N3)
    println(" OBJETIVO SUAVE: S = sum_triples exp(-w/λ) con λ=$(round(λ,digits=2)).")
    println("   (el conteo puro es un ACANTILADO sin gradiente: (N-1) fallo con N3=0, con y sin rampa)")
    hg = hom_greedy(A, m, 12, rng)
    obj(sv, h) = sv - pen * max(0.0, h - umb)
    cur = obj(S, hg); mejorN3 = (hg <= umb ? N3 : -1); mejorA = copy(A); mejorS = S
    # AUTO-CALIBRACION de T: se mide |dS| tipico con 200 flips de prueba (y se deshacen)
    acc = 0.0
    for _ in 1:200
        a1 = rand(rng, 1:m); b1 = rand(rng, 1:m); a1 == b1 && continue
        a1, b1 = minmax(a1, b1)
        flip!(A, a1, b1); (_, ds) = actualizar!(Wt, A, m, a1, b1, θ, λ)
        acc += abs(ds)
        flip!(A, a1, b1); actualizar!(Wt, A, m, a1, b1, θ, λ)
    end
    dtyp = max(acc / 200, 1e-12)
    T0, T1 = 8 * dtyp, 0.02 * dtyp
    @printf(" |dS| tipico = %.3e  ⟹  T: %.3e -> %.3e
", dtyp, T0, T1)
    for t in 1:pasos
        T = T0 * (T1 / T0)^(t / pasos)
        u = rand(rng, 1:m); v = rand(rng, 1:m); u == v && continue
        u, v = minmax(u, v)
        flip!(A, u, v)
        (dN, dS) = actualizar!(Wt, A, m, u, v, θ, λ)
        hgn = (t % 50 == 0) ? hom_greedy(A, m, 8, rng) : hg
        o = obj(S + dS, hgn)
        if o >= cur || rand(rng) < exp((o - cur) / max(T, 1e-9))
            N3 += dN; S += dS; hg = hgn; cur = o
            if hg <= umb && (N3 > mejorN3 || (N3 == mejorN3 && S > mejorS))
                mejorN3 = N3; mejorS = S; mejorA = copy(A)
            end
        else
            flip!(A, u, v)
            actualizar!(Wt, A, m, u, v, θ, λ)  # inversa exacta
        end
        if t % 5000 == 0
            (_, chk) = tabla(A, m, nw, θ)      # (N-5) control de consistencia
            @printf("   paso %6d T=%5.2f  N3=%7d (chk %7d %s)  hom_g=%3d  mejor(en clase)=%7d\n",
                    t, T, N3, chk, chk == N3 ? "OK" : "★DIFIERE★", hg, mejorN3)
            flush(stdout)
            chk != N3 && (N3 = chk)
        end
    end
    (mejorN3, mejorA, θ)
end

function escribir(A, m, path)
    open(path, "w") do f
        println(f, m)
        for i in 1:m
            println(f, join(bit(A, i, j) == 1 ? "1" : "0" for j in 1:m))
        end
    end
end

function main()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 96
    pasos = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 20000
    pen = length(ARGS) >= 3 ? parse(Float64, ARGS[3]) : 0.0
    etq = length(ARGS) >= 4 ? ARGS[4] : (pen == 0.0 ? "poder" : "clase")
    println("ADVERSARIO (LOW-W) j=3   m=$m pasos=$pasos pen=$pen  [$etq]")
    pen == 0.0 && println("  (N-1) PODER: sin restriccion debe llegar a N3 >= m^2/12 = $(m*m÷12)")
    (mejorN3, A, θ) = correr(m, pasos, pen, 82)
    ruta = "adv_j3_m$(m)_$(etq).txt"
    escribir(A, m, ruta)
    @printf("\nMEJOR N3 en clase = %d   (m^2/6=%d  m^2/12=%d  m*log2m=%d  11m=%d)\n",
            mejorN3, m*m÷6, m*m÷12, round(Int, m*log2(m)), 11m)
    println("escrito $ruta -> certificar: python3 certificar_hom.py 300 $ruta")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
