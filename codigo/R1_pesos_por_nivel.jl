# LOS PESOS POR NIVEL, derivados del setup de Fourier y medidos.
#
# LA DERIVACION. En el punto estructurado theta = 1/2 * 1_W (mitad en W, 0 afuera) la fase es
#     sum_{i<j}(th_i+th_j) A_{v_i v_j} = sum_i th_i deg_S(v_i) = (1/2) sum_{i in W} deg_S(v_i)
# y sum_{i in W} deg_S(v_i) = 2 e(S[W]) + e(W, S\W), asi que el signo es (-1)^{e(W, S\W)}.
# Y e(W,S\W) = sum_{u in S\W} |N(u) cap W| = <x_T, 1_{S\W}> mod 2, con x_T = XOR_{i in T} r_i
# y T el conjunto de VERTICES que caen en las posiciones W. Promediando sobre S:
#
#     |Phi(1/2 * 1_W)| / Phi(0)  =  | E_{T, |T|=w} [ K_y( wt(x_T) ) ] |     (Krawtchouk normaliz.)
#
# ⟹ EL PESO POR NIVEL ES 1/C(m,w): es un PROMEDIO sobre T, no una suma. Y con el conteo
# medido (count(w) ~ 64 m^{w-2}/w!, R1_j4_refuta), la parte de pesos bajos aporta
#     count(w)/C(m,w) = [64 m^{w-2}/w!] / [m^w/w!] = 64/m^2      CONSTANTE en w
# o sea que el crecimiento m^{w-2} del conteo se cancela EXACTO contra la normalizacion.
#
# ─────────────────────────────────────────────────────────────────────────────────
# CRITERIOS, FIJADOS ANTES DE CORRER
#  (Q-1) VERDAD: en gnp (d grande) el promedio tiene que dar ~ el valor generico, o sea del
#        orden de 1/sqrt(C(m,y)) o menos: los pesos son ~m/2 y K_y(m/2) es diminuto.
#  (Q-2) VEREDICTO: en la construccion extremal certificada en clase, E_T[K_y(wt)] tiene que
#        ser ~64/m^2 y PLANO en w = 2,3,4. Si es plano ⟹ la jerarquia SI es uniforme en el
#        objeto correctamente normalizado, y el m^{w-2} del conteo era un artefacto de mirar
#        la suma en vez del promedio.
#        Si CRECE con w ⟹ la cancelacion no ocurre y la jerarquia empeora de verdad.
#  (Q-3) Se reporta tambien count(w)/C(m,w) aparte, para separar "cuantos pesos bajos hay"
#        de "cuanto pesa cada uno".
# ─────────────────────────────────────────────────────────────────────────────────

using Printf

function leer(path)
    ls = filter(!isempty, strip.(readlines(path)))
    m = parse(Int, ls[1]); nw = cld(m, 64)
    A = zeros(UInt64, nw, m)
    for i in 1:m, j in 1:m
        ls[1+i][j] == '1' && (A[(j-1)÷64+1, i] |= UInt64(1) << ((j-1) % 64))
    end
    (A, m, nw)
end

"""Krawtchouk normalizado K_y(w;m)/C(m,y) = E_{|S|=y}[(-1)^{|S cap supp|}], en BigFloat."""
function Khat(m::Int, y::Int, ω::Int)
    ω == 0 && return BigFloat(1)
    s = BigFloat(0)
    for k in 0:min(ω, y)
        y - k > m - ω && continue
        s += (isodd(k) ? -1 : 1) * BigFloat(binomial(big(ω), big(k))) *
             BigFloat(binomial(big(m - ω), big(y - k)))
    end
    s / BigFloat(binomial(big(m), big(y)))
end

function main()
    archivos = isempty(ARGS) ? ["j3_m128_d9.txt"] : ARGS
    for f in archivos
        (A, m, nw) = leer(f)
        y = round(Int, 2.125 * log2(m)); θ = m ÷ y
        # cache de Khat por peso
        K = Dict{Int,BigFloat}()
        kh(ω) = get!(K, ω) do; Khat(m, y, ω) end
        @printf("\n%s   m=%d y=%d theta=%d   64/m^2 = %.3e\n", f, m, y, θ, 64/m^2)
        @printf(" %2s %12s %12s %14s %14s %14s\n",
                "w", "#T", "count(w)", "count/C(m,w)", "E_T[|Khat|]", "E_T[Khat] (con signo)")
        for w in 2:4
            tot = 0; cnt = 0
            sabs = BigFloat(0); ssig = BigFloat(0)
            if w == 2
                for a in 1:m-1, b in (a+1):m
                    ω = 0
                    for q in 1:nw; ω += count_ones(A[q,a] ⊻ A[q,b]); end
                    tot += 1; ω <= θ && (cnt += 1)
                    v = kh(ω); sabs += abs(v); ssig += v
                end
            elseif w == 3
                for a in 1:m-2, b in (a+1):m-1, c in (b+1):m
                    ω = 0
                    for q in 1:nw; ω += count_ones(A[q,a] ⊻ A[q,b] ⊻ A[q,c]); end
                    tot += 1; ω <= θ && (cnt += 1)
                    v = kh(ω); sabs += abs(v); ssig += v
                end
            else
                for a in 1:m-3, b in (a+1):m-2, c in (b+1):m-1
                    xab = ntuple(q -> A[q,a] ⊻ A[q,b] ⊻ A[q,c], nw)
                    for d in (c+1):m
                        ω = 0
                        for q in 1:nw; ω += count_ones(xab[q] ⊻ A[q,d]); end
                        tot += 1; ω <= θ && (cnt += 1)
                        v = kh(ω); sabs += abs(v); ssig += v
                    end
                end
            end
            @printf(" %2d %12d %12d %14.3e %14.3e %14.3e\n",
                    w, tot, cnt, cnt/tot, Float64(sabs/tot), Float64(ssig/tot))
            flush(stdout)
        end
    end
    println("\n(Q-2) si E_T[|Khat|] es PLANO en w ⟹ la jerarquia es uniforme en el objeto")
    println("      correctamente normalizado, y el m^{w-2} del conteo era artefacto de la SUMA")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
