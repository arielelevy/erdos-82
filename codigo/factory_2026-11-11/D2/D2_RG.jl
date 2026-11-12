# Frente D2 -- halving exacto de R[G] (sustitucion lexicografica) con R regular chico y G de spread chico.
#   julia D2_RG.jl <salida.csv> [nodecap]
# R: C5 (= Paley 5), K_{3,3}, Petersen, Paley 9, Paley 13.  G: todas las clases de isomorfismo de orden 4 y 5
# con spread >= 2.  spread(R[G]) = spread(G) porque R es regular.
# Por instancia: h(R[G]) y F(R[G]) exactos por B&B (o "NA" si se agota nodecap: no es un valor), contra
# |R|*h(G) (cota inferior por copias: S = R[S_G]) y |R|*F(G) (idem para regulares).
# Tambien exporta las instancias a <salida>.inst para certificar por CP-SAT (D2_certifica.py).
include(joinpath(@__DIR__, "D2_lib.jl"))

function perms(n)
    n == 1 && return [[1]]
    out = Vector{Vector{Int}}()
    for p in perms(n - 1), k in 1:n
        q = copy(p); insert!(q, k, n); push!(out, q)
    end
    return out
end
function classes(n)      # representantes de las clases de isomorfismo de orden n
    pairs = [(i, j) for i in 1:n for j in i+1:n]
    idx = Dict(p => k - 1 for (k, p) in enumerate(pairs))
    ps = perms(n)
    seen = Set{Int}(); reps = Vector{Vector{M}}()
    for mask in 0:(1<<length(pairs))-1
        mask in seen && continue
        for p in ps
            m2 = 0
            for (k, (i, j)) in enumerate(pairs)
                if (mask >> (k - 1)) & 1 == 1
                    a, b = minmax(p[i], p[j]); m2 |= 1 << idx[(a, b)]
                end
            end
            push!(seen, m2)
        end
        push!(reps, graph_from_edges(n, [pairs[k] for k in 1:length(pairs) if (mask >> (k - 1)) & 1 == 1]))
    end
    return reps
end
edgestr(adj) = join(("$i-$j" for i in 1:length(adj) for j in i+1:length(adj) if (adj[i] >> (j - 1)) & 1 == 1), " ")

function main()
    out = ARGS[1]
    nodecap = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 300_000_000
    Rs = [("C5", cycle(5), 5), ("K33", k33(), 6), ("Paley9", paley9(), 9), ("Petersen", petersen(), 10), ("Paley13", paley(13), 13)]
    for (nm, R, r) in Rs
        lo, hi, s = degs_spread(R, r)
        s == 0 || error("$nm no es regular")
        println("# $nm orden $r grado $lo primo $(is_prime(R, r)[1]) F=$(Fmax(R, r)) omega,alpha=$(hom_numbers(R, r))")
    end
    Gs = Tuple{Vector{M},Int}[]
    if length(ARGS) >= 3          # lista de G en graph6 (una por linea): extremales del censo de D
        for ln in eachline(ARGS[3])
            isempty(strip(ln)) && continue
            push!(Gs, parse_g6(strip(ln)))
        end
    else
        for g in (4, 5), G in classes(g)
            spread_of(G, g) >= 2 && push!(Gs, (G, g))
        end
    end
    println("# G: $(length(Gs)) grafos")
    io = open(out, "w"); ii = open(out * ".inst", "w")
    println(io, "R,r,G_aristas,g,sG,D,hG,FG,F1G,orden,h,h_copias,ret,retG,F,F_copias,F1,nodos_h,seg")
    flush(io)
    for (G, g) in Gs
        sG, D, hG, _, _ = halving(G, g)
        FG = Fmax(G, g); F1G = F1max(G, g)
        for (nm, R, r) in Rs
            r * g <= 64 || continue
            H, n = lexprod(R, r, G, g)
            spread_of(H, n) == sG || error("spread")
            t0 = time()
            # incumbente: copias
            h, hm, bb = win_max(H, n, D; init=r * hG - 1, nodecap=nodecap)
            hs = bb.aborted ? "NA" : string(h)
            F, _, bbF = win_max(H, n, 0; init=r * FG - 1, nodecap=nodecap)
            Fs = bbF.aborted ? "NA" : string(F)
            F1, _, bb1 = D == 1 ? (h, hm, bb) : win_max(H, n, 1; init=r * F1G - 1, nodecap=nodecap)
            F1s = bb1.aborted ? "NA" : string(F1)
            println(io, "$nm,$r,$(edgestr(G)),$g,$sG,$D,$hG,$FG,$F1G,$n,$hs,$(r*hG),$(bb.aborted ? "NA" : round(h / n, digits=4)),$(round(hG / g, digits=4)),$Fs,$(r*FG),$F1s,$(bb.nodes),$(round(time() - t0, digits=1))")
            flush(io)
            println(ii, "RG_$(nm)_g$(g)_$(replace(edgestr(G), " " => "_")) $n $(bb.aborted ? -1 : h) $(bbF.aborted ? -1 : F) $(hexrows(H))")
            flush(ii)
        end
    end
    close(io); close(ii)
end
main()
