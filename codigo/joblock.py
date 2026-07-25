"""
joblock.py — candado de instancia unica por script.

POR QUE EXISTE. Se relanzaron jobs sin matar los anteriores y quedaron 3 procesos de
longrun_M4_exact.py y 2 de selfreference_attack.py escribiendo el MISMO log y el MISMO JSON.
Los datos quedaron entreverados: aparecian filas de una corrida con parametros de la otra, y no
habia manera de saber que fila venia de que corrida. Eso es peor que no tener datos, porque una
tabla entreverada se lee como si fuera consistente.

USO. Primera linea del bloque main de cada script largo:

    from joblock import single_instance
    single_instance(__file__)

Si ya hay otra instancia viva del mismo script, aborta con codigo 1 en vez de duplicar la
escritura. El candado guarda el PID y se ignora si el proceso quedo huerfano (PID muerto).
"""
import os
import sys

LOCKDIR = "resultados_funsearch"


def _alive(pid):
    """¿Sigue vivo ese PID? (Windows: tasklist; POSIX: signal 0)"""
    try:
        if os.name == "nt":
            out = os.popen('tasklist /FI "PID eq %d" /NH' % pid).read()
            return str(pid) in out
        os.kill(pid, 0)
        return True
    except Exception:
        return False


def single_instance(script_path, quiet=False):
    """Aborta si ya corre otra instancia de este script. Devuelve la ruta del candado."""
    name = os.path.basename(script_path).replace(".py", "")
    lock = os.path.join(LOCKDIR, name + ".lock")
    if os.path.exists(lock):
        try:
            old = int(open(lock).read().strip())
        except Exception:
            old = None
        if old and old != os.getpid() and _alive(old):
            print("ABORTADO: ya corre %s con PID %d. Matalo antes de relanzar." % (name, old),
                  flush=True)
            sys.exit(1)
        if not quiet:
            print("(candado huerfano de PID %s descartado)" % old, flush=True)
    os.makedirs(LOCKDIR, exist_ok=True)
    with open(lock, "w") as fh:
        fh.write(str(os.getpid()))
    import atexit
    atexit.register(lambda: os.path.exists(lock) and os.remove(lock))
    return lock
