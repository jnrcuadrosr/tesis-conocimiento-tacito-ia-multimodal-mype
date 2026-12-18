"""Recalcula los recuentos del diagrama PRISMA 2020 del Lab 6 desde los archivos versionados (solo lectura).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/flujo_PRISMA.py

No escribe nada. Lee (sin modificarlos):
  - exportaciones/RSL_dedup_20261101.json (exportados y duplicados de deduplicar.py);
  - exportaciones/RSL_unicos_20261101_revisado.csv (bases de cada registro único y duplicado confirmado por R1);
  - el libro de búsqueda, hoja «Registros recuperados», columnas O, P y R (decisiones T/R ya pasadas por pasar_TR_al_libro.py);
  - texto_completo/manifiesto_TC.csv (obtenido / pendiente UNMSM al corte del 03/12/2026, 06:41);
  - cribado/R2_TC/R2_TC_piloto.csv, cribado/CUADROS_JHUNIOR_Cribado_TC_R1_piloto.xlsx y
    cribado/acuerdo/reconciliacion_TC_piloto_20261201.csv (piloto de 10);
  - cribado/CUADROS_JHUNIOR_Verificacion_TC_R1_final.xlsx (70 verificados; R1 ya terminó) con la corrección de R1
    en R0305 (cribado/acuerdo/verificacion_TC_R1_20261203.md, línea 6: Excluir, EC1);
  - cribado/acuerdo/EC5_evidencia_20261203.md (los 20 incluidos tras EC5).
«Brazo»: bases de datos = el registro aparece en Scopus, IEEE o ACM; otras vías = solo LA Referencia u OT-01
(decisión A-12 y protocolo registrado: LA Referencia y ALICIA son «otras vías»).
"""
import collections
import csv
import json
import re
import sys
from pathlib import Path

from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parents[5]
RSL = RAIZ / "03_LITERATURA" / "05_RSL_PRISMA"
LIBRO = RAIZ / "01_SEMINARIO_CURSO" / "03_LABORATORIOS_PROPIOS" / "CUADROS_JHUNIOR_Lab06_Libro_busqueda.xlsx"
BD = {"Scopus", "IEEE", "ACM"}


def leer_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def hoja(p, nombre):
    wb = load_workbook(p, read_only=True, data_only=True)
    filas = list(wb[nombre].iter_rows(values_only=True))
    wb.close()
    return filas


def main():
    errores = []
    dedup = json.loads((RSL / "exportaciones" / "RSL_dedup_20261101.json").read_text(encoding="utf-8"))
    exp = dedup["exportados_por_base"]
    rev = leer_csv(RSL / "exportaciones" / "RSL_unicos_20261101_revisado.csv")
    brazo = {r["id"]: ("BD" if BD & set(b.strip() for b in r["bases"].split(";")) else "OV") for r in rev}
    dups = {r["id"] for r in rev if (r.get("duplicado_de") or "").strip()}
    unicos = [r["id"] for r in rev]
    cribados = [i for i in unicos if i not in dups]

    print("== Identificación")
    id_bd = exp["Scopus"] + exp["IEEE"] + exp["ACM"]
    id_ov = exp["LAReferencia"] + exp["Otras"]
    print(f"Exportados: Scopus {exp['Scopus']}, IEEE {exp['IEEE']}, ACM {exp['ACM']} -> bases {id_bd}; "
          f"LA Referencia {exp['LAReferencia']}, OT-01 {exp['Otras']} -> otras vías {id_ov}; total {dedup['total_exportados']}")
    print(f"Duplicados deduplicar.py: internos {dedup['duplicados_internos_por_base']}, entre bases "
          f"{dedup['registros_en_mas_de_una_base']}, total {dedup['duplicados_eliminados']}; únicos {dedup['registros_unicos']}")
    print(f"Duplicado confirmado por R1: {sorted(dups)} -> duplicados eliminados {dedup['duplicados_eliminados'] + len(dups)}")
    c = collections.Counter(brazo[i] for i in cribados)
    print(f"Cribados T/R: {len(cribados)} (bases {c['BD']}, otras vías {c['OV']})")
    if len(cribados) != 457 or dedup["total_exportados"] - dedup["duplicados_eliminados"] - len(dups) != len(cribados):
        errores.append("identificación no cuadra")

    print("== Título y resumen (libro, columnas O, P, R)")
    filas = hoja(LIBRO, "Registros recuperados")
    tr = {}
    for f in filas[4:]:
        if f and f[0] and str(f[0]).startswith("R"):
            tr[str(f[0])] = (f[14], f[15], f[17])
    final_tr = {i: tr[i][2] for i in cribados}
    if any(v not in ("Excluir", "Texto completo") for v in final_tr.values()):
        errores.append("decisión T/R vacía o no válida")
    a_tc = [i for i in cribados if final_tr[i] == "Texto completo"]
    excl_tr = [i for i in cribados if final_tr[i] == "Excluir"]
    for nombre, lst in (("Excluidos T/R (R1 y R2 Excluir)", excl_tr), ("A texto completo (regla liberal)", a_tc)):
        cc = collections.Counter(brazo[i] for i in lst)
        print(f"{nombre}: {len(lst)} (bases {cc['BD']}, otras vías {cc['OV']})")
    solo = collections.Counter()
    for i in a_tc:
        r1, r2, _ = tr[i]
        k1, k2 = r1 in ("Incluir", "Dudoso"), r2 in ("Incluir", "Dudoso")
        solo["ambos" if k1 and k2 else "solo R1" if k1 else "solo R2"] += 1
    print(f"  pasan por: {dict(solo)}")
    regla = [i for i in cribados if tr[i][0] in ("Incluir", "Dudoso") or tr[i][1] in ("Incluir", "Dudoso")]
    if sorted(regla) != sorted(a_tc):
        errores.append("columna R no sigue la regla liberal")

    print("== Texto completo")
    man = {r["id"]: r for r in leer_csv(RSL / "texto_completo" / "manifiesto_TC.csv")}
    if set(man) != set(a_tc):
        errores.append("manifiesto_TC.csv no coincide con los 161 de la columna R")
    obt = sorted(i for i, r in man.items() if r["estado"] == "obtenido")
    norec = sorted(i for i, r in man.items() if r["estado"] != "obtenido")
    for nombre, lst in (("Buscados", sorted(man)), ("No recuperados (mod. 11)", norec), ("Evaluados", obt)):
        cc = collections.Counter(brazo[i] for i in lst)
        print(f"{nombre}: {len(lst)} (bases {cc['BD']}, otras vías {cc['OV']})")
    pdf = {p.stem for p in (RSL / "texto_completo").glob("R0*.pdf")}
    if pdf - set(obt):
        print(f"  AVISO: PDF en disco de registros que el manifiesto da como no recuperados: {sorted(pdf - set(obt))}")

    # piloto
    r2p = {r["id"]: (r["decision"], r["criterio"]) for r in leer_csv(RSL / "cribado" / "R2_TC" / "R2_TC_piloto.csv")}
    r1p = {}
    fp = hoja(RSL / "cribado" / "CUADROS_JHUNIOR_Cribado_TC_R1_piloto.xlsx", "Texto completo")
    cab = list(fp[0])
    for f in fp[1:]:
        if f and f[0]:
            r1p[str(f[0])] = f[cab.index("Decisión")]
    rec = {r["id"]: (r["decision_final"], r["codigo_final"]) for r in
           leer_csv(RSL / "cribado" / "acuerdo" / "reconciliacion_TC_piloto_20261201.csv")}
    final = {}
    for i in r2p:
        if i in rec:
            final[i] = rec[i]
        elif r1p[i] == r2p[i][0]:
            final[i] = r2p[i]  # acuerdo; mismo código en los 5 excluidos por ambos (acuerdo_TC_piloto_20261130.md)
        else:
            errores.append(f"piloto {i} sin reconciliar")
    # 70 verificados
    fv = hoja(RSL / "cribado" / "CUADROS_JHUNIOR_Verificacion_TC_R1_final.xlsx", "Verificación")
    cab = list(fv[0])
    iD, iC = cab.index("Decisión final"), cab.index("Código final")
    for f in fv[1:]:
        if f and f[0]:
            final[str(f[0])] = (f[iD], f[iC] or "")
    final["R0305"] = ("Excluir", "EC1")  # verificacion_TC_R1_20261203.md, línea 6
    if sorted(final) != obt:
        errores.append(f"evaluados ({len(final)}) != obtenidos ({len(obt)})")
    inc = sorted(i for i, (d, _) in final.items() if d == "Incluir")
    exc = collections.Counter(cod for d, cod in final.values() if d == "Excluir")
    cc = collections.Counter(brazo[i] for i in inc)
    print(f"Excluidos TC: {sum(exc.values())} -> {dict(sorted(exc.items()))}")
    ce = collections.Counter(brazo[i] for i, (d, _) in final.items() if d == "Excluir")
    print(f"  por brazo: bases {ce['BD']}, otras vías {ce['OV']}")
    print(f"Incluidos (antes de EC5): {len(inc)} (bases {cc['BD']}, otras vías {cc['OV']}): {' '.join(inc)}")
    ec5 = (RSL / "cribado" / "acuerdo" / "EC5_evidencia_20261203.md").read_text(encoding="utf-8")
    m = re.search(r"Incluidos \(20\): ([R0-9, ]+)\.", ec5)
    lista = sorted(x.strip() for x in m.group(1).split(",")) if m else []
    print(f"Incluidos tras EC5 (R1, 03/12/2026): {len(lista)}; coincide con el cálculo: {lista == inc}")
    if lista != inc:
        errores.append("los incluidos no coinciden con EC5_evidencia")
    print("== Comprobaciones: buscados = no recuperados + evaluados; evaluados = excluidos + incluidos")
    print(f"{len(man)} = {len(norec)} + {len(obt)}: {len(man) == len(norec) + len(obt)}; "
          f"{len(obt)} = {sum(exc.values())} + {len(inc)}: {len(obt) == sum(exc.values()) + len(inc)}")
    print("RESULTADO:", "cuadra" if not errores else "NO CUADRA: " + "; ".join(errores))


if __name__ == "__main__":
    sys.exit(main())
