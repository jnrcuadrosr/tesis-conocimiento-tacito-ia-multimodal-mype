"""Une y valida salidas de R2 de texto completo (Lab 6, fase 6).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/unir_TC.py \
      <salida.csv> <lote1.md> <R2_1.csv> [<lote2.md> <R2_2.csv> ...]

- Cada CSV debe tener exactamente los IDs de su lote, en el mismo orden, con la cabecera
  id,decision,criterio,motivo,evidencia,paginas_leidas; decisión en {Incluir, Excluir, vacía}; código solo al excluir
  (IC1–IC4, EC1–EC4, EC6); vacía solo con «Problema de PDF»; motivo ≤ 25 palabras; evidencia y páginas no vacías.
- Escribe la unión en el orden de los lotes. Imprime solo conteos de formato (nunca decisiones).
"""
import csv
import io
import re
import sys
from pathlib import Path

H = ["id", "decision", "criterio", "motivo", "evidencia", "paginas_leidas"]
COD = {"IC1", "IC2", "IC3", "IC4", "EC1", "EC2", "EC3", "EC4", "EC6"}


def main():
    a = sys.argv[1:]
    if len(a) < 3 or len(a) % 2 == 0:
        sys.exit(__doc__)
    sal = Path(a[0])
    if sal.exists():
        sys.exit(f"ABORTADO: {sal} ya existe.")
    filas, err = [], []
    for lote, r2 in zip(a[1::2], a[2::2]):
        ids = re.findall(r"^### (R\d{4})$", Path(lote).read_text(encoding="utf-8"), re.M)
        raw = Path(r2).read_bytes().decode("utf-8")
        rows = list(csv.DictReader(io.StringIO(raw)))
        if not rows or list(rows[0]) != H:
            err.append(f"{r2}: cabecera")
            continue
        if [r["id"] for r in rows] != ids:
            err.append(f"{r2}: IDs u orden distintos del lote")
        for r in rows:
            d, c, m = r["decision"].strip(), r["criterio"].strip(), r["motivo"].strip()
            if d not in ("Incluir", "Excluir", ""):
                err.append(f"{r['id']}: decisión")
            if (d == "Excluir") != (c in COD) or (d != "Excluir" and c):
                err.append(f"{r['id']}: código")
            if d == "" and not m.startswith("Problema de PDF"):
                err.append(f"{r['id']}: vacía sin «Problema de PDF»")
            if len(m.split()) > 25 or not r["evidencia"].strip() or not r["paginas_leidas"].strip():
                err.append(f"{r['id']}: motivo/evidencia/páginas")
        filas += rows
    if len({r["id"] for r in filas}) != len(filas):
        err.append("IDs repetidos entre lotes")
    if err:
        sys.exit("FORMATO NO VÁLIDO:\n- " + "\n- ".join(err))
    buf = io.StringIO()
    w = csv.DictWriter(buf, H, lineterminator="\n")
    w.writeheader()
    w.writerows(filas)
    sal.write_text(buf.getvalue(), encoding="utf-8", newline="\n")
    pdf = [r["id"] for r in filas if not r["decision"].strip()]
    print(f"OK: {len(filas)} filas con formato válido; problemas de PDF: {', '.join(pdf) or 'ninguno'}")


if __name__ == "__main__":
    main()
