"""Kappa binario y PABAK del piloto de texto completo (Lab 6; ampliación de la modificación 7 y modificación 10).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/acuerdo_TC_piloto_kappa.py

Plan registrado (protocolo_RSL.md, ampliación de la modificación 7, 05/11/2026): en texto completo se informan n, p0,
la tabla de contingencia, el kappa de Cohen binario (Incluir frente a Excluir) y el PABAK, solo descriptivos
(sin IC ni nivel de McHugh). La modificación 10 restringe ese acuerdo a los 10 del piloto (decisiones independientes).

Solo lectura de las entradas (versionadas en git):
  - cribado/CUADROS_JHUNIOR_Cribado_TC_R1_piloto.xlsx, hoja «Texto completo» (primeras decisiones de R1);
  - cribado/R2_TC/R2_TC_piloto.csv (decisiones de R2);
  - texto_completo/piloto_TC_ids.txt (los 10 IDs);
  - cribado/acuerdo/acuerdo_TC_piloto_20261130.json (tabla ya publicada por acuerdo_TC_piloto.py).
Recalcula la tabla desde las dos fuentes y exige que coincida con la del JSON y que los SHA-256 que ese JSON firma
coincidan con los archivos actuales; si no, aborta sin escribir.
pe = suma de los productos de las marginales de cada revisor; kappa = (p0 - pe) / (1 - pe); PABAK = 2 p0 - 1.
Escribe cribado/acuerdo/acuerdo_TC_piloto_kappa.{json,md} con procedencia (commit y SHA-256). Se niega a sobrescribir.
"""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parents[5]
RSL = RAIZ / "03_LITERATURA" / "05_RSL_PRISMA"
HOJA_R1 = RSL / "cribado" / "CUADROS_JHUNIOR_Cribado_TC_R1_piloto.xlsx"
R2CSV = RSL / "cribado" / "R2_TC" / "R2_TC_piloto.csv"
IDS = RSL / "texto_completo" / "piloto_TC_ids.txt"
PREVIO = RSL / "cribado" / "acuerdo" / "acuerdo_TC_piloto_20261130.json"
SALIDA = RSL / "cribado" / "acuerdo" / "acuerdo_TC_piloto_kappa"
SCRIPT = Path(__file__).resolve()
CATS = ["Incluir", "Excluir"]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rel(p):
    return Path(p).resolve().relative_to(RAIZ).as_posix()


def txt(v):
    return "" if v is None else str(v).strip()


def git(*args):
    r = subprocess.run(["git", "-C", str(RAIZ), *args], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout.strip()


def procedencia(entradas):
    _, commit = git("rev-parse", "HEAD")
    estado = {}
    for p in entradas:
        rc, _ = git("ls-files", "--error-unmatch", rel(p))
        _, cambios = git("status", "--porcelain", "--", rel(p))
        estado[rel(p)] = {"sha256": sha(p), "versionado": rc == 0, "sin_cambios_locales": cambios == ""}
    return commit, estado


def leer_r1():
    wb = load_workbook(HOJA_R1, read_only=True, data_only=True)
    filas = list(wb["Texto completo"].iter_rows(values_only=True))
    wb.close()
    cab = [txt(c) for c in filas[0]]
    iI, iD = cab.index("ID"), cab.index("Decisión")
    return {txt(f[iI]): txt(f[iD]) for f in filas[1:] if f and txt(f[iI])}


def leer_r2():
    with open(R2CSV, encoding="utf-8", newline="") as f:
        return {r["id"].strip(): r["decision"].strip() for r in csv.DictReader(f)}


def main():
    sj, sm = SALIDA.with_suffix(".json"), SALIDA.with_suffix(".md")
    if sj.exists() or sm.exists():
        sys.exit(f"ABORTADO: {rel(sj)} o {rel(sm)} ya existe.")
    errores = []
    ids = [x.strip() for x in IDS.read_text(encoding="utf-8").splitlines() if x.strip()]
    r1, r2 = leer_r1(), leer_r2()
    for nombre, d in (("R1", r1), ("R2", r2)):
        if sorted(d) != sorted(ids):
            errores.append(f"{nombre}: IDs distintos de piloto_TC_ids.txt")
        if any(v not in CATS for k, v in d.items() if k in ids):
            errores.append(f"{nombre}: decisión fuera de {CATS} (problema de PDF u otra); este cálculo no la admite")
    previo = json.loads(PREVIO.read_text(encoding="utf-8"))
    for p, h in previo["entradas"].items():
        if sha(RAIZ / p) != h:
            errores.append(f"{p} cambió desde acuerdo_TC_piloto_20261130.json")
    if errores:
        sys.exit("ABORTADO:\n- " + "\n- ".join(errores))

    tabla = {a: {b: sum(1 for i in ids if r1[i] == a and r2[i] == b) for b in CATS} for a in CATS}
    if tabla != previo["tabla_R1_filas_R2_columnas"]:
        sys.exit("ABORTADO: la tabla recalculada no coincide con acuerdo_TC_piloto_20261130.json")
    n = sum(tabla[a][b] for a in CATS for b in CATS)
    acu = sum(tabla[c][c] for c in CATS)
    p0 = acu / n
    marg_r1 = {c: sum(tabla[c].values()) for c in CATS}
    marg_r2 = {c: sum(tabla[a][c] for a in CATS) for c in CATS}
    pe = sum(marg_r1[c] * marg_r2[c] for c in CATS) / n ** 2
    kappa = (p0 - pe) / (1 - pe) if pe < 1 else None
    pabak = 2 * p0 - 1
    commit, entradas = procedencia([HOJA_R1, R2CSV, IDS, PREVIO])
    if not all(e["versionado"] and e["sin_cambios_locales"] for e in entradas.values()):
        print("AVISO: alguna entrada no está versionada o tiene cambios locales (ver «entradas»).")
    res = {
        "plan": ("protocolo_RSL.md, ampliación de la modificación 7 (05/11/2026): n, p0, tabla, kappa de Cohen binario "
                 "(Incluir frente a Excluir) y PABAK, solo descriptivos, sin IC ni nivel de McHugh; modificación 10: "
                 "solo los 10 del piloto"),
        "script": rel(SCRIPT), "script_sha256": sha(SCRIPT), "commit": commit, "entradas": entradas,
        "n": n, "acuerdos": acu, "p0": round(p0, 3),
        "tabla_R1_filas_R2_columnas": tabla,
        "marginales_R1": marg_r1, "marginales_R2": marg_r2,
        "pe": round(pe, 3), "kappa": None if kappa is None else round(kappa, 3), "pabak": round(pabak, 3),
        "nota": "Con n = 10 no se interpretan; sin IC ni nivel de McHugh por plan.",
    }
    sj.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    f3 = lambda x: f"{x:.3f}".replace(".", ",")
    L = ["# Kappa binario y PABAK del piloto de texto completo (solo descriptivos)", "",
         f"Plan: {res['plan']}.", "",
         f"Script: `{res['script']}` (SHA-256 `{res['script_sha256']}`) · commit `{commit}`.", "",
         "Entradas (SHA-256; versionado; sin cambios locales):", ""]
    L += [f"- `{k}`: `{v['sha256']}` · {v['versionado']} · {v['sin_cambios_locales']}" for k, v in entradas.items()]
    L += ["", "| R1 \\ R2 | Incluir | Excluir | Total |", "|---|---|---|---|"]
    L += [f"| {a} | {tabla[a]['Incluir']} | {tabla[a]['Excluir']} | {marg_r1[a]} |" for a in CATS]
    L += [f"| Total | {marg_r2['Incluir']} | {marg_r2['Excluir']} | {n} |", "",
          f"- n = {n}; acuerdos = {acu}; **p₀ = {f3(p0)}**",
          f"- pₑ = {f3(pe)} (marginales de cada revisor)",
          f"- **κ = {f3(kappa)}** (sin IC)" if kappa is not None else "- κ no definido (pₑ = 1)",
          f"- **PABAK = {f3(pabak)}** (2p₀ − 1)", "",
          "Con n = 10 no se interpretan (sin IC ni nivel de McHugh, por plan)."]
    sm.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
