"""Aporte de R2 y patrón de los no recuperados (Lab 6; cuentas descriptivas, no análisis registrado).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/aporte_R2.py

Calcula (auditoría final del informe, RS-F8-03 y RS-F8-05; G5 del Cap. II, JC-13b):
  (a) cuántos de los 161 buscados, de los 80 evaluados, de los 20 incluidos y de los 81 no recuperados pasaron a texto
      completo solo por R2 (R1 Excluir y R2 Incluir o Dudoso en título y resumen);
  (b) cuántos de los 81 no recuperados marcaron Incluir los dos revisores en título y resumen, con sus IDs, y el mismo
      patrón entre los 80 evaluados (cuántos de ellos se incluyeron);
  (c) de los 70 verificados por R1 en texto completo, cuántas decisiones de R2 son exclusiones con motivo que empieza
      por «Límite», y cuántas de ellas cambió R1.

Solo lectura de archivos versionados (las hojas de R1 se leen, nunca se escriben):
  - libro de búsqueda, hoja «Registros recuperados»: columnas «R1 título/resumen» (O), «R2 título/resumen» (P) y
    «Decisión T/R (final)» (R), localizadas por su encabezado;
  - texto_completo/manifiesto_TC.csv (161 buscados; «obtenido» = evaluado);
  - cribado/acuerdo/EC5_evidencia_20261203.md (los 20 incluidos tras EC5, decisión de R1);
  - cribado/R2_TC/R2_TC_verificacion_final.csv (decisiones de R2 del tramo verificado);
  - cribado/CUADROS_JHUNIOR_Verificacion_TC_R1_final.xlsx, hoja «Verificación» (los 70 verificados y la decisión final),
    con la corrección de R1 en R0305 (cribado/acuerdo/verificacion_TC_R1_20261203.md, línea 6: Excluir, EC1).
Escribe cribado/acuerdo/aporte_R2.{json,md} con procedencia (commit y SHA-256). Se niega a sobrescribir.
"""
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parents[5]
RSL = RAIZ / "03_LITERATURA" / "05_RSL_PRISMA"
LIBRO = RAIZ / "01_SEMINARIO_CURSO" / "03_LABORATORIOS_PROPIOS" / "CUADROS_JHUNIOR_Lab06_Libro_busqueda.xlsx"
MANIF = RSL / "texto_completo" / "manifiesto_TC.csv"
EC5 = RSL / "cribado" / "acuerdo" / "EC5_evidencia_20261203.md"
R2V = RSL / "cribado" / "R2_TC" / "R2_TC_verificacion_final.csv"
VERIF = RSL / "cribado" / "CUADROS_JHUNIOR_Verificacion_TC_R1_final.xlsx"
CORR = RSL / "cribado" / "acuerdo" / "verificacion_TC_R1_20261203.md"
SALIDA = RSL / "cribado" / "acuerdo" / "aporte_R2"
SCRIPT = Path(__file__).resolve()
PASA = ("Incluir", "Dudoso")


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


def leer_hoja(p, nombre):
    wb = load_workbook(p, read_only=True, data_only=True)
    filas = list(wb[nombre].iter_rows(values_only=True))
    wb.close()
    return filas


def leer_libro():
    filas = leer_hoja(LIBRO, "Registros recuperados")
    k = next(j for j, f in enumerate(filas) if f and txt(f[0]) == "N°")
    cab = [txt(c) for c in filas[k]]
    i1, i2, iF = cab.index("R1 título/resumen"), cab.index("R2 título/resumen"), cab.index("Decisión T/R (final)")
    return {txt(f[0]): (txt(f[i1]), txt(f[i2]), txt(f[iF])) for f in filas[k + 1:] if f and txt(f[0]).startswith("R")}


def leer_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    sj, sm = SALIDA.with_suffix(".json"), SALIDA.with_suffix(".md")
    if sj.exists() or sm.exists():
        sys.exit(f"ABORTADO: {rel(sj)} o {rel(sm)} ya existe.")
    errores = []
    tr = leer_libro()
    man = {r["id"].strip(): r["estado"].strip() for r in leer_csv(MANIF)}
    buscados = sorted(man)
    evaluados = sorted(i for i, e in man.items() if e == "obtenido")
    norec = sorted(i for i, e in man.items() if e != "obtenido")
    m = re.search(r"Incluidos \(20\): ([R0-9, ]+)\.", EC5.read_text(encoding="utf-8"))
    incluidos = sorted(x.strip() for x in m.group(1).split(",")) if m else []
    if len(buscados) != 161 or len(evaluados) != 80 or len(norec) != 81 or len(incluidos) != 20:
        errores.append(f"tamaños inesperados: {len(buscados)}/{len(evaluados)}/{len(norec)}/{len(incluidos)}")
    if set(incluidos) - set(evaluados):
        errores.append("hay incluidos que no están entre los evaluados")
    if set(buscados) - set(tr):
        errores.append("hay buscados que no están en el libro")
    if any(tr[i][2] != "Texto completo" for i in buscados):
        errores.append("hay buscados cuya decisión T/R final no es «Texto completo»")

    # (a) solo por R2
    solo_r2 = {i for i in buscados if tr[i][0] == "Excluir" and tr[i][1] in PASA}
    a = {g: sorted(solo_r2 & set(lst)) for g, lst in
         (("buscados", buscados), ("evaluados", evaluados), ("incluidos", incluidos), ("no_recuperados", norec))}
    if len(a["buscados"]) != len(a["evaluados"]) + len(a["no_recuperados"]):
        errores.append("(a) no cuadra: buscados != evaluados + no recuperados")

    # (b) ambos Incluir en T/R
    ambos = {i for i in buscados if tr[i][0] == "Incluir" and tr[i][1] == "Incluir"}
    b_norec = sorted(ambos & set(norec))
    b_eval = sorted(ambos & set(evaluados))
    b_eval_inc = sorted(ambos & set(incluidos))

    # (c) exclusiones «Límite» de R2 entre los 70 verificados
    fv = leer_hoja(VERIF, "Verificación")
    cab = [txt(c) for c in fv[0]]
    iD, iC = cab.index("Decisión final"), cab.index("Código final")
    ver = {txt(f[0]): (txt(f[iD]), txt(f[iC])) for f in fv[1:] if f and txt(f[0])}
    if ver.get("R0305", ("", ""))[0] != "Excluir":
        # Corrección de R1 posterior a la hoja (verificacion_TC_R1_20261203.md, línea 6): Excluir, EC1. Prevalece
        # sobre la hoja; la hoja de R1 no se modifica (igual que flujo_PRISMA.py).
        ver["R0305"] = ("Excluir", "EC1")
    r2 = {r["id"].strip(): r for r in leer_csv(R2V)}
    # Filas de R2 fuera de la hoja de R1: solo se admiten las de «Problema de PDF» sin decisión (p. ej., R0196, cuyo
    # PDF no correspondía al registro y quedó entre los no recuperados).
    fuera = sorted(set(r2) - set(ver))
    if set(ver) - set(r2):
        errores.append("hay verificados por R1 sin fila en R2_TC_verificacion_final.csv")
    for i in fuera:
        if r2[i]["decision"].strip() or not r2[i]["motivo"].strip().lower().startswith("problema de pdf"):
            errores.append(f"{i} está en R2_TC_verificacion_final.csv y no en la hoja de R1, sin ser «Problema de PDF»")
        elif i not in norec:
            errores.append(f"{i} (problema de PDF) no figura como no recuperado en manifiesto_TC.csv")
    if len(ver) != 70:
        errores.append(f"verificados = {len(ver)}, no 70")
    limite = sorted(i for i, r in r2.items()
                    if i in ver and r["decision"].strip() == "Excluir" and r["motivo"].strip().startswith("Límite"))
    lim_a_incluir = [i for i in limite if ver[i][0] == "Incluir"]
    lim_otro_codigo = [{"id": i, "R2": r2[i]["criterio"].strip(), "final": ver[i][1]} for i in limite
                       if ver[i][0] == "Excluir" and ver[i][1] != r2[i]["criterio"].strip()]
    if errores:
        sys.exit("ABORTADO:\n- " + "\n- ".join(errores))

    commit, entradas = procedencia([LIBRO, MANIF, EC5, R2V, VERIF, CORR])
    if not all(e["versionado"] and e["sin_cambios_locales"] for e in entradas.values()):
        print("AVISO: alguna entrada no está versionada o tiene cambios locales (ver «entradas»).")
    res = {
        "naturaleza": "Cuentas descriptivas pedidas por la auditoría (RS-F8-03, RS-F8-05) y por G5 (JC-13b); no es un "
                      "análisis registrado.",
        "script": rel(SCRIPT), "script_sha256": sha(SCRIPT), "commit": commit, "entradas": entradas,
        "tamanos": {"buscados": len(buscados), "evaluados": len(evaluados), "incluidos": len(incluidos),
                    "no_recuperados": len(norec), "verificados_R1": len(ver)},
        "a_solo_R2": {"definicion": "R1 Excluir y R2 Incluir o Dudoso en título y resumen",
                      **{g: {"n": len(v), "ids": v} for g, v in a.items()}},
        "b_ambos_Incluir_TR": {"no_recuperados": {"n": len(b_norec), "ids": b_norec},
                               "evaluados": {"n": len(b_eval), "ids": b_eval},
                               "evaluados_e_incluidos": {"n": len(b_eval_inc), "ids": b_eval_inc}},
        "c_limite_R2": {"definicion": "decisión de R2 Excluir con motivo que empieza por «Límite», entre los 70 "
                                      "verificados por R1",
                        "n": len(limite), "ids": limite,
                        "filas_R2_problema_pdf_fuera_de_los_70": fuera,
                        "R1_cambio_a_Incluir": lim_a_incluir,
                        "R1_confirmo_exclusion": len(limite) - len(lim_a_incluir),
                        "excluidas_con_otro_codigo": lim_otro_codigo},
    }
    sj.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    L = ["# Aporte de R2 y patrón de los no recuperados (descriptivo)", "", res["naturaleza"], "",
         f"Script: `{res['script']}` (SHA-256 `{res['script_sha256']}`) · commit `{commit}`.", "",
         "Entradas (SHA-256; versionado; sin cambios locales):", ""]
    L += [f"- `{k}`: `{v['sha256']}` · {v['versionado']} · {v['sin_cambios_locales']}" for k, v in entradas.items()]
    L += ["", "## (a) Pasaron a texto completo solo por R2 (R1 Excluir; R2 Incluir o Dudoso)", "",
          "| Grupo | Total | Solo por R2 |", "|---|---|---|"]
    L += [f"| {g.replace('_', ' ').capitalize()} | {res['tamanos'][g]} | {len(v)} |" for g, v in a.items()]
    L += ["", f"Incluidos que pasaron solo por R2: {', '.join(a['incluidos']) or 'ninguno'}.", "",
          "## (b) Los dos revisores marcaron Incluir en título y resumen", "",
          f"- No recuperados: **{len(b_norec)} de {len(norec)}**: {', '.join(b_norec)}.",
          f"- Evaluados con ese patrón: {len(b_eval)}; de ellos, incluidos: {len(b_eval_inc)}.", "",
          "## (c) Exclusiones «Límite» de R2 entre los 70 verificados por R1", "",
          f"- **{len(limite)} de {len(ver)}** decisiones de R2 son exclusiones con motivo «Límite».",
          f"- R1 cambió a Incluir: {', '.join(lim_a_incluir) or 'ninguna'}; confirmó la exclusión: "
          f"{res['c_limite_R2']['R1_confirmo_exclusion']}.",
          "- Excluidas por R1 con un código distinto del de R2: "
          + (", ".join(f"{d['id']} ({d['R2']} → {d['final']})" for d in lim_otro_codigo) or "ninguna") + ".",
          f"- IDs: {', '.join(limite)}.",
          f"- Filas de R2 con «Problema de PDF» fuera de los 70 (no recuperadas): {', '.join(fuera) or 'ninguna'}."]
    sm.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
