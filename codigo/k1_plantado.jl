# K1-bis: gnp con UN par casi-gemelo PLANTADO (acuerdo 0,95, viola (H1) que pide <= 0,91) — el caso que
# de verdad dispara el bancado. Recursion por el lado comun del par plantado; despues por el par mas
# parecido. Mismos criterios K1-1/K1-2/K1-4.
include("k1_clase_por_escala_lib.jl")
function main()
    m0 = 2048
    rng = MersenneTwister(21)
    A = host_perfil(m0, 15, 0.0)
    # plantar: fila 2 := fila 1 con 5% de flips (fuera de {1,2})
    for w in 3:m0
        e = A[1,w]
        if rand(rng) < 0.05; e = Int8(1) - e; end
        A[2,w] = e; A[w,2] = e
    end
    ref = Dict{Int,Float64}()
    function bgnp(mm)
        haskey(ref, mm) && return ref[mm]
        ref[mm] = mean([bspec_est(host_perfil(mm, 900+s, 0.0))[1] for s in 1:3]); ref[mm]
    end
    println("   host        nivel     |T|   B_signos   B_est    B_gnp(|T|)  ratio   #eig>|T|^(1+b0)   veredicto")
    for nivel in 0:3
        m = size(A,1)
        Bs = bspec_signos(A); Be, nr = bspec_est(A); Bg = bgnp(m)
        @printf("   %-11s  %d     %5d   %7.2f   %7.2f   %7.2f      %5.2f       %3d          %s\n", "plantado", nivel, m, Bs, Be, Bg, Be/Bg, nr, Be <= 1.5*Bg ? "OK" : "K1-1 FALLA")
        flush(stdout)
        nivel == 3 && break
        u, v, acu, lado, T = lado_comun(A)
        @printf("      -> par (%d,%d) acuerdo %.3f, lado %s, |T| = %d\n", u, v, acu, lado, length(T))
        A = A[T, T]
    end
end
main()
