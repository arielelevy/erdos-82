# Frente A2 (gate cruzado, ola 2, factory 2026-11-11). Instrumento PROPIO, escrito desde los
# enunciados de C/INFORME.md (Teoremas U, A, B). No importa ni ejecuta codigo de C.
#
# Adversario escalar contra la cadena. Un "host" es un estado escalar
#   lm = log|H| (natural), ls = log spr+(H) >= 0, y una cota heredada de F.
# Restricciones que TODO grafo cumple y que el adversario debe respetar:
#   (Mon) F no crece por inducidos;  (Ram) F(H) >= C0*log|H|, C0 = 1/(2 ln 2);
#   (Spr) spr(H) < |H|.
# Criterio de victoria del adversario (escrito desde la PRUEBA, no desde el instrumento de C):
#   WIN-X : alcanza un host con  L*lm < Fcap  (puede declarar F(H) = Fcap > L log|H| sin violar
#           F(H) <= F(G)/lam0^d <= K log n / lam0^d): la salida de clase no contradice nada.
#   WIN-N : alcanza un host con lm < wN (bajo el umbral max(N(L), m_L)): ni la hipotesis ni Q dicen nada.
#   Pierde en un terminal (spread <= 1) con lm >= wN y dentro de clase (lo mata Q-cl).
# OJO: Fcap baja con cada descenso (Fcap = K*u/lam0^d). Un criterio "x <= K/L" que ignore eso
# NO es el de la prueba; se imprime aparte como diagnostico (winC).

const C0 = 1 / (2 * log(2))
const TOL = 1e-9

aexp(rho, theta) = 1 - log(1 / rho) / log(1 / theta)

# ---------------------------------------------------------------- JUEGO A (EST_sigma)
# Estado (t, d): t contracciones, d descensos (el orden no cambia lm, ls, Fcap; si la factibilidad
# del camino, por eso se hace alcanzabilidad sobre la grilla).
function juegoA(; K, L, rho, theta, p, lam0, sigma, u, wN)
    lr = log(1 / rho); lth = log(1 / theta); lp = log(p); lsg = log(sigma); ll = log(lam0)
    dmax = 0
    while K * u / lam0^(dmax + 1) >= 1 - TOL && dmax < 400   # F >= 1 siempre
        dmax += 1
    end
    tmax = ceil(Int, (u + dmax * lsg) / lth) + 2
    cur = falses(tmax + 3)
    cur[1] = true
    minlm = Inf; maxd = 0; winX = false; winN = false; winC = false
    maxt = 0
    for d in 0:dmax
        nxt = falses(tmax + 3)
        any(cur) || break
        Fcap = K * u / lam0^d
        for t in 0:tmax
            cur[t+1] || continue
            lm = u - t * lr - d * lp
            ls = u + d * lsg - t * lth
            minlm = min(minlm, lm); maxd = max(maxd, d); maxt = max(maxt, t)
            if lm < wN
                winN = true; continue
            end
            if L * lm < Fcap - TOL
                winX = true; continue
            end
            if lm / u <= K / L
                winC = true          # diagnostico: criterio "x <= K/L" (no detiene la cadena)
            end
            ls <= TOL && continue    # terminal T en clase y grande: pierde por Q
            if lm - lr >= 0
                cur[t+2] = true      # contraccion (Ramsey se hereda: lm baja, Fcap igual)
            end
            lm3 = lm - lp            # descenso: el resultado debe cumplir Ramsey con la cota nueva
            if d + 1 <= dmax && lm3 >= 0 && C0 * lm3 <= Fcap / lam0 + TOL && Fcap / lam0 >= 1 - TOL
                nxt[t+1] = true
            end
        end
        cur = nxt
    end
    return (minlm=minlm, maxd=maxd, maxt=maxt, winX=winX, winN=winN, winC=winC)
end

function cotasA(; K, L, rho, theta, p, lam0, sigma, wN)
    a = aexp(rho, theta); lr = log(1 / rho)
    c = log(p) + (1 - a) * log(sigma)
    D = floor(Int, log(2K / (C0 * a)) / log(lam0))
    u0 = 2 * (D + 1) * c / a
    ustar = u0
    if L * a > K
        ustar = max(ustar, L * (D * c + lr) / (L * a - K), (wN + D * c + lr) / a)
    end
    return (a=a, c=c, D=D, u0=u0, ustar=ustar)
end

function tablaA()
    println("== JUEGO A: EST_sigma, alcanzabilidad exhaustiva sobre (t,d) ==")
    nchk = 0; nviol = 0; nhyp = 0; nfail = 0; nwinfail = 0
    ejemplos = String[]
    nskip = 0
    costo(K, u, lam0, theta) = u * log(K * u + 2) / log(lam0) / log(1 / theta)
    for K in (0.8, 5.0), (rho, theta) in ((0.75, 0.5), (0.625, 0.5), (0.55, 0.5), (0.505, 0.5), (0.5, 0.2), (0.8, 0.7)),
        p in (2.0, 8.0, 1e4), lam0 in (1.05, 1.5, 2.0, 16.0), sigma in (1.0, 2.0, 1e3), wN in (log(2.0^10),),
        fL in (1.01, 1.5, 3.0, 0.99, 0.9, 0.5)
        a = aexp(rho, theta)
        L = fL * K / a
        B = cotasA(K=K, L=L, rho=rho, theta=theta, p=p, lam0=lam0, sigma=sigma, wN=wN)
        lr = log(1 / rho)
        if fL > 1
            for mult in (1.0001, 2.0, 10.0)
                u = B.ustar * mult
                if costo(K, u, lam0, theta) > 4e7
                    nskip += 1; continue
                end
                r = juegoA(K=K, L=L, rho=rho, theta=theta, p=p, lam0=lam0, sigma=sigma, u=u, wN=wN)
                nchk += 1; nhyp += 1
                cota = a * u - B.D * B.c - lr
                tb = (u + B.D * log(sigma)) / log(1 / theta) + 1
                bad = r.maxd > B.D || r.minlm < cota - 1e-7 || r.winX || r.winN || r.maxt > tb + 1e-9
                if bad
                    nviol += 1
                    println("VIOLACION A: K=$K L=$L rho=$rho theta=$theta p=$p lam0=$lam0 sigma=$sigma u=$u -> $r  D=$(B.D) cota=$cota")
                end
            end
            # bajo el umbral: buscar si el adversario gana (el umbral no es decorativo)
            if length(ejemplos) < 12
                for u in (B.u0 * 0.02, B.u0 * 0.1, B.u0 * 0.3)
                    u < 5 && continue
                    r = juegoA(K=K, L=L, rho=rho, theta=theta, p=p, lam0=lam0, sigma=sigma, u=u, wN=wN)
                    if r.maxd > B.D || r.winX
                        push!(ejemplos, "bajo umbral: K=$K L=$(round(L,digits=3)) rho=$rho theta=$theta p=$p lam0=$lam0 sigma=$sigma u=$(round(u,digits=1)) (u0=$(round(B.u0,digits=1))): descensos=$(r.maxd) > D=$(B.D)? winX=$(r.winX)")
                        break
                    end
                end
            end
        else
            # hipotesis falla (L*a < K): el adversario debe ganar por X para u grande
            for u in (1e3, 1e4, 1e5)
                if costo(K, u, lam0, theta) > 4e7
                    nskip += 1; continue
                end
                r = juegoA(K=K, L=L, rho=rho, theta=theta, p=p, lam0=lam0, sigma=sigma, u=u, wN=wN)
                nchk += 1; nfail += 1
                if r.winX
                    nwinfail += 1
                else
                    println("NO GANA con L*a<K: K=$K L=$L rho=$rho theta=$theta p=$p lam0=$lam0 sigma=$sigma u=$u fL=$fL -> $r")
                end
            end
        end
    end
    println("omitidas por costo: $nskip")
    println("corridas: $nchk ; con hipotesis (L*a>K, u>=u*): $nhyp, violaciones (descensos>D, lm<cota, #contr, WIN): $nviol")
    println("sin hipotesis (L*a<K): $nfail, adversario gana por X en $nwinfail")
    for e in ejemplos; println("  ", e); end
    # ajuste de la cota: un caso impreso
    for (K, L, rho, p, lam0, sigma) in ((2.0, 20.0, 0.625, 8.0, 2.0, 2.0), (1.0, 400.0, 0.505, 100.0, 1.5, 10.0))
        B = cotasA(K=K, L=L, rho=rho, theta=0.5, p=p, lam0=lam0, sigma=sigma, wN=log(1024.0))
        for mult in (1.0001, 10.0, 100.0)
            u = B.ustar * mult
            u > 3e5 && continue
            r = juegoA(K=K, L=L, rho=rho, theta=0.5, p=p, lam0=lam0, sigma=sigma, u=u, wN=log(1024.0))
            println("  ajuste: K=$K L=$L eps=$(2rho-1) p=$p lam0=$lam0 sigma=$sigma a=$(round(B.a,digits=5)) D=$(B.D) u=$(round(u,digits=1)): d_max=$(r.maxd) x_min=$(round(r.minlm/u,digits=6)) cota_x=$(round((B.a*u-B.D*B.c-log(1/rho))/u,digits=6)) winX=$(r.winX) winN=$(r.winN) winC=$(r.winC)")
        end
    end
end

# ---------------------------------------------------------------- JUEGO B (spread libre)
# Estado (d, T, t): d descensos, T contracciones totales, t contracciones en la fase actual.
# lm = u - T*lr - d*lp ; spread: el resultado de un descenso tiene spr < |G|, o sea ls = lm al
# empezar la fase; tras t contracciones ls = (lm + t*lr) - t*lth.
function juegoB(; K, L, rho, theta, p, lam0, u, wN, dcap=60)
    lr = log(1 / rho); lth = log(1 / theta); lp = log(p)
    Tmax = ceil(Int, u / lr) + 1
    minlm = Inf; maxd = 0; winX = false; winN = false; winC = false
    cur = falses(Tmax + 2, Tmax + 2)     # [T+1, t+1] para el d actual
    cur[1, 1] = true
    dwinX = -1
    for d in 0:dcap
        nxt = falses(Tmax + 2, Tmax + 2)
        any(cur) || break
        Fcap = K * u / lam0^d
        for T in 0:Tmax, t in 0:T
            cur[T+1, t+1] || continue
            lm = u - T * lr - d * lp
            lm < -TOL && continue
            ls = lm + t * lr - t * lth
            minlm = min(minlm, lm); maxd = max(maxd, d)
            if lm < wN
                winN = true; continue
            end
            if L * lm < Fcap - TOL
                winX = true; dwinX < 0 && (dwinX = d); continue
            end
            if lm / u <= K / L
                winC = true
            end
            ls <= TOL && continue
            if T + 1 <= Tmax && lm - lr >= 0
                cur[T+2, t+2] = true
            end
            lm3 = lm - lp
            if d < dcap && lm3 >= 0 && Fcap / lam0 >= 1 - TOL && C0 * lm3 <= Fcap / lam0 + TOL
                nxt[T+1, 1] = true
            end
        end
        cur = nxt
    end
    return (minlm=minlm, maxd=maxd, winX=winX, winN=winN, winC=winC, dwinX=dwinX)
end

# Estrategia tardia (para u grande): en cada fase contrae mientras el host siga no terminal y
# desciende desde el ultimo no terminal si Ramsey lo permite; revisa X y N en cada host.
function tardioB(; K, L, rho, theta, p, lam0, u, wN, dcap=100000)
    lr = log(1 / rho); lth = log(1 / theta); lp = log(p)
    lm = u; d = 0; minlm = u; winC = false
    while true
        Fcap = K * u / lam0^d
        ls = lm
        # numero maximo de contracciones con host no terminal: ls - t*(lth - lr)... el spread tras t es lm0 - t*lth
        lm0 = lm
        tfin = max(0, ceil(Int, lm0 / lth - 1e-12) - 1)      # ultimo t con lm0 - t*lth > 0
        # X o N en algun host de la fase (lm decrece en t: alcanza mirar el ultimo, incluido el terminal)
        lmterm = lm0 - (tfin + 1) * lr
        lmlast = lm0 - tfin * lr
        minlm = min(minlm, lmlast)
        if lmlast < wN
            return (minlm=lmlast, maxd=d, res=:winN, winC=winC)
        end
        if L * lmlast < Fcap - TOL
            return (minlm=lmlast, maxd=d, res=:winX, winC=winC)
        end
        if lmlast / u <= K / L
            winC = true
        end
        lm3 = lmlast - lp
        if d < dcap && lm3 >= 0 && Fcap / lam0 >= 1 - TOL && C0 * lm3 <= Fcap / lam0 + TOL
            lm = lm3; d += 1
            continue
        end
        # no puede descender: sigue al terminal
        minlm = min(minlm, lmterm)
        if lmterm < wN
            return (minlm=lmterm, maxd=d, res=:winN, winC=winC)
        end
        if L * lmterm < Fcap - TOL
            return (minlm=lmterm, maxd=d, res=:winX, winC=winC)
        end
        return (minlm=lmterm, maxd=d, res=:pierde, winC=winC)
    end
end

function cotasB(; K, L, rho, theta, p, lam0, wN)
    a = aexp(rho, theta); lr = log(1 / rho)
    la = lam0 * a
    la > 1 || return (a=a, la=la, DB=-1, ustar=Inf, ustarC=Inf)
    DB = floor(Int, log(2K / C0) / log(la))
    cp = log(p) / (1 - a)
    ustar = max(2cp / a^(DB + 1), (wN + cp + lr) / a^(DB + 1))
    if L * a > K      # condicion AFINADA por este gate: basta L*a > K
        for j in 0:DB
            ustar = max(ustar, L * (cp + lr) / (L * a^(j + 1) - K / lam0^j))
        end
    else
        ustar = Inf
    end
    return (a=a, la=la, DB=DB, ustar=ustar, condC=(L * a^(DB + 1) > K))
end

function tablaB()
    println("\n== JUEGO B: spread libre ==")
    println("prediccion de este gate: para u grande el adversario GANA  sii  (lam0*a <= 1)  o  (L*a <= K).")
    println("prediccion del Teorema B de C: PIERDE si lam0*a>1 y L*a^(D_B+1)>K (condicion suficiente).")
    println("-- exhaustivo (todas las estrategias) --")
    println("eps lam0 p K L | a lam0*a D_B condC(L a^(DB+1)>K) | u | d_max x_min | winX winN | winC(diag x<=K/L) | veredicto | pred_gate")
    nchk = 0; ndis = 0
    casos = [
        # (eps, lam0, p, K, L)
        (0.5, 4.0, 2.0, 1.0, 100.0), (0.5, 4.0, 2.0, 1.0, 4.0), (0.5, 4.0, 2.0, 1.0, 1.8), (0.5, 4.0, 2.0, 1.0, 1.5),
        (0.5, 2.0, 2.0, 1.0, 100.0), (0.5, 2.0, 4.0, 2.0, 5.0), (0.5, 2.0, 2.0, 2.0, 3.0),
        (0.5, 1.7, 2.0, 1.0, 100.0), (0.5, 1.5, 2.0, 1.0, 1e6),
        (0.25, 4.0, 2.0, 2.0, 1e3), (0.25, 4.0, 2.0, 2.0, 1e9), (0.25, 4.0, 2.0, 2.0, 7.0), (0.25, 4.0, 2.0, 2.0, 6.0),
        (0.25, 2.0, 2.0, 2.0, 1e3), (0.25, 3.0, 2.0, 2.0, 1e9), (0.25, 3.2, 2.0, 2.0, 1e3),
        (1 / 6, 5.0, 3.0, 1.0, 50.0), (1 / 6, 4.0, 3.0, 1.0, 1e6),
        # casos que separan la condicion de C (L a^(D_B+1) > K) de la afinada (L a > K)
        (0.5, 3.0, 2.0, 1.0, 1.75), (0.5, 4.0, 2.0, 2.0, 3.5), (0.5, 6.0, 2.0, 2.0, 3.45), (0.5, 8.0, 3.0, 3.0, 5.2),
        # el caso de C (sus unidades son log2: K=2, L=1000 alla = K=2/ln2, L=1000/ln2 en naturales)
        (0.25, 4.0, 2.0, 2 / log(2), 1000 / log(2)),
    ]
    for (eps, lam0, p, K, L) in casos
        rho = (1 + eps) / 2; theta = 0.5; wN = log(2.0^12)
        B = cotasB(K=K, L=L, rho=rho, theta=theta, p=p, lam0=lam0, wN=wN)
        for u in (300.0, 700.0, 1400.0)
            r = juegoB(K=K, L=L, rho=rho, theta=theta, p=p, lam0=lam0, u=u, wN=wN)
            gana = r.winX || r.winN
            pred = (B.la <= 1 || L * B.a <= K) ? "GANA" : (u >= B.ustar ? "PIERDE" : "(u<u*: sin prediccion)")
            ver = gana ? "GANA" : "PIERDE"
            nchk += 1
            if pred != "(u<u*: sin prediccion)" && pred != ver
                ndis += 1
            end
            println("$(round(eps,digits=4)) $lam0 $p $(round(K,digits=4)) $(round(L,digits=2)) | $(round(B.a,digits=4)) $(round(B.la,digits=3)) $(B.DB) $(B.DB>=0 ? B.condC : "-") u*=$(round(B.ustar,sigdigits=3)) | $u | $(r.maxd) $(round(r.minlm/u,digits=6)) | $(r.winX) $(r.winN) | $(r.winC) | $ver | $pred" *
                    (pred == ver || startswith(pred, "(") ? "" : "   <-- DISCREPA (ver nota u)"))
        end
    end
    println("corridas exhaustivas: $nchk ; discrepancias con la prediccion del gate: $ndis")
    println("-- estrategia tardia, u grande (nats) --")
    println("eps lam0 p K L | a lam0*a D_B condC | u | d x | resultado | winC(diag) | pred_gate")
    nchk2 = 0; ndis2 = 0
    for (eps, lam0, p, K, L) in vcat(casos, [(0.25, 4.0, 2.0, 2.0, 1e3), (0.05, 30.0, 2.0, 1.0, 20.0), (0.05, 30.0, 2.0, 1.0, 1e4),
                                             (0.05, 14.0, 2.0, 1.0, 1e12), (0.01, 70.0, 16.0, 1.0, 80.0), (0.01, 69.0, 16.0, 1.0, 1e15)])
        rho = (1 + eps) / 2; theta = 0.5; wN = log(2.0^12)
        B = cotasB(K=K, L=L, rho=rho, theta=theta, p=p, lam0=lam0, wN=wN)
        for u in (1e4, 1e6, 1e9, 1e13)
            r = tardioB(K=K, L=L, rho=rho, theta=theta, p=p, lam0=lam0, u=u, wN=wN)
            gana = r.res != :pierde
            pred = (B.la <= 1 || L * B.a <= K) ? "GANA" : (u >= B.ustar ? "PIERDE" : "(u<u*)")
            nchk2 += 1
            dis = (pred == "GANA" && !gana) || (pred == "PIERDE" && gana)
            dis && (ndis2 += 1)
            println("$(round(eps,digits=4)) $lam0 $p $(round(K,digits=4)) $(round(L,digits=2)) | $(round(B.a,digits=4)) $(round(B.la,digits=3)) $(B.DB) $(B.DB>=0 ? B.condC : "-") u*=$(round(B.ustar,sigdigits=3)) | $u | $(r.maxd) $(round(r.minlm/u,sigdigits=5)) | $(r.res) | $(r.winC) | $pred" * (dis ? "  <-- DISCREPA" : ""))
        end
    end
    println("corridas tardias: $nchk2 ; discrepancias con la prediccion del gate: $ndis2")
end

# ---------------------------------------------------------------- JUEGO U (potencial)
# Jugadas aleatorias que cumplen (*) con igualdad (el adversario gasta todo lo permitido):
# elige ls' en [0, min(lm', ls + salto)] y lF' en [log max(1, C0*lm'), lF].
function xorshift(s::UInt64)
    s ⊻= s << 13; s ⊻= s >> 7; s ⊻= s << 17; return s
end
mutable struct Rng; s::UInt64; end
function rnd(r::Rng)
    r.s = xorshift(r.s); return (r.s >> 11) / 2.0^53
end

function playoutU(r::Rng; K, L, a, beta, kappa, u, wN)
    lm = u; ls = u; lF = log(K * u)          # host inicial: lo peor permitido
    minlm = lm; winX = false; winN = false; pasos = 0
    while true
        if lm < wN; winN = true; break; end
        # X: F(H) > L log|H| ; el adversario puede declarar F = e^lF (ya respeta Mon y Ram)
        if exp(lF) > L * lm + TOL; winX = true; break; end
        ls <= TOL && break
        pasos += 1; pasos > 100000 && break
        # proponer jugada
        ok = false
        for intento in 1:30
            modo = rnd(r)
            ls2 = modo < 0.5 ? ls * rnd(r) : (modo < 0.7 ? 0.0 : (modo < 0.85 ? ls + 3 * rnd(r) : ls))
            fl = log(max(1.0, C0 * lm))
            lF2 = rnd(r) < 0.6 ? lF : fl + (lF - fl) * rnd(r)
            lF2 = min(lF2, lF)
            delta = (1 - a) * (ls - ls2) + beta * (lF - lF2) + (ls2 <= TOL ? kappa : 0.0)
            delta > 1e-6 || continue
            lm2 = lm - delta
            lm2 >= 0 || continue
            ls2 <= lm2 || continue                       # spr < |H'|
            exp(lF2) >= max(1.0, C0 * lm2) - TOL || continue   # Ramsey en H'
            lm = lm2; ls = ls2; lF = lF2; ok = true
            break
        end
        ok || break
        minlm = min(minlm, lm)
    end
    return (minlm=minlm, winX=winX, winN=winN)
end

# extremal: spread a 0 y F al piso de Ramsey: lm = a*u - beta*(log(K u) - log(max(1,C0 lm))) - kappa
function extremalU(; K, a, beta, kappa, u)
    lm = a * u
    for _ in 1:200
        lm = a * u - beta * (log(K * u) - log(max(1.0, C0 * max(lm, 1e-300)))) - kappa
        lm <= 0 && return -Inf
    end
    return lm
end

function tablaU()
    println("\n== JUEGO U: potencial, jugadas aleatorias + extremal ==")
    r = Rng(0x9E3779B97F4A7C15)
    nchk = 0; nviol = 0; nwinhyp = 0; nfail = 0; nwinfail = 0; nplay = 0
    bajo = String[]
    for K in (0.8, 2.0, 5.0), a in (0.6, 0.2, 0.05, 0.01), beta in (0.0, 1.0, 10.0, 200.0), kappa in (0.0, 0.7, 5.0),
        fL in (1.05, 2.0, 0.95, 0.5), wN in (log(2.0^10),)
        L = fL * K / a
        cotaconst = beta * log(2K / (C0 * a)) + kappa
        # u1: paso crudo a*u/2 >= beta*log(K u) + kappa ; u2: salidas
        u1 = 10.0
        while a * u1 / 2 < beta * log(K * u1) + kappa || K * u1 < 1; u1 *= 1.05; end
        if fL > 1
            u2 = max(u1, L * cotaconst / (L * a - K), (wN + cotaconst) / a) * 1.0001
            for mult in (1.0, 3.0, 30.0)
                u = u2 * mult
                ex = extremalU(K=K, a=a, beta=beta, kappa=kappa, u=u)
                nchk += 1
                cota = a * u - cotaconst
                if ex < cota - 1e-7
                    nviol += 1; println("VIOLACION U extremal: K=$K a=$a beta=$beta kappa=$kappa u=$u ex=$ex cota=$cota")
                end
                for _ in 1:300
                    q = playoutU(r; K=K, L=L, a=a, beta=beta, kappa=kappa, u=u, wN=wN)
                    nplay += 1
                    if q.minlm < cota - 1e-7
                        nviol += 1; println("VIOLACION U playout: K=$K a=$a beta=$beta kappa=$kappa u=$u min=$(q.minlm) cota=$cota")
                    end
                    if q.winX || q.winN
                        nwinhyp += 1
                    end
                end
            end
            # bajo el umbral crudo: la cota (2) puede fallar?
            if beta > 0 && length(bajo) < 8
                for u in (u1 * 0.05, u1 * 0.2, u1 * 0.5)
                    K * u >= 1 || continue
                    ex = extremalU(K=K, a=a, beta=beta, kappa=kappa, u=u)
                    if ex < a * u - cotaconst - 1e-7
                        push!(bajo, "K=$K a=$a beta=$beta kappa=$kappa u=$(round(u,digits=1)) (u1=$(round(u1,digits=1))): extremal lm=$(ex) < cota (2) = $(round(a*u-cotaconst,digits=2))")
                        break
                    end
                end
            end
        else
            for u in (1e4, 1e6)
                u = max(u, 2u1)
                nfail += 1
                # sin gastar F y con spread a 0: lm = a*u - kappa ; X si K*u > L*lm
                g = false
                for _ in 1:300
                    q = playoutU(r; K=K, L=L, a=a, beta=beta, kappa=kappa, u=u, wN=wN)
                    nplay += 1
                    g |= q.winX
                end
                g |= (K * u > L * (a * u - kappa))      # estrategia pura "solo spread"
                g && (nwinfail += 1)
                g || println("NO GANA U con L*a<K: K=$K a=$a beta=$beta kappa=$kappa u=$u")
            end
        end
    end
    println("extremales con hipotesis: $nchk ; jugadas aleatorias totales: $nplay")
    println("violaciones de la cota (2) |H_i| >= C_L n^a (u >= u2): $nviol ; victorias del adversario con hipotesis: $nwinhyp")
    println("sin hipotesis (L*a < K): $nfail juegos, adversario gana por X en $nwinfail")
    println("bajo el umbral del paso crudo la cota (2) falla (el umbral n1 no es decorativo):")
    for b in bajo; println("  ", b); end
end

# ---------------------------------------------------------------- Corolario B2: cual es la condicion
function tablaB2()
    println("\n== Corolario B2: condicion L*a^(D_B+1) > K con lam0*a = kappa0 fijo ==")
    println("eps(L) = L^(-delta): con delta fijo falla para K grande; con a_L = L^{-o(1)} alcanza (no hace falta exp(-c sqrt(log L)))")
    for kap in (1.5, 4.0), K in (1.0, 10.0, 100.0)
        DB = floor(Int, log(2K / C0) / log(kap))
        println("kappa0=$kap K=$K: D_B=$DB ; L*a^(D_B+1) > K  <=>  a > (K/L)^(1/$(DB+1)) ; con a = 1/log(L): L minimo ~ ",
                let L = 10.0; while L / log(L)^(DB + 1) <= K && L < 1e300; L *= 10; end; L end,
                " ; con la forma afinada (L*a > K): L minimo ~ ",
                let L = 10.0; while L / log(L) <= K && L < 1e300; L *= 10; end; L end)
    end
end

function main()
    sel = length(ARGS) >= 1 ? ARGS[1] : "UBA"
    if occursin("U", sel); tablaU(); flush(stdout); tablaB2(); flush(stdout); end
    if occursin("B", sel); tablaB(); flush(stdout); end
    if occursin("A", sel); tablaA(); flush(stdout); end
end
main()
