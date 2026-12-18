"""Hoja de verificación de R1 para el texto completo (Lab 6, fase 6; modificación 10).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/hoja_verificacion_TC.py \
      <R2_TC_tanda.csv> <instrucciones_R1_texto_completo_v2.md> <salida.xlsx>

- Pestaña «Instrucciones»: cómo verificar (modificación 10) y la sección A de las instrucciones v2 (criterios y aclaración).
- Pestaña «Verificación»: ID, título, año, tipo, fuente, DOI, PDF (enlace) y la propuesta de R2 (decisión, código, motivo,
  evidencia), y en amarillo las columnas de R1: Verificación (Confirmo/Cambio), Decisión final, Código final, Motivo de R1.
- Los registros con problema de PDF (decisión de R2 vacía) no van a la hoja: se listan al final de la salida.
- Se niega a sobrescribir.
"""
import csv
import os
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

REVISADO = Path("03_LITERATURA/05_RSL_PRISMA/exportaciones/RSL_unicos_20261101_revisado.csv")
TC = Path("03_LITERATURA/05_RSL_PRISMA/texto_completo")
NAVY, AMARILLO, GRIS = "17324D", "FFF4CC", "EDEFF2"
CODIGOS = ["IC1", "IC2", "IC3", "IC4", "EC1", "EC2", "EC3", "EC4", "EC6"]
COLS = [("ID", 8), ("Título", 50), ("Año", 6), ("Tipo", 14), ("Fuente", 24), ("DOI", 22), ("PDF", 10),
        ("R2 decisión", 11), ("R2 código", 9), ("R2 motivo", 45), ("R2 evidencia", 20),
        ("Verificación", 12), ("Decisión final", 12), ("Código final", 10), ("Motivo de R1", 40)]
GUIA = [
    "Cómo verificar (modificación 10, registrada en OSF antes de empezar):",
    "1. Abre el PDF (columna PDF) y lee como mínimo lo que pide el punto 2 de abajo. Mira la página de «R2 evidencia».",
    "2. Si estás de acuerdo con R2: Verificación = Confirmo; copia en Decisión final y Código final la decisión y el código de R2.",
    "3. Si no: Verificación = Cambio; pon tu Decisión final y tu Código final (primer código que falla, en el orden del punto 3) y el motivo en «Motivo de R1».",
    "4. Ojo con el sesgo de automatización: no confirmes una exclusión sin comprobar en el PDF que el criterio falla de verdad.",
    "5. Si el PDF no es el registro o está incompleto: deja Verificación vacía y escribe «Problema de PDF: <qué>» en «Motivo de R1».",
    "",
    "Criterios e instrucciones (instrucciones de R1 v2, sección A):",
]


def seccion_a(md):
    t = Path(md).read_text(encoding="utf-8")
    m = re.search(r"(?ms)^## A\. Instrucciones.*?\n(.*?)(?=^## )", t)
    if not m:
        sys.exit("ABORTADO: sin sección A en las instrucciones.")
    return [re.sub(r"\*\*|`", "", ln.rstrip()) for ln in m.group(1).strip().splitlines() if ln.strip()]


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    r2csv, md, sal = (Path(x) for x in sys.argv[1:])
    if sal.exists():
        sys.exit(f"ABORTADO: {sal} ya existe.")
    with REVISADO.open(encoding="utf-8-sig", newline="") as f:
        rev = {r["id"]: r for r in csv.DictReader(f)}
    with r2csv.open(encoding="utf-8", newline="") as f:
        r2 = list(csv.DictReader(f))
    pdf = [r["id"] for r in r2 if not r["decision"].strip()]
    filas = [r for r in r2 if r["decision"].strip()]

    wb = Workbook()
    ins = wb.active
    ins.title = "Instrucciones"
    ins["A1"] = "Verificación del texto completo: R1 (tesista)"
    ins["A1"].font = Font(bold=True, size=14, color=NAVY)
    for n, ln in enumerate(GUIA + seccion_a(md), start=3):
        ins[f"A{n}"] = ln
        ins[f"A{n}"].alignment = Alignment(wrap_text=True, vertical="top")
    ins.column_dimensions["A"].width = 130

    ws = wb.create_sheet("Verificación")
    for c, (nombre, ancho) in enumerate(COLS, start=1):
        x = ws.cell(1, c, nombre)
        x.font = Font(bold=True, color="FFFFFF")
        x.fill = PatternFill("solid", fgColor=NAVY)
        x.alignment = Alignment(wrap_text=True)
        ws.column_dimensions[x.column_letter].width = ancho
    rel = os.path.relpath(TC.resolve(), sal.resolve().parent)
    for n, r in enumerate(filas, start=2):
        x = rev[r["id"]]
        vals = [r["id"], x["titulo"], x["anio"], x["tipo_doc"], x["fuente"], x["doi"], "Abrir PDF",
                r["decision"], r["criterio"], r["motivo"], r["evidencia"]]
        for c, v in enumerate(vals, start=1):
            cel = ws.cell(n, c, v)
            cel.alignment = Alignment(wrap_text=c in (2, 10), vertical="top")
            if c >= 8:
                cel.fill = PatternFill("solid", fgColor=GRIS)
        ws.cell(n, 7).hyperlink = (Path(rel) / f"{r['id']}.pdf").as_posix()
        ws.cell(n, 7).font = Font(color="0563C1", underline="single")
        for c in range(12, 16):
            ws.cell(n, c).fill = PatternFill("solid", fgColor=AMARILLO)
    fin = len(filas) + 1
    for rango, lista in ((f"L2:L{fin}", "Confirmo,Cambio"), (f"M2:M{fin}", "Incluir,Excluir"),
                         (f"N2:N{fin}", ",".join(CODIGOS))):
        dv = DataValidation(type="list", formula1=f'"{lista}"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(rango)
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:O{fin}"
    wb.save(sal)
    print(f"Hoja escrita: {sal} ({len(filas)} registros); fuera por problema de PDF: {', '.join(pdf) or 'ninguno'}")


if __name__ == "__main__":
    main()
