# PROBE del gate A: el DP de iteracion_mw_producto.jl arranca en el conjunto VACIO (l=0).
# Teorema B/C arrancan en el J0 REAL (nivel w0, un solo T). Este probe mide, por nivel l,
# el R "de un solo estado" R_s = M2_l(s)/M_l(s)^2  (= el R que ve una celda cuyo J0 tiene estado s)
# y lo compara con el R agregado <M2>/<M>^2 que el DP reporta.
include("iteracion_mw_producto.jl")

function probe(k::Int, q::Int, pa::Int, pb::Int)
    M = Modelo(k, q, pa, pb, true)
    out = correr(M; verbose=false)
    out === nothing && return
    B = k + 3
    P = out.P; nlow = out.nlow
    # backward Mv
    Mv = Vector{Dict{Int128,Float64}}(undef, k + 1)
    Mv[k+1] = Dict{Int128,Float64}()
    for (key, p) in P[k+1]
        c, da, db = decodificar(key, 2, B)
        Mv[k+1][key] = (da == 0 && db == 0 && c[2] == nlow) ? 1.0 : 0.0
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
    println("k=$k rebanada ($q,$pa,$pb)   [x_agg = agregado (lo que el DP reporta); x_max = peor J0 de ese nivel]")
    @printf("  %3s %8s %10s %10s %10s %10s\n", "l", "#adm", "x_agg/k", "x_max/k", "x_p90/k", "cierre c<")
    for l in 0:k-1
        L = k - l + 2
        A = 0.0; sM = 0.0; sM2 = 0.0
        xs = Float64[]; ws = Float64[]
        for (key, p) in P[l+1]
            Mv[l+1][key] > 0 || continue
            c, da, db = decodificar(key, L, B)
            s2 = 0.0
            transiciones(M, l, c, da, db, function (kn, w)
                mv = get(Mv[l+2], kn, 0.0); s2 += w * mv * mv
            end)
            A += p; sM += p * Mv[l+1][key]; sM2 += p * s2
            Rs = s2 / Mv[l+1][key]^2
            push!(xs, (l + 2 + log2(Rs)) / 2); push!(ws, p)
        end
        A > 0 || continue
        Ragg = (sM2 / A) / (sM / A)^2
        xagg = (l + 2 + log2(Ragg)) / 2
        ord = sortperm(xs); cw = cumsum(ws[ord]) ./ sum(ws)
        i90 = findfirst(>=(0.90), cw); x90 = xs[ord[i90]]
        @printf("  %3d %8d %10.4f %10.4f %10.4f %10.4f\n", l, length(xs), xagg/k, maximum(xs)/k, x90/k, 0.5/(maximum(xs)/k))
    end
end

for (k,q,pa,pb) in [(8,5,0,0),(10,6,0,0),(12,7,0,0),(13,7,0,0)]
    probe(k,q,pa,pb)
end
