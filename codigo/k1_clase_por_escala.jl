# K1 (02/09): el HUECO DE CLASE POR ESCALA, medido sobre la recursion REAL.
# La recursion de T2 baja a G[T], con T el lado comun (both-side) del par casi-gemelo que viola (H1)
# (DIC_B1B2 §2, esqueleto §1.7), y necesita (H2) en cada escala: B_spec(G[T]) <= |T|^{b0} tras el
# re-centrado por pares con perfil ESTIMADO (HG12), a 0 bits. HG12 lo midio solo en el tope, en hosts
# de perfil rango 1, 5 celdas. Aca se baja la recursion 3 niveles desde m = 2048 en cuatro familias.
#
# CRITERIOS PREFIJADOS (K1):
#  (K1-1) en cada nivel, B_spec(G[T], re-centrado estimado) <= 1,5 * B_gnp(|T|) para gnp, perfil rango 1
#         (eta = 0,10 y 0,15) y bloques (0,50/0,544). Si falla en algun nivel para algun host => el
#         re-centrado NO restablece la clase por escala: hueco REAL (y hay que tarifar el corte).
#  (K1-2) el numero de autovalores con lambda^2 > |T|^{1+b0} (b0 = 0,20) — el rango que el corte
#         tendria que absorber — queda <= 14 en todos los niveles (el "rank medido 1-14" del esqueleto).
#  (K1-3) se reporta B_spec(nivel)/B_spec(tope) contra m/|T| (la prediccion "lambda_max invariante").
#  (K1-4) control: sin re-centrar (matriz de signos), B_spec de los hosts con perfil debe inflar (asi se ve
#         que el test no es vacuo).
# julia --threads=8 k1_clase_por_escala.jl
using LinearAlgebra, Random, Statistics, Printf
BLAS.set_num_threads(8)

const B0 = 0.20

function host_perfil(m, seed, eta)
    rng = MersenneTwister(seed)
    f = [0.5 + eta*(2*(i-1)/(m-1) - 1) for i in 1:m]; fb = sum(f)/m
    A = zeros(Int8, m, m)
    for u in 1:m, v in (u+1):m
        p = clamp(f[u]*f[v]/fb, 0.0, 1.0)
        e = rand(rng) < p ? Int8(1) : Int8(0); A[u,v]=e; A[v,u]=e
    end
    A
end
function host_bloques(m, seed)
    rng = MersenneTwister(seed); A = zeros(Int8, m, m)
    for u in 1:m, v in (u+1):m
        pu_ = u <= m÷2 ? 0.50 : 0.544; pv_ = v <= m÷2 ? 0.50 : 0.544
        e = rand(rng) < (pu_+pv_)/2 ? Int8(1) : Int8(0); A[u,v]=e; A[v,u]=e
    end
    A
end

"""B_spec del re-centrado por pares ESTIMADO (f_u = grado/m, q_uv = f_u f_v / fbar), y el numero de
autovalores con lambda^2 > m^{1+b0}."""
function bspec_est(A)
    m = size(A,1)
    deg = vec(sum(Int.(A), dims=1)); f = deg ./ m; fb = sum(f)/m
    X = zeros(Float64, m, m)
    @inbounds for u in 1:m, v in 1:m
        u == v && continue
        c = clamp(f[u]*f[v]/fb, 1e-6, 1-1e-6)
        X[u,v] = (Float64(A[u,v]) - c)/sqrt(c*(1-c))
    end
    ev = eigvals(Symmetric((X + X')/2))
    lam2 = ev.^2
    (maximum(lam2)/m, count(>(m^(1+B0)), lam2))
end
function bspec_signos(A)
    m = size(A,1)
    X = 2.0 .* Float64.(A) .- 1.0; for i in 1:m; X[i,i] = 0.0; end
    maximum(abs.(eigvals(Symmetric(X))))^2/m
end

"""El par mas casi-gemelo (max acuerdo) y su lado comun mayor (both-red o both-blue)."""
function lado_comun(A)
    m = size(A,1)
    Ai = Int.(A)
    G = Ai * Ai                       # both-red
    deg = vec(sum(Ai, dims=1))
    best = (-1, 0, 0)
    for u in 1:m, v in (u+1):m
        # acuerdo = m - dist. Hamming de las filas (los indices u,v aportan O(1))
        acuerdo = m - (deg[u] + deg[v] - 2*G[u,v])
        if acuerdo > best[1]; best = (acuerdo, u, v); end
    end
    _, u, v = best
    red = [w for w in 1:m if w != u && w != v && Ai[u,w] == 1 && Ai[v,w] == 1]
    blue = [w for w in 1:m if w != u && w != v && Ai[u,w] == 0 && Ai[v,w] == 0]
    T = length(red) >= length(blue) ? red : blue
    (u, v, best[1]/(m-2), length(red) >= length(blue) ? "red" : "blue", T)
end

function main()
    println("K1 — clase por escala sobre la recursion real (G[T], T = lado comun del par mas casi-gemelo)")
    m0 = 2048; niveles = 3
    # referencia gnp por tamano (3 seeds)
    ref = Dict{Int,Float64}()
    function bgnp(mm)
        haskey(ref, mm) && return ref[mm]
        vals = [bspec_est(host_perfil(mm, 900+s, 0.0))[1] for s in 1:3]
        ref[mm] = mean(vals); ref[mm]
    end
    hosts = [("gnp", host_perfil(m0, 11, 0.0)), ("perfil0.10", host_perfil(m0, 12, 0.10)),
             ("perfil0.15", host_perfil(m0, 13, 0.15)), ("bloques", host_bloques(m0, 14))]
    println("   host        nivel     |T|   acuerdo  lado   B_signos   B_est    B_gnp(|T|)  ratio   #eig>|T|^(1+b0)  B_est/B_top  m/|T|   veredicto")
    for (nom, A0) in hosts
        A = A0
        Btop = NaN
        for nivel in 0:niveles
            m = size(A,1)
            Bs = bspec_signos(A)
            Be, nrank = bspec_est(A)
            nivel == 0 && (Btop = Be)
            Bg = bgnp(m)
            ok1 = Be <= 1.5*Bg; ok2 = nrank <= 14
            @printf("   %-11s  %d     %5d   %s   %7.2f   %7.2f   %7.2f      %5.2f       %3d           %5.2f     %5.2f   %s\n",
                    nom, nivel, m, nivel == 0 ? "   -     -  " : "", Bs, Be, Bg, Be/Bg, nrank, Be/Btop, m0/m,
                    (ok1 && ok2) ? "OK" : (ok1 ? "K1-2 FALLA" : "K1-1 FALLA"))
            flush(stdout)
            nivel == niveles && break
            u, v, acu, lado, T = lado_comun(A)
            @printf("      -> par (%d,%d) acuerdo %.3f, lado %s, |T| = %d\n", u, v, acu, lado, length(T))
            A = A[T, T]
        end
        println()
    end
    println(" (K1-1) B_est <= 1,5 B_gnp en todos los niveles; (K1-2) #eig <= 14; (K1-4) B_signos infla en los hosts con perfil.")
end
main()
