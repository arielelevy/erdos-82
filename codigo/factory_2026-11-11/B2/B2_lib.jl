# Frente B2 (COLAPSO). Nucleo en Julia sin paquetes: grafon escalonado (w, Q), K partes, densidades Q simetricas.
#   rho*(w,Q)   = max{ sum x : 0<=x<=w, ventana_{supp x}(Qx) <= s/2 },  s = rango(Qw)
#   chi_mu(w,Q) = min{ ventana_{supp x}(Qx) : sum x >= mu } / s
# Ambos por enumeracion de soportes U y un simplex primal denso propio (todas las LP tienen origen factible):
#   LP_rho(U):  max sum x,  x <= w_U,  (Qx)_i - (Qx)_j <= W  (i != j en U)
#   LP_chi(U):  x = w_U - y;  max om',  y <= w_U,  sum y <= w(U) - mu,  -(Qy)_i + (Qy)_j + om' <= om0 - (g_i - g_j),
#               g = Q_U w_U, om0 = rango(g);  ventana minima = om0 - om'.
# Instrumento independiente de control: B2_core.py (HiGHS LP y MILP).
using Random, Printf

const TOL = 1e-10

mutable struct WS
    T::Matrix{Float64}      # T[col, fila]
    B::Vector{Int}
    U::Vector{Int}
    g::Vector{Float64}
    wm::Vector{Float64}
    ord::Vector{Int}
end
function WS(K::Int)
    m = K * (K - 1) + K + 1; n = K + 1
    WS(zeros(n + m + 1, m + 1), zeros(Int, m), zeros(Int, K), zeros(K), zeros(1 << K), collect(1:(1 << K) - 1))
end

# maximiza c'x, Ax <= b (b >= 0), x >= 0. Tableau precargado: filas 1..m = [A | I | b], fila m+1 = [-c | 0 | 0].
function simplex!(ws::WS, m::Int, n::Int)
    T = ws.T; B = ws.B; nc = n + m + 1
    @inbounds for i in 1:m; B[i] = n + i; end
    it = 0
    @inbounds while true
        it += 1
        j = 0
        if it < 300
            best = -TOL
            for q in 1:n + m
                if T[q, m + 1] < best; best = T[q, m + 1]; j = q; end
            end
        else
            for q in 1:n + m
                if T[q, m + 1] < -TOL; j = q; break; end
            end
        end
        j == 0 && break
        r = 0; br = Inf
        for i in 1:m
            a = T[j, i]
            if a > TOL
                ratio = T[nc, i] / a
                if ratio < br - 1e-13
                    br = ratio; r = i
                elseif ratio < br + 1e-13 && B[i] < B[r]
                    br = min(br, ratio); r = i
                end
            end
        end
        r == 0 && return Inf
        p = T[j, r]
        for q in 1:nc; T[q, r] /= p; end
        for i in 1:m + 1
            if i != r
                f = T[j, i]
                if f != 0.0
                    for q in 1:nc; T[q, i] -= f * T[q, r]; end
                end
            end
        end
        B[r] = j
        it > 20000 && error("simplex no converge")
    end
    return ws.T[nc, m + 1]
end

function setU!(ws::WS, mask::Int, K::Int)
    k = 0
    for i in 1:K
        if (mask >> (i - 1)) & 1 == 1; k += 1; ws.U[k] = i; end
    end
    k
end

function lp_rho!(ws::WS, w, Q, mask::Int, K::Int, W::Float64)
    k = setU!(ws, mask, K); U = ws.U; T = ws.T
    n = k; m = k + k * (k - 1); nc = n + m + 1
    @inbounds for i in 1:m + 1, q in 1:nc; T[q, i] = 0.0; end
    @inbounds for a in 1:k
        T[a, a] = 1.0; T[n + a, a] = 1.0; T[nc, a] = w[U[a]]
    end
    row = k
    @inbounds for a in 1:k, b in 1:k
        a == b && continue
        row += 1
        for c in 1:k; T[c, row] = Q[U[a], U[c]] - Q[U[b], U[c]]; end
        T[n + row, row] = 1.0; T[nc, row] = W
    end
    @inbounds for c in 1:k; T[c, m + 1] = -1.0; end
    simplex!(ws, m, n)
end

# devuelve la ventana minima (absoluta) con soporte contenido en U y restricciones sobre todo U, masa >= mu
function lp_chi!(ws::WS, w, Q, mask::Int, K::Int, mu::Float64, wU::Float64)
    k = setU!(ws, mask, K); U = ws.U; T = ws.T; g = ws.g
    gmax = -Inf; gmin = Inf
    @inbounds for a in 1:k
        v = 0.0
        for c in 1:k; v += Q[U[a], U[c]] * w[U[c]]; end
        g[a] = v; gmax = max(gmax, v); gmin = min(gmin, v)
    end
    om0 = gmax - gmin
    om0 <= 1e-14 && return 0.0
    n = k + 1; m = k + 1 + k * (k - 1); nc = n + m + 1
    @inbounds for i in 1:m + 1, q in 1:nc; T[q, i] = 0.0; end
    @inbounds for a in 1:k
        T[a, a] = 1.0; T[n + a, a] = 1.0; T[nc, a] = w[U[a]]
        T[a, k + 1] = 1.0
    end
    T[n + k + 1, k + 1] = 1.0; T[nc, k + 1] = max(wU - mu, 0.0)
    row = k + 1
    @inbounds for a in 1:k, b in 1:k
        a == b && continue
        row += 1
        for c in 1:k; T[c, row] = -Q[U[a], U[c]] + Q[U[b], U[c]]; end
        T[k + 1, row] = 1.0
        T[n + row, row] = 1.0; T[nc, row] = om0 - (g[a] - g[b])
    end
    T[k + 1, m + 1] = -1.0
    om0 - simplex!(ws, m, n)
end

function prep!(ws::WS, w, K::Int)
    wm = ws.wm
    @inbounds for mask in 1:(1 << K) - 1
        s = 0.0
        for i in 1:K
            if (mask >> (i - 1)) & 1 == 1; s += w[i]; end
        end
        wm[mask] = s
    end
    sort!(ws.ord, by = x -> -wm[x])
    nothing
end

function spread(w, Q, K)
    dmax = -Inf; dmin = Inf
    @inbounds for i in 1:K
        v = 0.0
        for j in 1:K; v += Q[i, j] * w[j]; end
        dmax = max(dmax, v); dmin = min(dmin, v)
    end
    dmax - dmin
end

# rho* (requiere prep!). Corta si supera cutoff. frac = fraccion del spread permitida (1/2 para halving).
function rho_star!(ws::WS, w, Q, K::Int, s::Float64; cutoff = Inf, frac = 0.5)
    best = 0.0
    for mask in ws.ord
        ws.wm[mask] <= best + 1e-12 && break
        v = lp_rho!(ws, w, Q, mask, K, frac * s)
        v > best && (best = v)
        best > cutoff && return best
    end
    best
end

# chi_mu (requiere prep!). Corta si baja de cut.
function chi!(ws::WS, w, Q, K::Int, s::Float64, mu::Float64; cut = -Inf)
    best = Inf
    for mask in ws.ord
        ws.wm[mask] < mu - 1e-12 && break
        v = lp_chi!(ws, w, Q, mask, K, mu, ws.wm[mask]) / s
        v < best && (best = v)
        best <= cut && return best
    end
    best
end

function eval_full(w, Q, K, mus)
    ws = WS(K); prep!(ws, w, K); s = spread(w, Q, K)
    r = rho_star!(ws, w, Q, K, s)
    (r, [chi!(ws, w, Q, K, s, mu) for mu in mus], s)
end

# ---------- Perfil de Psi: kappa*(mu0) = min{ ventana(x) / (s * masa(x)) : masa(x) >= mu0 } ----------
# (invariante por escala de x; kappa* < 1 con masa >= mu0 es un paso (rho, theta) con theta = kappa * rho.)
# Decision por soporte: LP_cono(U, kap) = max sum x, x <= w_U, (Qx)_i - (Qx)_j - kap*s*sum x <= 0; factible sii >= mu0.
function lp_cone!(ws::WS, w, Q, mask::Int, K::Int, ks::Float64)
    k = setU!(ws, mask, K); U = ws.U; T = ws.T
    n = k; m = k + k * (k - 1); nc = n + m + 1
    @inbounds for i in 1:m + 1, q in 1:nc; T[q, i] = 0.0; end
    @inbounds for a in 1:k
        T[a, a] = 1.0; T[n + a, a] = 1.0; T[nc, a] = w[U[a]]
    end
    row = k
    @inbounds for a in 1:k, b in 1:k
        a == b && continue
        row += 1
        for c in 1:k; T[c, row] = Q[U[a], U[c]] - Q[U[b], U[c]] - ks; end
        T[n + row, row] = 1.0; T[nc, row] = 0.0
    end
    @inbounds for c in 1:k; T[c, m + 1] = -1.0; end
    simplex!(ws, m, n)
end

# hay x con masa >= mu0 y ventana <= kap*s*masa?  (requiere prep!). Devuelve la mascara testigo o 0.
function kappa_feasible!(ws::WS, w, Q, K::Int, s::Float64, mu0::Float64, kap::Float64; first = 0)
    if first != 0 && ws.wm[first] >= mu0 - 1e-12
        lp_cone!(ws, w, Q, first, K, kap * s) >= mu0 - 1e-11 && return first
    end
    for mask in ws.ord
        ws.wm[mask] < mu0 - 1e-12 && break
        mask == first && continue
        lp_cone!(ws, w, Q, mask, K, kap * s) >= mu0 - 1e-11 && return mask
    end
    0
end

function kappa_star!(ws::WS, w, Q, K::Int, s::Float64, mu0::Float64; lo = 0.0, hi = 1.0, iters = 40)
    kappa_feasible!(ws, w, Q, K, s, mu0, lo) != 0 && return lo
    f = 0
    for _ in 1:iters
        mid = 0.5 * (lo + hi)
        g = kappa_feasible!(ws, w, Q, K, s, mu0, mid; first = f)
        if g != 0; hi = mid; f = g; else; lo = mid; end
        hi - lo < 1e-9 && break
    end
    hi
end
