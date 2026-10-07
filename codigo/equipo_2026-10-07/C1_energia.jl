# C1: estadístico agregado de diferencias de filas en aristas, sin imports.
using Printf

function edge_energy(rows)
    multiplicities = Dict{UInt64,Int}()
    fibers = Dict{UInt64,Int}()
    for row in rows
        multiplicities[row]=get(multiplicities,row,0)+1
    end
    n=length(rows)
    for y in 1:n, z in y+1:n
        rows[y] & (UInt64(1)<<(z-1)) != 0 || continue
        difference=rows[y]⊻rows[z]
        @assert difference!=0
        fibers[difference]=get(fibers,difference,0)+1
    end
    edges=sum(values(fibers));energy=sum(x*x for x in values(fibers))
    peak=isempty(fibers) ? 0 : maximum(values(fibers))
    edges,energy,peak,maximum(values(multiplicities))
end

function main()
    length(ARGS)==1 || error("Uso C1_energia.jl log")
    open(ARGS[1],"w") do io
        for line in eachline("codigo/equipo_2026-10-07/C1_gnp.log")
            startswith(line,"GNP ") || continue
            fields=Dict(split(token,'=';limit=2) for token in split(line)[2:end])
            rows=parse.(UInt64,split(fields["rows"],','))
            e,E,peak,mu=edge_energy(rows);F=parse(Int,fields["F"])
            @assert 2peak<=mu*F && 2E<=mu*F*e
            @printf(io,"ENERGY n=%d seed=%s F=%d e=%d E=%d peak=%d mu=%d Gamma=%.8f\n",
                length(rows),fields["seed"],F,e,E,peak,mu,e==0 ? 0.0 : E/e)
            flush(io)
        end
    end
end

main()
