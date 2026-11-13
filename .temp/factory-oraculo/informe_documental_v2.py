"""Oráculo por defecto de Factory (goals_factory_autoprep): el informe del frente y sus pruebas declaradas.

Uso: python -I -S informe_estado_v2.py <informe.md>. Aprueba (exit 0) sólo si el informe existe, su último `ESTADO:`
dice «listo para integrar», declara al menos una línea `PRUEBA: <comando>` y cada comando sale con 0. Corre los
comandos sin intérprete de shell, en el cwd del objetivo, con el tiempo restante del plazo de la verificación. No es
un sandbox: corre lo que el frente declaró, con el mismo usuario con el que el frente ya trabaja en el repo.
"""
import os
import re
import shlex
import shutil
import subprocess
import sys
import time

LIMIT = 290
import types
_executor = types.ModuleType("factory_subproc")
exec(compile('"""Correr un programa externo sin que pueda colgar al server.\n\nUna sola función, `correr`, para todo lo que el lienzo lanza y espera (git, powershell, tmux).\nJunta las tres lecciones que estaban repartidas (revisión 2026-10-04, 0.5):\n\n- La salida va a ARCHIVOS temporales, no a tuberías. Con una credencial de git vencida el Git\n  Credential Manager queda vivo como nieto de git y retiene la tubería: `subprocess.run(timeout=)`\n  mata a git pero la lectura sigue colgada para siempre (medido el 2026-10-03 en health; el mismo\n  cuelgue estaba latente en secretos.leer_git_local). Un archivo no espera a nadie.\n- Al vencer el plazo se mata el ÁRBOL (taskkill /T /F en Windows, el grupo de procesos en el\n  resto), no solo el hijo: el nieto es justamente el que retiene.\n- Sin stdin heredado (DEVNULL): un proceso sin consola heredable hace fallar el DuplicateHandle con\n  WinError 50 (medido en health con powershell). Y sin ventana (CREATE_NO_WINDOW).\n\nSin `own_tree`, no levanta TimeoutExpired ni OSError: devuelve código y motivo en stderr.\n`own_tree` exige pertenencia/limpieza comprobada mediante Job Windows; si falla, propaga\nOSError para que el caller conserve el resultado incierto en lugar de acreditar limpieza.\n"""\n\nfrom __future__ import annotations\n\nimport os\nimport signal\nimport subprocess\nimport sys\nimport tempfile\nimport threading\n\nWINDOWS = sys.platform == "win32"\nCREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)\n\nVENCIDO = 124  # como `timeout` de coreutils: se mató el árbol porque no terminó a tiempo\nNO_ARRANCO = 127  # como la shell con un comando que no existe: OSError al lanzar\n\n# Lo que evita que git (o el Git Credential Manager) abra una ventana de login o pregunte por\n# consola: en un server sin nadie mirando, una pregunta es un cuelgue.\nENV_SIN_PROMPTS = {"GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}\n\n\n# SetErrorMode: sin el cuadro modal de Windows cuando un hijo no arranca. Medido el 2026-10-21: con la\n# RAM al límite, el `git ls-remote` de health (cada 300 s) hacía fallar a git-remote-https.exe con\n# 0xc0000142 y Windows le mostraba a Ariel «Application Error» en el escritorio. El modo se hereda a\n# todo lo que el server lanza (salvo CREATE_DEFAULT_ERROR_MODE): el hijo falla con su código y\n# `correr` lo devuelve como cualquier otro error, sin que nadie tenga que cerrar un cartel.\nSEM_FAILCRITICALERRORS = 0x0001\nSEM_NOGPFAULTERRORBOX = 0x0002\nSEM_NOOPENFILEERRORBOX = 0x8000\nSIN_CUADROS = SEM_FAILCRITICALERRORS | SEM_NOGPFAULTERRORBOX | SEM_NOOPENFILEERRORBOX\n\n\ndef sin_cuadros_de_error() -> int | None:\n    """Apaga los cuadros de error del sistema para este proceso y sus hijos. Devuelve el modo nuevo\n    (None fuera de Windows o si la llamada no está). Conserva los bits que ya hubiera."""\n    if not WINDOWS:\n        return None\n    try:\n        import ctypes\n\n        k32 = ctypes.WinDLL("kernel32", use_last_error=True)\n        modo = k32.GetErrorMode() | SIN_CUADROS\n        k32.SetErrorMode(modo)\n        return k32.GetErrorMode()\n    except OSError, AttributeError:\n        return None\n\n\ndef _matar_arbol(p: subprocess.Popen) -> None:\n    """Mata `p` y todo lo que lanzó. Nunca levanta: si ya terminó, no hay nada que matar."""\n    if WINDOWS:\n        try:\n            subprocess.run(\n                ["taskkill", "/T", "/F", "/PID", str(p.pid)],\n                stdin=subprocess.DEVNULL,\n                stdout=subprocess.DEVNULL,\n                stderr=subprocess.DEVNULL,\n                timeout=10,\n                creationflags=CREATE_NO_WINDOW,\n            )\n        except OSError, subprocess.SubprocessError:\n            pass\n    else:\n        try:\n            os.killpg(p.pid, signal.SIGKILL)  # arrancó con start_new_session: su grupo es su pid\n        except OSError:\n            pass\n    try:\n        p.kill()\n    except OSError:\n        pass\n    try:\n        p.wait(timeout=5)\n    except subprocess.TimeoutExpired:\n        pass  # no se espera más: el código de salida ya es VENCIDO\n\n\ndef _escribir(stdin, datos: bytes) -> None:\n    try:\n        stdin.write(datos)\n    except OSError:\n        pass  # el programa terminó o cerró su entrada sin leerla: no es asunto nuestro\n    finally:\n        try:\n            stdin.close()\n        except OSError:\n            pass\n\n\ndef correr(\n    argv: list[str] | str,\n    *,\n    entrada: str | None = None,\n    timeout: float,\n    sin_prompts: bool = False,\n    env: dict | None = None,\n    cwd: str | None = None,\n    max_output: int | None = None,\n    own_tree: bool = False,\n) -> tuple[int, str, str]:\n    """(código de salida, stdout, stderr) como texto UTF-8 (lo ilegible se reemplaza).\n\n    `entrada` va por una tubería que escribe un hilo aparte y no por un archivo temporal: suele ser\n    un secreto (`git credential approve` lleva la contraseña) y los secretos del lienzo no tocan\n    disco (secretos.py). Escribir no cuelga como leer: si el programa no la lee, el hilo queda\n    trabado en un write que muere con el proceso al vencer el plazo.\n\n    Al vencer `timeout` mata el árbol y devuelve (VENCIDO, lo que haya salido, motivo). Si el\n    programa no existe o no se puede lanzar, (NO_ARRANCO, "", motivo)."""\n    entorno = {**os.environ, **(env or {}), **(ENV_SIN_PROMPTS if sin_prompts else {})}\n    programa = argv if isinstance(argv, str) else argv[0]\n    extra = {"creationflags": CREATE_NO_WINDOW} if WINDOWS else {"start_new_session": True}\n    job = None\n    if own_tree and WINDOWS:\n        from win_job import CREATE_SUSPENDED, OwnedJob\n\n        job = OwnedJob()\n        extra["creationflags"] |= CREATE_SUSPENDED\n    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:\n        try:\n            p = subprocess.Popen(\n                argv,\n                stdin=subprocess.PIPE if entrada is not None else subprocess.DEVNULL,\n                stdout=out,\n                stderr=err,\n                env=entorno,\n                cwd=cwd,\n                **extra,\n            )\n        except OSError as e:\n            if job is not None:\n                job.close()\n            return NO_ARRANCO, "", f"no se pudo lanzar {programa}: {type(e).__name__}: {e}"\n        if job is not None:\n            try:\n                job.attach_and_resume(p)\n            except OSError:\n                p.kill()\n                p.wait(timeout=5)\n                job.close()\n                raise\n        if entrada is not None:\n            threading.Thread(target=_escribir, args=(p.stdin, entrada.encode("utf-8")), daemon=True).start()\n        try:\n            rc = p.wait(timeout=timeout)\n            motivo = ""\n        except subprocess.TimeoutExpired:\n            _matar_arbol(p)\n            rc, motivo = VENCIDO, f"{programa} no termino en {timeout:g} s: se mato el arbol de procesos"\n        finally:\n            if job is not None:\n                job.close()\n\n        def leer(f) -> str:\n            f.seek(0)\n            return f.read(max_output if max_output is not None else -1).decode("utf-8", errors="replace")\n\n        stdout, stderr = leer(out), leer(err)\n    if motivo:\n        stderr = (stderr + "\\n" + motivo).strip()\n    return rc, stdout, stderr\n', "subproc.py", "exec"), _executor.__dict__)
_jobs = types.ModuleType("win_job")
exec(compile('"""Árbol Windows exclusivo: asignar suspendido antes de que pueda crear descendientes.\n\nSólo se usa para procesos que este runner acaba de lanzar. Nunca toma PIDs persistidos.\nJob Objects: https://learn.microsoft.com/windows/win32/procthread/job-objects\n"""\n\nfrom __future__ import annotations\n\nimport ctypes as c\nimport time\nfrom ctypes import wintypes as w\n\nCREATE_SUSPENDED = 0x00000004\n\n\nclass BasicLimits(c.Structure):\n    _fields_ = [("process_time", c.c_longlong), ("job_time", c.c_longlong), ("flags", w.DWORD),\n                ("min_working", c.c_size_t), ("max_working", c.c_size_t), ("active", w.DWORD),\n                ("affinity", c.c_size_t), ("priority", w.DWORD), ("scheduling", w.DWORD)]\n\n\nclass IoCounters(c.Structure):\n    _fields_ = [(name, c.c_ulonglong) for name in ("read_ops", "write_ops", "other_ops", "read_bytes", "write_bytes", "other_bytes")]\n\n\nclass ExtendedLimits(c.Structure):\n    _fields_ = [("basic", BasicLimits), ("io", IoCounters), ("process_memory", c.c_size_t),\n                ("job_memory", c.c_size_t), ("peak_process", c.c_size_t), ("peak_job", c.c_size_t)]\n\n\nclass Accounting(c.Structure):\n    _fields_ = [("user", c.c_longlong), ("kernel", c.c_longlong), ("period_user", c.c_longlong),\n                ("period_kernel", c.c_longlong), ("faults", w.DWORD), ("total", w.DWORD),\n                ("active", w.DWORD), ("terminated", w.DWORD)]\n\n\nclass ThreadEntry(c.Structure):\n    _fields_ = [("size", w.DWORD), ("usage", w.DWORD), ("id", w.DWORD), ("owner", w.DWORD),\n                ("priority", w.LONG), ("delta", w.LONG), ("flags", w.DWORD)]\n\n\nclass OwnedJob:\n    def __init__(self, *, name=None):\n        self.api = c.WinDLL("kernel32", use_last_error=True)\n        signatures = {\n            "CreateJobObjectW": ([c.c_void_p, w.LPCWSTR], w.HANDLE),\n            "SetInformationJobObject": ([w.HANDLE, c.c_int, c.c_void_p, w.DWORD], w.BOOL),\n            "QueryInformationJobObject": ([w.HANDLE, c.c_int, c.c_void_p, w.DWORD, c.c_void_p], w.BOOL),\n            "AssignProcessToJobObject": ([w.HANDLE, w.HANDLE], w.BOOL),\n            "TerminateJobObject": ([w.HANDLE, w.UINT], w.BOOL),\n            "CreateToolhelp32Snapshot": ([w.DWORD, w.DWORD], w.HANDLE),\n            "Thread32First": ([w.HANDLE, c.POINTER(ThreadEntry)], w.BOOL),\n            "Thread32Next": ([w.HANDLE, c.POINTER(ThreadEntry)], w.BOOL),\n            "OpenThread": ([w.DWORD, w.BOOL, w.DWORD], w.HANDLE),\n            "ResumeThread": ([w.HANDLE], w.DWORD),\n            "CloseHandle": ([w.HANDLE], w.BOOL),\n        }\n        for api_name, (arguments, result) in signatures.items():\n            function = getattr(self.api, api_name)\n            function.argtypes, function.restype = arguments, result\n        self.handle = self.api.CreateJobObjectW(None, name)\n        if not self.handle:\n            raise c.WinError(c.get_last_error())\n        if name and c.get_last_error() == 183:\n            self.api.CloseHandle(self.handle)\n            self.handle = None\n            raise OSError("El Job Object nombrado ya existe; no se adopta")\n        limits = ExtendedLimits()\n        limits.basic.flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE, sin breakaway\n        if not self.api.SetInformationJobObject(self.handle, 9, c.byref(limits), c.sizeof(limits)):\n            error = c.WinError(c.get_last_error())\n            self.api.CloseHandle(self.handle)\n            self.handle = None\n            raise error\n\n    def attach_and_resume(self, process):\n        if not self.api.AssignProcessToJobObject(self.handle, int(process._handle)):\n            raise c.WinError(c.get_last_error())\n        snapshot = self.api.CreateToolhelp32Snapshot(4, 0)  # TH32CS_SNAPTHREAD\n        if snapshot == c.c_void_p(-1).value:\n            raise c.WinError(c.get_last_error())\n        try:\n            entry = ThreadEntry()\n            entry.size = c.sizeof(entry)\n            found = self.api.Thread32First(snapshot, c.byref(entry))\n            while found:\n                if entry.owner == process.pid:\n                    self._resume(entry.id)\n                    return\n                found = self.api.Thread32Next(snapshot, c.byref(entry))\n            raise OSError("No se encontró el hilo del proceso suspendido propio")\n        finally:\n            self.api.CloseHandle(snapshot)\n\n    def attach_current(self):\n        """Guardián dedicado: todo hijo nace dentro del Job, sin ventana sin pertenencia."""\n        if not self.api.AssignProcessToJobObject(self.handle, -1):  # GetCurrentProcess pseudo-handle\n            raise c.WinError(c.get_last_error())\n\n    def _resume(self, tid):\n        handle = self.api.OpenThread(2, False, tid)  # THREAD_SUSPEND_RESUME\n        if not handle:\n            raise c.WinError(c.get_last_error())\n        try:\n            if self.api.ResumeThread(handle) == 0xFFFFFFFF:\n                raise c.WinError(c.get_last_error())\n        finally:\n            self.api.CloseHandle(handle)\n\n    def close(self):\n        if not self.handle:\n            return\n        try:\n            if not self.api.TerminateJobObject(self.handle, 0):\n                raise c.WinError(c.get_last_error())\n            deadline = time.monotonic() + 3\n            while True:\n                accounting = Accounting()\n                if not self.api.QueryInformationJobObject(self.handle, 1, c.byref(accounting), c.sizeof(accounting), None):\n                    raise c.WinError(c.get_last_error())\n                if not accounting.active:\n                    break\n                if time.monotonic() >= deadline:\n                    raise OSError("El árbol propio de revisión no terminó al cerrar su Job Object")\n                time.sleep(0.02)\n        finally:\n            self.api.CloseHandle(self.handle)\n            self.handle = None\n', "win_job.py", "exec"), _jobs.__dict__)
sys.modules["win_job"] = _jobs
SHELLS = {"cmd", "powershell", "pwsh", "sh", "bash", "dash", "zsh", "fish", "wscript", "cscript"}


def resolver(argv):
    """En Windows `npx`, `npm` o `yarn` son .cmd: sin shell, CreateProcess no los encuentra (WinError 2). Se resuelve
    el ejecutable del PATH (con PATHEXT) y se corre por su ruta completa; lo que el frente escribió no cambia."""
    exe = shutil.which(argv[0])
    return [exe, *argv[1:]] if exe else argv


CONTRATO = "documental"
VEREDICTOS = ("probado", "refutado", "abierto", "medido")


def _documentos(text):
    # Negrita (`**DOCUMENTO:** ruta`) se admite; `DOCUMENTO:` entre backticks es una cita, no una declaración.
    rutas = [line.strip().strip("`* ") for line in re.findall(r"(?m)^\W*DOCUMENTO:(?!`)\s*(.+)$", text)
             if line.strip().strip("`* ")]
    for ruta in rutas:
        norm = ruta.replace("\\", "/")
        if os.path.isabs(norm) or ":" in norm or ".." in norm.split("/"):
            return rutas, f"DOCUMENTO fuera del repo: {ruta}"
        if not os.path.isfile(norm) or os.path.getsize(norm) == 0:
            return rutas, f"DOCUMENTO inexistente o vacío: {ruta}"
    return rutas, None


def contrato(text, pruebas):
    """Motivo de falla del contrato, o None si se cumple. Las PRUEBA declaradas igual se corren después."""
    docs, error = _documentos(text)
    if error:
        return error
    if CONTRATO == "documental":
        if not docs:
            return "contrato documental sin `DOCUMENTO: <ruta>` (el entregable tiene que existir en el repo)"
        return None
    found = re.findall(r"(?mi)^\W*VEREDICTO:\s*(.+)$", text)
    if not found:
        return "contrato research sin `VEREDICTO: probado | refutado | abierto | medido`"
    words = found[-1].strip().strip("`* ").split()
    veredicto = words[0].lower().strip(".,;:`*") if words else ""
    if veredicto not in VEREDICTOS:
        return f"VEREDICTO desconocido: {found[-1].strip()}"
    if veredicto == "refutado" and not re.search(r"(?mi)^\W*TESTIGO:\s*\S", text):
        return "VEREDICTO refutado sin `TESTIGO: <contraejemplo o caso>`"
    if veredicto == "abierto" and not re.search(r"(?mi)^\W*OBST[ÁA]CULO:\s*\S", text):
        return "VEREDICTO abierto sin `OBSTÁCULO: <qué lo frena>`"
    if veredicto in ("probado", "medido") and not pruebas and not docs:
        return f"VEREDICTO {veredicto} sin evidencia (`PRUEBA:` que pase o `DOCUMENTO:`)"
    return None



def main(path):
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as exc:
        print(f"FALLA: no se pudo leer el informe {path}: {exc}")
        return 1
    estados = re.findall(r"(?mi)^\W*ESTADO:\s*(.+)$", text)
    if not estados:
        print("FALLA: el informe no tiene una línea ESTADO:")
        return 1
    if "listo para integrar" not in estados[-1].lower():
        print(f"FALLA: el último ESTADO no dice «listo para integrar»: {estados[-1].strip()}")
        return 1
    pruebas = [line.strip() for line in re.findall(r"(?m)^\W*PRUEBA:(?!`)\s*(.+)$", text) if line.strip()]
    falla = contrato(text, pruebas)
    if falla:
        print(f"FALLA: {falla}")
        return 1
    start = time.monotonic()
    for command in pruebas:
        argv = [part.strip('"') for part in shlex.split(command.strip("`"), posix=os.name != "nt")]
        name = os.path.basename(argv[0]).lower() if argv else ""
        if not argv or name.removesuffix(".exe") in SHELLS or name.endswith((".bat", ".cmd", ".ps1")):
            print(f"FALLA: prueba sin comando o con un intérprete de shell: {command}")
            return 1
        left = LIMIT - (time.monotonic() - start)
        if left <= 0:
            print(f"FALLA: sin tiempo para correr {command}")
            return 1
        try:
            code, out, err = _executor.correr(resolver(argv), timeout=left, own_tree=True)
        except OSError as exc:
            print(f"FALLA: no se confirmó la limpieza de {command}: {exc}")
            return 1
        print(f"code={code} {command}\n{out[-4000:]}{err[-4000:]}")
        if code != 0:
            hint = "" if shutil.which(argv[0]) else " (si el programa no está en el PATH, escribí `node node_modules/...`)"
            print(f"FALLA: {command} salió con {code}{hint}")
            return 1
    print(f"OK: ESTADO listo para integrar y {len(pruebas)} prueba(s) declarada(s) en verde")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]) if len(sys.argv) == 2 else 2)
