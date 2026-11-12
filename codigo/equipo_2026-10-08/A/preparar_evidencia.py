"""Write unapproved portable skill proposals; never accepts cases or baselines."""

import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).parent
RESULTS = ROOT / "resultados"
ACTOR = "Codex A 01a11bca-c456-7870-a545-465c7e0be059"


def write_json(name, data):
    (RESULTS / name).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    RESULTS.mkdir(exist_ok=True)
    roles = []

    def record(role, start, outputs, limitations):
        roles.append({"rol": role, "actor": ACTOR, "modo": "secuencial",
                      "inicioUtc": start, "finUtc": datetime.now(timezone.utc).isoformat(),
                      "entradas": ["INFORME.md", "gate_integral.py"], "salidas": outputs,
                      "comandos": [], "limitaciones": limitations})

    start = datetime.now(timezone.utc).isoformat()
    write_json("blueprint.nuevo.json", {
        "version": 1,
        "estados": [{"id": "control-analitico", "nombre": "CLI de controles del gate",
                     "url": "", "observado": True}],
        "transiciones": [], "elementos": [],
        "flujos": [{"id": "gate-uniforme", "nombre": "Controles de la envolvente y M cercano a uno",
                    "valor": "alto", "estados": ["control-analitico"],
                    "observado": True, "origen": "gate_integral.py; ejecución directa código 0"}],
    })
    record("Explorer", start, ["blueprint.nuevo.json"],
           ["CLI matemática, sin UI: no aplica navegador. Registro de artefactos posterior a exploración; tiempos previos no disponibles."])

    start = datetime.now(timezone.utc).isoformat()
    write_json("requisitos.nuevo.json", {"version": 1, "requisitos": [{
        "id": "uniformidad-M", "fuente": "INFORME.md §§2–4",
        "cita": "El margen de cola relativo a δ tiende a cero uniformemente: J_s(δ)/δ≤H_s→0.",
        "coherencia": 3, "completitud": 3, "testabilidad": 1,
        "invest": {"I": True, "N": False, "V": True, "E": True, "S": True, "T": False},
        "conflictos": [], "huecos": [{"descripcion": "Los controles finitos no prueban el límite asintótico.",
                                      "pregunta": "Gate externo de la prueba escrita pendiente."}],
        "criterios_propuestos": [], "nodos": ["gate-uniforme"],
    }]})
    record("Analyser", start, ["requisitos.nuevo.json"], ["Fuentes propias todavía sin gate externo."])

    start = datetime.now(timezone.utc).isoformat()
    write_json("casos.nuevo.json", {"version": 1, "casos": [{
        "id": "controles-integral", "archivo": "gate_integral.py", "requisitos": ["uniformidad-M"],
        "nodos": ["gate-uniforme"], "tipo": "borde", "datos": ["δ=2^-j, j=1..80", "ln s=10^4..10^48"],
        "tecnica": "limite", "clase": "M hacia 1 y endpoints de la envolvente",
        "oraculo": {"fuente": "requisito", "ref": "uniformidad-M", "auditado": False},
        "escenario": {"dado": "La prueba escrita", "cuando": "Se controlan sus bordes finitos",
                      "entonces": "No aparece una contradicción en los valores examinados"},
        "justificacion": "Sobre blueprint y requisitos nuevos sin aprobar; ejecutado directamente con código 0. No prueba asintótica.",
        "comando": ["python", "gate_integral.py"], "cubre": ["gate_integral.py"],
    }]})
    write_json("mutaciones.nuevo.json", {"version": 1, "mutaciones": [{
        "id": "invertir-brecha", "requisito": "uniformidad-M", "archivo": "gate_integral.py",
        "buscar": "assert 1 - (1 - delta)**p >= delta", "reemplazar": "assert 1 - (1 - delta)**p < delta",
        "por_que": "Invierte el control exacto de la brecha 1-M^p; propuesta sin ejecutar ni aprobar.",
    }]})
    record("Designer", start, ["casos.nuevo.json", "mutaciones.nuevo.json"],
           ["Propuestas sin aprobación: no se incorporan a casos ni mutaciones de config."])
    write_json("roles.json", roles)
    config = {"nombre": "A gate independiente F1 sección 4", "raiz": ".", "resultados": "resultados",
              "reglas": ["Controles finitos no prueban la asintótica ni #82.", "No aceptar baselines ni propuestas."],
              "precondiciones": [], "casos": [], "mutaciones": []}
    (ROOT / "pruebas-agenticas.json").write_text(json.dumps(config, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
