# Frente C2 -- curva exacta h_D(H_r(G)) para TODO D, literal (todos los subconjuntos),
# contra las cotas del informe:
#   UB(D)  = min(4N, max(2D+2n, N+D+n, 2N))                 (para todo G)
#   UBnu(D)= min(4N, max(2D+2nu, N+D+nu, 2N)), nu = dg(G)+dg(Gc)+1 <= n   (afinada)
#   EX(D)  = max(2N, 2D+2n)   para 0 <= D <= s-1, G vacio o completo (formula exacta)
# Controles negativos: UB-1; formula EX aplicada a G no regular; objeto alterado (C4, sin B-C).
#
# uso: julia -t 4 c2_curva_hr.jl n r [modo]     modo = todos | iso
include(joinpath(@__DIR__, "c2_common.jl"))

function analizar(G::Vector{UInt64}, n::Int, r::Int)
    N = r * n; M = 4N
    adj = build_H(G, n, r)
    s = spread_total(adj, M)
    dG = [count_ones(G[i]) for i in 1:n]
    sG = maximum(dG) - minimum(dG)
    nu = dgmax(G, n) + dgmax(complemento(G, n), n) + 1
    h = acumular(curva_exacta(adj, M))
    viol_s = (s != 2N - n + sG) ? 1 : 0
    viol_UB = 0; viol_UBnu = 0; att_UB = 0; ctrl_UBm1 = 0; ex_ok = 0; ex_bad = 0; npairs = 0
    for D in 0:s-1
        npairs += 1
        hD = h[D+1]
        UB = min(4N, max(2D + 2n, N + D + n, 2N))
        UBnu = min(4N, max(2D + 2nu, N + D + nu, 2N))
        EX = max(2N, 2D + 2n)
        if hD > UB; viol_UB += 1; end
        if hD > UBnu; viol_UBnu += 1; end
        if hD == UB; att_UB += 1; end
        if hD > UB - 1; ctrl_UBm1 += 1; end
        if hD == EX; ex_ok += 1; else; ex_bad += 1; end
    end
    A, DA = exponente_A(h, M, s)
    return (s = s, sG = sG, nu = nu, h = h, viol_s = viol_s, viol_UB = viol_UB, viol_UBnu = viol_UBnu,
            att_UB = att_UB, ctrl_UBm1 = ctrl_UBm1, ex_ok = ex_ok, ex_bad = ex_bad,
            npairs = npairs, A = A, DA = DA)
end

function control_objeto(G::Vector{UInt64}, n::Int, r::Int, variante::Symbol)
    N = r * n; M = 4N
    adj = build_H(G, n, r; variante = variante)
    s = spread_total(adj, M)
    h = acumular(curva_exacta(adj, M))
    viol = 0
    for D in 0:s-1
        UB = min(4N, max(2D + 2n, N + D + n, 2N))
        if h[D+1] > UB; viol += 1; end
    end
    return viol, s
end

function main()
    n = parse(Int, ARGS[1]); r = parse(Int, ARGS[2])
    modo = length(ARGS) >= 3 ? ARGS[3] : "todos"
    npairs = div(n * (n - 1), 2)
    codes = modo == "iso" ? clases_iso(n) : collect(0:(1<<npairs)-1)
    N = r * n
    println("== (n,r)=($n,$r)  |H|=$(4N)  grafos=$(length(codes)) modo=$modo  hilos=$(Threads.nthreads())")
    flush(stdout)
    res = Vector{Any}(undef, length(codes))
    Threads.@threads for i in 1:length(codes)
        res[i] = analizar(grafo_de_codigo(codes[i], n), n, r)
    end
    tot(f) = sum(getfield(x, f) for x in res)
    println("pares (G,D): ", tot(:npairs))
    println("violaciones spr(H)=2N-n+s_G: ", tot(:viol_s))
    println("violaciones UB: ", tot(:viol_UB), "   violaciones UBnu: ", tot(:viol_UBnu))
    println("pares con h_D == UB: ", tot(:att_UB), "   [control] pares con h_D > UB-1: ", tot(:ctrl_UBm1))
    # formula exacta en vacio / completo; control: en los no regulares debe fallar
    code_vacio = 0; code_compl = (1 << npairs) - 1
    for (nombre, c) in (("vacio", code_vacio), ("completo", code_compl))
        i = findfirst(==(c), codes)
        x = res[i]
        println("G $nombre: formula EX exacta en $(x.ex_ok)/$(x.npairs) valores de D;  s=$(x.s)  A(H)=$(round(x.A, digits=4)) en D=$(x.DA)")
        println("   h_D, D=0..s-1: ", x.h[1:x.s])
    end
    nreg = 0; nreg_ex = 0; nirr = 0; nirr_falla = 0
    for x in res
        if x.sG == 0
            nreg += 1; if x.ex_bad == 0; nreg_ex += 1; end
        else
            nirr += 1; if x.ex_bad > 0; nirr_falla += 1; end
        end
    end
    println("G regulares: $nreg, con EX exacta en todo D: $nreg_ex.   [control] G no regulares: $nirr, EX falla en $nirr_falla")
    As = [x.A for x in res]
    println("A(H) sobre G: min=$(round(minimum(As), digits=4)) max=$(round(maximum(As), digits=4))")
    # controles de objeto alterado sobre el grafo vacio y uno intermedio
    for c in unique((code_vacio, codes[cld(length(codes), 2)]))
        for var in (:c4, :sinBC)
            v, s = control_objeto(grafo_de_codigo(c, n), n, r, var)
            println("[control objeto] G=code $c variante $var: spread=$s, violaciones de UB = $v")
        end
    end
    flush(stdout)
end

main()
