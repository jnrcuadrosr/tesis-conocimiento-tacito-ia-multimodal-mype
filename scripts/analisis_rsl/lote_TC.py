"""Lote de R2 para el cribado por texto completo (Lab 6, fase 6).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/lote_TC.py \
      <salida.md> R0xxx R0yyy ...

- Un bloque por ID, en el orden dado: «### Rxxxx», «Record: título · año · tipo · fuente · DOI: doi» (la misma línea
  que ve R1) y «PDF: <ruta>». Campos vacíos → «—».
- Aborta si un ID no está en el CSV revisado, si falta su PDF o si el SHA-256 del PDF no coincide con manifiesto_TC.csv.
- Se niega a sobrescribir la salida.
"""
import csv
import hashlib
import sys
from pathlib import Path

REVISADO = Path("03_LITERATURA/05_RSL_PRISMA/exportaciones/RSL_unicos_20261101_revisado.csv")
TC = Path("03_LITERATURA/05_RSL_PRISMA/texto_completo")


def bloque(i, r):
    v = lambda k: (r.get(k) or "").strip() or "—"
    return (f"### {i}\nRecord: {v('titulo')} · {v('anio')} · {v('tipo_doc')} · {v('fuente')} · DOI: {v('doi')}\n"
            f"PDF: {(TC / f'{i}.pdf').as_posix()}\n")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sal, ids = Path(sys.argv[1]), sys.argv[2:]
    if sal.exists():
        sys.exit(f"ABORTADO: {sal} ya existe.")
    with REVISADO.open(encoding="utf-8-sig", newline="") as f:
        rev = {r["id"]: r for r in csv.DictReader(f)}
    with (TC / "manifiesto_TC.csv").open(encoding="utf-8", newline="") as f:
        man = {r["id"]: r for r in csv.DictReader(f)}
    for i in ids:
        p = TC / f"{i}.pdf"
        if i not in rev or i not in man or not p.exists():
            sys.exit(f"ABORTADO: {i} sin registro, sin fila en el manifiesto o sin PDF.")
        if hashlib.sha256(p.read_bytes()).hexdigest() != man[i].get("sha256"):
            sys.exit(f"ABORTADO: el SHA-256 de {i}.pdf no coincide con el manifiesto.")
    sal.write_text("\n".join(bloque(i, rev[i]) for i in ids), encoding="utf-8", newline="\n")
    print(f"Lote escrito: {sal} ({len(ids)} registros)")


if __name__ == "__main__":
    main()
