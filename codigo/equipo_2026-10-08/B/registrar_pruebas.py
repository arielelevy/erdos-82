"""Record unapproved proposals and real validator outputs."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
RESULTS = ROOT / "resultados"
PLUGIN = Path("C:/Users/ArielLevy/.codex/plugins/cache/pruebas-agenticas/pruebas-agenticas/0.5.25")
ACTOR = "Codex 01a11bca-c456-7870-a545-465c7e0be059, A continua B"
OUTPUTS = {
    "Explorer": ["blueprint.nuevo.json"], "Analyser": ["requisitos.nuevo.json"],
    "Designer": ["casos.nuevo.json", "mutaciones.nuevo.json"],
    "Executor": ["compuerta.log", "ejecuciones-directas.json"],
    "Detective": ["defectos.nuevo.json", "estado-codigo.json"],
}


def now():
    return datetime.now(timezone.utc).isoformat()


def write_json(name, value):
    (RESULTS / name).write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")


def run_validator(name):
    argv = ["node", str(PLUGIN / "runner" / f"{name}.mjs"), str(ROOT / "pruebas-agenticas.json")]
    result = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=30)
    log = RESULTS / f"{name}.log"
    log.write_text(result.stdout + result.stderr, encoding="utf-8")
    return {"argv": argv, "codigo": result.returncode, "log": str(log.relative_to(ROOT))}


def record_role(roles, name, start, commands, limits):
    roles.append({"rol": name, "actor": ACTOR, "modo": "secuencial",
                  "inicioUtc": start, "finUtc": now(), "entradas": ["INFORME.md", "selector_mixto.py"],
                  "salidas": OUTPUTS[name], "comandos": commands, "limitaciones": limits})


def write_config():
    config = {"nombre": "B selector mixto", "raiz": ".", "resultados": "resultados",
              "reglas": ["No confundir control LP sobre V con spread del inducido.",
                         "Los controles finitos no prueban disponibilidad asintótica.",
                         "Sin aceptar propuestas ni baseline."],
              "precondiciones": [], "casos": [], "mutaciones": []}
    (ROOT / "pruebas-agenticas.json").write_text(json.dumps(config, indent=2), encoding="utf-8")


def write_blueprint():
    write_json("blueprint.nuevo.json", {"version": 1,
        "estados": [{"id": "cli-selector", "nombre": "Controles CLI por caso", "url": "", "observado": True}],
        "transiciones": [], "elementos": [],
        "flujos": [{"id": "mezcla-cuotas", "nombre": "Certificado mixto y contraste LP-entero", "valor": "alto",
                    "estados": ["cli-selector"], "observado": True, "origen": "controles-positivo/negativo/borde.log"}]})


def write_requirements():
    write_json("requisitos.nuevo.json", {"version": 1, "requisitos": [{
        "id": "contraste-y-cuotas", "fuente": "INFORME.md §§1,2,4,6",
        "cita": "La presencia de x_u en la activación es esencial. El LP de F4 no es una relajación superior de (2); puede dar un óptimo inferior al entero.",
        "coherencia": 3, "completitud": 2, "testabilidad": 3,
        "invest": {"I": True, "N": False, "V": True, "E": True, "S": True, "T": True},
        "conflictos": [], "huecos": [{"descripcion": "Control finito no demuestra disponibilidad bajo F chico.",
                                      "pregunta": "Cómo garantizar carrier, cuotas y margen uniformemente en L?"}],
        "criterios_propuestos": [], "nodos": ["cli-selector", "mezcla-cuotas"]}]})


def write_design():
    cases = []
    for case, kind, technique, group in (
        ("positivo", "positivo", "tabla-decision", "cuotas completas e interiores; cuatro filtros"),
        ("negativo", "negativo", "particion", "LP distinto del entero y simetría LP falsa"),
        ("borde", "borde", "limite", "carrier vacío y cuotas fuera del dominio"),
    ):
        cases.append({"id": "selector-" + case, "archivo": "selector_mixto.py",
                      "requisitos": ["contraste-y-cuotas"], "nodos": ["cli-selector", "mezcla-cuotas"],
                      "tipo": kind, "datos": [group], "tecnica": technique, "clase": group,
                      "oraculo": {"fuente": "requisito", "ref": "contraste-y-cuotas", "auditado": False},
                      "escenario": {"dado": "Un control finito documentado", "cuando": "Se ejecuta " + case,
                                    "entonces": "Se respeta el predicado y se conserva su límite de alcance"},
                      "justificacion": "Diseño sobre propuestas sin aprobar. Comando ejecutado directamente con código 0; registro por argv.",
                      "comando": ["python", "selector_mixto.py", "--caso", case], "cubre": ["selector_mixto.py"]})
    write_json("casos.nuevo.json", {"version": 1, "casos": cases})
    write_json("mutaciones.nuevo.json", {"version": 1, "mutaciones": [{
        "id": "aceptar-cuota-imposible", "requisito": "contraste-y-cuotas", "archivo": "selector_mixto.py",
        "buscar": "not 0 <= quota <= len(group)", "reemplazar": "not 0 <= quota <= len(group) + 1",
        "por_que": "Permite una cuota mayor que la clase; propuesta, no ejecutada."}]})


def write_defects():
    write_json("defectos.nuevo.json", {"version": 1, "corrida": "ejecuciones-directas.json",
        "defectos": [{"id": "simetria-lp-F4", "titulo": "LP sobre todo V no es simétrico por complemento",
                     "clase": "defecto", "estado": "confirmada", "conocido": "nueva",
                     "severidad": "alta", "prioridad": "alta",
                     "razon": "Afecta la interpretación del filtro de la tabla F4, no el predicado entero",
                     "requisito": "contraste-y-cuotas", "casos": ["selector-negativo"],
                     "causa": "Término -x no constante bajo complemento; prueba exacta INFORME §6",
                     "divergencia": "Afirmación heredada de F4, no regresión de este instrumento",
                     "reproducir": ["python selector_mixto.py --caso negativo"],
                     "evidencia": ["resultados/controles-negativo.json", "controles-negativo.log"],
                     "accion": "COORD evaluar corrección de la fila LP en F4 sin modificar nota ajena"}]})


def write_snapshot():
    files = (ROOT / "selector_mixto.py", ROOT / "registrar_pruebas.py", ROOT / "requirements.txt")
    write_json("estado-codigo.json", {"fechaRegistroUtc": now(), "archivos": {
        path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in files},
        "nota": "Hashes al cierre; selector_mixto.py sin cambios desde las tres corridas directas."})


def run_stage(roles, name, writer, validator, limits):
    start = now()
    writer()
    record_role(roles, name, start, [run_validator(validator)], limits)


def main():
    RESULTS.mkdir(exist_ok=True)
    write_config()
    roles = []
    run_stage(roles, "Explorer", write_blueprint, "delta",
              ["Sin UI. Tiempos de escritura/validación; observaciones directas previas registradas por comando."])
    run_stage(roles, "Analyser", write_requirements, "certificar",
              ["Requisitos nuevos sin aprobar; prueba propia sin gate externo."])
    run_stage(roles, "Designer", write_design, "trazabilidad",
              ["Casos y mutación propuestos, sin aceptación."])
    start = now()
    direct = json.loads((RESULTS / "ejecuciones-directas.json").read_text(encoding="utf-8-sig"))
    gate = run_validator("compuerta")
    record_role(roles, "Executor", start, direct + [gate],
                ["Directos previos con tiempos propios; sin suite aprobada ni mutaciones."])
    start = now()
    write_snapshot()
    write_defects()
    record_role(roles, "Detective", start, [],
                ["Compuerta 2 sin actual.json. No PASS; sin baseline aprobado; sin tickets externos."])
    write_json("roles.json", roles)
    print(json.dumps({"directos": [row["codigo"] for row in direct], "compuerta": gate["codigo"],
                      "roles": len(roles)}, indent=2))


if __name__ == "__main__":
    main()
