# MT19937 de CPython (random.Random) replicado en Julia — 2026-08-13.
#
# Por que: la regla de aceptacion de la spec pide reproducir celdas ya medidas. Con un
# RNG distinto solo se puede pedir acuerdo estadistico (+-0.01); replicando el stream de
# Python, TODOS los acumuladores enteros (SA,SB,T,Q,...) salen IDENTICOS y la aceptacion
# es con tolerancia 0. Es la misma logica del Replay que valido muestrea_J0.
#
# Cubre: seed(int), getrandbits(k<=32), randrange(n)=_randbelow, sample(range(n),k).

const _N = 624
const _M = 397
const _UPPER = 0x80000000
const _LOWER = 0x7fffffff

mutable struct PyRandom
    mt::Vector{UInt32}
    mti::Int
end

function _init_genrand!(r::PyRandom, s::UInt32)
    r.mt[1] = s
    @inbounds for i in 2:_N
        prev = r.mt[i-1]
        r.mt[i] = UInt32(1812433253) * (prev ⊻ (prev >> 30)) + UInt32(i - 1)
    end
    r.mti = _N
end

function _init_by_array!(r::PyRandom, key::Vector{UInt32})
    _init_genrand!(r, UInt32(19650218))
    i = 2; j = 1                      # indices 1-based sobre mt y key
    kl = length(key)
    k = max(_N, kl)
    @inbounds while k > 0
        prev = r.mt[i-1]
        r.mt[i] = (r.mt[i] ⊻ ((prev ⊻ (prev >> 30)) * UInt32(1664525))) +
                  key[j] + UInt32(j - 1)
        i += 1; j += 1
        if i > _N; r.mt[1] = r.mt[_N]; i = 2; end
        if j > kl; j = 1; end
        k -= 1
    end
    k = _N - 1
    @inbounds while k > 0
        prev = r.mt[i-1]
        r.mt[i] = (r.mt[i] ⊻ ((prev ⊻ (prev >> 30)) * UInt32(1566083941))) - UInt32(i - 1)
        i += 1
        if i > _N; r.mt[1] = r.mt[_N]; i = 2; end
        k -= 1
    end
    r.mt[1] = 0x80000000
    r.mti = _N
end

"PyRandom(seed) == random.Random(seed) para seed entero >= 0."
function PyRandom(seed::Integer)
    r = PyRandom(zeros(UInt32, _N), _N)
    n = abs(BigInt(seed))
    key = UInt32[]
    if n == 0
        push!(key, UInt32(0))
    else
        while n > 0
            push!(key, UInt32(n & 0xFFFFFFFF))
            n >>= 32
        end
    end
    _init_by_array!(r, key)
    r
end

@inline function genrand_uint32(r::PyRandom)::UInt32
    mt = r.mt
    if r.mti >= _N
        @inbounds for kk in 1:(_N - _M)
            y = (mt[kk] & _UPPER) | (mt[kk+1] & _LOWER)
            mt[kk] = mt[kk + _M] ⊻ (y >> 1) ⊻ (isodd(y) ? 0x9908b0df : 0x00000000)
        end
        @inbounds for kk in (_N - _M + 1):(_N - 1)
            y = (mt[kk] & _UPPER) | (mt[kk+1] & _LOWER)
            mt[kk] = mt[kk + (_M - _N)] ⊻ (y >> 1) ⊻ (isodd(y) ? 0x9908b0df : 0x00000000)
        end
        @inbounds begin
            y = (mt[_N] & _UPPER) | (mt[1] & _LOWER)
            mt[_N] = mt[_M] ⊻ (y >> 1) ⊻ (isodd(y) ? 0x9908b0df : 0x00000000)
        end
        r.mti = 0
    end
    @inbounds y = mt[r.mti + 1]
    r.mti += 1
    y ⊻= (y >> 11)
    y ⊻= (y << 7) & 0x9d2c5680
    y ⊻= (y << 15) & 0xefc60000
    y ⊻= (y >> 18)
    y
end

"getrandbits(k) para k <= 32 (camino rapido de CPython)."
@inline function getrandbits32(r::PyRandom, k::Int)::UInt32
    k == 0 && return UInt32(0)
    genrand_uint32(r) >> (32 - k)
end

@inline function bitlength(n::Int)::Int
    n <= 0 && return 0
    64 - leading_zeros(UInt64(n))
end

"_randbelow_with_getrandbits(n): devuelve 0..n-1. n <= 2^32."
@inline function randbelow(r::PyRandom, n::Int)::Int
    n == 0 && return 0
    k = bitlength(n)          # CPython usa n.bit_length(), NO (n-1)
    v = Int(getrandbits32(r, k))
    while v >= n
        v = Int(getrandbits32(r, k))
    end
    v
end

@inline randrange(r::PyRandom, n::Int) = randbelow(r, n)

# para que sigma_core.jl (que llama rand(rng, 0:(m-1))) use este stream sin cambios
@inline Base.rand(r::PyRandom, rg::UnitRange{Int}) = first(rg) + randbelow(r, length(rg))

"sample(range(n), k) de CPython — rama del set (n >> setsize, que es nuestro caso)."
function pysample(r::PyRandom, n::Int, k::Int)::Vector{Int}
    k == 0 && return Int[]
    setsize = 21
    if k > 5
        setsize += 4 ^ Int(ceil(log(k * 3) / log(4)))
    end
    res = Vector{Int}(undef, k)
    if n <= setsize
        pool = collect(0:(n-1))
        @inbounds for i in 1:k
            j = randbelow(r, n - i + 1)
            res[i] = pool[j+1]
            pool[j+1] = pool[n - i + 1]
        end
    else
        sel = Set{Int}()
        @inbounds for i in 1:k
            j = randbelow(r, n)
            while j in sel
                j = randbelow(r, n)
            end
            push!(sel, j)
            res[i] = j
        end
    end
    res
end
