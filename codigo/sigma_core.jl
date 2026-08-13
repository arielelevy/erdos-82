# Nucleo de verificar_TD_sigma_curva.py portado a Julia (2026-08-13).
# Alcance: host perezoso + perfiles_core + muestrea_J0. El analisis S1-S7 se queda
# en Python (spec: documentos/port_sigma_julia_2026-08-13.md).
#
# NO USAR hasta pasar la regla de aceptacion celda por celda de la spec.

const M64 = typemax(UInt64)
const K1 = 0x9E3779B97F4A7C15
const K2 = 0xC2B2AE3D27D4EB4F

@inline function mix(x::UInt64)
    x ⊻= x >> 30
    x *= 0xBF58476D1CE4E5B9
    x ⊻= x >> 27
    x *= 0x94D049BB133111EB
    x ⊻= x >> 31
    x
end

struct Host
    m::Int
    seed::UInt64
    tipo::Symbol      # :gnp | :twin
    ncl::Int
end

@inline function adj(H::Host, u::Int, v::Int)::Int
    u == v && return 0
    a, b = u < v ? (u, v) : (v, u)
    h = mix((UInt64(a) * K1) ⊻ (UInt64(b) * K2) ⊻ (H.seed * 0x9E3779B1))
    if H.tipo === :gnp
        Int(h & 1)
    elseif H.tipo === :spread
        pu = a < H.m ÷ 2 ? 0.30 : 0.70
        pv = b < H.m ÷ 2 ? 0.30 : 0.70
        ((h >> 11) / 9007199254740992.0 < (pu + pv) / 2) ? 1 : 0
    else
        cu, cv = a % H.ncl, b % H.ncl
        if cu == cv
            Int(h & 1)
        else
            hb = mix((UInt64(min(cu,cv)) * K1) ⊻ (UInt64(max(cu,cv)) * K2) ⊻ H.seed)
            Int(hb & 1)
        end
    end
end

"Perfiles admisibles de F = J0 ++ R (Lema Pi). Calco 1:1 de perfiles_core."
function perfiles_core(H::Host, J0::Vector{Int}, degJ::Vector{Int},
                       ua0::Vector{Int}, ub0::Vector{Int}, R::Vector{Int},
                       a::Int, b::Int)
    w = length(J0); nr = length(R); kk = w + nr
    deg = Vector{Int}(undef, kk)
    @inbounds for i in 1:w; deg[i] = degJ[i]; end
    @inbounds for i in (w+1):kk; deg[i] = 0; end
    @inbounds for i in 1:nr, j in (i+1):nr
        if adj(H, R[i], R[j]) == 1
            deg[w+i] += 1; deg[w+j] += 1
        end
    end
    @inbounds for i in 1:w, j in 1:nr
        if adj(H, J0[i], R[j]) == 1
            deg[i] += 1; deg[w+j] += 1
        end
    end
    ua = Vector{Int}(undef, kk); ub = Vector{Int}(undef, kk)
    @inbounds for i in 1:w; ua[i] = ua0[i]; ub[i] = ub0[i]; end
    @inbounds for j in 1:nr
        ua[w+j] = adj(H, R[j], a); ub[w+j] = adj(H, R[j], b)
    end
    alpha = sum(ua); beta = sum(ub)
    out = Tuple{Vector{Int},Int,Int,Int}[]
    pis = Vector{Int}(undef, kk)
    for pa in 0:1, pb in 0:1
        q = alpha + pa
        beta + pb != q && continue
        ok = true; s = 0
        @inbounds for i in 1:kk
            t = q + 1 - (deg[i] + ua[i] + ub[i])
            if t != 0 && t != 1
                ok = false; break
            end
            pis[i] = t; s += t
        end
        (!ok || s + pa + pb != q + 1) && continue
        push!(out, (copy(pis), pa, pb, alpha))
    end
    out
end

"Perfiles del core F sin mascaras (calco de perfiles_local). Solo para el control G0."
function perfiles_local(H::Host, F::Vector{Int}, a::Int, b::Int)
    k = length(F)
    degF = zeros(Int, k)
    @inbounds for i in 1:k, j in (i+1):k
        if adj(H, F[i], F[j]) == 1; degF[i] += 1; degF[j] += 1; end
    end
    ua = [adj(H, u, a) for u in F]
    ub = [adj(H, u, b) for u in F]
    alpha = sum(ua); beta = sum(ub)
    out = Tuple{Vector{Int},Int,Int,Int}[]
    for pa in 0:1, pb in 0:1
        q = alpha + pa
        beta + pb != q && continue
        pis = Int[]; ok = true
        for i in 1:k
            t = q + 1 - (degF[i] + ua[i] + ub[i])
            if t != 0 && t != 1; ok = false; break; end
            push!(pis, t)
        end
        (!ok || sum(pis) + pa + pb != q + 1) && continue
        push!(out, (pis, pa, pb, q))
    end
    out
end

"[t^w] (1+t)^{k-L}(1-t)^L. Entero exacto."
function kraw(w::Int, L::Int, k::Int)
    s = 0
    for i in 0:min(w, L)
        (0 <= w - i <= k - L) || continue
        s += (isodd(i) ? -1 : 1) * binomial(L, i) * binomial(k - L, w - i)
    end
    s
end

"G0 (nucleo equivalente) y G2 (Krawtchouk), tolerancia CERO. NO consume RNG."
function control_G0_G2!(H::Host, J0::Vector{Int}, R::Vector{Int}, a::Int, b::Int, k::Int,
                        Pi::Vector{Tuple{Vector{Int},Int,Int,Int}}, chk::Vector{Int})
    chk[1] += 1
    F = vcat(J0, R)
    Pl = perfiles_local(H, F, a, b)
    A = sort([(p[1], p[2], p[3]) for p in Pi])
    B = sort([(p[1], p[2], p[3]) for p in Pl])
    A != B && (chk[3] += 1)
    for (pis, pa, pb, alpha) in Pi
        L = sum(pis)
        acc = zeros(Int, k + 1)
        for sub in 0:((1 << k) - 1)
            par = 0; ww = 0
            for i in 1:k
                if (sub >> (i - 1)) & 1 == 1
                    ww += 1; par ⊻= pis[i]
                end
            end
            acc[ww+1] += par != 0 ? -1 : 1
        end
        for ww in 0:k
            acc[ww+1] != kraw(ww, L, k) && (chk[4] += 1)
        end
        if k >= 2 * L
            sum(abs(kraw(ww, L, k)) for ww in 0:k) > 2.0^(k - L) && (chk[5] += 1)
        end
        chk[6] += 1
    end
end

"Calco de muestrea_J0. Devuelve nothing si no junta cores. chk: [tests,tope,G0,G2id,G2cota,perfiles]."
function muestrea_J0(H::Host, a::Int, b::Int, c::Int, k::Int, z::Int,
                     J0::Vector{Int}, rng, n_comp::Int, max_draws::Int,
                     chk::Union{Nothing,Vector{Int}} = nothing)
    w = length(J0)
    degJ = zeros(Int, w)
    @inbounds for i in 1:w, j in (i+1):w
        if adj(H, J0[i], J0[j]) == 1
            degJ[i] += 1; degJ[j] += 1
        end
    end
    ua0 = [adj(H, u, a) for u in J0]
    ub0 = [adj(H, u, b) for u in J0]
    w_in = count(u -> adj(H,a,u) != adj(H,c,u), J0)
    need_in = z - w_in
    need_out = (k - z) - (w - w_in)
    (need_in < 0 || need_out < 0) && return nothing
    prohib = Set(J0); push!(prohib, a); push!(prohib, b); push!(prohib, c)
    m = H.m

    SA = zeros(Int,4); SB = zeros(Int,4); T = zeros(Int,4); Q = zeros(Int,4)
    TpA = 0; TpB = 0; nA = 0; nB = 0; ncomp = 0; ndraw = 0
    s_alpha = 0; s_pb = 0; s_npi = 0
    R = Int[]
    while ncomp < n_comp && ndraw < max_draws
        ndraw += 1
        empty!(R); ok = true
        for (lado, need) in ((1, need_in), (0, need_out))
            t = 0; tries = 0
            while t < need
                tries += 1
                if tries > 500; ok = false; break; end
                v = rand(rng, 0:(m-1))
                (v in prohib || v in R) && continue
                if (adj(H,a,v) != adj(H,c,v) ? 1 : 0) == lado
                    push!(R, v); t += 1
                end
            end
            ok || break
        end
        ok || continue
        Pi = perfiles_core(H, J0, degJ, ua0, ub0, R, a, b)
        if chk !== nothing && chk[1] < chk[2]
            control_G0_G2!(H, J0, R, a, b, k, Pi, chk)
        end
        isempty(Pi) && continue
        ncomp += 1
        s = zeros(Int,4)
        for (pis, pa, pb, alpha) in Pi
            par = 0
            @inbounds for i in 1:w; par ⊻= pis[i]; end
            s_alpha += alpha; s_pb += pb; s_npi += 1
            for tau in 0:3
                bit = par ⊻ ((tau & 1) & pa) ⊻ (((tau >> 1) & 1) & pb)
                s[tau+1] += bit != 0 ? -1 : 1
            end
        end
        npi = length(Pi)
        if isodd(ncomp)
            nA += 1; TpA += npi
            for tau in 1:4; SA[tau] += s[tau]; end
        else
            nB += 1; TpB += npi
            for tau in 1:4; SB[tau] += s[tau]; end
        end
        for tau in 1:4
            T[tau] += abs(s[tau]); Q[tau] += s[tau]^2
        end
    end
    (nA < 2 || nB < 2) && return nothing
    (SA=SA, SB=SB, T=T, Q=Q, TpA=TpA, TpB=TpB, nA=nA, nB=nB,
     ncomp=ncomp, ndraw=ndraw, w_in=w_in, s_alpha=s_alpha, s_pb=s_pb, s_npi=s_npi)
end

# ---- replay RNG: consume una secuencia de sorteos grabada de Python (validacion) ----
mutable struct Replay
    v::Vector{Int}
    i::Int
end
Replay(v) = Replay(v, 0)
Base.rand(r::Replay, ::UnitRange{Int}) = (r.i += 1; r.v[r.i])
