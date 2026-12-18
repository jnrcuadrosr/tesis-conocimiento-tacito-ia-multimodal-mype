"""Capa de revisión de los registros únicos antes del cribado (Lab 6).

Uso: python revisar_registros.py <carpeta_exportaciones> <AAAAMMDD> <correcciones.json> [correcciones_metadatos.json]

No modifica las exportaciones originales. Lee RSL_unicos_<fecha>.csv y escribe
RSL_unicos_<fecha>_revisado.csv con dos cambios:
  1. «tipo_doc»: tipo de documento legible, tomado de la base de origen
     (Scopus M3; LA Referencia formats; IEEE, ACM y otras vías TY). Si un registro está en
     varias bases, se prefiere la etiqueta de Scopus, porque distingue «Revisión».
  2. Resúmenes corregidos según <correcciones.json>:
     {"Rxxxx": {"resumen": "...", "fuente": "...", "motivo": "..."}}
     y limpieza de etiquetas HTML sueltas (<br />).
  3. Opcional: metadatos corregidos según <correcciones_metadatos.json>:
     {"Rxxxx": {"fuente": "...", "fuente_dato": "...", "motivo": "...", ...}}
     Se aplican: titulo, anio, fuente y tipo_doc (los ven los revisores); nota_resumen (se añade a la nota que
     la hoja de R1 y el lote de R2 muestran tras el resumen); y duplicado_de (columna nueva: el registro es un
     duplicado confirmado por R1 de otro ID; no se criba y no cuenta). Los demás campos («autores», «version»,
     «fuente_dato», «motivo») son documentación: quedan en la capa y no cambian el CSV.
"""
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from deduplicar import leer_ris, norm_doi, norm_titulo, primero  # noqa: E402

M3_SCOPUS = {"Article": "Artículo", "Conference paper": "Ponencia", "Review": "Revisión", "Book chapter": "Capítulo de libro",
             "Book": "Libro", "Conference review": "Revisión de congreso", "Editorial": "Editorial", "Note": "Nota",
             "Letter": "Carta", "Short survey": "Revisión breve", "Data paper": "Artículo de datos", "Erratum": "Fe de erratas"}
FORMATOS_LR = {"masterThesis": "Tesis de maestría", "doctoralThesis": "Tesis doctoral", "bachelorThesis": "Tesis de pregrado",
               "article": "Artículo", "bookPart": "Capítulo de libro", "book": "Libro", "report": "Informe",
               "conferenceObject": "Ponencia", "other": "Otro"}
TY = {"CONF": "Ponencia", "JOUR": "Artículo", "CHAP": "Capítulo de libro", "BOOK": "Libro", "THES": "Tesis"}
ARCHIVOS = [("Scopus", "SC-01"), ("IEEE", "IE-01"), ("ACM", "AC-01"), ("LAReferencia", "LR-01"), ("Otras", "OT-01"),
            ("ALICIA", "AL-01")]  # mismo orden que BASES en deduplicar.py


def etiqueta(base, r):
    if base == "Scopus":
        m3 = primero(r, "M3")
        return M3_SCOPUS.get(m3, m3 or "Artículo")
    if base in ("LAReferencia", "ALICIA"):  # ALICIA usa el mismo VuFind que LA Referencia
        f = primero(r, "M3").split(",")[0].strip()
        return FORMATOS_LR.get(f, f or "Otro")
    return TY.get(primero(r, "TY"), "Otro")


def main():
    carpeta, fecha, corr = Path(sys.argv[1]), sys.argv[2], json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    meta = json.loads(Path(sys.argv[4]).read_text(encoding="utf-8")) if len(sys.argv) > 4 else {}
    por_doi, por_tit = {}, {}
    for base, pref in ARCHIVOS:  # el primero que asigna gana: Scopus tiene prioridad
        ruta = carpeta / f"{pref}_{fecha}.ris"
        if not ruta.exists():
            continue
        for r in leer_ris(ruta):
            e = etiqueta(base, r)
            d, t = norm_doi(primero(r, "DO")), norm_titulo(primero(r, "TI", "T1"))
            if d:
                por_doi.setdefault(d, e)
            if t:
                por_tit.setdefault(t, e)
    filas = list(csv.DictReader(open(carpeta / f"RSL_unicos_{fecha}.csv", encoding="utf-8-sig")))
    sin_tipo = 0
    for f in filas:
        f["tipo_doc"] = por_doi.get(f["doi"]) or por_tit.get(norm_titulo(f["titulo"])) or ""
        sin_tipo += not f["tipo_doc"]
        f["resumen"] = re.sub(r"\s*<br\s*/?>\s*", " ", f["resumen"]).strip()
        f["nota_resumen"] = ""
        if f["id"] in corr:
            c = corr[f["id"]]
            f["resumen"], f["nota_resumen"] = c["resumen"], f"{c['motivo']} Fuente: {c['fuente']}"
        if meta:
            f["duplicado_de"] = ""
        for campo, valor in meta.get(f["id"], {}).items():
            if campo in ("titulo", "anio", "fuente", "tipo_doc"):
                f[campo] = valor
            elif campo == "nota_resumen":
                f["nota_resumen"] = f"{f['nota_resumen']} {valor}".strip()
            elif campo == "duplicado_de":
                f["duplicado_de"] = valor
                aviso = f"Duplicado de {valor} (confirmado por R1); no se criba."
                f["nota_resumen"] = f"{f['nota_resumen']} {aviso}".strip()
    campos = list(filas[0].keys())
    with open(carpeta / f"RSL_unicos_{fecha}_revisado.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos)
        w.writeheader()
        w.writerows(filas)
    from collections import Counter
    print(Counter(f["tipo_doc"] for f in filas).most_common())
    print(f"sin tipo: {sin_tipo} | resúmenes corregidos: {sum(1 for f in filas if f['nota_resumen'])} | registros con metadatos corregidos: {len(meta)}")


if __name__ == "__main__":
    main()
