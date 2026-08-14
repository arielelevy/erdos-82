# p1_puro_seq en VERSION FLOAT64 + clave UInt128: para k = 23..26 sin OOM. 2026-08-14.
# El BigInt explotaba (31.5 GB en k=23). Aca: conteo en Float64 (2^253 << 2^1024, error
# relativo ~1e-13, sobra para 4 digitos del ratio) y clave empaquetada 5 bits/grado.
# VALIDACION OBLIGATORIA: reproducir el ratio exacto BigInt en k = 12, 16, 20 a >= 6 digitos.

const MEMOF = Dict{UInt128,Float64}()

function packkey(dd::Vector{Int})::UInt128
    key = UInt128(0)
    for v in dd
        key = (key << 5) | UInt128(v)
    end
    key
end

function ngraf_f(d::Vector{Int})::Float64
    dd = sort(d, rev = true)
    while !isempty(dd) && dd[end] == 0
        pop!(dd)
    end
    isempty(dd) && return 1.0
    (dd[1] > length(dd) - 1) && return 0.0
    isodd(sum(dd)) && return 0.0
    key = packkey(dd)
    v = get(MEMOF, key, -1.0)
    v >= 0 && return v
    r = dd[1]; resto = dd[2:end]
    vals = unique(resto)
    cnt = [count(==(x), resto) for x in vals]
    nc = length(vals)
    tot = 0.0
    pick = zeros(Int, nc)
    function rec(j::Int, falta::Int)
        if j > nc
            falta != 0 && return
            nuevo = Int[]
            mult = 1.0
            for t in 1:nc
                mult *= binomial(cnt[t], pick[t])
                for _ in 1:pick[t]; push!(nuevo, vals[t] - 1); end
                for _ in 1:(cnt[t] - pick[t]); push!(nuevo, vals[t]); end
            end
            any(<(0), nuevo) && return
            tot += mult * ngraf_f(nuevo)
            return
        end
        for c in 0:min(cnt[j], falta)
            pick[j] = c
            rec(j + 1, falta - c)
        end
        pick[j] = 0
    end
    rec(1, r)
    MEMOF[key] = tot
    tot
end

function nivel_kf(k::Int)
    NUM = 0.0; DEN = 0.0
    est = [(a, b, lo) for a in 0:1, b in 0:1, lo in (true, false)][:]
    ne = length(est)
    lfact = [Float64(log(factorial(big(i)))) for i in 0:k]
    for pa in 0:1, pb in 0:1
        sg_tau0 = pa == 1 ? -1.0 : 1.0
        for q in 0:(2k)
            alpha = q - pa; beta = q - pb; L = q + 1 - pa - pb
            (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
            degof = [q + (lo ? 0 : 1) - a - b for (a, b, lo) in est]
            ok_e = [0 <= degof[j] <= k - 1 for j in 1:ne]
            cnts = zeros(Int, ne)
            function rec(j::Int, falta::Int, sa::Int, sb::Int, sl::Int)
                if j == ne
                    cnts[ne] = falta
                    falta > 0 && !ok_e[ne] && return
                    (a8, b8, l8) = est[ne]
                    SA = sa + falta * a8; SB = sb + falta * b8; SL = sl + falta * (l8 ? 1 : 0)
                    for j1 in 1:ne
                        ok_e[j1] || continue
                        (a1, b1, l1) = est[j1]
                        (SA + a1 == alpha && SB + b1 == beta && SL + (l1 ? 1 : 0) == L) || continue
                        d1 = degof[j1]
                        dv = Int[d1]
                        llm = lfact[k+0]
                        llm = lfact[k]           # (k-1)!
                        for t in 1:ne
                            llm -= lfact[cnts[t]+1]
                            for _ in 1:cnts[t]; push!(dv, degof[t]); end
                        end
                        isodd(sum(dv)) && continue
                        Ng = ngraf_f(dv)
                        Ng == 0.0 && continue
                        w = exp(llm + log(Ng))
                        sg = ((alpha - a1 + d1) & 1) == 1 ? -1.0 : 1.0
                        NUM += sg_tau0 * sg * w
                        DEN += w
                    end
                    return
                end
                if !ok_e[j]
                    cnts[j] = 0; rec(j + 1, falta, sa, sb, sl); return
                end
                (aj, bj, lj) = est[j]
                for c in 0:falta
                    cnts[j] = c
                    rec(j + 1, falta - c, sa + c * aj, sb + c * bj, sl + c * (lj ? 1 : 0))
                end
                cnts[j] = 0
            end
            rec(1, k - 1, 0, 0, 0)
        end
    end
    (abs(NUM), DEN)
end

function main()
    EX = Dict(12 => 0.0548563, 16 => 0.0457026, 20 => 0.0389301, 22 => 0.0422881)
    ks = length(ARGS) >= 1 ? [parse(Int, x) for x in split(ARGS[1], ",")] : [12, 16, 20]
    println("== seq FLOAT64: validacion contra BigInt, despues k grande ==")
    for k in ks
        t0 = time()
        n, d = nivel_kf(k)
        r = n / d
        e = get(EX, k, NaN)
        println(" k=", k, "  ratio=", round(r, digits = 7),
                isnan(e) ? "" : "  (exacto $(e), dif rel $(round(abs(r-e)/e, sigdigits=2)))",
                "  tasa=", round(r^(1 / (k - 1)), digits = 4),
                "  (", round(time() - t0, digits = 1), " s, memo=", length(MEMOF), ")")
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
