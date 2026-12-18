"""Acuerdo R1–R2 en el piloto de texto completo (Lab 6, fase 6; modificación 9, instrucciones de R1 v1, sección B).

Uso (desde la raíz del proyecto, solo después de que R1 termine el piloto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/acuerdo_TC_piloto.py \
      <hoja_R1_piloto.xlsx> <R2_TC_piloto.csv> <piloto_TC_ids.txt> <salida_sin_extension>

- Valida el formato de las dos fuentes (mismos 10 IDs; Decisión en {Incluir, Excluir, vacía}; código solo al excluir,
  de IC1–IC4, EC1–EC4, EC6; vacía solo con «Problema de PDF» en Nota/motivo). Si hay errores, los lista y no calcula.
- Plan del piloto: n, p0 y tabla 2 × 2 (Incluir / Excluir), aparte y sin interpretar (ni kappa ni etiquetas).
  Los registros con problema de PDF en cualquiera de los dos quedan fuera de n y se listan.
- Descriptivo: coincidencia del código entre los excluidos por ambos; lista de desacuerdos para que R1 los revise.
- Escribe <salida>.json y <salida>.md con el SHA-256 de cada entrada. Se niega a sobrescribir.
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

from openpyxl import load_workbook

CODIGOS = {"IC1", "IC2", "IC3", "IC4", "EC1", "EC2", "EC3", "EC4", "EC6"}
CATS = ["Incluir", "Excluir"]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def txt(v):
    return "" if v is None else str(v).strip()


def leer_r1(xlsx):
    wb = load_workbook(xlsx, read_only=True, data_only=True)
    ws = wb["Texto completo"]
    filas = list(ws.iter_rows(values_only=True))
    cab = [txt(c) for c in filas[0]]
    idx = {k: cab.index(k) for k in ("ID", "Decisión", "Criterio", "Evidencia", "Nota")}
    out = {}
    for f in filas[1:]:
        i = txt(f[idx["ID"]])
        if not i:
            continue
        out[i] = {"decision": txt(f[idx["Decisión"]]), "criterio": txt(f[idx["Criterio"]]).upper(),
                  "evidencia": txt(f[idx["Evidencia"]]), "nota": txt(f[idx["Nota"]])}
    return out


def leer_r2(path):
    with open(path, encoding="utf-8", newline="") as f:
        return {r["id"]: {"decision": r["decision"].strip(), "criterio": r["criterio"].strip().upper(),
                          "evidencia": r["evidencia"], "nota": r["motivo"]} for r in csv.DictReader(f)}


def errores(nombre, d, ids):
    e = []
    if sorted(d) != sorted(ids):
        e.append(f"{nombre}: IDs distintos de la lista del piloto (faltan {sorted(set(ids) - set(d))}, "
                 f"sobran {sorted(set(d) - set(ids))})")
    for i, x in d.items():
        dec, c = x["decision"], x["criterio"]
        if dec not in ("Incluir", "Excluir", ""):
            e.append(f"{nombre} {i}: decisión no válida")
        elif dec == "Excluir" and c not in CODIGOS:
            e.append(f"{nombre} {i}: Excluir sin código válido")
        elif dec == "Incluir" and c:
            e.append(f"{nombre} {i}: código con Incluir")
        elif dec == "" and (c or not x["nota"].lower().startswith("problema de pdf")):
            e.append(f"{nombre} {i}: decisión vacía sin «Problema de PDF»")
    return e


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    hoja, r2csv, idstxt, sal = sys.argv[1:]
    sj, sm = Path(sal + ".json"), Path(sal + ".md")
    if sj.exists() or sm.exists():
        sys.exit(f"ABORTADO: {sj} o {sm} ya existe.")
    ids = [x.strip() for x in Path(idstxt).read_text(encoding="utf-8").splitlines() if x.strip()]
    r1, r2 = leer_r1(hoja), leer_r2(r2csv)
    e = errores("R1", r1, ids) + errores("R2", r2, ids)
    if e:
        sys.exit("FORMATO NO VÁLIDO (se corrige con R1 antes de calcular):\n- " + "\n- ".join(e))

    pdf = [i for i in ids if r1[i]["decision"] == "" or r2[i]["decision"] == ""]
    val = [i for i in ids if i not in pdf]
    tabla = {a: {b: sum(1 for i in val if r1[i]["decision"] == a and r2[i]["decision"] == b) for b in CATS}
             for a in CATS}
    n = len(val)
    acu = sum(tabla[c][c] for c in CATS)
    exc = [i for i in val if r1[i]["decision"] == r2[i]["decision"] == "Excluir"]
    des = [i for i in val if r1[i]["decision"] != r2[i]["decision"]]
    res = {
        "plan": "Modificación 9; instrucciones_R1_texto_completo.md v1, sección B: n, p0 y tabla; sin interpretar",
        "entradas": {Path(p).as_posix(): sha(p) for p in (hoja, r2csv, idstxt)},
        "n": n, "acuerdos": acu, "p0": round(acu / n, 3) if n else None,
        "tabla_R1_filas_R2_columnas": tabla,
        "problema_pdf": pdf,
        "excluidos_por_ambos": len(exc),
        "mismo_codigo_entre_excluidos_por_ambos": sum(1 for i in exc if r1[i]["criterio"] == r2[i]["criterio"]),
        "codigo_distinto": [{"id": i, "R1": r1[i]["criterio"], "R2": r2[i]["criterio"]}
                            for i in exc if r1[i]["criterio"] != r2[i]["criterio"]],
        "desacuerdos": [{"id": i, "R1": [r1[i]["decision"], r1[i]["criterio"]],
                         "R2": [r2[i]["decision"], r2[i]["criterio"]]} for i in des],
    }
    sj.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    L = ["# Acuerdo R1–R2 en el piloto de texto completo", "",
         f"Plan: {res['plan']}.", "", "Entradas (SHA-256):", ""]
    L += [f"- `{k}`: `{v}`" for k, v in res["entradas"].items()]
    L += ["", f"**n = {n}** · acuerdos = {acu} · **p₀ = {res['p0']}**"
          + (f" · fuera de n por problema de PDF: {', '.join(pdf)}" if pdf else ""), "",
          "| R1 \\ R2 | Incluir | Excluir |", "|---|---|---|"]
    L += [f"| {a} | {tabla[a]['Incluir']} | {tabla[a]['Excluir']} |" for a in CATS]
    L += ["", f"Excluidos por ambos: {len(exc)}; con el mismo código: {res['mismo_codigo_entre_excluidos_por_ambos']} "
          "(descriptivo).", ""]
    L += ["Desacuerdos de decisión (los revisa R1; reconciliación en la columna X):", ""]
    L += [f"- {d['id']}: R1 {' '.join(filter(None, d['R1']))} · R2 {' '.join(filter(None, d['R2']))}"
          for d in res["desacuerdos"]] or ["- ninguno"]
    L += ["", "Código distinto entre excluidos por ambos (descriptivo):", ""]
    L += [f"- {d['id']}: R1 {d['R1']} · R2 {d['R2']}" for d in res["codigo_distinto"]] or ["- ninguno"]
    sm.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
