"""Validación del formato de la hoja de cribado de R1, sin mostrar sus decisiones (Lab 6, fases 4 y 5).

Uso: python validar_formato_R1.py <hoja_R1.xlsx> [--resumen]

Recorre las columnas «Decisión» y «Criterio» de la hoja «Cribado» y reporta SOLO el ID, la celda
y la regla que no se cumple; nunca el valor de la celda ni un conteo por categoría.
Reglas:
  R1 · «Decisión» es Incluir, Excluir, Dudoso o vacío (sin espacios ni otras grafías).
  R2 · Si «Decisión» es Excluir, «Criterio» no está vacío.
  R3 · «Criterio», si no está vacío, es uno de los códigos IC1–IC4, EC1–EC4.
  R4 · (aviso) «Criterio» solo se llena al excluir: hay criterio con otra decisión o sin decisión.
  R5 · Cada fila con datos tiene un ID y los ID no se repiten.
Con --resumen solo dice cuántas filas tienen alguna decisión (sin desglosar) y no valida.
Lo puede correr el tesista cuando quiera; la IA, solo al terminar R1 (PROCEDIMIENTO_RSL.md, fase 4):
aunque no imprime valores, las reglas R2 y R4 dejan deducir si la decisión de ese ID fue o no Excluir.
Aborta si el archivo está abierto en Excel (bloqueo ~$). Sale con código 1 si hay errores (R1, R2, R3, R5).
"""
import argparse
import sys
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

sys.path.insert(0, str(Path(__file__).parent))
from hoja_cribado import CODIGOS, abortar_si_abierta, abrir_cribado, indices_cabecera  # noqa: E402

DECISIONES = {"Incluir", "Excluir", "Dudoso"}
REGLAS = {
    "R1": "decisión no válida (solo Incluir, Excluir, Dudoso o vacío)",
    "R2": "falta el criterio (obligatorio al excluir)",
    "R3": "código de criterio inexistente",
    "R4": "aviso: criterio con una decisión que no es excluir, o sin decisión",
    "R5": "ID vacío o repetido",
}


def vacio(v):
    return v is None or (isinstance(v, str) and v.strip() == "")


def main():
    ap = argparse.ArgumentParser(description="Formato de la hoja de R1, sin mostrar sus decisiones.")
    ap.add_argument("hoja", help="hoja de cribado de R1 (.xlsx)")
    ap.add_argument("--resumen", action="store_true", help="solo cuántas filas tienen decisión, sin desglose")
    a = ap.parse_args()  # una opción desconocida o mal escrita aborta (no corre la validación completa)
    ruta, resumen = Path(a.hoja), a.resumen
    if not ruta.is_file():
        sys.exit(f"ABORTADO: no existe el archivo {ruta}.")
    abortar_si_abierta(ruta)
    ws = abrir_cribado(ruta, load_workbook)
    wb = ws.parent
    filas = ws.iter_rows(values_only=True)
    cab = list(next(filas, None) or [])
    i_id, i_dec, i_cri = indices_cabecera(cab, ("ID", "Decisión", "Criterio"), ruta)
    l_dec, l_cri = get_column_letter(i_dec + 1), get_column_letter(i_cri + 1)
    total = con_decision = 0
    problemas, vistos = [], set()
    for n, f in enumerate(filas, start=2):
        if f is None or all(vacio(v) for v in f):
            continue
        total += 1
        rid, dec, cri = f[i_id], f[i_dec], f[i_cri]
        if not vacio(dec):
            con_decision += 1
        if resumen:
            continue
        etiqueta = rid if not vacio(rid) else f"(fila {n})"
        if vacio(rid) or rid in vistos:
            problemas.append((etiqueta, f"A{n}", "R5"))
        vistos.add(rid)
        if not vacio(dec) and dec not in DECISIONES:
            problemas.append((etiqueta, f"{l_dec}{n}", "R1"))
        if dec == "Excluir" and vacio(cri):
            problemas.append((etiqueta, f"{l_cri}{n}", "R2"))
        if not vacio(cri):
            if cri not in CODIGOS:
                problemas.append((etiqueta, f"{l_cri}{n}", "R3"))
            if dec != "Excluir":
                problemas.append((etiqueta, f"{l_cri}{n}", "R4"))
    wb.close()
    print(f"Filas con decisión: {con_decision} de {total}")
    if resumen:
        return
    errores = [p for p in problemas if p[2] != "R4"]
    avisos = len(problemas) - len(errores)
    for rid, celda, regla in problemas:
        print(f"  {rid} · celda {celda} · {regla}: {REGLAS[regla]}")
    print(f"Errores de formato: {len(errores)} · avisos: {avisos}")
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
