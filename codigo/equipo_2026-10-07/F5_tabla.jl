# F5_tabla.jl — tarea (1) de F5: descomposición modular exacta + F(Q_max) exacto en
#   (a) los 9 extremales certificados de O2 (F de certificados.jsonl),
#   (b) 50 muestras del modelo aditivo p_ij = 1/4 + (i+j+1)/(4n) (i,j en 0..n-1) a n = 24, 32, 48,
#   (c) control apareado G(n,1/2), mismas semillas,
#   (d) las bases DM de O2 (fibra_esc) y los extremos de fibra de O2 a n = 32, 40, 48.
# Salida: una línea JSON por grafo en O2_extremales/tanda2/modular.jsonl (flush), con s, órdenes de los
# cocientes primos, F, F(Q_max), alpha, omega y el Q_max como edgelist si es propio (|Q|<n).
# F5 (Claude Fable 5.1), sin gate. uso: julia F5_tabla.jl
include("F5_modular.jl")
const DIR = "D:/Apps/Teorema/codigo/equipo_2026-10-07/O2_extremales"
const OUTD = "$DIR/tanda2"; mkpath(OUTD)
out = open("$OUTD/modular.jsonl", "a")
function registrar(etq, g; F = -1, guardarQ = false)
    t = @elapsed r = analizar(g; F = F)
    println(out, linea(etq, r; extra = ",\"seg\":$(round(t,digits=2))")); flush(out)
    println(linea(etq, r; extra = ",\"seg\":$(round(t,digits=2))")); flush(stdout)
    if guardarQ && r.Qmax !== nothing && r.Qmax.n < g.n
        escribir_edgelist("$OUTD/Qmax_$(replace(etq, "/" => "_")).edgelist", r.Qmax; cabecera = "F5 cociente primo maximo de $etq |Q|=$(r.Qmax.n) F(Q)=$(r.FQ)")
    end
    r
end
# (a) extremales certificados
certs = ["G_tabu_n16_t4_s1_gnp_F4" => 4, "G_esc_s1_n17_F5" => 5, "G_esc_s1_n18_F5" => 5, "G_esc_s1_n19_F5" => 5,
         "G_esc_s1_n20_F6" => 6, "G_esc_s1_n21_F6" => 6, "G_esc_s1_n22_F6" => 6, "G_esc_s1_n23_F6" => 6, "G_n20_s1_sa_gnp_F6" => 6]
println("# (a) extremales certificados")
for (f, F) in certs
    g = leer_edgelist("$DIR/$f.edgelist")
    r = registrar(f, g; F = F, guardarQ = true)
    @assert r.F == F
end
# escalera no certificada n=24..26 (F exacto por B&B)
for f in ("G_esc_s1_n24_F6", "G_esc_s1_n25_F6", "G_esc_s1_n26_F6")
    registrar(f, leer_edgelist("$DIR/$f.edgelist"); guardarQ = true)
end
# (d) bases DM de O2 y extremos de fibra
println("# (d) bases y extremos de fibra de O2")
for f in filter(x -> endswith(x, ".edgelist"), readdir("$DIR/fibra_esc"))
    registrar("fibra_esc/" * f[1:end-9], leer_edgelist("$DIR/fibra_esc/$f"); guardarQ = true)
end
# (b)+(c) modelo aditivo y control gnp
for n in (24, 32, 48)
    println("# (b) aditivo n=$n")
    for s in 1:50
        registrar("aditivo_n$(n)_s$(s)", aditivo(n, MersenneTwister(5000n + s)); guardarQ = true)
    end
    println("# (c) gnp n=$n")
    for s in 1:50
        registrar("gnp_n$(n)_s$(s)", gnp(n, 0.5, MersenneTwister(5000n + s)); guardarQ = true)
    end
end
close(out)
println("FIN")
