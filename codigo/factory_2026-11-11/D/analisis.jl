# Frente D -- analisis del censo. Uso: julia analisis.jl SALIDA.md DIR_n4 DIR_n5 ... (un directorio por n, en orden n=4..)
# Lee tabla_n{n}.csv (contingencia exacta sobre TODAS las clases de isomorfismo) y extremales_n{n}.csv.
# Todo estratificado por n; nada pooled.
include(joinpath(@__DIR__, "censo_lib.jl"))
using Printf

struct Row
    spread::Int; F::Int; h::Int; prime::Int; twin::Int; mindist::Int; maxmod::Int; dhalf::Int; dquart::Int; m::Int; c::Int
end

function load(path)
    rows = Row[]
    for line in readlines(path)[2:end]
        f = parse.(Int, split(line, ","))
        push!(rows, Row(f[2], f[3], f[4], f[5], f[6], f[7], f[8], f[9], f[10], f[11], f[12]))
    end
    return rows
end

cnt(rows) = sum(r.c for r in rows; init=0)
frac(rows, pred) = (t = cnt(rows); t == 0 ? NaN : sum(r.c for r in rows if pred(r); init=0) / t)
mean(rows, f) = (t = cnt(rows); t == 0 ? NaN : sum(r.c * f(r) for r in rows; init=0.0) / t)
function wmedian_h(rows)
    t = cnt(rows)
    hs = sort(unique(r.h for r in rows))
    acc = 0
    for h in hs
        acc += sum(r.c for r in rows if r.h == h)
        if 2 * acc >= t
            return h
        end
    end
    return hs[end]
end
function pearson(rows, fx, fy)
    t = cnt(rows)
    t == 0 && return NaN
    mx = mean(rows, fx); my = mean(rows, fy)
    sxy = sum(r.c * (fx(r) - mx) * (fy(r) - my) for r in rows)
    sxx = sum(r.c * (fx(r) - mx)^2 for r in rows)
    syy = sum(r.c * (fy(r) - my)^2 for r in rows)
    (sxx == 0 || syy == 0) && return NaN
    return sxy / sqrt(sxx * syy)
end
pct(x) = isnan(x) ? "--" : @sprintf("%.1f%%", 100x)
f2(x) = isnan(x) ? "--" : @sprintf("%.2f", x)
f3(x) = isnan(x) ? "--" : @sprintf("%.3f", x)

function group_line(io, label, n, rows)
    println(io, "| ", label, " | ", cnt(rows), " | ", pct(frac(rows, r -> r.prime == 0)), " | ", pct(frac(rows, r -> r.twin == 1)),
        " | ", pct(frac(rows, r -> r.mindist <= 1)), " | ", pct(frac(rows, r -> r.prime == 0 || r.mindist <= 1)),
        " | ", f2(mean(rows, r -> r.mindist)), " | ", f2(mean(rows, r -> r.maxmod / n)),
        " | ", f2(mean(rows, r -> r.F)), " | ", f2(mean(rows, r -> r.F / log2(n))), " | ", f2(mean(rows, r -> r.F / r.dhalf)),
        " | ", f2(mean(rows, r -> r.spread)), " | ", f2(mean(rows, r -> 2 * r.m / (n * (n - 1)))), " |")
end
const GHEAD = "| grupo | hosts | con módulo | con gemelos | mindist≤1 | módulo o mindist≤1 | mindist medio | maxmod/n | F medio | λ=F/log₂n | F/dhalf | spread medio | densidad |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|"

function main()
    out = ARGS[1]
    dirs = ARGS[2:end]
    io = open(out, "w")
    summary = String[]
    crit = String[]
    for (i, d) in enumerate(dirs)
        n = 3 + i
        p = joinpath(d, "tabla_n$(n).csv")
        isfile(p) || continue
        all = load(p)
        hosts = [r for r in all if r.spread > 1]
        println(io, "\n## n = ", n, "\n")
        println(io, "Clases de isomorfismo: ", cnt(all), "; primos: ", sum(r.c for r in all if r.prime == 1),
            "; hosts con spread > 1: ", cnt(hosts), " (primos: ", sum(r.c for r in hosts if r.prime == 1; init=0), ").\n")
        hs = sort(unique(r.h for r in hosts))
        hmin = hs[1]
        hmed = wmedian_h(hosts)
        println(io, "### Distribución de la retención h/n (hosts con spread > 1)\n")
        println(io, replace(GHEAD, "| grupo |" => "| h (ret.) |"; count=1))
        for h in hs
            group_line(io, @sprintf("%d (%.3f)", h, h / n), n, [r for r in hosts if r.h == h])
        end
        group_line(io, "todos", n, hosts)
        println(io, "\n### Extremales (h = ", hmin, ", retención ", f3(hmin / n), ") contra control (h mediano = ", hmed, ", retención ", f3(hmed / n), ")\n")
        ext = [r for r in hosts if r.h == hmin]
        ctl = [r for r in hosts if r.h == hmed]
        println(io, GHEAD)
        group_line(io, "extremales", n, ext)
        group_line(io, "control (h mediano)", n, ctl)
        group_line(io, "todos los hosts", n, hosts)
        # control apareado por spread
        println(io, "\n### Estratos por spread: mínimo y mediana de h, y fracción con módulo en cada uno\n")
        println(io, "| spread | D | hosts | h mín | #h mín | con módulo (h mín) | mindist≤1 (h mín) | h mediano | con módulo (h mediano) | mindist≤1 (h mediano) | F medio (h mín) | F medio (h mediano) |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
        for s in sort(unique(r.spread for r in hosts))
            st = [r for r in hosts if r.spread == s]
            hm = minimum(r.h for r in st); hd = wmedian_h(st)
            a = [r for r in st if r.h == hm]; b = [r for r in st if r.h == hd]
            println(io, "| ", s, " | ", s >> 1, " | ", cnt(st), " | ", hm, " | ", cnt(a), " | ", pct(frac(a, r -> r.prime == 0)), " | ",
                pct(frac(a, r -> r.mindist <= 1)), " | ", hd, " | ", pct(frac(b, r -> r.prime == 0)), " | ", pct(frac(b, r -> r.mindist <= 1)),
                " | ", f2(mean(a, r -> r.F)), " | ", f2(mean(b, r -> r.F)), " |")
        end
        # primos
        pr = [r for r in hosts if r.prime == 1]
        println(io, "\n### Sólo hosts primos\n")
        if isempty(pr)
            println(io, "No hay hosts primos con spread > 1.")
        else
            println(io, "| h | hosts primos | mindist≤1 | mindist medio | F medio | F/dhalf | spread medio |\n|---|---|---|---|---|---|---|")
            for h in sort(unique(r.h for r in pr))
                g = [r for r in pr if r.h == h]
                println(io, "| ", h, " (", f3(h / n), ") | ", cnt(g), " | ", pct(frac(g, r -> r.mindist <= 1)), " | ", f2(mean(g, r -> r.mindist)),
                    " | ", f2(mean(g, r -> r.F)), " | ", f2(mean(g, r -> r.F / r.dhalf)), " | ", f2(mean(g, r -> r.spread)), " |")
            end
        end
        hminp = isempty(pr) ? -1 : minimum(r.h for r in pr)
        # retencion vs F
        println(io, "\n### Retención contra F (forma inversa de EST), dentro de n = ", n, "\n")
        println(io, "| F | λ=F/log₂n | hosts | h medio | retención media | h mín | fracción con h = h mín global | con módulo |\n|---|---|---|---|---|---|---|---|")
        for F in sort(unique(r.F for r in hosts))
            g = [r for r in hosts if r.F == F]
            println(io, "| ", F, " | ", f2(F / log2(n)), " | ", cnt(g), " | ", f2(mean(g, r -> r.h)), " | ", f3(mean(g, r -> r.h / n)), " | ",
                minimum(r.h for r in g), " | ", pct(frac(g, r -> r.h == hmin)), " | ", pct(frac(g, r -> r.prime == 0)), " |")
        end
        rho = pearson(hosts, r -> r.h, r -> r.F)
        # correlacion dentro de estratos de spread (promedio ponderado)
        num = 0.0; den = 0
        for s in unique(r.spread for r in hosts)
            st = [r for r in hosts if r.spread == s]
            c = pearson(st, r -> r.h, r -> r.F)
            if !isnan(c)
                num += c * cnt(st); den += cnt(st)
            end
        end
        rhos = den == 0 ? NaN : num / den
        rhop = pearson(pr, r -> r.h, r -> r.F)
        println(io, "\nPearson(h, F) sobre los hosts: ", f3(rho), "; promedio ponderado dentro de estratos de spread: ", f3(rhos),
            "; sólo primos: ", f3(rhop), ".")
        push!(summary, "| $n | $(cnt(all)) | $(cnt(hosts)) | $hmin/$n = $(f3(hmin/n)) | $(cnt(ext)) | $hmed/$n = $(f3(hmed/n)) | " *
                       (hminp < 0 ? "--" : "$hminp/$n = $(f3(hminp/n))") * " | " * (hminp < 0 ? "0" : string(cnt([r for r in pr if r.h == hminp]))) *
                       " | $(f2(mean(ext, r -> r.F))) | $(f2(mean(ctl, r -> r.F))) | $(f3(rho)) | $(f3(rhos)) |")
        push!(crit, "| $n | $(cnt(ext)) | $(pct(frac(ext, r -> r.prime == 0))) | $(pct(frac(ctl, r -> r.prime == 0))) | $(pct(frac(hosts, r -> r.prime == 0))) | " *
                    "$(pct(frac(ext, r -> r.twin == 1))) | $(pct(frac(ctl, r -> r.twin == 1))) | $(pct(frac(ext, r -> r.mindist <= 1))) | $(pct(frac(ctl, r -> r.mindist <= 1))) | " *
                    "$(pct(frac(ext, r -> r.prime == 0 || r.mindist <= 1))) | $(pct(frac(ctl, r -> r.prime == 0 || r.mindist <= 1))) |")
        # lista de extremales
        pe = joinpath(d, "extremales_n$(n).csv")
        if isfile(pe)
            lines = readlines(pe)[2:end]
            for grp in ("todos", "primos")
                L = [l for l in lines if startswith(l, grp * ",")]
                println(io, "\n### Lista de extremales, grupo «", grp, "» (", length(L), " grafos", length(L) > 30 ? "; se listan 30" : "", ")\n")
                println(io, "| graph6 | aristas | m | spread | F | h | #S ópt. | primo | maxmod | gem. V/F (clases) | mindist | dhalf | dquart |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
                for l in L[1:min(30, length(L))]
                    f = split(l, ",")
                    adj, nn = g6_to_adj(String(f[2]))
                    println(io, "| `", f[2], "` | ", nn <= 8 ? edges_str(adj, nn) : "(ver graph6)", " | ", f[4], " | ", f[7], " | ", f[8], " | ", f[10], " | ", f[12],
                        " | ", f[13] == "1" ? "sí" : "no", " | ", f[14], " | ", f[16], "/", f[17], " | ", f[19], " | ", f[21], " | ", f[22], " |")
                end
            end
        end
    end
    println(io, "\n## Resumen por n\n")
    println(io, "| n | clases | hosts spread>1 | retención mínima | #extremales | retención mediana | retención mínima entre primos | #primos extremales | F medio extremales | F medio control | Pearson(h,F) | ídem dentro de spread |\n|---|---|---|---|---|---|---|---|---|---|---|---|")
    foreach(s -> println(io, s), summary)
    println(io, "\n## Criterio de FACTORY §2 por n (extremales = h mínimo; control = h mediano)\n")
    println(io, "| n | #ext | con módulo: ext | ctl | todos | con gemelos: ext | ctl | mindist≤1: ext | ctl | módulo o mindist≤1: ext | ctl |\n|---|---|---|---|---|---|---|---|---|---|---|")
    foreach(s -> println(io, s), crit)
    close(io)
end
main()
