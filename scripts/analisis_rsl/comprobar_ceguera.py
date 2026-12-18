"""Comprobación de la ceguera de las sesiones de R3 y del adjudicador (Lab 6, fase 7; RS-P3-04).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/comprobar_ceguera.py \
      <transcripcion.jsonl> <ID> <tarea>

- <transcripcion.jsonl>: transcripción del subagente que guarda Claude Code
  (~/.claude/projects/<proyecto>/<sesión>/subagents/agent-<id>.jsonl).
- <tarea>: R2 | R3_ciego | R3_verificacion | adjudicacion.
- Lista cada llamada a herramienta (nombre y ruta, patrón, comando o URL) y marca las rutas prohibidas para esa tarea.
- Escribe `03_LITERATURA/05_RSL_PRISMA/extraccion/ceguera/<ID>_<tarea>.md` (se niega a sobrescribir) y sale con código 2
  si hay alguna ruta prohibida (la sesión se anula y se repite).
"""
import json
import sys
from pathlib import Path

PROHIBIDAS = {
    "R2": ["extraccion/_piloto_v1", "extraccion/_anuladas", "formulario_extraccion_v1", "prompt_R2_extraccion_v1", "extraccion/R3_", "extraccion/adjudicacion", "extraccion/claves", "instrucciones_R1_extraccion", "prompt_R3", "prompt_adjudicacion", "cribado/"],
    "R3_ciego": ["extraccion/_piloto_v1", "extraccion/_anuladas", "extraccion/R2", "extraccion/citas", "extraccion/acuerdo", "extraccion/final", "extraccion/R3_verificacion", "extraccion/adjudicacion", "extraccion/claves", "prompt_R2", "cribado/"],
    "R3_verificacion": ["extraccion/_piloto_v1", "extraccion/_anuladas", "extraccion/R2", "extraccion/acuerdo", "extraccion/final", "_citas.csv", "extraccion/R3_ciego", "extraccion/adjudicacion", "extraccion/claves", "prompt_R2", "cribado/"],
    "adjudicacion": ["extraccion/_piloto_v1", "extraccion/_anuladas", "extraccion/R2", "extraccion/citas", "extraccion/acuerdo", "extraccion/final", "extraccion/R3_ciego", "extraccion/R3_verificacion", "extraccion/claves", "prompt_R2", "prompt_R3", "cribado/"],
}
CLAVES = ("file_path", "path", "pattern", "command", "url", "query", "glob")


def llamadas(jsonl):
    for linea in jsonl.read_text(encoding="utf-8").splitlines():
        try:
            ev = json.loads(linea)
        except json.JSONDecodeError:
            continue
        msg = ev.get("message") or {}
        cont = msg.get("content") if isinstance(msg, dict) else None
        if not isinstance(cont, list):
            continue
        for c in cont:
            if isinstance(c, dict) and c.get("type") == "tool_use":
                inp = c.get("input") or {}
                det = " | ".join(f"{k}={inp[k]}" for k in CLAVES if k in inp)
                yield c.get("name", "?"), det


def main():
    if len(sys.argv) != 4 or sys.argv[3] not in PROHIBIDAS:
        sys.exit(__doc__)
    jsonl, ident, tarea = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    sal = Path("03_LITERATURA/05_RSL_PRISMA/extraccion/ceguera") / f"{ident}_{tarea}.md"
    if sal.exists():
        sys.exit(f"ABORTADO: {sal} ya existe.")
    filas, malas = [], []
    for nombre, det in llamadas(jsonl):
        norm = det.replace("\\", "/")
        prohib = [p for p in PROHIBIDAS[tarea] if p in norm]
        # La propia salida de la sesión está permitida.
        if tarea != "R2" and nombre == "Write":
            prohib = []
        filas.append((nombre, det, prohib))
        if prohib:
            malas.append((nombre, det, prohib))
    sal.parent.mkdir(parents=True, exist_ok=True)
    txt = [f"# Comprobación de la ceguera · {ident} · {tarea}", "",
           f"- Transcripción: `{jsonl.name}`", f"- Llamadas a herramientas: {len(filas)}",
           f"- Rutas prohibidas abiertas: {len(malas)} → **{'ANULAR Y REPETIR' if malas else 'ceguera conservada'}**", "",
           "| # | Herramienta | Entrada | Prohibida |", "|---|---|---|---|"]
    for i, (n, d, p) in enumerate(filas, 1):
        txt.append(f"| {i} | {n} | {d.replace('|', '/')[:200]} | {', '.join(p) or '—'} |")
    sal.write_text("\n".join(txt) + "\n", encoding="utf-8", newline="\n")
    print(f"{sal}: {len(filas)} llamadas, {len(malas)} prohibidas")
    sys.exit(2 if malas else 0)


if __name__ == "__main__":
    main()
