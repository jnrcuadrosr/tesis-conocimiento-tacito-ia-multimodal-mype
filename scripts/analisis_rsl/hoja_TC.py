"""Hoja de cribado por texto completo para R1 (Lab 6, fase 6).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/hoja_TC.py \
      <ids.txt> <revisado.csv> <instrucciones_R1_texto_completo.md> <carpeta_pdf> <salida.xlsx>

- <ids.txt>: un Rxxxx por línea (p. ej., la lista del piloto), en el orden en que van a la hoja.
- Pestaña «Instrucciones»: el texto de la sección «## A. Instrucciones» del .md, sin cambios (paridad con el prompt de R2).
- Pestaña «Texto completo»: ID, título, primer autor, año, tipo, fuente, DOI, PDF (enlace relativo al archivo),
  y en amarillo Decisión (Incluir/Excluir), Criterio (IC1–IC5, EC1–EC6), Evidencia y Nota, con listas desplegables.
- No incluye ninguna decisión de título y resumen (ni de R1 ni de R2).
- Se niega a sobrescribir la salida y aborta si un ID no tiene PDF en <carpeta_pdf>.
"""
import csv
import os
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

NAVY, AMARILLO = "17324D", "FFF4CC"
CODIGOS_TC = ["IC1", "IC2", "IC3", "IC4", "EC1", "EC2", "EC3", "EC4", "EC6"]  # IC5 y EC5 no los usan los revisores (precisión 5)
COLS = [("ID", 8), ("Título", 60), ("Primer autor", 18), ("Año", 7), ("Tipo de documento", 16), ("Fuente", 30),
        ("DOI", 26), ("PDF", 12), ("Decisión", 11), ("Criterio", 10), ("Evidencia", 18), ("Nota", 40)]


def instrucciones(md):
    t = Path(md).read_text(encoding="utf-8")
    m = re.search(r"(?ms)^## A\. Instrucciones.*?\n(.*?)(?=^## )", t)
    if not m:
        sys.exit("ABORTADO: no encuentro la sección «## A. Instrucciones» en el .md.")
    return [ln.rstrip() for ln in m.group(1).strip().splitlines() if ln.strip()]


def main():
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    ids_txt, revisado, md, carpeta, salida = (Path(x) for x in sys.argv[1:])
    if salida.exists():
        sys.exit(f"ABORTADO: {salida} ya existe; no se sobrescribe una hoja de R1.")
    ids = [x.strip() for x in ids_txt.read_text(encoding="utf-8").splitlines() if x.strip()]
    if len(ids) != len(set(ids)):
        sys.exit("ABORTADO: IDs repetidos en la lista.")
    with revisado.open(encoding="utf-8-sig", newline="") as f:
        rev = {r["id"]: r for r in csv.DictReader(f)}
    faltan = [i for i in ids if i not in rev or not (carpeta / f"{i}.pdf").exists()]
    if faltan:
        sys.exit(f"ABORTADO: sin registro o sin PDF: {faltan}")

    wb = Workbook()
    ins = wb.active
    ins.title = "Instrucciones"
    ins["A1"] = "Cribado por texto completo: R1 (tesista)"
    ins["A1"].font = Font(bold=True, size=14, color=NAVY)
    for n, ln in enumerate(instrucciones(md), start=3):
        ins[f"A{n}"] = re.sub(r"\*\*|`", "", ln)
        ins[f"A{n}"].alignment = Alignment(wrap_text=True, vertical="top")
    ins.column_dimensions["A"].width = 130

    ws = wb.create_sheet("Texto completo")
    for c, (nombre, ancho) in enumerate(COLS, start=1):
        celda = ws.cell(1, c, nombre)
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor=NAVY)
        ws.column_dimensions[celda.column_letter].width = ancho
    amarillo = PatternFill("solid", fgColor=AMARILLO)
    rel = os.path.relpath(carpeta.resolve(), salida.resolve().parent)
    for r, i in enumerate(ids, start=2):
        x = rev[i]
        vals = [i, x["titulo"], x["primer_autor"], x["anio"], x["tipo_doc"], x["fuente"], x["doi"]]
        for c, v in enumerate(vals, start=1):
            ws.cell(r, c, v).alignment = Alignment(wrap_text=(c == 2), vertical="top")
        enlace = ws.cell(r, 8, "Abrir PDF")
        enlace.hyperlink = (Path(rel) / f"{i}.pdf").as_posix()
        enlace.font = Font(color="0563C1", underline="single")
        for c in range(9, 13):
            ws.cell(r, c).fill = amarillo
    fin = len(ids) + 1
    dv1 = DataValidation(type="list", formula1='"Incluir,Excluir"', allow_blank=True)
    dv2 = DataValidation(type="list", formula1='"' + ",".join(CODIGOS_TC) + '"', allow_blank=True)
    ws.add_data_validation(dv1)
    ws.add_data_validation(dv2)
    dv1.add(f"I2:I{fin}")
    dv2.add(f"J2:J{fin}")
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:L{fin}"
    wb.save(salida)
    print(f"Hoja escrita: {salida} ({len(ids)} registros)")


if __name__ == "__main__":
    main()
