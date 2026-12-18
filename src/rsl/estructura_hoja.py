"""Estructura de una hoja Excel sin mostrar sus datos (Lab 6, fase 4).

Uso: python estructura_hoja.py <hoja.xlsx>

Es la única forma en que la IA mira la hoja de cribado de R1 mientras R1 criba
(`_HARNESS/PROCEDIMIENTO_RSL.md`, fase 4). Imprime, por cada hoja del libro:
  - el nombre, el número de filas y de columnas;
  - la cabecera (fila 1) de las hojas de tabla («Cribado»);
  - las validaciones de datos (rango y lista permitida), la inmovilización y el filtro.
NUNCA imprime el valor de una celda de datos (fila 2 en adelante), ni el texto de las hojas
que no son de tabla, ni fórmulas. Aborta si el archivo está abierto en Excel (bloqueo ~$).
"""
import argparse
import sys
from pathlib import Path

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).parent))
from hoja_cribado import abortar_si_abierta  # noqa: E402

HOJAS_TABLA = {"Cribado"}  # solo de estas se muestra la cabecera (fila 1)


def main():
    ap = argparse.ArgumentParser(description="Estructura de una hoja Excel sin mostrar sus datos.")
    ap.add_argument("hoja", help="archivo .xlsx")
    ruta = Path(ap.parse_args().hoja)
    if not ruta.is_file():
        sys.exit(f"ABORTADO: no existe el archivo {ruta}.")
    abortar_si_abierta(ruta)
    try:
        wb = load_workbook(ruta)  # modo completo: las validaciones no se leen en read_only
    except Exception as ex:
        sys.exit(f"ABORTADO: no se pudo leer {ruta.name} como libro de Excel ({type(ex).__name__}).")
    print(f"Archivo: {ruta.name}")
    print(f"Hojas: {', '.join(wb.sheetnames)}")
    for ws in wb.worksheets:
        print(f"\n## {ws.title}")
        print(f"  filas: {ws.max_row} (sin la cabecera: {max(ws.max_row - 1, 0)}) · columnas: {ws.max_column}")
        if ws.title in HOJAS_TABLA:
            cab = [c.value for c in ws[1]]
            for k, h in enumerate(cab, start=1):
                print(f"  col {k:>2}: {h}")
        else:
            print("  (hoja de texto o de fórmulas: no se muestra su contenido)")
        for dv in ws.data_validations.dataValidation:
            print(f"  validación: {dv.sqref} · tipo {dv.type} · lista {dv.formula1} · admite vacío: {bool(dv.allow_blank)}")
        if ws.freeze_panes:
            print(f"  inmovilizado en: {ws.freeze_panes}")
        if ws.auto_filter and ws.auto_filter.ref:
            print(f"  filtro: {ws.auto_filter.ref}")


if __name__ == "__main__":
    main()
