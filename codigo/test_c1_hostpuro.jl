E = Dict(6=>1.913269,7=>1.097071,8=>1.103760,9=>0.970696,10=>0.961785,
         11=>0.989810,12=>1.006016,13=>1.006365,14=>1.001722)
ys = collect(8:14)
d = [abs(E[y]-1) for y in ys]
println("Test de (C1) sobre el HOST PURO, donde Psi-q esta PROBADO y los valores son EXACTOS:")
for i in eachindex(ys)
    println("  y=", ys[i], "  |Psi_3 - 1| = ", round(d[i], digits=4))
end
mono = all(d[i] >= d[i+1] for i in 1:(length(d)-1))
println()
println("  (C1) 'decreciente en y >= 8' sobre el host puro EXACTO: ", mono ? "CUMPLE" : "FALLA")
for i in 1:(length(d)-1)
    if d[i] < d[i+1]
        println("      SUBE en y=", ys[i], " -> ", ys[i+1], "  (", round(d[i],digits=4),
                " -> ", round(d[i+1],digits=4), ")")
    end
end
