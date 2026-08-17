# ADVERSARIO de (LOW-W) j=3, DESDE EL OTRO LADO: arrancar del extremo y bajar el hom.
#
# El adversario que arrancaba de gnp NO tiene poder (R1_ley_j3 §5bis, cuatro iteraciones): el
# camino de wt = m/2 a wt <= theta por flips de un bit es larguisimo y el objetivo es plano.
# El rediseno es el mismo patron que arreglo el adversario de Q el 17/08: arrancar DONDE el
# objetivo ya vale mucho.
#
#   inicio  = construccion lineal con d minimo  ⟹  N3 ~ m^2/6  y  hom > 2,5 log2 m (fuera)
#   objetivo = MINIMIZAR hom  sujeto a  N3 >= piso
#   se barre el piso  ⟹  la curva hom(N3), que es la ley de intercambio
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (O-1) PODER en ESTA direccion: con piso = 0 el recocido tiene que bajar hom_greedy desde
#        el de la construccion lineal hasta ~2 log2 m (el de gnp). Si no puede bajar el hom,
#        no tiene poder y un "no pudo mantener N3" no significa nada.
#  (O-2) VERDAD: el inicio tiene que dar N3 ~ m^2/6 y hom_greedy > 2,5 log2 m. Si no, la
#        construccion no es la extremal y no se lee nada.
#  (O-3) VEREDICTO: para cada piso, el hom que se logra se CERTIFICA con CP-SAT. El mayor N3
#        con hom certificado <= 2,5 log2 m es la medicion; su escalado en m es el veredicto.
#        Y solo la direccion refutatoria del solver cuenta (maximizar con timeout da piso).
# ─────────────────────────────────────────────────────────────────────────────────

using Printf, Random

const W64 = 64
nwords(m) = cld(m, W64)
@inline bit(A, i, v) = (A[(v-1)÷W64+1, i] >> ((v-1) % W64)) & UInt64(1)
@inline function flip!(A, u, v)
    A[(v-1)÷W64+1, u] ⊻= UInt64(1) << ((v-1) % W64)
    A[(u-1)÷W64+1, v] ⊻= UInt64(1) << ((u-1) % W64)
end

"""la construccion EXTREMAL: etiquetas de peso par en F2^d, A_uv = <x_u,x_v>."""
function lineal(m, d, rng)
    vistas = Set{Int}(); lab = Int[]
    while length(lab) < m
        x = rand(rng, 0:(1<<d - 1))
        count_ones(x) % 2 == 1 && (x ⊻= 1)
        (x != 0 && !(x in vistas)) && (push!(vistas, x); push!(lab, x))
    end
    A = zeros(UInt64, nwords(m), m)
    for i in 1:m, j in (i+1):m
        count_ones(lab[i] & lab[j]) % 2 == 1 && flip!(A, i, j)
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

function tabla(A, m, nw, θ)
    Wt = zeros(Int16, m, m, m); N3 = 0
    @inbounds for a in 1:m-2, b in (a+1):m-1, c in (b+1):m
        w = wt3(A, a, b, c, nw); Wt[a, b, c] = Int16(w); w <= θ && (N3 += 1)
    end
    (Wt, N3)
end

@inline function actualizar!(Wt, A, m, u, v, θ)
    dN = 0
    @inbounds for (x, o) in ((u, v), (v, u))
        for a in 1:m-1
            (a == x || a == o) && continue
            for b in (a+1):m
                (b == x || b == o) && continue
                p, q, r = x < a ? (x, a, b) : (x < b ? (a, x, b) : (a, b, x))
                nb = bit(A, p, o) ⊻ bit(A, q, o) ⊻ bit(A, r, o)
                w0 = Int(Wt[p, q, r]); w1 = w0 + (nb == 1 ? 1 : -1)
                Wt[p, q, r] = Int16(w1)
                (w1 <= θ) && (w0 > θ) && (dN += 1)
                (w1 > θ) && (w0 <= θ) && (dN -= 1)
            end
        end
    end
    @inbounds for z in 1:m
        (z == u || z == v) && continue
        p, q, r = z < u ? (z, u, v) : (z < v ? (u, z, v) : (u, v, z))
        du = bit(A, p, u) ⊻ bit(A, q, u) ⊻ bit(A, r, u)
        dv = bit(A, p, v) ⊻ bit(A, q, v) ⊻ bit(A, r, v)
        w0 = Int(Wt[p, q, r]); w1 = w0 + (du == 1 ? 1 : -1) + (dv == 1 ? 1 : -1)
        Wt[p, q, r] = Int16(w1)
        (w1 <= θ) && (w0 > θ) && (dN += 1)
        (w1 > θ) && (w0 <= θ) && (dN -= 1)
    end
    dN
end

"""hom por greedy — SOLO empujador."""
function hom_greedy(A, m, reps, rng)
    best = 0
    for comp in (false, true), _ in 1:reps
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
    best
end

escribir(A, m, path) = open(path, "w") do f
    println(f, m)
    for i in 1:m
        println(f, join(bit(A, i, j) == 1 ? "1" : "0" for j in 1:m))
    end
end

function correr(m, pasos, piso, semilla)
    rng = MersenneTwister(semilla)
    nw = nwords(m)
    y = round(Int, 2.125 * log2(m)); θ = m ÷ y; umb = 2.5 * log2(m)
    d = Int(floor(log2(m))) + 2
    A = lineal(m, d, rng)
    (Wt, N3) = tabla(A, m, nw, θ)
    hg = hom_greedy(A, m, 16, rng)
    @printf(" m=%d y=%d theta=%d umbral_hom=%.1f  d=%d\n", m, y, θ, umb, d)
    @printf(" (O-2) INICIO: N3=%d (m^2/6=%d)  hom_greedy=%d (umbral %.1f)  piso pedido=%d\n",
            N3, m*m÷6, hg, umb, piso)
    # objetivo: minimizar hom con piso de N3 ⟹ maximizar  -hom - BIG*max(0, piso-N3)
    BIG = 50.0
    obj(n, h) = -Float64(h) - BIG * max(0.0, Float64(piso - n))
    cur = obj(N3, hg)
    mejorN3 = (hg <= umb ? N3 : -1); mejorA = copy(A); mejorH = hg
    T0, T1 = 3.0, 0.05
    for t in 1:pasos
        T = T0 * (T1 / T0)^(t / pasos)
        u = rand(rng, 1:m); v = rand(rng, 1:m); u == v && continue
        u, v = minmax(u, v)
        flip!(A, u, v)
        dN = actualizar!(Wt, A, m, u, v, θ)
        hgn = hom_greedy(A, m, 20, rng)
        o = obj(N3 + dN, hgn)
        if o >= cur || rand(rng) < exp((o - cur) / max(T, 1e-9))
            N3 += dN; hg = hgn; cur = o
            if hg <= umb && N3 > mejorN3
                mejorN3 = N3; mejorH = hg; mejorA = copy(A)
            end
        else
            flip!(A, u, v); actualizar!(Wt, A, m, u, v, θ)
        end
        if t % 2000 == 0
            (_, chk) = tabla(A, m, nw, θ)
            @printf("   paso %6d T=%5.2f N3=%7d (chk %7d %s) hom_g=%3d  mejor_en_clase=%7d\n",
                    t, T, N3, chk, chk == N3 ? "OK" : "DIFIERE", hg, mejorN3)
            flush(stdout); chk != N3 && (N3 = chk)
        end
    end
    (mejorN3, mejorH, mejorA)
end

function main()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 96
    pasos = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 8000
    piso = length(ARGS) >= 3 ? parse(Int, ARGS[3]) : 0
    etq = length(ARGS) >= 4 ? ARGS[4] : "piso$piso"
    println("ADVERSARIO j=3 BAJANDO EL HOM  m=$m pasos=$pasos piso=$piso  [$etq]")
    piso == 0 && println("  (O-1) PODER: con piso=0 debe bajar hom_greedy hasta ~2log2m = $(round(2*log2(m),digits=1))")
    (mN3, mH, A) = correr(m, pasos, piso, 82)
    ruta = "advb_j3_m$(m)_$(etq).txt"
    escribir(A, m, ruta)
    @printf("\nMEJOR: N3=%d con hom_greedy=%d   (m^2/6=%d  11m=%d)\n", mN3, mH, m*m÷6, 11m)
    println("escrito $ruta -> certificar: python3 certificar_hom.py 300 $ruta")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
