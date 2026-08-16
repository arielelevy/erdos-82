# R1 — el instrumento. Criterios en documentos/R1_criterios_2026-08-16.md (fijados ANTES).
#
#   N_y(G)      conteo EXACTO de subconjuntos de tamano y que inducen regular
#   N_y^pred    prediccion de CLT local, en DOS versiones:
#                 (P-int)  intercambiable, con sigma^2 y rho EXACTOS del host
#                 (P-perf) consciente del perfil (medias y varianzas por vertice,
#                          modelo de un factor para la correlacion)
#   rho_obs     = [N/N^pred](host) / [N/N^pred](gnp)      <- EL OBSERVABLE
#
# Sin paquetes (no hay ninguno instalado). RNG propio (xorshift) para que el grafo
# sea reproducible y exportable a Python en hex.

const MASK64 = ~UInt64(0)

# ---------- RNG reproducible ----------
mutable struct RNG; s::UInt64; end
function nextu(r::RNG)
    x = r.s; x ⊻= x << 13; x ⊻= x >> 7; x ⊻= x << 17; r.s = x; return x
end
rnd(r::RNG) = Float64(nextu(r) >> 11) * (1.0 / 9007199254740992.0)

# ---------- hosts ----------
function desde_p(m::Int, pfun, r::RNG)
    adj = zeros(UInt64, m)
    for i in 1:m, j in (i+1):m
        if rnd(r) < pfun(i, j)
            adj[i] |= UInt64(1) << (j-1)
            adj[j] |= UInt64(1) << (i-1)
        end
    end
    adj
end

function host(nombre::String, m::Int, semilla::UInt64)
    r = RNG(semilla)
    if nombre == "gnp" || nombre == "gnp2"
        return desde_p(m, (i, j) -> 0.5, r)
    elseif nombre == "aks"                     # perfil de AKS: p_i = 1/4 + i/(2m)
        p = [0.25 + i / (2m) for i in 1:m]
        return desde_p(m, (i, j) -> (p[i] + p[j]) / 2, r)
    elseif nombre == "logi"                    # genero del perfil logistico de D-M
        p = [0.15 + 0.70 / (1 + exp(-(i - m/2) / (m/8))) for i in 1:m]
        return desde_p(m, (i, j) -> (p[i] + p[j]) / 2, r)
    elseif nombre == "spike"                   # el spike difuso que rompio la Rama D
        v = [rnd(r) < 0.5 ? -1.0 : 1.0 for _ in 1:m]
        return desde_p(m, (i, j) -> 0.5 + 0.15 * v[i] * v[j], r)
    elseif nombre == "twin"                    # casi-gemelos plantados
        adj = desde_p(m, (i, j) -> 0.5, r)
        t = max(2, round(Int, sqrt(m)))
        base = 1
        for k in 2:t                            # copiar la fila de 'base' con ruido
            for w in 1:m
                (w == k || w == base) && continue
                bit = UInt64(1) << (w-1)
                quiere = (adj[base] & bit) != 0
                if rnd(r) < 0.03; quiere = !quiere; end
                tiene = (adj[k] & bit) != 0
                if quiere != tiene
                    adj[k] ⊻= bit; adj[w] ⊻= UInt64(1) << (k-1)
                end
            end
        end
        return adj
    elseif nombre == "2cliques"                # CONTROL DE DIENTES (hacia ARRIBA)
        adj = zeros(UInt64, m)
        h = m ÷ 2
        for i in 1:m, j in (i+1):m
            if (i <= h) == (j <= h)
                adj[i] |= UInt64(1) << (j-1); adj[j] |= UInt64(1) << (i-1)
            end
        end
        return adj
    elseif nombre == "umbral"                  # CONTROL DE DIENTES (hacia ABAJO)
        # grafo de umbral: vecindades ANIDADAS (i~j sii i+j > m). Los grados dentro de
        # cualquier S son casi estrictamente crecientes en el indice => la igualdad de
        # grados es RARA respecto de la prediccion gaussiana. Es la direccion que mata.
        adj = zeros(UInt64, m)
        for i in 1:m, j in (i+1):m
            if i + j > m
                adj[i] |= UInt64(1) << (j-1); adj[j] |= UInt64(1) << (i-1)
            end
        end
        return adj
    elseif nombre == "cascada"                 # CONTROL DE DIENTES (hacia ABAJO, C-Ramsey?)
        # gradiente fuerte de densidad SIN anidamiento exacto: p_i de 0,05 a 0,95
        p = [0.05 + 0.90 * (i - 1) / (m - 1) for i in 1:m]
        return desde_p(m, (i, j) -> sqrt(p[i] * p[j]), r)
    end
    error("host desconocido: $nombre")
end

function a_hex(adj::Vector{UInt64}, m::Int)
    cod = BigInt(0); k = 0
    for i in 1:m, j in (i+1):m
        if (adj[i] >> (j-1)) & 1 == 1
            cod |= BigInt(1) << k
        end
        k += 1
    end
    string(cod, base = 16)
end

# ---------- conteo EXACTO de y-conjuntos regulares ----------
function rec!(adj, m, y, S, deg, d, inicio, cnt)
    if d == y
        r = deg[1]
        @inbounds for i in 2:y
            deg[i] == r || return
        end
        cnt[1] += 1
        return
    end
    rest = y - d
    if d > 1
        mn = deg[1]; mx = deg[1]
        @inbounds for i in 2:d
            deg[i] < mn && (mn = deg[i]); deg[i] > mx && (mx = deg[i])
        end
        mx > mn + rest && return
    end
    @inbounds for v in inicio:(m - rest + 1)
        bit = UInt64(1) << (v-1)
        nd = 0
        for i in 1:d
            if (adj[S[i]] & bit) != 0
                deg[i] += 1; nd += 1
            end
        end
        S[d+1] = v; deg[d+1] = nd
        rec!(adj, m, y, S, deg, d+1, v+1, cnt)
        for i in 1:d
            if (adj[S[i]] & bit) != 0
                deg[i] -= 1
            end
        end
    end
end

function contar_regulares(adj::Vector{UInt64}, m::Int, y::Int)
    S = zeros(Int, y); deg = zeros(Int, y); cnt = Int[0]
    rec!(adj, m, y, S, deg, 0, 1, cnt)
    cnt[1]
end

# ---------- momentos EXACTOS del vector de grados ----------
"""mu, sigma2 (por coordenada) y rho (entre dos coordenadas), exactos sobre S uniforme."""
function momentos(adj::Vector{UInt64}, m::Int, y::Int)
    d = [count_ones(adj[v]) for v in 1:m]
    E = sum(d) / 2
    p1 = (y - 1) / (m - 1)
    p2 = (y - 1) * (y - 2) / ((m - 1) * (m - 2))
    mu = 2 * E * (y - 1) / (m * (m - 1))
    E2 = 0.0
    for v in 1:m
        E2 += d[v] * p1 + d[v] * (d[v] - 1) * p2
    end
    E2 /= m
    sigma2 = E2 - mu^2
    q1 = (y - 2) / (m - 2)
    q2 = (y - 2) * (y - 3) / ((m - 2) * (m - 3))
    acc = 0.0; np = 0
    for u in 1:m, v in 1:m
        u == v && continue
        auv = ((adj[u] >> (v-1)) & 1) == 1 ? 1 : 0
        a = d[u] - auv; b = d[v] - auv
        c = count_ones(adj[u] & adj[v])
        acc += auv + auv * (a + b) * q1 + c * q1 + (a * b - c) * q2
        np += 1
    end
    rho = acc / np - mu^2
    # varianza por vertice (para P-perf)
    muv = [d[v] * p1 for v in 1:m]
    s2v = [d[v] * p1 + d[v] * (d[v] - 1) * p2 - muv[v]^2 for v in 1:m]
    (mu, sigma2, rho, muv, s2v, d)
end

# ---------- predicciones ----------
function pred_intercambiable(m, y, sigma2, rho)
    v = sigma2 - rho
    v <= 0 && return NaN
    lg = -(y - 1) / 2 * log(2π * v) - 0.5 * log(y) + (iseven(y) ? log(2.0) : 0.0)
    exp(lg)
end

# Gauss-Hermite de 32 nodos para integrar el factor comun
const GH_N = 32
function gh_nodos()
    # Golub-Welsch por Jacobi simetrica (QR implicito via eigen de tridiagonal: hecho a mano
    # con el metodo de la potencia inversa seria caro; usamos la regla de Gauss-Hermite
    # tabulada por recurrencia de Newton sobre los ceros de H_n).
    n = GH_N
    x = zeros(n); w = zeros(n)
    for i in 1:((n + 1) ÷ 2)
        # semilla clasica de Numerical Recipes
        z = if i == 1
            sqrt(2n + 1) - 1.85575 * (2n + 1)^(-1/6)
        elseif i == 2
            x[1] - 1.14 * n^0.426 / x[1]
        elseif i == 3
            1.86 * x[2] - 0.86 * x[1]
        elseif i == 4
            1.91 * x[3] - 0.91 * x[2]
        else
            2.0 * x[i-1] - x[i-2]
        end
        pp = 0.0
        for _ in 1:100
            p1 = π^(-0.25); p2 = 0.0
            for j in 1:n
                p3 = p2; p2 = p1
                p1 = z * sqrt(2.0 / j) * p2 - sqrt((j - 1) / j) * p3
            end
            pp = sqrt(2.0 * n) * p2
            z1 = z; z = z1 - p1 / pp
            abs(z - z1) <= 1e-14 && break
        end
        x[i] = z; x[n + 1 - i] = -z
        w[i] = 2.0 / (pp * pp); w[n + 1 - i] = w[i]
    end
    (x, w)
end
const GHX, GHW = gh_nodos()

"""P-perf: E_S[ sum_r int phi(w) prod_v N(r; mu_v + sqrt(rho) w, s2v - rho) dw ]."""
function pred_perfil(m, y, muv, s2v, rho, semilla::UInt64; muestras = 4000)
    r = RNG(semilla)
    rho_ef = rho
    mn = minimum(s2v)
    rho_ef > 0.98 * mn && (rho_ef = 0.98 * mn)
    rho_ef < 0.0 && (rho_ef = 0.0)
    sq = sqrt(rho_ef)
    idx = zeros(Int, y)
    tot = 0.0
    for _ in 1:muestras
        # S uniforme de tamano y (muestreo por rechazo simple)
        for i in 1:y
            while true
                v = 1 + Int(nextu(r) % UInt64(m))
                rep = false
                for j in 1:(i-1)
                    if idx[j] == v
                        rep = true
                        break
                    end
                end
                if !rep
                    idx[i] = v
                    break
                end
            end
        end
        mlo = Inf; mhi = -Inf
        for i in 1:y
            mlo = min(mlo, muv[idx[i]]); mhi = max(mhi, muv[idx[i]])
        end
        s = 0.0
        for gi in 1:GH_N
            # w = sqrt(2)*GHX[gi], peso GHW[gi]/sqrt(pi)  (phi gaussiana estandar)
            w = sqrt(2.0) * GHX[gi]
            pw = GHW[gi] / sqrt(π)
            acc = 0.0
            rlo = max(0, floor(Int, mlo + sq * w - 6.0))
            rhi = min(y - 1, ceil(Int, mhi + sq * w + 6.0))
            for rr in rlo:rhi
                pr = 1.0
                for i in 1:y
                    vv = s2v[idx[i]] - rho_ef
                    vv <= 0 && (vv = 1e-9)
                    z = (rr - muv[idx[i]] - sq * w)
                    pr *= exp(-z * z / (2vv)) / sqrt(2π * vv)
                    pr < 1e-300 && break
                end
                acc += pr
            end
            s += pw * acc
        end
        tot += s
    end
    tot / muestras
end

# ---------- driver ----------
function binom(n::Int, k::Int)
    r = BigInt(1)
    for i in 1:k; r = r * (n - k + i) ÷ i; end
    Float64(r)
end

deterministico(nb) = nb in ("2cliques", "umbral")

function main()
    ms = length(ARGS) >= 1 ? parse.(Int, split(ARGS[1], ",")) : [24, 28, 32, 36]
    ys = length(ARGS) >= 2 ? parse.(Int, split(ARGS[2], ",")) : [4, 5, 6, 7, 8]
    nombres = length(ARGS) >= 3 ? String.(split(ARGS[3], ",")) :
        ["gnp", "gnp2", "aks", "logi", "spike", "twin", "2cliques"]
    nsem = length(ARGS) >= 4 ? parse(Int, ARGS[4]) : 8
    println("R1 — (LLT) en la clase dura.  criterios: documentos/R1_criterios_2026-08-16.md")
    println("m = $ms   y = $ys   hosts = $nombres   sorteos por familia = $nsem")
    println("(ratio AGRUPADO sobre los sorteos: sum(N)/sum(pred); el sorteo unico no ",
            "resuelve la fluctuacion host-a-host en las celdas de conteo chico)\n")
    hexes = Dict{String,String}()
    resultados = []
    for m in ms
        # una familia = nsem grafos independientes (1 si es deterministica)
        fam = Dict{String,Vector{Vector{UInt64}}}()
        for nb in nombres
            base = nb == "gnp2" ? "gnp" : nb
            k = deterministico(nb) ? 1 : nsem
            gs = Vector{Vector{UInt64}}()
            for s in 1:k
                sem = UInt64(hash((nb, m, s)) | 1)
                push!(gs, host(base, m, sem))
            end
            fam[nb] = gs
            hexes["$(nb)_$(m)"] = a_hex(gs[1], m)
        end
        println("=== m = $m ===")
        println(rpad("host", 10), rpad("y", 4), rpad("N_tot", 12), rpad("sigma2", 10),
                rpad("rho", 10), rpad("N/Pint", 11), rpad("N/Pperf", 11),
                rpad("cv_sorteos", 11), rpad("seg", 7))
        for y in ys
            for nb in nombres
                t0 = time()
                Ntot = 0; Pint = 0.0; Pperf = 0.0
                s2m = 0.0; rhom = 0.0
                rs = Float64[]
                for adj in fam[nb]
                    N = contar_regulares(adj, m, y)
                    (mu, s2, rho, muv, s2v, dd) = momentos(adj, m, y)
                    pi_ = pred_intercambiable(m, y, s2, rho) * binom(m, y)
                    pp_ = pred_perfil(m, y, muv, s2v, rho, UInt64(12345 + y)) * binom(m, y)
                    Ntot += N; Pint += pi_; Pperf += pp_
                    s2m += s2; rhom += rho
                    push!(rs, pp_ > 0 ? N / pp_ : NaN)
                end
                k = length(fam[nb])
                s2m /= k; rhom /= k
                rint = Ntot / Pint; rperf = Ntot / Pperf
                mu_r = sum(rs) / k
                cv = k > 1 ? sqrt(sum((x - mu_r)^2 for x in rs) / (k - 1)) / mu_r : 0.0
                push!(resultados, (m = m, y = y, host = nb, N = Ntot, sigma2 = s2m,
                                   rho = rhom, rint = rint, rperf = rperf, cv = cv, k = k))
                println(rpad(nb, 10), rpad(y, 4), rpad(Ntot, 12),
                        rpad(round(s2m, digits = 3), 10), rpad(round(rhom, digits = 4), 10),
                        rpad(round(rint, digits = 4), 11), rpad(round(rperf, digits = 4), 11),
                        rpad(round(cv, digits = 3), 11), rpad(round(time() - t0, digits = 1), 7))
            end
            flush(stdout)
        end
        println()
    end
    # salida: JSON a mano (sin paquetes)
    open("resultados_funsearch/R1_llt.json", "w") do io
        println(io, "[")
        for (i, r) in enumerate(resultados)
            print(io, "{\"m\":", r.m, ",\"y\":", r.y, ",\"host\":\"", r.host, "\",\"N\":", r.N,
                  ",\"sigma2\":", r.sigma2, ",\"rho\":", r.rho,
                  ",\"rint\":", r.rint, ",\"rperf\":", r.rperf, ",\"cv\":", r.cv, ",\"k\":", r.k, "}")
            println(io, i == length(resultados) ? "" : ",")
        end
        println(io, "]")
    end
    open("resultados_funsearch/R1_hosts_hex.txt", "w") do io
        for (k, v) in hexes
            println(io, k, " ", v)
        end
    end
    println("guardado: resultados_funsearch/R1_llt.json y R1_hosts_hex.txt")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
