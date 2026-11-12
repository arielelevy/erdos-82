# Frente D2 -- arma las tablas a partir de los logs del recocido.
#   julia D2_tabla.jl <dir_datos> [dir_censo_D]
# Lee <dir_datos>/recocido_*.log (lineas ARCH / FIN / FONLY / SINARRANQUE) y, si existe,
# <dir_datos>/cert_candidatos.csv (salida de D2_certifica.py). Escribe:
#   candidatos.inst  (id n h F hexrows)  -> entrada de D2_certifica.py
#   candidatos.csv   (todo lo exacto por B&B de Julia)
#   tablas.md
include(joinpath(@__DIR__, "D2_lib.jl"))

function parse_g6(s::AbstractString)
    b = [Int(c) - 63 for c in s]
    n = b[1]
    adj = zeros(M, n)
    k = 0
    for j in 2:n, i in 1:j-1
        byte = b[2+k÷6]; bitv = (byte >> (5 - k % 6)) & 1
        bitv == 1 && flip!(adj, i, j)
        k += 1
    end
    return adj, n
end
kv(ln) = Dict(split(t, "=", limit=2)[1] => split(t, "=", limit=2)[2] for t in split(ln) if occursin("=", t))
estratos(n) = [("A: s=2-3", 2, 3), ("B: s=4-7", 4, 7), ("C: s>=8", 8, n - 1), ("Q: s>=n/4", cld(n, 4), n - 1)]
const TOPE = Dict(12 => 5, 16 => 5, 20 => 6, 24 => 7, 28 => 7)

function main()
    dir = ARGS[1]
    arch = Dict{Tuple{Char,Int,Int},Tuple{Int,Int,Vector{M}}}()     # (clase, n, spread) -> (h, nopt, adj)
    fonly = Dict{Tuple{Int,Char},Vector{Tuple{Int,Int,Vector{M}}}}() # (n, estr) -> [(Fmin, spread, adj)]
    fins = Dict{Tuple{Char,Int,Char},Vector{Tuple{Int,Int}}}()       # (clase, n, estr) -> [(h final, spread)]
    sinarr = Dict{Tuple{Int,Char},Int}()
    presup = Dict{Int,Int}()
    for f in sort(readdir(dir))
        (startswith(f, "recocido") && endswith(f, ".log")) || continue
        for ln in eachline(joinpath(dir, f))
            if startswith(ln, "ARCH")
                d = kv(ln); cl = d["clase"][1]; n = parse(Int, d["n"]); s = parse(Int, d["spread"])
                h = parse(Int, d["h"]); c = parse(Int, d["nopt"]); key = (cl, n, s)
                if !haskey(arch, key) || (h, c) < (arch[key][1], arch[key][2])
                    arch[key] = (h, c, parse_hexrows(d["g"]))
                end
            elseif startswith(ln, "FONLY")
                d = kv(ln); n = parse(Int, d["n"]); e = d["estr"][1]
                push!(get!(fonly, (n, e), []), (parse(Int, d["Fmin"]), parse(Int, d["spread"]), parse_hexrows(d["g"])))
            elseif startswith(ln, "FIN")
                d = kv(ln); n = parse(Int, d["n"])
                push!(get!(fins, (d["clase"][1], n, d["estr"][1]), []), (parse(Int, d["h"]), parse(Int, d["spread"])))
                presup[n] = parse(Int, d["pasos"])
            elseif startswith(ln, "SINARRANQUE")
                d = kv(ln); k = (parse(Int, d["n"]), d["estr"][1]); sinarr[k] = get(sinarr, k, 0) + 1
            end
        end
    end
    ns = sort(unique(k[2] for k in keys(arch)))
    cert = Dict{String,Vector{String}}()
    cf = joinpath(dir, "cert_candidatos.csv")
    if isfile(cf)
        for ln in eachline(cf)
            t = split(ln, ","); cert[t[1]] = t
        end
    end
    io = open(joinpath(dir, "tablas.md"), "w")
    ci = open(joinpath(dir, "candidatos.inst"), "w")
    cc = open(joinpath(dir, "candidatos.csv"), "w")
    println(cc, "id,clase,n,spread,D,h,nopt,ret,exceso_n,F,F1,F1_sobre_F,m,primo,mindist,omega,alpha,g")
    rows = Dict{Tuple{Char,Int,Int},NamedTuple}()
    for key in sort(collect(keys(arch)))
        (cl, n, s) = key; (h, c, adj) = arch[key]
        # re-verificacion desde cero del objeto del enunciado
        s2, D, h2, c2, _ = halving(adj, n)
        (s2 == s && h2 == h) || error("inconsistencia en $key: log (s=$s,h=$h) recomputado (s=$s2,h=$h2)")
        F = Fmax(adj, n); F1 = F1max(adj, n)
        cl == 'H' && F > TOPE[n] && error("F > tope en $key")
        pr = is_prime(adj, n)[1]; md = mindist_of(adj, n); om, al = hom_numbers(adj, n)
        id = "$(cl)_n$(n)_s$(s)_h$(h)_$(string(sum(UInt64(i) * a for (i, a) in enumerate(adj)) % UInt64(65521), base=16))"   # incluye huella del grafo: un certificado nunca se atribuye a otro host
        rows[key] = (id=id, D=D, h=h, c=c2, F=F, F1=F1, pr=pr, md=md, om=om, al=al, m=nedges(adj))
        println(cc, "$id,$cl,$n,$s,$D,$h,$c2,$(round(h / n, digits=4)),$(round((h / n - 0.5) * n, digits=2)),$F,$F1,$(round(F1 / F, digits=3)),$(nedges(adj)),$(pr ? 1 : 0),$md,$om,$al,$(hexrows(adj))")
        println(ci, "$id $n $h $F $(hexrows(adj))")
    end
    close(cc); close(ci)
    certtxt(id) = haskey(cert, id) ? (cert[id][7] == "None" ? "h DESCARTADO" : "h=$(cert[id][7])") * (cert[id][9] == "None" ? ", F DESCARTADO" : ", F=$(cert[id][9])") * (cert[id][11] == "None" ? "" : ", F1=$(cert[id][11])") : "sin certificar"

    println(io, "# D2 -- tablas del recocido (generado por D2_tabla.jl)\n")
    println(io, "Presupuesto por corrida (pasos): ", join(("n=$n: $(get(presup, n, 0))" for n in ns), ", "), ". Topes de F: ", join(("n=$n: $(TOPE[n])" for n in ns), ", "), ".\n")
    for (cl, tit) in (('H', "Clase H: minimo de h hallado con F <= tope"), ('C', "Clase C (control de poder): minimo de h hallado SIN restriccion de F"))
        println(io, "## $tit, por n y estrato de spread\n")
        println(io, "| n | estrato | spread del minimo | h min | retencion | (ret-1/2)*n | F | F^{<=1} | F^{<=1}/F | primo | mindist | omega/alpha | CP-SAT |")
        println(io, "|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for n in ns, (nm, lo, hi) in estratos(n)
            ks = [k for k in keys(rows) if k[1] == cl && k[2] == n && lo <= k[3] <= hi]
            if isempty(ks)
                println(io, "| $n | $nm | — | no hallado | | | | | | | | | |")
                continue
            end
            hm = minimum(rows[k].h for k in ks)
            kk = sort([k for k in ks if rows[k].h == hm])
            k = kk[1]; r = rows[k]
            println(io, "| $n | $nm | $(join((string(q[3]) for q in kk), ",")) | $hm | $(round(hm / n, digits=3)) | $(round(hm - n / 2, digits=1)) | $(r.F) | $(r.F1) | $(round(r.F1 / r.F, digits=2)) | $(r.pr ? "si" : "no") | $(r.md) | $(r.om)/$(r.al) | $(certtxt(r.id)) |")
        end
        println(io)
        println(io, "### $tit, por spread exacto\n")
        println(io, "| n | spread | D | h min | ret | (ret-1/2)*n | nopt | F | F^{<=1} | primo | mindist | omega/alpha | m | CP-SAT |")
        println(io, "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for key in sort([k for k in keys(rows) if k[1] == cl])
            r = rows[key]; n = key[2]
            println(io, "| $n | $(key[3]) | $(r.D) | $(r.h) | $(round(r.h / n, digits=3)) | $(round(r.h - n / 2, digits=1)) | $(r.c) | $(r.F) | $(r.F1) | $(r.pr ? "si" : "no") | $(r.md) | $(r.om)/$(r.al) | $(r.m) | $(certtxt(r.id)) |")
        end
        println(io)
        println(io, "### $tit: h final de cada corrida, por estrato pedido (min / mediana / max sobre semillas)\n")
        println(io, "| n | estrato pedido | corridas | h final min | mediana | max | sin arranque |")
        println(io, "|---|---|---|---|---|---|---|")
        for n in ns, e in ('A', 'B', 'C', 'Q', 'Z')
            v = sort([x[1] for x in get(fins, (cl, n, e), [])])
            sa = cl == 'H' ? get(sinarr, (n, e), 0) : 0
            isempty(v) ? println(io, "| $n | $e | 0 | — | — | — | $sa |") :
            println(io, "| $n | $e | $(length(v)) | $(v[1]) | $(v[(length(v)+1)÷2]) | $(v[end]) | $sa |")
        end
        println(io)
    end
    println(io, "## Solo-F: F minimo hallado (estrato '-' = sin restriccion de spread = control de poder)\n")
    println(io, "| n | estrato | corridas | F min hallado | #corridas que lo alcanzan | spread de esos | F^{<=1} de esos | F^{<=1}/F |")
    println(io, "|---|---|---|---|---|---|---|---|")
    fi = open(joinpath(dir, "fmin.inst"), "w")
    for key in sort(collect(keys(fonly)))
        v = fonly[key]; fm = minimum(x[1] for x in v); w = [x for x in v if x[1] == fm]
        f1 = [F1max(x[3], key[1]) for x in w]
        println(io, "| $(key[1]) | $(key[2]) | $(length(v)) | $fm | $(length(w)) | $(join(sort([x[2] for x in w]), ",")) | $(join(sort(f1), ",")) | $(round(minimum(f1) / fm, digits=2))–$(round(maximum(f1) / fm, digits=2)) |")
        for (i, x) in enumerate(w)
            println(fi, "F_n$(key[1])_$(key[2] == '-' ? "libre" : string(key[2]))_$i $(key[1]) -1 $fm $(hexrows(x[3]))")
        end
    end
    close(fi)
    println(io)
    # censo de D: F^{<=1} contra F
    if length(ARGS) >= 2
        println(io, "## Censo de D (n <= 10): F^{<=1} contra F\n")
        println(io, "| n | grupo | grafos | F: distribucion | F^{<=1}: distribucion | F^{<=1}/F min / media / max | F^{<=1} - F: distribucion |")
        println(io, "|---|---|---|---|---|---|---|")
        dist(v) = join(("$a: $(count(==(a), v))" for a in sort(unique(v))), " · ")
        for n in 6:9
            f = joinpath(ARGS[2], "censo_n$n.csv"); isfile(f) || continue
            hdr = split(readline(f), ","); ig = findfirst(==("g6"), hdr); iF = findfirst(==("F"), hdr); ih = findfirst(==("h"), hdr); is = findfirst(==("spread"), hdr)
            Fs = Int[]; F1s = Int[]; hs = Int[]; ss = Int[]
            for (k, ln) in enumerate(eachline(f))
                k == 1 && continue
                t = split(ln, ","); adj, nn = parse_g6(t[ig])
                F = parse(Int, t[iF]); Fmax(adj, nn) == F || error("F del censo no coincide: $(t[ig])")
                push!(Fs, F); push!(F1s, F1max(adj, nn)); push!(hs, parse(Int, t[ih])); push!(ss, parse(Int, t[is]))
            end
            fmin = minimum(Fs)
            for (nm, sel) in (("todos", trues(length(Fs))), ("F = f(n) = $fmin", Fs .== fmin), ("F = f(n), spread >= 2", (Fs .== fmin) .& (ss .>= 2)), ("h minimo (extremales del halving)", (ss .>= 2) .& (hs .== minimum(hs[ss.>=2]))))
                a = Fs[sel]; b = F1s[sel]; q = b ./ a
                println(io, "| $n | $nm | $(length(a)) | $(dist(a)) | $(dist(b)) | $(round(minimum(q), digits=2)) / $(round(sum(q) / length(q), digits=2)) / $(round(maximum(q), digits=2)) | $(dist(b .- a)) |")
            end
        end
        f = joinpath(ARGS[2], "extremales_n10.csv")
        if isfile(f)
            hdr = split(readline(f), ","); ig = findfirst(==("g6"), hdr); iF = findfirst(==("F"), hdr); igr = findfirst(==("grupo"), hdr)
            Fs = Int[]; F1s = Int[]
            for (k, ln) in enumerate(eachline(f))
                k == 1 && continue
                t = split(ln, ","); t[igr] == "todos" || continue
                adj, nn = parse_g6(t[ig]); push!(Fs, parse(Int, t[iF])); push!(F1s, F1max(adj, nn))
            end
            q = F1s ./ Fs
            println(io, "| 10 | h minimo (extremales del halving) | $(length(Fs)) | $(dist(Fs)) | $(dist(F1s)) | $(round(minimum(q), digits=2)) / $(round(sum(q) / length(q), digits=2)) / $(round(maximum(q), digits=2)) | $(dist(F1s .- Fs)) |")
        end
        println(io)
    end
    close(io)
    println("ok: ", length(rows), " candidatos")
end
main()
