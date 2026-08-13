#=
bench_solver_cp.jl — Chuffed (lazy clause generation) contra CP-SAT en la pregunta central.

POR QUE CHUFFED Y NO UN MIP. bench_solver_jl.jl ya midio HiGHS y SCIP (MIP con big-M):
4.03x y 6.50x mas lentos que CP-SAT en la direccion UNSAT. Pero esos son branch-and-bound,
no clause learning, asi que la comparacion no era del mismo genero. Chuffed SI es lazy
clause generation — la misma familia que CP-SAT — y es el unico peer conceptual disponible
en el ecosistema Julia (registro consultado: Chuffed v0.4.1 / Chuffed_jll v0.10.4).

VENTAJA DE MODELADO: Chuffed soporta reificacion NATIVA, asi que el modelo es el mismo que
recibe CP-SAT (x_v = 1 ==> sum = d), sin big-M. Es la comparacion mas justa posible.

⚠ Se ataca por FlatZinc directo (fzn-chuffed.exe) y no por MiniZinc.jl porque en esta
maquina MiniZinc.jl v0.2.1 no encuentra libminizinc (no hay minizinc.exe en ningun
artifact; MiniZinc_jll en Windows no trae el compilador). El binario del solver si esta.

DIRECCION DEL SOLVER, sin cambios: testigo -> se VERIFICA a mano; =====UNSATISFIABLE=====
-> 'infactible'; timeout / UNKNOWN -> 'indeciso', que NUNCA cuenta como "no existe".

Uso: julia bench_solver_cp.jl
=#

using Printf

const Mask = UInt64

const CHUFFED = joinpath(homedir(), ".julia", "artifacts",
                         "a3017d837595d9f580e2278bd4c8af488a6883ba",
                         "bin", "fzn-chuffed.exe")

struct Inst
    i::Int; m::Int; F::Int; dg::Int; adj::Vector{Mask}
end
struct Consulta
    i::Int; tipo::String; d::Int; k::Int; cpsat::String; cpsat_s::Float64
end

function leer(ruta::String)
    insts = Inst[]; cons = Consulta[]; tlim = 120.0
    for ln in eachline(ruta)
        t = split(ln); isempty(t) && continue
        if t[1] == "TIME"
            tlim = parse(Float64, t[2])
        elseif t[1] == "I"
            m = parse(Int, t[3])
            push!(insts, Inst(parse(Int, t[2]) + 1, m, parse(Int, t[4]),
                              parse(Int, t[5]), [parse(Mask, t[5 + j]) for j in 1:m]))
        elseif t[1] == "Q"
            push!(cons, Consulta(parse(Int, t[2]) + 1, t[3], parse(Int, t[4]),
                                 parse(Int, t[5]), t[6], parse(Float64, t[7])))
        end
    end
    insts, cons, tlim
end

"""
FlatZinc con reificacion nativa — el MISMO modelo que recibe CP-SAT:
    x_v  ->  sum_{u in N(v)} bool2int(x_u) = d        (int_lin_eq_reif + bool_le)
    deg(v) < d  =>  x_v = false
    sum_v bool2int(x_v) >= k                          (int_lin_le con coefs -1)
Se declaran variables individuales (no arrays) para no depender de como cada backend
interpreta el acceso indexado dentro de literales de array.
"""
function fzn_model(adj::Vector{Mask}, n::Int, d::Int, k::Int)
    dec = IOBuffer(); con = IOBuffer()
    for v in 1:n
        println(dec, "var bool: x$v :: output_var;")
        println(dec, "var 0..1: y$v;")
        println(con, "constraint bool2int(x$v, y$v);")
    end
    nb = 0
    for v in 1:n
        nbrs = [u for u in 1:n if (adj[v] >> (u - 1)) & one(Mask) == 1]
        if length(nbrs) < d
            println(con, "constraint bool_clause([], [x$v]);")
            continue
        end
        nb += 1
        println(dec, "var bool: b$nb;")
        coefs = join(fill("1", length(nbrs)), ",")
        vars = join(["y$u" for u in nbrs], ",")
        println(con, "constraint int_lin_eq_reif([$coefs], [$vars], $d, b$nb);")
        println(con, "constraint bool_le(x$v, b$nb);")
    end
    println(con, "constraint int_lin_le([", join(fill("-1", n), ","), "], [",
            join(["y$v" for v in 1:n], ","), "], ", -k, ");")
    println(con, "solve satisfy;")
    String(take!(dec)) * String(take!(con))
end

function verificar(adj::Vector{Mask}, S::Vector{Int}, d::Int, k::Int)
    length(S) >= k || return false
    mm = zero(Mask)
    for v in S; mm |= Mask(1) << (v - 1); end
    all(count_ones(adj[v] & mm) == d for v in S)
end

"('testigo'|'infactible'|'indeciso', S, seg)"
function at_least_chuffed(adj::Vector{Mask}, n::Int, d::Int, k::Int;
                          time_limit::Float64 = 120.0)
    degs = [count_ones(adj[v]) for v in 1:n]
    # mismo prefiltro trivial que CP-SAT
    if d >= n || k > n || count(g -> g >= d, degs) < k
        return ("infactible", Int[], 0.0)
    end
    ruta = joinpath(tempdir(), "erdos82_$(n)_$(d)_$(k)_$(getpid()).fzn")
    write(ruta, fzn_model(adj, n, d, k))
    ms = max(1, round(Int, time_limit * 1000))
    t0 = time_ns()
    salida = try
        read(pipeline(`$CHUFFED -t $ms $ruta`, stderr = devnull), String)
    catch e
        ""
    end
    dt = (time_ns() - t0) / 1e9
    rm(ruta; force = true)

    if occursin("=====UNSATISFIABLE=====", salida)
        return ("infactible", Int[], dt)
    end
    if occursin("----------", salida)
        S = Int[]
        for mm in eachmatch(r"x(\d+)\s*=\s*(true|false)", salida)
            mm.captures[2] == "true" && push!(S, parse(Int, mm.captures[1]))
        end
        return (verificar(adj, S, d, k) ? "testigo" : "indeciso", S, dt)
    end
    ("indeciso", Int[], dt)   # UNKNOWN / timeout: NUNCA es "no existe"
end

function main()
    isfile(CHUFFED) || error("no esta fzn-chuffed.exe en $CHUFFED")
    ruta = "resultados_funsearch/bench_solver.txt"
    isfile(ruta) || error("falta $ruta: correr primero bench_solver_py.py")
    insts, cons, tlim = leer(ruta)
    println("Chuffed (lazy clause generation) vs CP-SAT — reificacion nativa en ambos")
    println("$(length(insts)) instancias, $(length(cons)) consultas, time_limit=$(tlim)s\n")

    @printf("%3s %3s %6s %3s %3s | %11s %8s | %11s %8s | %s\n",
            "i", "m", "tipo", "d", "k", "cpsat", "seg", "chuffed", "seg", "veredicto")
    errores = 0; indecisos = 0
    tc = Dict("SAT" => 0.0, "UNSAT" => 0.0); tj = Dict("SAT" => 0.0, "UNSAT" => 0.0)
    peor = 0.0
    for q in cons
        it = insts[q.i]
        r, S, dt = at_least_chuffed(it.adj, it.m, q.d, q.k; time_limit = tlim)
        esp = q.tipo == "SAT" ? "testigo" : "infactible"
        disc = (r != "indeciso" && q.cpsat != "indeciso" && r != q.cpsat)
        disc && (errores += 1); r == "indeciso" && (indecisos += 1)
        tc[q.tipo] += q.cpsat_s; tj[q.tipo] += dt; peor = max(peor, dt)
        marca = disc ? "*** DISCREPANCIA ***" :
                (r == "indeciso" ? "indeciso (timeout: NO refuta)" :
                 (r == esp ? "ok" : "!= esperado"))
        @printf("%3d %3d %6s %3d %3d | %11s %8.3f | %11s %8.3f | %s\n",
                q.i, it.m, q.tipo, q.d, q.k, q.cpsat, q.cpsat_s, r, dt, marca)
        flush(stdout)
    end

    println("-"^88)
    for tipo in ("SAT", "UNSAT")
        et = tipo == "UNSAT" ? "  <- la direccion CARA" : ""
        @printf("%-6s  cpsat %8.2fs   chuffed %8.2fs   ratio %7.2fx%s\n",
                tipo, tc[tipo], tj[tipo], tj[tipo] / max(tc[tipo], 1e-9), et)
    end
    a = sum(values(tc)); b = sum(values(tj))
    @printf("TOTAL   cpsat %8.2fs   chuffed %8.2fs   ratio %7.2fx\n",
            a, b, b / max(a, 1e-9))
    @printf("peor consulta chuffed: %.2fs   indecisos: %d/%d   discrepancias: %d\n",
            peor, indecisos, length(cons), errores)
    errores == 0 && println("\n(los dos backends coinciden en las ", length(cons) - indecisos,
                            " consultas donde ambos deciden)")
end

# guardado (2026-08-13) para poder incluir este archivo desde repesca_chuffed.jl
if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
