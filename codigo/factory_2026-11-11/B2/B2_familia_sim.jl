# Familia de 4 partes simetrica por complemento (orden L1, L2, H1, H2; masas a, 1/2-a, a, 1/2-a; Q = 1/2 + delta*Qt):
#   Qt = [ p  r  0  t ;  r  q -t  0 ;  0 -t -p -r ;  t  0 -r -q ],   p = (-1/2 - (r+t) b)/a,  q = (-1/2 - (r-t) a)/b,  b = 1/2 - a
# (grados -1/2 en L y +1/2 en H: s = 1).  Barre (a, r, t) e imprime los puntos con rho* = 1/2 y su chi a varias masas.
include(joinpath(@__DIR__, "B2_lib.jl"))
function Qt(a, r, t)
    b = 0.5 - a; p = (-0.5 - (r + t) * b) / a; q = (-0.5 - (r - t) * a) / b
    [p r 0 t; r q -t 0; 0 -t -p -r; t 0 -r -q], [a, b, a, b]
end
function main()
    K = 4; ws = WS(K); n = 0; out = Tuple{Float64,Float64,Float64,Float64,Float64,Float64}[]
    for a in 0.02:0.02:0.48, r in -4:0.125:4, t in -4:0.125:4
        t == 0 && continue
        Q, w = Qt(a, r, t)
        prep!(ws, w, K); s = spread(w, Q, K)
        abs(s - 1) > 1e-9 && continue
        rho = rho_star!(ws, w, Q, K, s; cutoff = 0.5 + 1e-9)
        rho > 0.5 + 1e-9 && continue
        n += 1
        push!(out, (a, r, t, chi!(ws, w, Q, K, s, 0.45), chi!(ws, w, Q, K, s, 0.40), chi!(ws, w, Q, K, s, 0.30)))
    end
    sort!(out, by = x -> -x[4])
    println("puntos con rho* = 1/2: ", n, "   min abs(t) entre ellos: ", minimum(abs(x[3]) for x in out), "   max chi45: ", out[1][4])
    for tt in (0.125, 0.25, 0.5); println("  con abs(t) = ", tt, ": ", count(x -> abs(x[3]) == tt, out)); end
    for x in out[1:min(40, end)]
        @printf("a=%.3f r=%.4f t=%.4f  chi45=%.4f chi40=%.4f chi30=%.4f\n", x...)
    end
end
main()
