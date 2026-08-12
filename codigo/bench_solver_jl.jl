#=
bench_solver_jl.jl — retador Julia (JuMP + HiGHS / SCIP) contra CP-SAT en la pregunta
central del proyecto: existe inducido d-regular de tamano >= k?

Protocolo: identico a bench_cpsat.py. Lee las MISMAS instancias y las MISMAS consultas
que ya resolvio CP-SAT (resultados_funsearch/bench_solver.txt) y compara veredicto y
tiempo consulta por consulta. Cualquier discrepancia de veredicto es ERROR.

MODELO. CP-SAT usa la indicadora reificada  x_v = 1 ==> sum_{u in N(v)} x_u = d.
Un MIP no tiene reificacion, hay que linealizar. Big-M AJUSTADO (no n, que seria flojo):
    sum_{u in N(v)} x_u <= d + (deg(v) - d) * (1 - x_v)     [x_v=1 => <= d]
    sum_{u in N(v)} x_u >= d * x_v                           [x_v=1 => >= d]
Ambas son tight en x_v=1 y vacuas en x_v=0. Mismo prefiltro trivial que CP-SAT
(deg(v) < d => x_v = 0, y descarte por conteo de grados) para que la comparacion sea
sobre el trabajo de busqueda, no sobre el preprocesado.

DIRECCION DEL SOLVER (regla del proyecto, sin cambios):
  * testigo -> se VERIFICA a mano; nunca se confia en el solver;
  * INFEASIBLE probado -> 'infactible';
  * limite de tiempo o cualquier otro estado -> 'indeciso'. Un timeout NUNCA es "no existe".

Se cronometra solo optimize! (CP-SAT tambien cronometra solo Solve); el tiempo de armado
del modelo se reporta aparte.

Uso: julia bench_solver_jl.jl [higgs|scip|ambos]
=#

using JuMP
using Printf
import HiGHS
import SCIP

const Mask = UInt64

struct Inst
    i::Int
    m::Int
    F::Int
    dg::Int
    adj::Vector{Mask}
end

struct Consulta
    i::Int
    tipo::String
    d::Int
    k::Int
    cpsat::String
    cpsat_s::Float64
end

function leer(ruta::String)
    insts = Inst[]
    cons = Consulta[]
    tlim = 120.0
    for ln in eachline(ruta)
        t = split(ln)
        isempty(t) && continue
        if t[1] == "TIME"
            tlim = parse(Float64, t[2])
        elseif t[1] == "I"
            m = parse(Int, t[3])
            adj = [parse(Mask, t[5 + j]) for j in 1:m]
            push!(insts, Inst(parse(Int, t[2]) + 1, m, parse(Int, t[4]),
                              parse(Int, t[5]), adj))
        elseif t[1] == "Q"
            push!(cons, Consulta(parse(Int, t[2]) + 1, t[3], parse(Int, t[4]),
                                 parse(Int, t[5]), t[6], parse(Float64, t[7])))
        end
    end
    insts, cons, tlim
end

"Verificacion a mano del testigo: |S| >= k y todo v en S tiene exactamente d vecinos en S."
function verificar(adj::Vector{Mask}, S::Vector{Int}, d::Int, k::Int)
    length(S) >= k || return false
    mm = zero(Mask)
    for v in S
        mm |= Mask(1) << (v - 1)
    end
    all(count_ones(adj[v] & mm) == d for v in S)
end

"""
('testigo'|'infactible'|'indeciso', S, seg_optimize, seg_armado)
`backend` es :highs o :scip.
"""
function at_least_jump(adj::Vector{Mask}, n::Int, d::Int, k::Int, backend::Symbol;
                       time_limit::Float64 = 120.0, threads::Int = 2)
    degs = [count_ones(adj[v]) for v in 1:n]
    # mismo prefiltro trivial que CP-SAT
    if d >= n || k > n || count(g -> g >= d, degs) < k
        return ("infactible", Int[], 0.0, 0.0)
    end

    tb0 = time_ns()
    model = backend === :highs ? Model(HiGHS.Optimizer) : Model(SCIP.Optimizer)
    set_silent(model)
    if backend === :highs
        set_attribute(model, "time_limit", time_limit)
        set_attribute(model, "threads", threads)
    else
        set_attribute(model, "limits/time", time_limit)
    end

    @variable(model, x[1:n], Bin)
    for v in 1:n
        nbrs = [u for u in 1:n if (adj[v] >> (u - 1)) & one(Mask) == 1]
        if length(nbrs) < d
            @constraint(model, x[v] == 0)
            continue
        end
        s = sum(x[u] for u in nbrs)
        @constraint(model, s <= d + (length(nbrs) - d) * (1 - x[v]))
        @constraint(model, s >= d * x[v])
    end
    @constraint(model, sum(x) >= k)
    tb = (time_ns() - tb0) / 1e9

    t0 = time_ns()
    optimize!(model)
    dt = (time_ns() - t0) / 1e9

    st = termination_status(model)
    if primal_status(model) == MOI.FEASIBLE_POINT
        S = [v for v in 1:n if value(x[v]) > 0.5]
        return (verificar(adj, S, d, k) ? "testigo" : "indeciso", S, dt, tb)
    end
    st == MOI.INFEASIBLE && return ("infactible", Int[], dt, tb)
    ("indeciso", Int[], dt, tb)
end

function correr(backend::Symbol, insts, cons, tlim)
    nombre = backend === :highs ? "HiGHS" : "SCIP"
    println("\n" * "="^96)
    println("$nombre  (JuMP $(pkgversion(JuMP)))   time_limit=$(tlim)s")
    println("="^96)
    @printf("%3s %3s %6s %3s %3s | %11s %8s | %11s %8s %8s | %s\n",
            "i", "m", "tipo", "d", "k", "cpsat", "seg", nombre, "seg", "armado",
            "veredicto")
    errores = 0
    indecisos = 0
    tot_c = Dict("SAT" => 0.0, "UNSAT" => 0.0)
    tot_j = Dict("SAT" => 0.0, "UNSAT" => 0.0)
    peor_j = 0.0
    filas = []
    for q in cons
        it = insts[q.i]
        r, S, dt, tb = at_least_jump(it.adj, it.m, q.d, q.k, backend;
                                     time_limit = tlim)
        esp = q.tipo == "SAT" ? "testigo" : "infactible"
        # discrepancia = los dos solvers dan veredictos definidos y distintos
        disc = (r != "indeciso" && q.cpsat != "indeciso" && r != q.cpsat)
        disc && (errores += 1)
        r == "indeciso" && (indecisos += 1)
        tot_c[q.tipo] += q.cpsat_s
        tot_j[q.tipo] += dt
        peor_j = max(peor_j, dt)
        marca = disc ? "*** DISCREPANCIA ***" :
                (r == "indeciso" ? "indeciso (timeout: NO refuta)" :
                 (r == esp ? "ok" : "!= esperado"))
        @printf("%3d %3d %6s %3d %3d | %11s %8.3f | %11s %8.3f %8.3f | %s\n",
                q.i, it.m, q.tipo, q.d, q.k, q.cpsat, q.cpsat_s, r, dt, tb, marca)
        flush(stdout)
        push!(filas, (q.i, it.m, q.tipo, q.d, q.k, q.cpsat, q.cpsat_s, r, dt))
    end

    println("-"^96)
    for tipo in ("SAT", "UNSAT")
        c, j = tot_c[tipo], tot_j[tipo]
        et = tipo == "UNSAT" ? "  <- la direccion CARA" : ""
        @printf("%-6s  cpsat %8.2fs   %-6s %8.2fs   ratio %7.2fx%s\n",
                tipo, c, nombre, j, j / max(c, 1e-9), et)
    end
    tc = sum(values(tot_c))
    tj = sum(values(tot_j))
    @printf("TOTAL   cpsat %8.2fs   %-6s %8.2fs   ratio %7.2fx\n",
            tc, nombre, tj, tj / max(tc, 1e-9))
    @printf("peor consulta %s: %.2fs   indecisos (timeout): %d/%d   discrepancias: %d\n",
            nombre, peor_j, indecisos, length(cons), errores)
    (nombre = nombre, tc = tc, tj = tj, indecisos = indecisos, errores = errores,
     tot_c = tot_c, tot_j = tot_j)
end

function main()
    ruta = "resultados_funsearch/bench_solver.txt"
    isfile(ruta) || error("falta $ruta: correr primero bench_solver_py.py")
    insts, cons, tlim = leer(ruta)
    println("julia $VERSION   $(length(insts)) instancias, $(length(cons)) consultas")
    println("instancias: ", join(["m=$(i.m) F=$(i.F) d*=$(i.dg)" for i in insts], "  "))

    cual = length(ARGS) >= 1 ? ARGS[1] : "ambos"
    backends = cual == "higgs" ? [:highs] : cual == "scip" ? [:scip] : [:highs, :scip]

    # warmup (JIT + carga de los solvers), fuera de toda medicion
    let it = insts[1]
        for b in backends
            at_least_jump(it.adj, it.m, 2, 3, b; time_limit = 5.0)
        end
    end

    resumen = [correr(b, insts, cons, tlim) for b in backends]

    println("\n" * "="^96)
    println("RESUMEN — la pregunta que importa: quien prueba INFACTIBILIDAD mas rapido")
    println("="^96)
    @printf("%-8s %12s %12s %10s %12s %12s\n",
            "backend", "UNSAT_s", "vs_cpsat", "indecisos", "TOTAL_s", "vs_cpsat")
    r1 = resumen[1]
    @printf("%-8s %12.2f %12s %10s %12.2f %12s\n",
            "CP-SAT", r1.tot_c["UNSAT"], "1.00x", "0", r1.tc, "1.00x")
    for r in resumen
        @printf("%-8s %12.2f %11.2fx %10d %12.2f %11.2fx\n",
                r.nombre, r.tot_j["UNSAT"],
                r.tot_j["UNSAT"] / max(r.tot_c["UNSAT"], 1e-9),
                r.indecisos, r.tj, r.tj / max(r.tc, 1e-9))
    end
    tot_err = sum(r.errores for r in resumen)
    println("\ndiscrepancias de veredicto totales: $tot_err",
            tot_err == 0 ? "  (los backends coinciden donde ambos deciden)" :
                           "  *** REVISAR ***")
end

main()
