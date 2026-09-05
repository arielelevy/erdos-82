# Certificado independiente del J0 que hace peor un camino mixto.
# No usa el DP: enumera los bits de los tres vertices que faltan.
# La separacion se certifica con intervalos racionales para todas las raices.
using Printf

function certify(io)
    edges=[(1,2),(1,3),(1,4),(2,3)]
    abit=[1,0,0,0,0]; bbit=[0,0,0,1,0]
    initial=[sum(u in edge for edge in edges)+abit[u]+bbit[u] for u in 1:5]
    @assert initial==[4,2,2,2,0]
    slo=[isqrt(BigInt(j)<<128) for j in 0:512]
    shi=[slo[j+1]^2==(BigInt(j)<<128) ? slo[j+1] : slo[j+1]+1 for j in 0:512]
    pure=zeros(BigInt,128); lower=zeros(BigInt,128); upper=zeros(BigInt,128)
    completions=0; prefixpairs=0
    for xmask in 0:127
        xa=(xmask>>5)&1; xb=(xmask>>6)&1
        d6=[initial[i]+((xmask>>(i-1))&1) for i in 1:5]
        push!(d6,count_ones(xmask&31)+xa+xb)
        for ymask in 0:255
            ya=(ymask>>6)&1; yb=(ymask>>7)&1
            alpha=1+xa+ya; beta=1+xb+yb
            za=3-alpha; zb=2-beta
            (za in 0:1 && zb in 0:1) || continue
            d7=[d6[i]+((ymask>>(i-1))&1) for i in 1:6]
            push!(d7,count_ones(ymask&63)+ya+yb)
            all(d in 2:4 for d in d7) || continue
            count=0
            for zmask in 0:127
                dz=count_ones(zmask)+za+zb
                dz in 3:4 || continue
                lows=(dz==3 ? 1 : 0); valid=true
                for i in 1:7
                    d=d7[i]+((zmask>>(i-1))&1)
                    if !(d in 3:4)
                        valid=false; break
                    end
                    lows+=(d==3 ? 1 : 0)
                end
                count+=(valid && lows==3 ? 1 : 0)
            end
            prefixpairs+=1
            completions+=count
            pure[xmask+1]+=count
            lower[xmask+1]+=slo[count+1]
            upper[xmask+1]+=shi[count+1]
        end
    end
    # Factores 1/256, 1/512 y la escala 2^64 cancelan en cada Q.
    pnum=128sum(v*v for v in pure); pden=sum(pure)^2
    lnum=128sum(v*v for v in lower); lden=sum(upper)^2
    unum=128sum(v*v for v in upper); uden=sum(lower)^2
    exact_separation=lnum*pden>pnum*lden
    @assert exact_separation
    @printf(io,"J0_LITERAL vertices=5 internal_edges=%s a_bits=%s b_bits=%s D=%s\n",edges,abit,bbit,initial)
    println(io,"J0_LITERAL k=8 q=3 pa=0 pb=1; mixed path ca = A(sqrt(M7)); pure path aa = A(M7)")
    @printf(io,"J0_LITERAL prefix_pairs_after_pruning=%d exact_compatible_completions=%d\n",prefixpairs,completions)
    println(io,"Q_PURE_SQUARED_EXACT=",pnum//pden)
    println(io,"Q_MIXED_SQUARED_LOWER=",lnum//lden)
    println(io,"Q_MIXED_SQUARED_UPPER=",unum//uden)
    @printf(io,"Q_PURE=%.15f Q_MIXED_LOWER=%.15f Q_MIXED_UPPER=%.15f\n",
        sqrt(BigFloat(pnum)/BigFloat(pden)),sqrt(BigFloat(lnum)/BigFloat(lden)),sqrt(BigFloat(unum)/BigFloat(uden)))
    println(io,"EXACT_INTEGER_SEPARATION=",exact_separation)
end

if length(ARGS)==1
    open(ARGS[1],"w") do io
        certify(io)
    end
else
    certify(stdout)
end
