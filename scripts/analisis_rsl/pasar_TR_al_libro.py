"""Pasa las decisiones de título y resumen al libro de búsqueda (Lab 6, PROCEDIMIENTO_RSL.md, fase 5, punto 5).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/pasar_TR_al_libro.py \
      <libro.xlsx> <hoja_R1.xlsx> <R2_vigente.csv> <revisado.csv>

Hoja «Registros recuperados» (filas desde la 5, una por Rxxxx, localizadas por el ID de la columna A):
  O «R1 título/resumen» ← Decisión de la hoja de R1 · P «R2 título/resumen» ← decisión de R2 vigente ·
  R «Decisión T/R (final)» ← «Texto completo» si R1 o R2 ∈ {Incluir, Dudoso} (regla liberal, A-03), si no «Excluir».
  Q (acuerdo) y «Flujo PRISMA» son fórmulas y no se tocan. El duplicado confirmado (columna N «Duplicado de…»)
  queda vacío en O, P y R.
Solo escribe si O, P y R están vacías en todas las filas (no sobrescribe). Antes copia el libro a
<libro>_respaldo_<AAAAMMDD-HHMM>.xlsx (fuera de git). Aborta si el libro o la hoja de R1 están abiertos en Excel.
Al final imprime solo los totales que debe dar «Flujo PRISMA» (C8, C9, C10, C26), calculados aquí.
"""
import csv
import datetime
import shutil
import sys
from pathlib import Path

from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(RAIZ / "_HARNESS" / "herramientas" / "rsl"))
from hoja_cribado import abortar_si_abierta, abrir_cribado, indices_cabecera  # noqa: E402

DEC = {"Incluir", "Dudoso", "Excluir"}
COL_ID, COL_N, COL_O, COL_P, COL_R = 1, 14, 15, 16, 18
CABECERAS = {COL_O: "R1 título/resumen", COL_P: "R2 título/resumen", COL_R: "Decisión T/R (final)"}


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    libro, hoja, r2csv, revisado = (Path(x) for x in sys.argv[1:])
    for p in (libro, hoja):
        abortar_si_abierta(p)

    ws1 = abrir_cribado(hoja, load_workbook)
    filas = ws1.iter_rows(values_only=True)
    cab = list(next(filas))
    i_id, i_dec = indices_cabecera(cab, ("ID", "Decisión"), hoja)
    r1 = {str(f[i_id]): f[i_dec] for f in filas if f and f[i_id]}
    ws1.parent.close()
    with r2csv.open(encoding="utf-8-sig", newline="") as f:
        r2 = {r["id"]: r["decision"] for r in csv.DictReader(f)}
    with revisado.open(encoding="utf-8-sig", newline="") as f:
        rev = list(csv.DictReader(f))
    dups = {r["id"] for r in rev if (r.get("duplicado_de") or "").strip()}
    ids = [r["id"] for r in rev if r["id"] not in dups]
    for nombre, d in (("R1", r1), ("R2", r2)):
        if any(d.get(i) not in DEC for i in ids):
            sys.exit(f"ABORTADO: {nombre} no tiene una decisión válida en todos los registros cribados.")

    wb = load_workbook(libro)
    ws = wb["Registros recuperados"]
    for c, t in CABECERAS.items():
        if ws.cell(4, c).value != t:
            sys.exit(f"ABORTADO: la cabecera de la columna {c} no es «{t}».")
    fila_de = {}
    for r in range(5, ws.max_row + 1):
        v = ws.cell(r, COL_ID).value
        if v:
            if v in fila_de:
                sys.exit(f"ABORTADO: {v} repetido en el libro.")
            fila_de[v] = r
            if any(ws.cell(r, c).value not in (None, "") for c in CABECERAS):
                sys.exit(f"ABORTADO: {v} ya tiene datos en O, P o R; no se sobrescribe.")
    faltan = [i for i in ids + sorted(dups) if i not in fila_de]
    if faltan:
        sys.exit(f"ABORTADO: IDs sin fila en el libro: {faltan[:10]}")
    for d in dups:
        if not str(ws.cell(fila_de[d], COL_N).value or "").startswith("Duplicado de"):
            sys.exit(f"ABORTADO: {d} es duplicado en el CSV, pero la columna N del libro no lo marca.")

    sello = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    respaldo = libro.with_name(f"{libro.stem}_respaldo_{sello}{libro.suffix}")
    shutil.copy2(libro, respaldo)

    pasan = excl = 0
    for i in ids:
        r = fila_de[i]
        ws.cell(r, COL_O).value = r1[i]
        ws.cell(r, COL_P).value = r2[i]
        pasa = r1[i] != "Excluir" or r2[i] != "Excluir"
        ws.cell(r, COL_R).value = "Texto completo" if pasa else "Excluir"
        pasan += pasa
        excl += r1[i] == "Excluir" and r2[i] == "Excluir"
    wb.save(libro)
    print(f"Respaldo: {respaldo.name}")
    print(f"Escritas {len(ids)} filas (sin el duplicado {', '.join(sorted(dups))}).")
    print(f"Flujo PRISMA esperado: C8 cribados = {len(ids)} · C9 excluidos T/R = {excl} · "
          f"C10 textos completos = {pasan} · C26 control = {len(ids) - excl - pasan}")


if __name__ == "__main__":
    main()
