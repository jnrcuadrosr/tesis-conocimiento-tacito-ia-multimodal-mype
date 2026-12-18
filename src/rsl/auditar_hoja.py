"""Doble chequeo de la hoja de cribado de R1 y de los registros únicos (Lab 6).

Uso: python auditar_hoja.py <hoja_R1.xlsx> <RSL_unicos_revisado.csv> <carpeta_exportaciones> <AAAAMMDD> <salida.json>

Revisa campo por campo y fila por fila:
  A. Integridad de la hoja: misma cantidad, orden e ID que el CSV; ID únicos; ninguna fila vacía.
  B. Correspondencia: título y resumen originales de la hoja = CSV revisado.
  C. Título original: vacío, todo en mayúsculas, HTML, entidades, codificación rota, espacios raros.
  D. Título en español: vacío; idéntico al inglés (no traducido); longitud anómala; números o siglas
     del original que no aparecen (posible desalineación con otro registro).
  E. Año: vacío, fuera de 2016–2027, o distinto entre las bases que se unieron.
  F. Tipo de documento: vacío o no reconocido.
  G. Fuente (revista o actas): vacía.
  H. Resumen en español: vacío con original presente; longitud anómala; texto en inglés; cifras del
     original que faltan.
  I. Deduplicación: grupos unidos con autores o años distintos (unión dudosa) y títulos parecidos
     (≥ 0,85) que quedaron separados (posible duplicado).
"""
import csv
import difflib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).parent))
from deduplicar import leer_ris, norm_doi, norm_titulo, primero, anio as anio_ris  # noqa: E402

TIPOS_OK = {"Ponencia", "Artículo", "Tesis de maestría", "Tesis doctoral", "Capítulo de libro", "Libro", "Informe",
            "Revisión", "Tesis de pregrado", "Otro"}
EN = re.compile(r"\b(the|and|of|with|which|this|that|is|are|for|from|we|our)\b", re.I)


def numeros(s):
    return set(re.findall(r"\d+(?:[.,]\d+)?", s or ""))


def siglas(s):
    return set(re.findall(r"\b[A-Z][A-Z0-9]{1,}[a-z]?\b", s or ""))


def main():
    hoja, csv_rev, carpeta, fecha, salida = sys.argv[1:6]
    filas = list(csv.DictReader(open(csv_rev, encoding="utf-8-sig")))
    ws = openpyxl.load_workbook(hoja)["Cribado"]
    cab = [c.value for c in ws[1]]
    col = {h: i + 1 for i, h in enumerate(cab)}
    n_hoja = sum(1 for r in range(2, ws.max_row + 1) if ws.cell(r, 1).value)
    hall = defaultdict(list)

    def h(idr, campo, problema, detalle=""):
        hall[campo].append({"id": idr, "problema": problema, "detalle": detalle[:160]})

    # A. integridad
    ids_hoja = [ws.cell(r, 1).value for r in range(2, n_hoja + 2)]
    if ids_hoja != [f["id"] for f in filas]:
        h("-", "A_integridad", "orden o IDs de la hoja distintos del CSV")
    if len(set(ids_hoja)) != len(ids_hoja):
        h("-", "A_integridad", "IDs repetidos")

    for k, f in enumerate(filas):
        r = k + 2
        idr = f["id"]
        val = lambda nombre: ws.cell(r, col[nombre]).value or ""  # noqa: E731
        t_o, t_e = val("Título (original)"), val("Título (español)")
        a_o, a_e = val("Resumen (original)"), val("Resumen (español)")
        # B. correspondencia
        if t_o != f["titulo"]:
            h(idr, "B_correspondencia", "título de la hoja distinto del CSV")
        if not a_o.startswith((f["resumen"] or "(sin resumen en la fuente)")[:200]):
            h(idr, "B_correspondencia", "resumen de la hoja distinto del CSV")
        # C. título original
        if len(t_o.strip()) < 8:
            h(idr, "C_titulo_original", "vacío o muy corto", t_o)
        if t_o.isupper() and len(t_o) > 20:
            h(idr, "C_titulo_original", "todo en mayúsculas (solo estético)", t_o)
        if re.search(r"<[^>]+>|&[a-z]+;|&#\d+;", t_o):
            h(idr, "C_titulo_original", "etiquetas HTML o entidades", t_o)
        if re.search(r"Ã[\x80-\xbf©¡³±º]|â€|Â|�", t_o + a_o):
            h(idr, "C_titulo_original", "codificación rota", t_o)
        if t_o.rstrip().endswith(("†", "*")):
            h(idr, "C_titulo_original", "símbolo de nota al final", t_o)
        # D. título en español
        if not t_e.strip():
            h(idr, "D_titulo_es", "vacío")
        elif t_e.strip().lower() == t_o.strip().lower() and len(EN.findall(t_o)) >= 2:
            h(idr, "D_titulo_es", "no traducido (idéntico al inglés)", t_o)
        elif len(t_o) > 30 and not (0.7 <= len(t_e) / len(t_o) <= 1.8):
            h(idr, "D_titulo_es", "longitud anómala", f"{len(t_o)}→{len(t_e)}")
        faltan = (numeros(t_o) - numeros(t_e)) | {s for s in siglas(t_o) - siglas(t_e) if len(s) > 2 and s.lower() not in t_e.lower()}
        if faltan:
            h(idr, "D_titulo_es", "números o siglas del original ausentes", f"{sorted(faltan)} | {t_e}")
        # E. año
        a = f["anio"]
        if not a:
            h(idr, "E_anio", "vacío")
        elif not 2016 <= int(a) <= 2027:
            h(idr, "E_anio", "fuera de 2016–2027", a)
        # F. tipo
        if val("Tipo de documento") not in TIPOS_OK:
            h(idr, "F_tipo", "vacío o no reconocido", val("Tipo de documento"))
        # G. fuente
        if not str(val("Fuente")).strip() and "LAReferencia" not in f["bases"]:
            h(idr, "G_fuente", "vacía")
        # H. resumen en español
        sin = a_o.startswith("(sin resumen")
        if not a_e.strip() and not sin:
            h(idr, "H_resumen_es", "vacío con original presente")
        base_o = re.sub(r"\n\n\[Nota de revisión:.*$", "", a_o, flags=re.S)
        if len(base_o) > 200 and a_e and not (0.8 <= len(a_e) / len(base_o) <= 1.7):
            h(idr, "H_resumen_es", "longitud anómala", f"{len(base_o)}→{len(a_e)}")
        if len(EN.findall(a_e)) >= 8:
            h(idr, "H_resumen_es", "contiene texto en inglés", a_e[-120:])
        cifras = {n for n in numeros(base_o) - numeros(a_e) if len(n) >= 2 and not re.match(r"^(19|20)\d\d$", n)}
        cifras = {n for n in cifras if n.replace(".", ",") not in numeros(a_e) and n.replace(",", ".") not in numeros(a_e)}
        if len(cifras) >= 2:
            h(idr, "H_resumen_es", "cifras del original ausentes en la traducción", str(sorted(cifras)[:8]))

    # I. deduplicación: reconstruye los grupos desde las exportaciones
    fuentes = []
    for base, pref in [("Scopus", "SC-01"), ("IEEE", "IE-01"), ("ACM", "AC-01"), ("LAReferencia", "LR-01"), ("Otras", "OT-01")]:
        ruta = Path(carpeta) / f"{pref}_{fecha}.ris"
        if ruta.exists():
            fuentes += [(base, r) for r in leer_ris(ruta)]
    por_id = {f["id"]: f for f in filas}
    clave = {}
    for f in filas:
        if f["doi"]:
            clave[("d", f["doi"])] = f["id"]
        clave[("t", norm_titulo(f["titulo"]))] = f["id"]
    grupos = defaultdict(list)
    for base, r in fuentes:
        d, t = norm_doi(primero(r, "DO")), norm_titulo(primero(r, "TI", "T1"))
        idr = clave.get(("d", d)) if d else None
        idr = idr or clave.get(("t", t))
        grupos[idr].append((base, r))
    for idr, miembros in grupos.items():
        if idr is None:
            h("-", "I_dedup", f"{len(miembros)} registros exportados sin correspondencia en los únicos")
            continue
        anios = {anio_ris(r) for _, r in miembros if anio_ris(r)}
        if len(anios) > 1:
            h(idr, "I_dedup", "años distintos entre bases (se usó el de mayor prioridad)", str(sorted(anios)))
        apellidos = {re.split(r"[ ,]", primero(r, "AU", "A1").strip())[0].lower() for _, r in miembros if primero(r, "AU", "A1")}
        apellidos = {unicode_ascii(a) for a in apellidos if a}
        if len(apellidos) > 1 and len(miembros) > 1:
            h(idr, "I_dedup", "primer autor distinto entre copias unidas (revisar si es el mismo trabajo)", str(sorted(apellidos)) + " | " + por_id[idr]["titulo"][:80])
    tit = [(f["id"], norm_titulo(f["titulo"]), f["titulo"]) for f in filas]
    for i in range(len(tit)):
        for j in range(i + 1, len(tit)):
            a, b = tit[i][1], tit[j][1]
            if abs(len(a) - len(b)) > 25 or not a or not b:
                continue
            s = difflib.SequenceMatcher(None, a, b).ratio()
            if s >= 0.85:
                h(f"{tit[i][0]}~{tit[j][0]}", "I_dedup", f"títulos parecidos no unidos ({s:.2f})", f"{tit[i][2][:70]} | {tit[j][2][:70]}")

    resumen = {k: len(v) for k, v in sorted(hall.items())}
    Path(salida).write_text(json.dumps({"filas_hoja": n_hoja, "filas_csv": len(filas), "resumen": resumen, "hallazgos": hall}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"filas hoja {n_hoja} | filas CSV {len(filas)}")
    for k, v in resumen.items():
        print(f"  {k}: {v}")


def unicode_ascii(s):
    import unicodedata
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


if __name__ == "__main__":
    main()
