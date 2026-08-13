include(joinpath(@__DIR__, "sigma_core.jl"))
using Random, Printf
function main()
    H = Host(1<<16, UInt64(4016), :gnp, 8)
    a,b,c = 1,2,3; k,z = 5,3; J0 = [10,20]
    # calentar (compilacion)
    muestrea_J0(H,a,b,c,k,z,J0,Xoshiro(1),20,40000)
    for (nc, md) in ((300, 400_000), (3000, 4_000_000))
        rng = Xoshiro(11)
        t0 = time()
        r = muestrea_J0(H,a,b,c,k,z,J0,rng,nc,md)
        dt = time() - t0
        if r === nothing
            println("nothing"); continue
        end
        @printf("julia n_comp=%-5d: %.3fs  ncomp=%d ndraw=%d  draws/s = %.0f\n",
                nc, dt, r.ncomp, r.ndraw, r.ndraw/dt)
    end
end
main()
