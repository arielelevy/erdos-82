# HG12 — el re-centrado POR PARES (el de F-recentrado) vs el de COLUMNA: ¿restablece la
# clase a 0 bits? 2026-08-16. PLAN bloque 3 / DIC-B5.  julia --threads=16 hg12_...jl
#
# POR QUE: HG8 midio el re-centrado por COLUMNA (q_v) y NO alcanza: a eta >= 0.10 el
# B_spec residual queda 10-61 (umbral 6.1) y ADEMAS empeora con m. Pero (F-recentrado)
# no re-centra por columna: re-centra POR PARES (q_uv, perfil de rank bajo). Este test
# mide esa version, que es la que la arquitectura realmente usa.
#
# CRITERIOS PREFIJADOS (HG12):
#  (a) ORACULO: re-centrando con el q_uv VERDADERO (el que genero el host), B_spec debe
#      caer al nivel gnp (<= 1.5x). Si falla, el test esta mal.
#  (b) ESTIMADO (lo que importa): re-centrando con q_uv ESTIMADO del propio host
#      (f_u = grado normalizado, q_uv = f_u f_v / fbar), B_spec <= 1.5x gnp para eta
#      hasta 0.22 y para m = 1024 y 2048. Si PASA => (F-recentrado) restablece la clase
#      a 0 bits (no borra vertices) => el hueco de clase de DIC-B5 se CIERRA.
#      Si FALLA => el preprocesamiento por escala tiene costo y hay que tarifarlo.
#  (c) ESCALA: el residual NO debe crecer con m (que es lo que hace el de columna).

using LinearAlgebra, Random, Statistics, Printf

function host_perfil(m, seed, eta)
    rng = MersenneTwister(seed)
    f = [0.5 + eta*(2*(i-1)/(m-1) - 1) for i in 1:m]; fb = sum(f)/m
    A = zeros(Int8, m, m); P = zeros(Float64, m, m)
    for u in 1:m, v in (u+1):m
        p = clamp(f[u]*f[v]/fb, 0.0, 1.0); P[u,v]=p; P[v,u]=p
        e = rand(rng) < p ? Int8(1) : Int8(0); A[u,v]=e; A[v,u]=e
    end
    A, P
end

"""B_spec de X_uv = (A_uv - c_uv)/sqrt(c_uv(1-c_uv)), simetrizado."""
function bspec_centrado(A, C)
    m = size(A,1); X = zeros(Float64,m,m)
    @inbounds for u in 1:m, v in 1:m
        u == v && continue
        c = clamp(C[u,v], 1e-6, 1-1e-6)
        X[u,v] = (Float64(A[u,v]) - c)/sqrt(c*(1-c))
    end
    S = (X + X')/2
    maximum(abs.(eigvals(Symmetric(S))))^2/m
end

function main()
    println("HG12 — re-centrado POR PARES vs COLUMNA: restablece la clase a 0 bits?\n")
    println("   m    eta   B(±1)    B(columna)   B(pares ORACULO)  B(pares ESTIMADO)  umbral  veredicto")
    for m in [1024, 2048]
        A0,_ = host_perfil(m, 5, 0.0)
        deg0 = vec(sum(Int.(A0),dims=1)); q0 = clamp.(deg0./m,1e-9,1-1e-9)
        Cg = [q0[v] for u in 1:m, v in 1:m]
        Bg = bspec_centrado(A0, Cg); umbral = 1.5*Bg
        for eta in [0.0, 0.05, 0.10, 0.15, 0.22]
            A, P = host_perfil(m, 77, eta)
            # ±1 crudo
            X = 2.0.*Float64.(A) .- 1.0; for i in 1:m; X[i,i]=1.0; end
            Bpm = maximum(abs.(eigvals(Symmetric(X))))^2/m
            # columna
            deg = vec(sum(Int.(A),dims=1)); q = clamp.(deg./m,1e-9,1-1e-9)
            Ccol = [q[v] for u in 1:m, v in 1:m]
            Bcol = bspec_centrado(A, Ccol)
            # pares ORACULO
            Bora = bspec_centrado(A, P)
            # pares ESTIMADO: f_u del grado, q_uv = f_u f_v / fbar
            f = deg ./ m; fb = sum(f)/m
            Cest = [clamp(f[u]*f[v]/fb, 1e-6, 1-1e-6) for u in 1:m, v in 1:m]
            Best = bspec_centrado(A, Cest)
            @printf("  %4d  %.2f  %7.2f   %8.2f     %10.2f       %10.2f      %5.2f   %s\n",
                    m, eta, Bpm, Bcol, Bora, Best, umbral,
                    Best <= umbral ? "OK (clase a 0 bits)" : "NO alcanza")
        end
    end
    println("\n (a) oraculo debe caer al nivel gnp; (b) ESTIMADO es el que decide el hueco")
    println(" (c) el residual no debe crecer con m (el de columna SI crece: 5.73 -> 10.23)")
end
main()
