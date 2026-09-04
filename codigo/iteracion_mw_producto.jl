# iteracion_mw_producto.jl — el modelo producto (p = 1/2) del Lema Agregado ITERADO, exacto por DP.
#
# Objeto: cores F de tamano k con anclas a, b externas. Rebanada fija (q, pa, pb):
#   alpha = deg_a(F) = q - pa,  beta = deg_b(F) = q - pb,
#   D_u := deg_F(u) + A_au + A_bu  in {q, q+1}  para todo u in F,
#   #low := #{u : D_u = q} = q + 1 - pa - pb.                  (compat_slice literal de gate_lema_agregado_g2.py)
# Modelo producto: todos los bits (aristas internas, bits a a y a b) iid Bernoulli(1/2).
#
# Nivel l = |T|, T subconjunto de F construido secuencialmente. Estado de T:
#   deficit_u := q + 1 - base_u  (base_u = deg_T(u) + A_au + A_bu)  in [0, k-l+1]   (si no, T no completa)
#   da := alpha - |N(a) cap T| in [0, k-l],   db idem.
#   estado = (c[0..k-l+1] = conteo de vertices por deficit, da, db).
# Forward:  P_l(s)  = prob. de que un l-conjunto del modelo producto tenga estado s.
# Backward: M_l(s)  = prob. de que k-l vertices frescos completen s a un core compatible  (masa descendiente),
#           M2_l(s) = sum_{s'} K(s,s') M_{l+1}(s')^2  (segundo momento del paso siguiente).
# Cantidades del Lema Agregado iterado (por nivel):
#   A_l     = P(T tipo-admisible) = sum_{s : M_l(s) > 0} P_l(s)
#   <M>_l   = E[M_l | admisible],  <M2>_l = E[M2_l | admisible],  R_l = <M2>_l / <M>_l^2
#   x_l     = (l + 2 + log2 R_l) / 2   (bits: el error relativo del paso l -> l+1 es m^{x_l c - 1/2 + eta})
# En el tope l = k-1: <M>_{k-1} = <mu(Pi_T)> (la masa admisible media de G2), theta = fraccion libre (deficit 1).
#
# Uso:  julia iteracion_mw_producto.jl k [q pa pb] [--noab] [--validar]
#   sin (q,pa,pb): barre q in {qc-1, qc, qc+1} x (pa,pb) y resume.
#   --noab: modelo reducido sin anclas a, b (D_u = deg_F(u); #low = q+1).
#   --validar: k = 5 exhaustivo (2^20 configuraciones) contra el DP, tolerancia 0 en racionales (enteros).

using Printf
const ARBOL = Ref(false)
const PROF = Ref(99)
const SINFAM = Ref(false)

struct Modelo
    k::Int
    q::Int
    pa::Int
    pb::Int
    ab::Bool
end

# ---------------------------------------------------------------------------------------------
# codificacion del estado
# ---------------------------------------------------------------------------------------------
@inline function clave(c::Vector{Int}, da::Int, db::Int, B::Int)
    key = Int128(0)
    for x in c
        key = key * B + x
    end
    key = key * B + da
    key = key * B + db
    return key
end

function decodificar(key::Int128, L::Int, B::Int)
    db = Int(key % B); key ÷= B
    da = Int(key % B); key ÷= B
    c = zeros(Int, L)
    for i in L:-1:1
        c[i] = Int(key % B); key ÷= B
    end
    return c, da, db
end

# ---------------------------------------------------------------------------------------------
# kernel de transicion l -> l+1: enumera los vectores j (cuantos de cada deficit reciben arista a y)
# y los bits a,b de y. Llama f(key_nuevo, prob) por cada estado destino (posiblemente repetido).
# ---------------------------------------------------------------------------------------------
function transiciones(M::Modelo, l::Int, c::Vector{Int}, da::Int, db::Int, f::Function)
    k, q = M.k, M.q
    L = k - l + 2                  # deficits 0..k-l+1 en el nivel l
    Lp = k - l + 1                 # deficits 0..k-l   en el nivel l+1
    B = k + 3
    cp = zeros(Int, Lp)
    # j[d] in 0..c[d]; forzados: j[0] = 0 (deficit 0 no puede bajar), j[L-1] = c[L-1] (deficit k-l+1 debe bajar)
    nbits_edges = l
    base_w = 1.0 / 2.0^nbits_edges
    j = zeros(Int, L)
    function rec(d::Int, w::Float64, ones::Int)
        if d == L
            # cp: deficit d' con j[d'] bajando a d'-1
            fill!(cp, 0)
            for dd in 0:L-1
                stay = c[dd+1] - j[dd+1]
                if stay > 0
                    dd <= Lp - 1 || return          # deficit dd fuera de la ventana nueva
                    cp[dd+1] += stay
                end
                if j[dd+1] > 0
                    dd - 1 >= 0 || return
                    cp[dd] += j[dd+1]
                end
            end
            if M.ab
                for ba in 0:1, bb in 0:1
                    dap = da - ba; dbp = db - bb
                    (dap >= 0 && dbp >= 0 && dap <= k - l - 1 && dbp <= k - l - 1) || continue
                    dy = q + 1 - (ones + ba + bb)
                    (0 <= dy <= k - l) || continue
                    cp[dy+1] += 1
                    f(clave(cp, dap, dbp, B), w * base_w * 0.25)
                    cp[dy+1] -= 1
                end
            else
                dy = q + 1 - ones
                (0 <= dy <= k - l) || return
                cp[dy+1] += 1
                f(clave(cp, 0, 0, B), w * base_w)
                cp[dy+1] -= 1
            end
            return
        end
        cd = c[d+1]
        if d == 0
            j[1] = 0
            rec(1, w, ones)
        elseif d == L - 1
            j[L] = cd
            rec(L, w, ones + cd)
        else
            for jj in 0:cd
                j[d+1] = jj
                rec(d + 1, w * binomial(cd, jj), ones + jj)
            end
        end
    end
    rec(0, 1.0, 0)
end

# ---------------------------------------------------------------------------------------------
# forward + backward
# ---------------------------------------------------------------------------------------------
function correr(M::Modelo; verbose::Bool=true)
    k = M.k; B = k + 3
    alpha = M.q - M.pa; beta = M.q - M.pb
    if M.ab
        (0 <= alpha <= k && 0 <= beta <= k) || return nothing
    end
    nlow = M.q + 1 - (M.ab ? M.pa + M.pb : 0)
    (0 <= nlow <= k) || return nothing
    # forward
    P = Vector{Dict{Int128,Float64}}(undef, k + 1)
    c0 = zeros(Int, k + 2)
    P[1] = Dict(clave(c0, M.ab ? alpha : 0, M.ab ? beta : 0, B) => 1.0)
    for l in 0:k-1
        L = k - l + 2
        nxt = Dict{Int128,Float64}()
        for (key, p) in P[l+1]
            c, da, db = decodificar(key, L, B)
            transiciones(M, l, c, da, db, (kn, w) -> (nxt[kn] = get(nxt, kn, 0.0) + p * w))
        end
        P[l+2] = nxt
    end
    # backward: familia de pesos M^{(j)}_l = prob. de seguir tipo-admisible j niveles mas arriba
    #   M^{(0)}_l(s) = 1[M_l(s) > 0],  M^{(j)}_l = K M^{(j-1)}_{l+1},  M2^{(j)}_l = K (M^{(j)}_{l+1})^2
    #   (M^{(k-l)}_l = M_l, la masa descendiente completa)
    Mv = Vector{Dict{Int128,Float64}}(undef, k + 1)
    Mv[k+1] = Dict{Int128,Float64}()
    for (key, p) in P[k+1]
        c, da, db = decodificar(key, 2, B)
        ok = (da == 0 && db == 0 && c[2] == nlow)
        Mv[k+1][key] = ok ? 1.0 : 0.0
    end
    for l in k-1:-1:0
        L = k - l + 2
        Mv[l+1] = Dict{Int128,Float64}()
        for (key, p) in P[l+1]
            c, da, db = decodificar(key, L, B)
            s1 = 0.0
            transiciones(M, l, c, da, db, (kn, w) -> (s1 += w * get(Mv[l+2], kn, 0.0)))
            Mv[l+1][key] = s1
        end
    end
    # Mj[j+1][l+1] :: Dict  (j = 0..k-l);  M2j[j+1][l+1] = K (Mj[j+1][l+2])^2
    Mj = [Vector{Dict{Int128,Float64}}(undef, k + 1) for _ in 0:k]
    M2j = [Vector{Dict{Int128,Float64}}(undef, k + 1) for _ in 0:k]
    for l in 0:k
        Mj[1][l+1] = Dict(key => (Mv[l+1][key] > 0 ? 1.0 : 0.0) for (key, p) in P[l+1])
    end
    for j in 1:k, l in 0:k-j
        (SINFAM[] && j != k - l && j != 1) && continue
        L = k - l + 2
        Mj[j+1][l+1] = Dict{Int128,Float64}()
        for (key, p) in P[l+1]
            Mv[l+1][key] > 0 || (Mj[j+1][l+1][key] = 0.0; continue)
            c, da, db = decodificar(key, L, B)
            s1 = 0.0
            transiciones(M, l, c, da, db, (kn, w) -> (s1 += w * get(Mj[j][l+2], kn, 0.0)))
            Mj[j+1][l+1][key] = s1
        end
    end
    for j in 0:k-1, l in 0:k-1-j
        (SINFAM[] && j != k - 1 - l) && continue
        L = k - l + 2
        M2j[j+1][l+1] = Dict{Int128,Float64}()
        for (key, p) in P[l+1]
            Mv[l+1][key] > 0 || (M2j[j+1][l+1][key] = 0.0; continue)
            c, da, db = decodificar(key, L, B)
            s2 = 0.0
            transiciones(M, l, c, da, db, function (kn, w)
                mv = get(Mj[j+1][l+2], kn, 0.0)
                s2 += w * mv * mv
            end)
            M2j[j+1][l+1][key] = s2
        end
    end
    # resumen por nivel: para cada l y cada j in 0..k-1-l, R^{(j)}_l = <M2^{(j)}>_l / <M^{(j+1)}>_l^2
    res = []
    for l in 0:k-1
        A = 0.0; nst = 0; nadm = 0; sfree = 0.0
        L = k - l + 2
        for (key, p) in P[l+1]
            nst += 1
            Mv[l+1][key] > 0 || continue
            nadm += 1; A += p
            if l == k - 1
                c, _, _ = decodificar(key, L, B)
                sfree += p * c[2] / max(l, 1)
            end
        end
        Rj = Float64[]; xj = Float64[]
        for j in 0:k-1-l
            if SINFAM[] && j != k - 1 - l
                push!(Rj, NaN); push!(xj, -Inf); continue
            end
            sM = 0.0; sM2 = 0.0
            for (key, p) in P[l+1]
                Mv[l+1][key] > 0 || continue
                sM += p * Mj[j+2][l+1][key]; sM2 += p * M2j[j+1][l+1][key]
            end
            R = (sM2 / A) / (sM / A)^2
            push!(Rj, R); push!(xj, (l + 2 + log2(R)) / 2)
        end
        jfull = k - 1 - l
        meanM = sum((p * Mv[l+1][key] for (key, p) in P[l+1] if Mv[l+1][key] > 0); init=0.0) / A
        meanM2 = sum((p * M2j[jfull+1][l+1][key] for (key, p) in P[l+1] if Mv[l+1][key] > 0); init=0.0) / A
        jmax = argmax(xj) - 1
        # cota trivial b_w <= ||w||_inf a_w  =>  error rel <= sqrt(e * ||w||_inf / <a_w>).
        # Se evalua sobre TODA la familia de cadenas puro-a: w = M^{(j)}_{l+1} (masa a j pasos,
        # = la cadena que arranca en 1_{T*_{l+1+j}}), j = 0..k-1-l. j = k-1-l es la masa completa.
        xsup = -Inf; jsup = -1; xsupD = -Inf; jD = -1; nuD = NaN
        for j in 0:k-1-l
            (SINFAM[] && j != k - 1 - l && j != 0) && continue
            mx = 0.0
            for (key, p) in P[l+2]
                v = get(Mj[j+1][l+2], key, 0.0)
                v > mx && (mx = v)
            end
            mx > 0 || continue
            # <a_w>_l con a_w = M^{(j+1)}_l
            sA = 0.0
            for (key, p) in P[l+1]
                Mv[l+1][key] > 0 || continue
                sA += p * Mj[j+2][l+1][key]
            end
            sA > 0 || continue
            xx = (l + 2 + log2(mx / (sA / A))) / 2
            # Lema D: R_w <= 2 / nu_l({w >= ||w||inf/2}).  nu_l(S) = sum_{T adm} P_l(T) sum_{pi in Pi*_T, (T,pi) in S} mubar
            # Se calcula la masa nu del conjunto de nivel {M^{(j)}_{l+1} >= mx/2}.
            numass = 0.0
            for (key, p) in P[l+1]
                Mv[l+1][key] > 0 || continue
                c2, da2, db2 = decodificar(key, L, B)
                transiciones(M, l, c2, da2, db2, function (kn, ww)
                    get(Mj[j+1][l+2], kn, 0.0) >= mx / 2 && (numass += p * ww)
                end)
            end
            numass /= A
            if j == 0 || xx > xsupD
                xsupD = (l + 2 + log2(2.0 / max(numass, 1e-300))) / 2
                jD = j
                nuD = numass
            end
            if xx > xsup
                xsup = xx; jsup = j
            end
        end
        push!(res, (l=l, nst=nst, nadm=nadm, A=A, meanM=meanM, meanM2=meanM2, R=Rj[end], x=xj[end],
                    xmaxj=maximum(xj), jmax=jmax, x0=xj[1], xsup=xsup, jsup=jsup, xsupD=xsupD, nuD=nuD,
                    theta=(l == k - 1 ? sfree / A : NaN)))
    end
    Pcompat = Mv[1][first(keys(P[1]))]
    return (res=res, Pcompat=Pcompat, P=P, nlow=nlow)
end


# ---------------------------------------------------------------------------------------------
# LA TORRE DE MOMENTOS: v_0 = 1[compat] en el nivel k; en el nivel l = k-1-d,
#   a_d(s) = sum_s' K v_d(s'),  b_d(s) = sum_s' K v_d(s')^2,   R^torre_d = <b_d>_l / <a_d>_l^2,
#   v_{d+1} := b_d / max b_d  (la normalizacion no cambia R: es invariante de escala).
# La CS del paso l -> l+1 con peso v_d tiene error relativo sqrt(e_{l+2} R^torre_d); cierra sii
#   x_d := (l + 2 + log2 R_d)/2  <  (1/2 - eta) log2 m,  o sea  x_d/k < 1/(2c).
# d = 0 y d = 1 coinciden con R_l del peso completo; d >= 2 son cuartos momentos y mas.
# ---------------------------------------------------------------------------------------------
function torre(M::Modelo, P, nlow::Int)
    k = M.k; B = k + 3
    v = Dict{Int128,Float64}()
    for (key, p) in P[k+1]
        c, da, db = decodificar(key, 2, B)
        v[key] = (da == 0 && db == 0 && c[2] == nlow) ? 1.0 : 0.0
    end
    out = []
    for l in k-1:-1:0
        L = k - l + 2
        a = Dict{Int128,Float64}(); b = Dict{Int128,Float64}()
        for (key, p) in P[l+1]
            c, da, db = decodificar(key, L, B)
            s1 = 0.0; s2 = 0.0
            transiciones(M, l, c, da, db, function (kn, w)
                vv = get(v, kn, 0.0)
                s1 += w * vv; s2 += w * vv * vv
            end)
            a[key] = s1; b[key] = s2
        end
        A = 0.0; sa = 0.0; sb = 0.0
        for (key, p) in P[l+1]
            a[key] > 0 || continue
            A += p; sa += p * a[key]; sb += p * b[key]
        end
        R = (sb / A) / (sa / A)^2
        x = (l + 2 + log2(R)) / 2
        push!(out, (l=l, d=k - 1 - l, R=R, x=x))
        mb = maximum(values(b))
        v = Dict(key => b[key] / mb for key in keys(b))
    end
    return out
end

# ---------------------------------------------------------------------------------------------
# EL ARBOL BINARIO DE PESOS: desde w en el nivel l+1, a_w(s) = sum K w, b_w(s) = sum K w^2 en el nivel l.
# R_w = <b_w>_l / <a_w>_l^2 ; x_w = (l + 2 + log2 R_w)/2. Recurre sobre a_w y b_w (normalizados a max 1)
# hasta el nivel lmin. Devuelve por nivel el maximo de x_w y el camino (a/b) que lo alcanza; ademas
# el x del camino puro 'a' (la cadena de primer momento = M_l, el que entra en la paridad).
# ---------------------------------------------------------------------------------------------
function arbol(M::Modelo, P, nlow::Int; lmin::Int=0, maxnodes::Int=1 << 14)
    k = M.k; B = k + 3
    v0 = Dict{Int128,Float64}()
    for (key, p) in P[k+1]
        c, da, db = decodificar(key, 2, B)
        v0[key] = (da == 0 && db == 0 && c[2] == nlow) ? 1.0 : 0.0
    end
    best = Dict{Int,Tuple{Float64,String}}()      # l -> (xmax, camino)
    puro_a = Dict{Int,Float64}()
    nodos = Ref(0)
    function rec(w::Dict{Int128,Float64}, lsup::Int, camino::String)
        l = lsup - 1
        l >= lmin || return
        nodos[] += 1
        nodos[] <= maxnodes || return
        L = k - l + 2
        a = Dict{Int128,Float64}(); b = Dict{Int128,Float64}()
        A = 0.0; sa = 0.0; sb = 0.0
        for (key, p) in P[l+1]
            c, da, db = decodificar(key, L, B)
            s1 = 0.0; s2 = 0.0
            transiciones(M, l, c, da, db, function (kn, ww)
                vv = get(w, kn, 0.0)
                s1 += ww * vv; s2 += ww * vv * vv
            end)
            a[key] = s1; b[key] = s2
            if s1 > 0
                A += p; sa += p * s1; sb += p * s2
            end
        end
        sa > 0 || return
        R = (sb / A) / (sa / A)^2
        x = (l + 2 + log2(R)) / 2
        if !haskey(best, l) || x > best[l][1]
            best[l] = (x, camino)
        end
        if all(ch == 'a' for ch in camino)
            puro_a[l] = x
        end
        ma = maximum(values(a)); mb = maximum(values(b))
        an = Dict(kk => vv / ma for (kk, vv) in a)
        bn = Dict(kk => vv / mb for (kk, vv) in b)
        rec(an, l, camino * "a")
        rec(bn, l, camino * "b")
    end
    rec(v0, k, "")
    return best, puro_a, nodos[]
end

function imprimir(M::Modelo, out)
    k = M.k
    @printf("\n=== k=%d  rebanada (q,pa,pb)=(%d,%d,%d)  ab=%s   P(compat) = %.4e  (log2/k = %.4f)\n",
        k, M.q, M.pa, M.pb, M.ab, out.Pcompat, log2(out.Pcompat) / k)
    @printf("  %3s %8s %8s %10s %12s %12s %10s %8s %8s %8s %4s %8s %4s
", "l", "estados", "adm", "A_l", "<M>_l", "<M2>_l", "log2R_l", "x_l", "x_l(j0)", "maxj", "jmax", "x_sup", "jsup")
    xmax = -Inf; lmax = -1
    for r in out.res
        @printf("  %3d %8d %8d %10.3e %12.4e %12.4e %10.3f %8.3f %8.3f %8.3f %4d %8.3f %4d
", r.l, r.nst, r.nadm, r.A, r.meanM, r.meanM2, log2(r.R), r.x, r.x0, r.xmaxj, r.jmax, r.xsup, r.jsup)
        if r.xmaxj > xmax
            xmax = r.xmaxj; lmax = r.l
        end
    end
    top = out.res[end]
    @printf("  tope l=k-1: <mu> = %.4e  log2<mu>/k = %.4f  log2<mu>/(k-1) = %.4f  theta(libres) = %.4f  log2(1+theta)-1 = %.4f\n",
        top.meanM, log2(top.meanM) / k, log2(top.meanM) / (k - 1), top.theta, log2(1 + top.theta) - 1)
    @printf("  peor nivel: l=%d con x_l = %.4f bits/k => error m^{x c - 1/2}: c=0.52 -> %.4f ; cierra sii c < %.4f\n",
        lmax, xmax / k, xmax / k * 0.52 - 0.5, 0.5 / (xmax / k))
    # suma de errores sobre niveles (en unidades del tope): sum_l 2^{(x_l - x_top)}
    xt = top.x
    stot = sum(2.0^(r.xmaxj - xt) for r in out.res)
    tw = torre(M, out.P, out.nlow)
    println("  TORRE de momentos (v_{d+1} = K v_d^2):  l  d  log2R_d  x_d/k   [cierra sii x_d/k < 1/(2c) = 0.962 (c=0.52)]")
    xtmax = -Inf; dmax = -1
    for t in tw
        @printf("     %3d %3d %9.3f %8.4f%s
", t.l, t.d, log2(t.R), t.x / k, t.x / k > 0.962 ? "  <-- NO CIERRA" : "")
        if t.x > xtmax
            xtmax = t.x; dmax = t.d
        end
    end
    @printf("  torre: peor d=%d con x/k = %.4f => cierre c < %.4f
", dmax, xtmax / k, 0.5 / (xtmax / k))
    xs = maximum(r.xsup for r in out.res)
    ls = out.res[argmax([r.xsup for r in out.res])].l
    xd = maximum(r.xsupD for r in out.res)
    @printf("  LEMA D (R_w <= 2/nu{w >= max/2}): peor x_D/k = %.4f => cierre c < %.4f ; en el tope nu = %.4e (vs <mu> = %.4e)
",
        xd / k, 0.5 / (xd / k), out.res[end].nuD, out.res[end].meanM)
    @printf("  COTA SUP (b_w <= ||w||inf a_w, colapsa el arbol a la cadena): peor l=%d (j=%d) x_sup/k = %.4f => cierre c < %.4f ; suma/peor = %.3f
",
        ls, out.res[argmax([r.xsup for r in out.res])].jsup, xs / k, 0.5 / (xs / k), sum(2.0^(r.xsup - xs) for r in out.res))
    if ARBOL[]
        t0 = time()
        best, pa, nn = arbol(M, out.P, out.nlow; lmin=max(0, k - PROF[]))
        println("  ARBOL binario de pesos (a = primer momento, b = segundo), $nn nodos, profundidad $(PROF[]):  l  x_max/k  camino   x_puro_a/k")
        xa = -Inf
        for l in sort(collect(keys(best)); rev=true)
            @printf("     %3d %8.4f  %-14s %8.4f
", l, best[l][1] / k, best[l][2], get(pa, l, NaN) / k)
            xa = max(xa, best[l][1])
        end
        @printf("  arbol: max x/k = %.4f => cierre c < %.4f   [%.0f s]
", xa / k, 0.5 / (xa / k), time() - t0)
    end
    @printf("  suma sobre niveles / tope = %.3f  (dominancia del tope)\n", stot)
    return (xmax=xmax, lmax=lmax, top=top, stot=stot)
end

# ---------------------------------------------------------------------------------------------
# validacion exhaustiva k=5 (con anclas): 2^(10+5+5) configuraciones
# ---------------------------------------------------------------------------------------------
function compat_slice(alpha::Int, beta::Int, D::Vector{Int})
    delta = alpha - beta
    (delta > 1 || delta < -1) && return nothing
    cand = delta == 1 ? [(0, 1)] : delta == -1 ? [(1, 0)] : [(0, 0), (1, 1)]
    for (pa, pb) in cand
        q = alpha + pa
        s = 0; ok = true
        for d in D
            ti = q + 1 - d
            if ti != 0 && ti != 1
                ok = false; break
            end
            s += ti
        end
        if ok && s + pa + pb == q + 1
            return (q, pa, pb)
        end
    end
    return nothing
end

function validar(k::Int)
    pares = [(u, v) for u in 1:k for v in u+1:k]
    ne = length(pares)
    conteo = Dict{Tuple{Int,Int,Int},Int}()
    total = 1 << (ne + 2k)
    # ademas: masa media del tope por rebanada, exhaustiva sobre T = F menos el ultimo vertice
    for code in 0:total-1
        deg = zeros(Int, k)
        for (bit, (u, v)) in enumerate(pares)
            if (code >> (bit - 1)) & 1 == 1
                deg[u] += 1; deg[v] += 1
            end
        end
        abits = (code >> ne) & ((1 << k) - 1)
        bbits = (code >> (ne + k)) & ((1 << k) - 1)
        alpha = count_ones(abits); beta = count_ones(bbits)
        D = [deg[u] + ((abits >> (u - 1)) & 1) + ((bbits >> (u - 1)) & 1) for u in 1:k]
        sl = compat_slice(alpha, beta, D)
        sl === nothing && continue
        conteo[sl] = get(conteo, sl, 0) + 1
    end
    println("VALIDACION k=$k: conteo exhaustivo de cores compatibles por rebanada vs DP (P(compat) * 2^$(ne+2k))")
    fallas = 0
    for (sl, n) in sort(collect(conteo))
        M = Modelo(k, sl[1], sl[2], sl[3], true)
        out = correr(M; verbose=false)
        dp = out.Pcompat * total
        ok = abs(dp - n) < 1e-6 * max(1, n)
        fallas += ok ? 0 : 1
        @printf("  rebanada %s : exhaustivo %8d   DP %14.6f   %s\n", string(sl), n, dp, ok ? "OK" : "FALLA")
    end
    # rebanadas que el DP dice posibles y el exhaustivo no encontro
    println("  fallas: $fallas")
    return fallas
end

function main()
    args = copy(ARGS)
    noab = "--noab" in args; filter!(a -> a != "--noab", args)
    ARBOL[] = "--arbol" in args; filter!(a -> a != "--arbol", args)
    SINFAM[] = "--sinfamilia" in args; filter!(a -> a != "--sinfamilia", args)
    for a in args
        if startswith(a, "--prof=")
            PROF[] = parse(Int, a[8:end])
        end
    end
    filter!(a -> !startswith(a, "--prof="), args)
    val = "--validar" in args; filter!(a -> a != "--validar", args)
    if val
        validar(parse(Int, args[1]))
        return
    end
    k = parse(Int, args[1])
    if length(args) >= 4
        M = Modelo(k, parse(Int, args[2]), parse(Int, args[3]), parse(Int, args[4]), !noab)
        out = correr(M)
        out === nothing && (println("rebanada imposible"); return)
        imprimir(M, out)
        return
    end
    # barrido: q central
    qc = noab ? (k - 1) ÷ 2 : (k + 1) ÷ 2
    pares_ab = noab ? [(0, 0)] : [(0, 0), (1, 1), (0, 1), (1, 0)]
    resumen = []
    for q in qc-1:qc+1, (pa, pb) in pares_ab
        M = Modelo(k, q, pa, pb, !noab)
        t0 = time()
        out = correr(M)
        (out === nothing || out.Pcompat == 0) && continue
        r = imprimir(M, out)
        @printf("  [%.1f s]\n", time() - t0)
        push!(resumen, (q=q, pa=pa, pb=pb, Pc=out.Pcompat, mu=r.top.meanM, theta=r.top.theta, xmax=r.xmax / k, lmax=r.lmax, stot=r.stot))
    end
    println("\nRESUMEN k=$k (ab=$(!noab))")
    @printf("  %4s %3s %3s %12s %12s %10s %8s %10s %5s %8s\n", "q", "pa", "pb", "P(compat)", "<mu>_{k-1}", "log2mu/k", "theta", "xmax/k", "lmax", "sum/top")
    for r in resumen
        @printf("  %4d %3d %3d %12.4e %12.4e %10.4f %8.4f %10.4f %5d %8.3f\n", r.q, r.pa, r.pb, r.Pc, r.mu, log2(r.mu) / k, r.theta, r.xmax, r.lmax, r.stot)
    end
    # promedio ponderado por P(compat) del exponente de masa
    W = sum(r.Pc for r in resumen)
    mu_pond = sum(r.Pc * r.mu for r in resumen) / W
    @printf("  <mu> ponderada por P(compat): %.4e  log2/k = %.4f ; cierre c < %.4f (peor rebanada)\n",
        mu_pond, log2(mu_pond) / k, minimum(0.5 / r.xmax for r in resumen))
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
