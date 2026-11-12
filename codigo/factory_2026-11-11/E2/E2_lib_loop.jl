# E2_lib_loop.jl — DP de perfiles para "cografos con lazos" = cografones escalonados en una grilla.
# Hoja 'o' (sin lazo) = átomo independiente; hoja 'l' (con lazo) = átomo clique (cuenta su propio
# peso en el grado). Una selección 0/1 de átomos es una selección fraccional con valores de grilla.
# Tabla T[k+1,a+1], k = 0..n, a = 0..n (los grados llegan hasta n).
const INF = Int8(100)
const NEG = Int8(-100)
leaf_o() = Int8[NEG NEG; 0 INF]
leaf_l() = Int8[NEG NEG; 1 1]

function tcomb(T1::Matrix{Int8}, T2::Matrix{Int8}, isjoin::Bool)
    n1 = size(T1, 1) - 1; n2 = size(T2, 1) - 1; n = n1 + n2
    T = fill(INF, n + 1, n + 1)
    @inbounds for a in 0:n
        T[1, a+1] = NEG
        for k in 1:n
            best = INF
            for k1 in max(0, k - n2):min(k, n1)
                k2 = k - k1
                s1 = isjoin ? k2 : 0; s2 = isjoin ? k1 : 0
                v1 = NEG
                if k1 > 0
                    a1 = max(a - s1, 0)
                    v1 = a1 <= n1 ? T1[k1+1, a1+1] : INF
                    if v1 != INF; v1 += Int8(s1); end
                end
                v2 = NEG
                if k2 > 0
                    a2 = max(a - s2, 0)
                    v2 = a2 <= n2 ? T2[k2+1, a2+1] : INF
                    if v2 != INF; v2 += Int8(s2); end
                end
                v = max(v1, v2)
                if v < best; best = v; end
            end
            T[k+1, a+1] = best
        end
    end
    T
end

# complemento con lazos: grado d ↦ k − d
function tcompl(T::Matrix{Int8})
    n = size(T, 1) - 1
    C = fill(INF, n + 1, n + 1)
    @inbounds for a in 0:n
        C[1, a+1] = NEG
        for k in 1:n
            a > k && continue
            lim = k - a
            xbest = -1
            for x in 0:lim
                if T[k+1, x+1] <= lim; xbest = x; else; break; end
            end
            if xbest >= 0; C[k+1, a+1] = Int8(k - xbest); end
        end
    end
    C
end

function degrange(T::Matrix{Int8})
    n = size(T, 1) - 1
    d = 0
    for a in 0:n
        if T[n+1, a+1] != INF; d = a; else; break; end
    end
    (d, Int(T[n+1, d+1]))
end

function phi(T::Matrix{Int8}, a::Int, b::Int)
    n = size(T, 1) - 1
    aa = max(a, 0)
    aa > n && return 0
    b < aa && return 0
    for k in n:-1:1
        if T[k+1, aa+1] <= b; return k; end
    end
    0
end

# fuerza bruta: adj con diagonal (lazos) como matriz Bool
function brutetable(A::AbstractMatrix{Bool})
    n = size(A, 1)
    T = fill(INF, n + 1, n + 1); T[1, :] .= NEG
    for S in 1:(1 << n) - 1
        k = count_ones(S); mn = 1000; mx = -1
        for i in 1:n
            (S >> (i-1)) & 1 == 1 || continue
            d = 0
            for j in 1:n
                if (S >> (j-1)) & 1 == 1 && A[i, j]; d += 1; end
            end
            mn = min(mn, d); mx = max(mx, d)
        end
        for a in 0:mn
            if mx < T[k+1, a+1]; T[k+1, a+1] = Int8(mx); end
        end
    end
    T
end
