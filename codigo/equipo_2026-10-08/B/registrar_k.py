"""K extension: record proposals, empty-config Executor, and real logs without approvals."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
RESULTS = ROOT / "K_resultados"
CONFIG = ROOT / "pruebas-k.json"
PLUGIN = Path("C:/Users/ArielLevy/.codex/plugins/cache/pruebas-agenticas/pruebas-agenticas/0.5.25")
ACTOR = "Codex 01a11bca-c456-7870-a545-465c7e0be059, B K"
BLUEPRINT = {"version": 1,
             "estados": [{"id": "cli-k", "nombre": "Controles K y grados condicionados", "url": "", "observado": True}],
             "transiciones": [], "elementos": [],
             "flujos": [{"id": "k-cuotas", "nombre": "Dual, complemento y cuotas condicionadas",
                         "valor": "alto", "estados": ["cli-k"], "observado": True, "origen": "controles-k-final.log"}]}
REQUIREMENTS = {"version": 1, "requisitos": [{
    "id": "k-predicciones", "fuente": "Adjunto COORD 20261008-130809-b42ac28f0452-mensaje.md; INFORME §8",
    "cita": "Predicciones manuales a verificar: estrella K1,3 y complemento LP_K=14/5 (centro1,hojas3/5); bimodal triangulo+hojas LP_K=4 (altos1/3,bajos1).",
    "coherencia": 3, "completitud": 2, "testabilidad": 3,
    "invest": {"I": True, "N": False, "V": True, "E": True, "S": True, "T": True},
    "conflictos": [], "huecos": [{"descripcion": "No incluye disponibilidad asintótica ni tasa en L.",
                                  "pregunta": "Qué hipótesis desde F chico produce cuotas factibles con retención?"}],
    "criterios_propuestos": [], "nodos": ["cli-k", "k-cuotas"]}]}
CASES = {"version": 1, "casos": [{
    "id": "k-controles-conjuntos", "archivo": "selector_k.py", "requisitos": ["k-predicciones"],
    "nodos": ["cli-k", "k-cuotas"], "tipo": "positivo", "datos": ["n<=4", "estrella", "bimodal"],
    "tecnica": "tabla-decision", "clase": "predicciones y control conjunto del nuevo instrumento",
    "oraculo": {"fuente": "requisito", "ref": "k-predicciones", "auditado": False},
    "escenario": {"dado": "K y las predicciones de COORD", "cuando": "Se controlan dual y leyes condicionadas",
                  "entonces": "Se contrastan óptimos y distribuciones sin usar simetría F4"},
    "justificacion": "Propuesta conjunta sobre material sin aprobar; corrida directa final código 0. Internamente incluye contraejemplos y bordes.",
    "comando": ["python", "selector_k.py"], "cubre": ["selector_k.py", "selector_mixto.py"]}]}
MUTATIONS = {"version": 1, "mutaciones": [{
    "id": "olvidar-condicion-u", "requisito": "k-predicciones", "archivo": "selector_k.py",
    "buscar": "sample = quota - int(own)", "reemplazar": "sample = quota",
    "por_que": "Mide grado incondicional en vez de condicionado a u seleccionado; propuesta sin ejecutar."}]}


def now():
    return datetime.now(timezone.utc).isoformat()


def write_json(name, value):
    (RESULTS / name).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def run(name):
    argv = ["node", str(PLUGIN / "runner" / f"{name}.mjs"), str(CONFIG)]
    result = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=30)
    (RESULTS / f"{name}.log").write_text(result.stdout + result.stderr, encoding="utf-8")
    return {"argv": argv, "codigo": result.returncode, "log": f"K_resultados/{name}.log"}


def record(roles, name, start, outputs, commands):
    roles.append({"rol": name, "actor": ACTOR, "modo": "secuencial", "inicioUtc": start, "finUtc": now(),
                  "entradas": ["INFORME.md §8", "selector_k.py"], "salidas": outputs,
                  "comandos": commands, "limitaciones": [
                      "Registro de artefactos posterior al razonamiento; directo K conserva tiempos propios.",
                      "Sin aceptación de casos ni baseline; control conjunto, no aprobación de suite."]})


def main():
    RESULTS.mkdir(exist_ok=True)
    CONFIG.write_text(json.dumps({"nombre": "B K y cuotas condicionadas", "raiz": ".",
        "resultados": "K_resultados", "reglas": ["No usar LP como retención redondeada garantizada.",
        "Control seleccionado y control todo V son objetos distintos."],
        "precondiciones": [], "casos": [], "mutaciones": []}, indent=2), encoding="utf-8")
    roles = []
    for name, filename, data, validator in (
        ("Explorer", "blueprint.nuevo.json", BLUEPRINT, "delta"),
        ("Analyser", "requisitos.nuevo.json", REQUIREMENTS, "certificar"),
        ("Designer", "casos.nuevo.json", CASES, "trazabilidad"),
    ):
        start = now()
        write_json(filename, data)
        if name == "Designer":
            write_json("mutaciones.nuevo.json", MUTATIONS)
        record(roles, name, start, [filename], [run(validator)])
    start = now()
    direct = json.loads((ROOT / "ejecucion-k-final.json").read_text(encoding="utf-8-sig"))
    executor, gate = run("ejecutar"), run("compuerta")
    record(roles, "Executor", start, ["actual.json", "ejecutar.log", "compuerta.log"], [direct, executor, gate])
    start = now()
    actual = json.loads((RESULTS / "actual.json").read_text(encoding="utf-8"))
    write_json("cierre.json", {"fechaRegistroUtc": now(), "directoK": direct["codigo"],
        "ejecutar": executor["codigo"], "compuerta": gate["codigo"],
        "casosConfigurados": 0, "casosRunnerEjecutados": len(actual["resultados"]),
        "resultado": "Sin PASS; runner vacío sí corrió, faltan baseline y casos en config.",
        "casos": "Propuestos; no aprobados", "baseline": "Ausente; no fijado",
        "hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                   for name in ("selector_k.py", "registrar_k.py", "selector_mixto.py")}})
    write_json("defectos.nuevo.json", {"version": 1, "corrida": actual["idCorrida"], "defectos": []})
    record(roles, "Detective", start, ["cierre.json", "defectos.nuevo.json"], [])
    write_json("roles.json", roles)
    print(json.dumps({"directoK": direct["codigo"], "ejecutar": executor["codigo"],
                      "compuerta": gate["codigo"], "casosRunner": len(actual["resultados"])}, indent=2))


if __name__ == "__main__":
    main()
