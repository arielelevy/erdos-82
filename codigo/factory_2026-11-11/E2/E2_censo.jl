# E2_censo.jl — censo exhaustivo de cografos por cotrees canónicos con el DP de perfiles.
# Sólo se recorren los DISCONEXOS de cada orden (h y s son invariantes por complemento).
# Chequea E3f (h ≥ ⌈3n/5⌉ si s ≥ 2) y E3d (h_D ≥ ⌊n(D+1)/(s+1)⌋, 0 ≤ D ≤ s).
# uso: julia E2_censo.jl N
# Truco de memoria: se guardan tablas de conexos sólo hasta orden N−2; los disconexos de orden N
# con una componente de orden N−1 (= conexo de orden N−1 ⊔ K_1) se chequean al vuelo al visitar
# los disconexos de orden N−1.
include(joinpath(@__DIR__, "E2_lib.jl"))

const Parts = Vector{Tuple{Int8,Int32}}

function strcon(j, i, P, flip::Bool)
    j == 1 && return "1"
    inner = [strcon(Int(s), Int(q), P, !flip) for (s, q) in P[j][i]]
    (flip ? "U(" : "J(") * join(inner, ",") * ")"
end
strdis(parts, P) = "U(" * join([strcon(Int(s), Int(q), P, false) for (s, q) in parts], ",") * ")"
strjoin(parts, P) = "J(" * join([strcon(Int(s), Int(q), P, true) for (s, q) in parts], ",") * ")"

mutable struct Stat
    cnt::Int; viol3f::Int; viol3d::Int; minh::Int; ntight::Int
    minh_s::Dict{Int,Int}; tight::Vector{String}
end
Stat(n) = Stat(0, 0, 0, n, 0, Dict{Int,Int}(), String[])

function check!(st::Stat, T, descr)
    n = size(T, 2)
    st.cnt += 1
    (d, D0) = degrange(T); s = D0 - d
    hv = hvec(T)
    for D in 0:s
        if hv[D+1] < fld(n * (D + 1), s + 1)
            st.viol3d += 1
            st.viol3d <= 5 && println("VIOLACION E3d n=$n s=$s D=$D h_D=$(hv[D+1]) ", descr())
        end
    end
    if s >= 2
        h = hv[fld(s, 2)+1]
        need = cld(3n, 5)
        if h < need
            st.viol3f += 1
            println("VIOLACION E3f n=$n s=$s h=$h ", descr())
        end
        if h < st.minh; st.minh = h; end
        if h == need
            st.ntight += 1
            length(st.tight) < 8 && push!(st.tight, "s=$s " * descr())
        end
        if !haskey(st.minh_s, s) || h < st.minh_s[s]; st.minh_s[s] = h; end
    end
end

function report(n, st, t)
    println("n=$n disconexos=$(st.cnt) (cografos=$(2st.cnt)) viol_E3f=$(st.viol3f) viol_E3d=$(st.viol3d)  min_h(s>=2)=$(st.minh)  techo(3n/5)=$(cld(3n,5))  ajustados=$(st.ntight)  t=$(round(t,digits=1))s")
    println("   min h por s: ", join(["$s:$(st.minh_s[s])" for s in sort(collect(keys(st.minh_s)))], " "))
    for x in st.tight; println("   ajustado: ", x); end
    flush(stdout)
end

function main(N)
    Con = Vector{Vector{Matrix{Int8}}}(undef, N)
    P = Vector{Vector{Parts}}(undef, N)
    Con[1] = [k1table()]; P[1] = [Parts()]
    K1 = k1table()
    stN = Stat(N)
    t00 = time()
    for n in 2:N
        store = n <= N - 2
        newcon = Matrix{Int8}[]; newP = Parts[]
        st = n == N ? stN : Stat(n)
        parts = Parts()
        function visit(T)
            check!(st, T, () -> strdis(parts, P))
            if store
                push!(newcon, tcompl(T)); push!(newP, copy(parts))
            elseif n == N - 1
                # disconexo de orden N: (complemento de este) ⊔ K_1
                T2 = tunion(tcompl(T), K1)
                check!(stN, T2, () -> "U(" * strjoin(parts, P) * ",1)")
            end
        end
        function rec(rem, maxsz, maxidx, T)
            if rem == 0
                length(parts) >= 2 && visit(T)
                return
            end
            for sz in min(rem, maxsz):-1:1
                top = (sz == maxsz) ? min(maxidx, length(Con[sz])) : length(Con[sz])
                for i in top:-1:1
                    push!(parts, (Int8(sz), Int32(i)))
                    T2 = T === nothing ? Con[sz][i] : tunion(T, Con[sz][i])
                    rec(rem - sz, sz, i, T2)
                    pop!(parts)
                end
            end
        end
        t0 = time()
        rec(n, n == N ? max(N - 2, 1) : n - 1, typemax(Int), nothing)
        if store; Con[n] = newcon; P[n] = newP; end
        report(n, st, time() - t0)
    end
    println("FIN N=$N  total=$(round(time()-t00,digits=1))s")
end
main(parse(Int, ARGS[1]))
