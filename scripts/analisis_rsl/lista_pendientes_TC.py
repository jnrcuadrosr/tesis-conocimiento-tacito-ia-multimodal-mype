"""Lista de textos completos por conseguir, agrupada por editor, y DOI para Zotero (Lab 6, fase 6).

Uso (desde la raíz): .venv/Scripts/python.exe -I -X utf8 <este script> <carpeta_texto_completo>
Lee <carpeta>/manifiesto_TC.csv (de obtener_textos_completos.py), da por obtenido todo Rxxxx.pdf que ya esté en la
carpeta, y reescribe <carpeta>/pendientes_UNMSM_TC.md y <carpeta>/DOI_para_Zotero.txt (un DOI por línea).
No consulta la red.
"""
import csv
import sys
from pathlib import Path

GRUPOS = [  # (prefijo DOI, nombre, dónde)
    ("10.1109", "IEEE", "IEEE Xplore con el acceso UNMSM"),
    ("10.1016", "Elsevier", "ScienceDirect con el acceso UNMSM"),
    ("10.1007", "Springer", "SpringerLink con el acceso UNMSM"),
    ("10.1145", "ACM", "ACM Digital Library (de acceso abierto: se baja desde el navegador, sin UNMSM)"),
    ("10.3390", "MDPI", "MDPI (de acceso abierto: se baja desde el navegador)"),
]


def grupo(doi):
    for pref, nombre, donde in GRUPOS:
        if doi.startswith(pref + "/"):
            return nombre, donde
    if not doi:
        return "Sin DOI", "Repositorio o página del enlace (tesis y otros)"
    return "Otros editores", "Enlace DOI con el acceso UNMSM"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    car = Path(sys.argv[1])
    with (car / "manifiesto_TC.csv").open(encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    pend = [f for f in filas if not (car / f"{f['id']}.pdf").exists()]
    orden = [g[1] for g in GRUPOS] + ["Otros editores", "Sin DOI"]
    por = {}
    for f in pend:
        por.setdefault(grupo(f["doi"]), []).append(f)
    lin = ["# Textos completos por conseguir (Lab 6, fase 6)", "",
           f"**{len(pend)} de {len(filas)} registros.** Guarda cada PDF en `{car.as_posix()}/` con el nombre `<ID>.pdf` "
           "(p. ej., `R0005.pdf`). Si uno no se consigue ni con UNMSM, anótalo: se escribe a los autores "
           "(PROCEDIMIENTO_RSL, fase 6, punto 2).", "",
           "Atajo: `DOI_para_Zotero.txt` tiene los DOI; en Zotero, «Añadir elemento por identificador» acepta varios a la "
           "vez y, con el proxy de la UNMSM configurado, «Buscar PDF disponible» los descarga. Luego se renombran a `<ID>.pdf`.", ""]
    for nombre in orden:
        g = [(k, v) for k, v in por.items() if k[0] == nombre]
        if not g:
            continue
        (_, donde), fs = g[0]
        lin += [f"## {nombre} ({len(fs)}) · {donde}", "", "| ID | Año | Tipo | Título | Enlace |", "|---|---|---|---|---|"]
        for f in fs:
            enlace = f"https://doi.org/{f['doi']}" if f["doi"] else (f["url"] or "—")
            lin.append(f"| {f['id']} | {f['anio']} | {f['tipo']} | {f['titulo'].replace('|', '/')} | {enlace} |")
        lin.append("")
    (car / "pendientes_UNMSM_TC.md").write_text("\n".join(lin), encoding="utf-8", newline="\n")
    (car / "DOI_para_Zotero.txt").write_text("\n".join(f["doi"] for f in pend if f["doi"]) + "\n",
                                             encoding="utf-8", newline="\n")
    print(f"Pendientes: {len(pend)} · " + " · ".join(f"{k[0]} {len(v)}" for k, v in por.items()))


if __name__ == "__main__":
    main()
