# Lanzador: adversario fraccional sobre cografos con L = 6, 7 hojas (semilla y tiempo por argumento).
import sys, E_cotree_frac as M
tmax = float(sys.argv[1]); L = int(sys.argv[3])
M.busca(L, M.cograph_random, "COGRAFO", tmax)
