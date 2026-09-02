"""Parche v7 sobre vara_adversario_host.jl: ventana de grados (RD) del host preprocesado."""
import io
p = "D:/Apps/Teorema/codigo/vara_adversario_host.jl"
s = io.open(p, encoding="utf-8").read()
n0 = len(s)

def rep(a, b):
    global s
    assert a in s, "NO ENCONTRADO: " + a[:60]
    s = s.replace(a, b)

rep("""    dens::Float64      # densidad de aristas
end""", """    dens::Float64      # densidad de aristas
    dmin::Int
    dmax::Int
end""")
rep("""    dens = sum(count_ones, adj) / (m * (m - 1))
    return Stats(hom(adj), [q_hist(h[j], 0.99) for j in 1:jmax], [max_hist(h[j]) for j in 1:jmax], dens)
end""", """    dens = sum(count_ones, adj) / (m * (m - 1))
    ds = count_ones.(adj)
    return Stats(hom(adj), [q_hist(h[j], 0.99) for j in 1:jmax], [max_hist(h[j]) for j in 1:jmax], dens, minimum(ds), maximum(ds))
end

# (RD) ventana de grados del host preprocesado (P2 de DEF_host_preprocesado: (1+eps)-casi-regular,
# eps <= 0,2): todos los grados en [round(0,455(m-1)), round(0,545(m-1))] (razon max/min ~ 1,2).
# v7. Se activa con --degwin 1 (adv y poder) y en el baseline (hosts gnp REPARADOS a la ventana).
const DEGWIN = Ref((0, 10^9))
degwin_de(m::Int) = (round(Int, 0.455 * (m - 1)), round(Int, 0.545 * (m - 1)))
degwin_ok(st::Stats) = st.dmin >= DEGWIN[][1] && st.dmax <= DEGWIN[][2]

bitv(x::UInt64, v::Int) = ((x >> (v - 1)) & 1) == 1
function flip!(adj::Vector{UInt64}, u::Int, v::Int)
    adj[u] = xor(adj[u], UInt64(1) << (v - 1))
    adj[v] = xor(adj[v], UInt64(1) << (u - 1))
end

# repara un host a la ventana: quita aristas de vertices altos hacia sus vecinos mas altos,
# agrega aristas de vertices bajos hacia sus no-vecinos mas bajos
function reparar_grados!(adj::Vector{UInt64}, lo::Int, hi::Int, r::Rng)
    m = length(adj)
    for _ in 1:200000
        ds = count_ones.(adj)
        hv = [v for v in 1:m if ds[v] > hi]
        lv = [v for v in 1:m if ds[v] < lo]
        isempty(hv) && isempty(lv) && return true
        if !isempty(hv)
            u = hv[rint(r, length(hv))]
            cand = [v for v in 1:m if v != u && bitv(adj[u], v) && ds[v] > lo]
            isempty(cand) && (cand = [v for v in 1:m if v != u && bitv(adj[u], v)])
            dmx = maximum(ds[v] for v in cand)
            top = [v for v in cand if ds[v] == dmx]
            flip!(adj, u, top[rint(r, length(top))])
        else
            u = lv[rint(r, length(lv))]
            cand = [v for v in 1:m if v != u && !bitv(adj[u], v) && ds[v] < hi]
            isempty(cand) && (cand = [v for v in 1:m if v != u && !bitv(adj[u], v)])
            dmn = minimum(ds[v] for v in cand)
            bot = [v for v in cand if ds[v] == dmn]
            flip!(adj, u, bot[rint(r, length(bot))])
        end
    end
    return false
end""")
rep('''    dens_ok(st) || return false, "dens"''', '''    dens_ok(st) || return false, "dens"
    degwin_ok(st) || return false, "degwin"''')
rep('''\\"dens\\":$(fmt(st.dens)),\\"q99\\"''', '''\\"dens\\":$(fmt(st.dens)),\\"deg\\":[$(st.dmin),$(st.dmax)],\\"q99\\"''')
rep('''    out = getarg(args, "--out", "base_m$(m)")
    cs = panel(m, w, ncel, pseed)''', '''    out = getarg(args, "--out", "base_m$(m)")
    degwin = geti(args, "--degwin", 0) == 1
    if degwin
        DEGWIN[] = degwin_de(m)
        println("ventana de grados: ", DEGWIN[])
    end
    cs = panel(m, w, ncel, pseed)''')
rep('''        for s in 1:nb
            adj = gnp(m, 1000 + s)
            st = stats(adj, jmax)''', '''        for s in 1:nb
            adj = gnp(m, 1000 + s)
            degwin && reparar_grados!(adj, DEGWIN[][1], DEGWIN[][2], Rng(UInt64(s) * 0x99 + 1))
            st = stats(adj, jmax)''')
rep('''        println(io, "m=$m"); println(io, "k=$k"); println(io, "w=$w"); println(io, "jmax=$jmax")''',
    '''        println(io, "m=$m"); println(io, "k=$k"); println(io, "w=$w"); println(io, "jmax=$jmax"); println(io, "degwin=$(degwin ? 1 : 0)")''')
rep('''    dens_flag = geti(args, "--dens", 0) == 1      # poder con (R0) densidad: mide potencia SIN la palanca de densidad''',
    '''    dens_flag = geti(args, "--dens", 0) == 1      # poder con (R0) densidad: mide potencia SIN la palanca de densidad
    degwin = geti(args, "--degwin", 0) == 1       # (RD) ventana de grados del host preprocesado (v7)
    if degwin
        DEGWIN[] = degwin_de(m)
        println("ventana de grados: ", DEGWIN[])
    end''')
rep('''    adj = sem == "cayley" ? cayley_q(m, eps, seed) : gnp(m, 1000 + seed)
    r = Rng(UInt64(seed) * 0x5151 + 9)
''', '''    adj = sem == "cayley" ? cayley_q(m, eps, seed) : gnp(m, 1000 + seed)
    r = Rng(UInt64(seed) * 0x5151 + 9)
    degwin && reparar_grados!(adj, DEGWIN[][1], DEGWIN[][2], Rng(UInt64(seed) * 0x99 + 1))
''')
rep('''            adj = gnp(m, 1000 + seed + 100 * intentos)
            st = stats(adj, jmax)
            M = medir(adj, cs, k, w)
            ok, why = cumple(st, M.sum_nF, R)''', '''            adj = gnp(m, 1000 + seed + 100 * intentos)
            degwin && reparar_grados!(adj, DEGWIN[][1], DEGWIN[][2], Rng(UInt64(seed + 100 * intentos) * 0x99 + 1))
            st = stats(adj, jmax)
            M = medir(adj, cs, k, w)
            ok, why = cumple(st, M.sum_nF, R)''')
rep('''        while !dens_ok(st) && intentos < 30
            intentos += 1
            adj = gnp(m, 1000 + seed + 100 * intentos)
            st = stats(adj, jmax)
        end''', '''        while !(dens_ok(st) && (!degwin || degwin_ok(st))) && intentos < 30
            intentos += 1
            adj = gnp(m, 1000 + seed + 100 * intentos)
            degwin && reparar_grados!(adj, DEGWIN[][1], DEGWIN[][2], Rng(UInt64(seed + 100 * intentos) * 0x99 + 1))
            st = stats(adj, jmax)
        end''')
rep('''        adj2 = copy(adj)
        adj2[u] ⊻= UInt64(1) << (v - 1)
        adj2[v] ⊻= UInt64(1) << (u - 1)
        st2 = stats(adj2, jmax)''', '''        adj2 = copy(adj)
        if degwin && runif(r) < 0.5
            # mover una arista: u-v (vecino) -> u-w (no vecino); deg(u) se conserva
            nb = [x for x in 1:m if x != u && bitv(adj[u], x)]
            nn = [x for x in 1:m if x != u && !bitv(adj[u], x)]
            if !isempty(nb) && !isempty(nn)
                v = nb[rint(r, length(nb))]
                wv = nn[rint(r, length(nn))]
                flip!(adj2, u, v); flip!(adj2, u, wv)
            else
                flip!(adj2, u, v)
            end
        else
            flip!(adj2, u, v)
        end
        st2 = stats(adj2, jmax)''')
rep('''        elseif dens_flag && !dens_ok(st2)
            rech += 1
            admisible = false
        end''', '''        elseif (dens_flag && !dens_ok(st2)) || (degwin && !degwin_ok(st2))
            rech += 1
            admisible = false
        end''')
io.open(p, "w", encoding="utf-8").write(s)
print("OK", n0, "->", len(s), "degwin x", s.count("degwin"))
