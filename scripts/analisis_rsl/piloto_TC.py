"""Piloto de calibración del texto completo (Lab 6, fase 6; modificación 9).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/piloto_TC.py \
      <carpeta_texto_completo> [--no-coinciden R0xxx,R0yyy] [--escribir]

- Candidatos: los registros de manifiesto_TC.csv con su PDF en disco. Estratos: «bases» (Scopus, IEEE Xplore o ACM
  en la columna bases del CSV revisado; se lee del manifiesto vía el CSV revisado) y «otras» (LA Referencia u otras vías).
- En cada estrato: sorted(ids) barajado con random.Random(20261101) (un generador por estrato, en el orden
  «bases», «otras»); se toman los primeros 7 («bases») y 3 («otras») que no estén en --no-coinciden
  (PDF que el orquestador comprobó que no corresponde a su registro).
- Sin --escribir: imprime el orden barajado de cada estrato (para comprobar los PDF en ese orden).
- Con --escribir: escribe <carpeta>/piloto_TC_ids.txt (orden del CSV revisado), <carpeta>/piloto_TC.md (lista,
  estrato, SHA-256 del PDF y los descartados) y añade la columna sha256 a manifiesto_TC.csv para los PDF en disco.
"""
import csv
import hashlib
import random
import sys
from pathlib import Path

SEMILLA, CUOTA = 20261101, {"bases": 7, "otras": 3}
REVISADO = Path("03_LITERATURA/05_RSL_PRISMA/exportaciones/RSL_unicos_20261101_revisado.csv")


def estrato(bases):
    return "bases" if any(b in bases for b in ("Scopus", "IEEE", "ACM")) else "otras"


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    car = Path(a[0])
    excl = set(a[a.index("--no-coinciden") + 1].split(",")) if "--no-coinciden" in a else set()
    with (car / "manifiesto_TC.csv").open(encoding="utf-8") as f:
        man = list(csv.DictReader(f))
    with REVISADO.open(encoding="utf-8-sig", newline="") as f:
        rev = {r["id"]: r for r in csv.DictReader(f)}
    orden_csv = list(rev)
    con_pdf = [m["id"] for m in man if (car / f"{m['id']}.pdf").exists()]
    grupos = {"bases": [], "otras": []}
    for i in con_pdf:
        grupos[estrato(rev[i]["bases"])].append(i)
    barajado, elegidos = {}, []
    for g in ("bases", "otras"):
        ids = sorted(grupos[g])
        random.Random(SEMILLA).shuffle(ids)
        barajado[g] = ids
        elegidos += [i for i in ids if i not in excl][:CUOTA[g]]
        if len([i for i in ids if i not in excl]) < CUOTA[g]:
            sys.exit(f"ABORTADO: el estrato {g} no tiene {CUOTA[g]} PDF válidos.")
    if "--escribir" not in a:
        for g, ids in barajado.items():
            print(g, len(ids), "orden:", " ".join(ids))
        return
    sha = {i: hashlib.sha256((car / f"{i}.pdf").read_bytes()).hexdigest() for i in con_pdf}
    for m in man:
        m["sha256"] = sha.get(m["id"], "")
    with (car / "manifiesto_TC.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(man[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(man)
    piloto = [i for i in orden_csv if i in set(elegidos)]
    (car / "piloto_TC_ids.txt").write_text("\n".join(piloto) + "\n", encoding="utf-8", newline="\n")
    lin = ["# Piloto de calibración del texto completo: 10 registros (modificación 9)", "",
           f"- Regla: `random.Random({SEMILLA}).shuffle(sorted(ids))` por estrato; 7 de bases de datos y 3 de otras vías, "
           f"entre los {len(con_pdf)} con PDF en disco el 15/11/2026; se saltan los PDF que no corresponden a su registro.",
           f"- PDF descartados por no corresponder al registro: {', '.join(sorted(excl)) or 'ninguno'}.",
           "- Generada por `fuente/lab06/analisis/piloto_TC.py`. Se versiona antes de que R2 cribe.", "",
           "| ID | Estrato | SHA-256 del PDF |", "|---|---|---|"]
    lin += [f"| {i} | {estrato(rev[i]['bases'])} | `{sha[i]}` |" for i in piloto]
    (car / "piloto_TC.md").write_text("\n".join(lin) + "\n", encoding="utf-8", newline="\n")
    print("Piloto:", " ".join(piloto))


if __name__ == "__main__":
    main()
