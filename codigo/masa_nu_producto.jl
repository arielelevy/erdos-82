# Referencia den^2 de celdas: dos colores conservan el signo del core inicial.
include(joinpath(@__DIR__, "iteracion_mw_producto.jl"))
include(joinpath(@__DIR__, "telescopio_absoluto_nu.jl"))

function nu_forward(M,w)
    k=M.k; B=k+3
    law=Dict(clave(zeros(Int,k+2),M.q-M.pa,M.q-M.pb,B)=>1.0)
    for l in 0:w-1
        nxt=Dict{Int128,Float64}()
        for (key,prob) in law
            c,da,db=decodificar(key,k-l+2,B)
            transiciones(M,l,c,da,db,(kn,p)->(nxt[kn]=get(nxt,kn,0.0)+prob*p))
        end
        law=nxt
    end
    law
end

function nu_backward(M,w)
    k=M.k
    memo=Dict{Tuple,Tuple{Float64,Float64}}()
    function solve(c,d,da,db)
        key=(Tuple(c),Tuple(d),da,db)
        haskey(memo,key) && return memo[key]
        l=sum(c)+sum(d); r=k-l
        if r==0
            ok=da==0 && db==0 && c[2]+d[2]==M.q+1-M.pa-M.pb
            ans=ok ? (1.0,isodd(c[1]) ? -1.0 : 1.0) : (0.0,0.0)
            memo[key]=ans; return ans
        end
        L=r+2; jm=zeros(Int,L); ju=zeros(Int,L)
        accm=0.0; accs=0.0
        function choices(pos,mult,ones)
            if pos>2L
                cm=zeros(Int,L-1); cu=zeros(Int,L-1)
                for (src,chosen,dest) in ((c,jm,cm),(d,ju,cu)), j in 1:L
                    stay=src[j]-chosen[j]
                    if stay>0
                        j<L || return
                        dest[j]+=stay
                    end
                    if chosen[j]>0
                        j>1 || return
                        dest[j-1]+=chosen[j]
                    end
                end
                for ba in 0:1, bb in 0:1
                    na=da-ba; nb=db-bb; deficit=M.q+1-ones-ba-bb
                    0<=na<=r-1 && 0<=nb<=r-1 && 0<=deficit<=r || continue
                    cu[deficit+1]+=1
                    vm,vs=solve(cm,cu,na,nb)
                    cu[deficit+1]-=1
                    prob=mult/2.0^(l+2)
                    accm+=prob*vm; accs+=prob*vs
                end
                return
            end
            j=mod1(pos,L); src=pos<=L ? c : d; dst=pos<=L ? jm : ju
            lo=j==L ? src[j] : 0; hi=j==1 ? 0 : src[j]
            for count in lo:hi
                dst[j]=count
                choices(pos+1,mult*binomial(src[j],count),ones+count)
            end
        end
        choices(1,1.0,0)
        ans=(accm,accs); memo[key]=ans; ans
    end
    return solve,memo
end

function nu_reference(M,w,io;literal=false)
    law=nu_forward(M,w); solve,memo=nu_backward(M,w)
    den=0.0; num=0.0; det=0.0; first=0.0; signedfirst=0.0
    for (key,p) in law
        c,da,db=decodificar(key,M.k-w+2,M.k+3)
        vm,vs=solve(c,zeros(Int,length(c)),da,db)
        @assert abs(vs)<=vm+1e-14
        den+=p*vm^2; num+=p*vs^2; first+=p*vm; signedfirst+=p*vs
        abs(vs)==vm && vm>0 && (det+=p*vm^2)
    end
    @assert den>0 && num<=den*(1+1e-12) && det<=num+1e-14
    if literal
        k=M.k; masses=zeros(Int,1<<bitsize(w)); signs=copy(masses)
        for mask in 0:(1<<bitsize(k))-1
            mm,ss=literal_terminal(mask,k,w)
            idx=(mask&((1<<bitsize(w))-1))+1
            masses[idx]+=Int(mm); signs[idx]+=Int(ss)
        end
        maxerr=0.0; completions=2.0^(bitsize(k)-bitsize(w))
        for base in 0:(1<<bitsize(w))-1
            degree=zeros(Int,w); aa=0; bb=0
            for u in 1:w
                off=bitsize(u-1)
                for v in 1:u-1
                    bit=(base>>(off+v-1))&1; degree[u]+=bit; degree[v]+=bit
                end
                a=(base>>(off+u-1))&1; b=(base>>(off+u))&1
                aa+=a; bb+=b; degree[u]+=a+b
            end
            deficits=M.q+1 .- degree; da=M.q-M.pa-aa; db=M.q-M.pb-bb
            vm=0.0; vs=0.0
            if all(x->0<=x<=k-w+1,deficits) && 0<=da<=k-w && 0<=db<=k-w
                c=[count(==(j),deficits) for j in 0:k-w+1]
                vm,vs=solve(c,zeros(Int,length(c)),da,db)
            end
            err=max(abs(vm-masses[base+1]/completions),abs(vs-signs[base+1]/completions))
            @assert err<=1e-11
            maxerr=max(maxerr,err)
        end
        d_exact=sum(BigInt(x)^2 for x in masses)
        n_exact=sum(BigInt(x)^2 for x in signs)
        @assert abs(num/den-Float64(n_exact//d_exact))<=1e-11
        @printf(io,"LITERAL k=%d w=%d prefixes=%d ratio=%s max_error=%.3e failures=0\n",k,w,length(masses),string(n_exact//d_exact),maxerr)
    end
    value=num/den; rate=value^(1/(2*(M.k-w)))
    @printf(io,"REFERENCE k=%d q=%d pa=%d pb=%d w=%d states=%d Lprod=%.12f det_mass=%.12f rate=%.12f global_mean_squared=%.12f threshold_pass=%s\n",M.k,M.q,M.pa,M.pb,w,length(memo),value,det/den,rate,(signedfirst/first)^2,string(rate<=0.947))
    flush(io)
end

function main_nu(io)
    for w in 1:4
        nu_reference(Modelo(5,2,1,1,true),w,io;literal=true)
    end
    for (k,q) in ((4,1),(6,3),(8,3))
        nu_reference(Modelo(k,q,0,1,true),k÷2,io)
    end
end

if abspath(PROGRAM_FILE)==@__FILE__
    if isempty(ARGS)
        main_nu(stdout)
    else
        open(main_nu,ARGS[1],"w")
    end
end
