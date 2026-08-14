# IT-1: P1 EXACTO en el host puro — 2026-08-13 (plan_5it §3, idea I-1).
#
# LA OBSERVACION (la misma que destrabo Psi-q). El aparato de P1 por core depende de
#   - las aristas INTERNAS de F                (C(k,2) monedas)
#   - las aristas F -> a y F -> b              (2k monedas)
#   - el estrato z = |F n D'|, que depende de F -> c
# En G(m,1/2) todas son monedas independientes, y z es INDEPENDIENTE del resto: dado
# moneda(u,a), z lo decide moneda(u,c), que es fresca. => el condicionamiento por estrato
# es VACUO en el ensemble, y
#     T/SumaH  ->  E[g*sigma*1_compat] / E[|g|*1_compat]      (m -> oo)
# sobre C(k,2)+2k monedas: SIN m. Enumerable exacto hasta k=6 (2^27 configuraciones).
#
# Objetos (calco de verificar_P1.py, w=1, J0={u0}=vertice 1, J'={u0,a}):
#   perfil admisible (pa,pb):  q = alpha+pa ;  beta+pb = q ;
#                              pi_i = q+1-(deg_i + a_i + b_i) en {0,1} para todo i ;
#                              sum(pi) + pa + pb = q+1
#   g_tau = sum_{(pa,pb) adm} (-1)^{(w+t1)*pa + t2*pb},  w=1, tau=(t1,t2)
#   sigma = prod_{i>=2} (-1)^{a_i + e_{1i}}  =  (-1)^{(alpha - a_1) + deg_1}   (cerrada)
#   ratio_tau = |E[g_tau*sigma*1_compat]| / E[|g_tau|*1_compat]
#   tasa por vertice = ratio^{1/(k-1)}   contra la vara 0.947
#
# GATE (prefijado en el plan): antes de creer la identidad, el CONTROL MC — muestrear
# cores compatibles con F ∋ u0 en un host perezoso GRANDE (gnp, m=2^14) y comparar contra
# el valor exacto del ensemble. Si no coinciden dentro del error MC, la observacion de
# independencia esta mal y se documenta la obstruccion.
#
# Uso: julia --threads=N p1_puro.jl [kmax] [mc_samples]

include(joinpath(@__DIR__, "sigma_core.jl"))

# ---------------- enumeracion exacta del ensemble ----------------
"(num[tau], den[tau], pcompat) exactos para G(*,1/2) a nivel k, w=1."
function exacto_k(k::Int)
    npar = k * (k - 1) ÷ 2
    pares = Tuple{Int,Int}[]
    for i in 1:k, j in (i+1):k
        push!(pares, (i, j))
    end
    nt = Threads.nthreads()
    NUM = zeros(Float64, 4, nt); DEN = zeros(Float64, 4, nt)
    COMPAT = zeros(Int64, nt)
    total = Int64(1) << npar
    Threads.@threads for t in 1:nt
        lo = div((t - 1) * total, nt); hi = div(t * total, nt)
        deg = zeros(Int, k)
        pis = 0
        for E in lo:(hi-1)
            fill!(deg, 0)
            @inbounds for (idx, (i, j)) in enumerate(pares)
                if (E >> (idx - 1)) & 1 == 1
                    deg[i] += 1; deg[j] += 1
                end
            end
            d1 = deg[1]
            for am in 0:((1 << k) - 1)
                alpha = count_ones(am)
                a1 = am & 1
                sg = ((alpha - a1 + d1) & 1) == 1 ? -1.0 : 1.0   # sigma cerrada
                for bm in 0:((1 << k) - 1)
                    beta = count_ones(bm)
                    # perfiles admisibles
                    g = zeros(Int, 4)      # por tau
                    adm = false
                    for pa in 0:1, pb in 0:1
                        q = alpha + pa
                        beta + pb == q || continue
                        s = 0; ok = true
                        @inbounds for i in 1:k
                            ti = q + 1 - (deg[i] + ((am >> (i-1)) & 1) + ((bm >> (i-1)) & 1))
                            if ti != 0 && ti != 1
                                ok = false; break
                            end
                            s += ti
                        end
                        (!ok || s + pa + pb != q + 1) && continue
                        adm = true
                        for tau in 0:3
                            t1 = tau & 1; t2 = (tau >> 1) & 1
                            bit = ((1 + t1) * pa + t2 * pb) & 1
                            g[tau+1] += bit == 1 ? -1 : 1
                        end
                    end
                    adm || continue
                    COMPAT[t] += 1
                    @inbounds for tau in 1:4
                        NUM[tau, t] += g[tau] * sg
                        DEN[tau, t] += abs(g[tau])
                    end
                end
            end
        end
    end
    num = [sum(NUM[tau, :]) for tau in 1:4]
    den = [sum(DEN[tau, :]) for tau in 1:4]
    ncfg = Float64(total) * 4.0^k
    (num, den, sum(COMPAT) / ncfg)
end

# ---------------- control MC en host perezoso grande ----------------
"T/SumaH por MC en gnp(m) con muestreo de cores compatibles F ∋ u0 (sin estrato)."
function mc_host(m::Int, k::Int, nsamp::Int, semilla::UInt64)
    H = Host(m, UInt64(4012), :gnp, 8)
    nt = Threads.nthreads()
    NUM = zeros(Float64, 4, nt); DEN = zeros(Float64, 4, nt)
    Threads.@threads for t in 1:nt
        st = semilla ⊻ (UInt64(t) * 0x9E3779B97F4A7C15)
        F = Vector{Int}(undef, k)
        deg = Vector{Int}(undef, k)
        por = cld(nsamp, nt)
        hechos = 0
        while hechos < por
            # plantilla y u0 frescos por muestra (promedia sobre plantillas)
            st = mix(st + 1); a = Int(st % UInt64(m))
            st = mix(st + 1); b = Int(st % UInt64(m))
            st = mix(st + 1); c = Int(st % UInt64(m))
            (a == b || b == c || a == c) && continue
            adj(H, c, b) == 1 || continue
            adj(H, a, b) == 0 || continue
            # core al azar con u0 = F[1]
            ok = true
            for i in 1:k
                tries = 0
                while true
                    tries += 1
                    if tries > 200; ok = false; break; end
                    st = mix(st + 1); v = Int(st % UInt64(m))
                    (v == a || v == b || v == c) && continue
                    rep = false
                    for j in 1:(i-1)
                        F[j] == v && (rep = true; break)
                    end
                    rep && continue
                    F[i] = v; break
                end
                ok || break
            end
            ok || continue
            fill!(deg, 0)
            for i in 1:k, j in (i+1):k
                if adj(H, F[i], F[j]) == 1
                    deg[i] += 1; deg[j] += 1
                end
            end
            alpha = 0; beta = 0
            av = Vector{Int}(undef, k); bv = Vector{Int}(undef, k)
            for i in 1:k
                av[i] = adj(H, F[i], a); bv[i] = adj(H, F[i], b)
                alpha += av[i]; beta += bv[i]
            end
            g = zeros(Int, 4); adm = false
            for pa in 0:1, pb in 0:1
                q = alpha + pa
                beta + pb == q || continue
                s = 0; okp = true
                for i in 1:k
                    ti = q + 1 - (deg[i] + av[i] + bv[i])
                    if ti != 0 && ti != 1; okp = false; break; end
                    s += ti
                end
                (!okp || s + pa + pb != q + 1) && continue
                adm = true
                for tau in 0:3
                    t1 = tau & 1; t2 = (tau >> 1) & 1
                    bit = ((1 + t1) * pa + t2 * pb) & 1
                    g[tau+1] += bit == 1 ? -1 : 1
                end
            end
            adm || continue           # solo cuenta la familia compatible
            hechos += 1
            sg = ((alpha - av[1] + deg[1]) & 1) == 1 ? -1.0 : 1.0
            for tau in 1:4
                NUM[tau, t] += g[tau] * sg
                DEN[tau, t] += abs(g[tau])
            end
        end
    end
    num = [sum(NUM[tau, :]) for tau in 1:4]
    den = [sum(DEN[tau, :]) for tau in 1:4]
    (num, den)
end

function main()
    kmax = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 6
    nmc = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 200_000
    println("== IT-1: P1 EXACTO en el host puro (ensemble, sin m) ==")
    println("   tasa por vertice = |ratio|^{1/(k-1)}  contra la vara 0.947\n")
    println(" k    tau    ratio=|T|/SumaH   tasa/vert   P(compat)   [exacto por enumeracion]")
    for k in 3:kmax
        t0 = time()
        num, den, pc = exacto_k(k)
        dt = time() - t0
        for tau in 1:4
            r = den[tau] > 0 ? abs(num[tau]) / den[tau] : NaN
            tasa = r > 0 ? r^(1 / (k - 1)) : 0.0
            marca = tau == 1 ? (" k=" * string(k)) : "    "
            println(rpad(marca, 5), " tau=", tau - 1, "  ", rpad(round(r, digits = 6), 16),
                    "  ", rpad(round(tasa, digits = 4), 9), "  ",
                    tau == 1 ? rpad(round(pc, digits = 5), 9) : "         ",
                    tau == 1 ? "  ($(round(dt, digits=1)) s)" : "")
        end
        flush(stdout)
    end

    println("\n== GATE: control MC en host perezoso gnp(m=2^14), cores compatibles ==")
    println("   (si no coincide con el exacto dentro del error MC, la independencia esta mal)")
    for k in (4, 5)
        nume, dene, _ = exacto_k(k)
        num, den = mc_host(1 << 14, k, nmc, UInt64(777))
        println(" k=", k)
        for tau in 1:4
            re = dene[tau] > 0 ? abs(nume[tau]) / dene[tau] : NaN
            rm = den[tau] > 0 ? abs(num[tau]) / den[tau] : NaN
            se = den[tau] > 0 ? 1.0 / sqrt(den[tau]) : NaN     # escala del error MC
            z = (rm - re) / se
            println("   tau=", tau - 1, "  exacto=", rpad(round(re, digits = 5), 9),
                    " mc=", rpad(round(rm, digits = 5), 9), " z~", round(z, digits = 2))
        end
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
