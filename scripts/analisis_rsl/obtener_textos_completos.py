"""Textos completos de la fase 6 del Lab 6: descarga legal de los de acceso abierto y lista para el acceso UNMSM.

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/obtener_textos_completos.py \
      <libro.xlsx> <revisado.csv> <carpeta_salida>

- Toma los registros con «Decisión T/R (final)» = «Texto completo» (columna R de «Registros recuperados»).
- Busca una versión de acceso abierto: OpenAlex por DOI (o por título si no hay DOI), con los mismos candidatos
  que `_HARNESS/herramientas/biblioteca.py`; y, para los repositorios (tesis de LA Referencia y similares), la
  etiqueta `citation_pdf_url` de la página del registro; además, `openAccessPdf` de la API de Semantic Scholar. Solo guarda archivos que empiezan por «%PDF» y pesan
  más de 20 KB. Verificación TLS siempre activa.
- Escribe <carpeta_salida>/Rxxxx.pdf (fuera de git), <carpeta_salida>/manifiesto_TC.csv
  (id, titulo, anio, tipo, doi, url, estado, origen_pdf) y <carpeta_salida>/pendientes_UNMSM_TC.md.
- Es reanudable: si Rxxxx.pdf ya existe (p. ej., lo bajó el tesista), lo da por obtenido y no consulta la red.
- No lee ninguna decisión de cribado: solo la columna R (regla liberal), que no dice quién decidió qué.
"""
import csv
import html
import re
import sys
import time
import urllib.request
from pathlib import Path

from openpyxl import load_workbook

RAIZ = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(RAIZ / "_HARNESS" / "herramientas"))
import biblioteca as B  # noqa: E402  (openalex, por_titulo, candidatos, bajar, UA)
import json  # noqa: E402
import urllib.parse  # noqa: E402


def semantic_scholar(doi):
    """URL de la versión abierta que declara la API pública de Semantic Scholar (openAccessPdf), si la hay."""
    u = "https://api.semanticscholar.org/graph/v1/paper/DOI:" + urllib.parse.quote(doi) + "?fields=openAccessPdf"
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=B.UA), timeout=40))
        url = (d.get("openAccessPdf") or {}).get("url")
        return [url] if url and url.startswith("http") else []
    except Exception:
        return []

REPOS = ("handle", "repositorio", "ddd.uab.cat", "/record/", "bitstream", "tesis", "dspace", "repository", "hdl.")


def pdf_de_pagina(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=B.UA), timeout=40) as r:
            txt = r.read(2_000_000).decode("utf-8", "ignore")
    except Exception:
        return []
    out = re.findall(r'<meta[^>]+name="citation_pdf_url"[^>]+content="([^"]+)"', txt, re.I)
    out += re.findall(r'<meta[^>]+content="([^"]+)"[^>]+name="citation_pdf_url"', txt, re.I)
    return [html.unescape(u) for u in out if u.startswith("https://")]


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    libro, revisado, salida = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    salida.mkdir(parents=True, exist_ok=True)
    ws = load_workbook(libro, read_only=True)["Registros recuperados"]
    ids = [f[0] for f in ws.iter_rows(min_row=5, values_only=True) if f[0] and f[17] == "Texto completo"]
    with revisado.open(encoding="utf-8-sig", newline="") as f:
        rev = {r["id"]: r for r in csv.DictReader(f)}
    filas = []
    for n, i in enumerate(ids, 1):
        r = rev[i]
        destino = salida / f"{i}.pdf"
        estado, origen = "pendiente UNMSM", ""
        if destino.exists():
            estado, origen = "obtenido", "ya en disco"
        else:
            w = B.openalex(r["doi"]) if r["doi"] else B.por_titulo(r["titulo"])
            cands = B.candidatos({"doi": r["doi"] or "", "url": r["url"] or ""}, w)
            if r["url"] and any(k in r["url"].lower() for k in REPOS):
                cands += pdf_de_pagina(r["url"])
            if r["doi"]:
                cands += semantic_scholar(r["doi"])
            for u in dict.fromkeys(cands):
                if B.bajar(u, destino):
                    estado, origen = "obtenido", u
                    break
            time.sleep(0.2)
        filas.append({"id": i, "titulo": r["titulo"], "anio": r["anio"], "tipo": r["tipo_doc"], "doi": r["doi"],
                      "url": r["url"], "estado": estado, "origen_pdf": origen})
        print(f"{n}/{len(ids)} {i} {estado}", flush=True)
    with (salida / "manifiesto_TC.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    pend = [f for f in filas if f["estado"] != "obtenido"]
    lin = ["# Textos completos por conseguir con el acceso UNMSM (Lab 6, fase 6)", "",
           f"{len(pend)} de {len(filas)} registros. Guarda cada PDF en `{salida.as_posix()}/` con el nombre "
           "`<ID>.pdf` (p. ej., `R0007.pdf`). Si un texto no se consigue ni con UNMSM, anótalo: se escribe a los "
           "autores (PROCEDIMIENTO_RSL, fase 6, punto 2).", "",
           "| ID | Año | Tipo | Título | Enlace |", "|---|---|---|---|---|"]
    for f in pend:
        enlace = f"https://doi.org/{f['doi']}" if f["doi"] else (f["url"] or "—")
        lin.append(f"| {f['id']} | {f['anio']} | {f['tipo']} | {f['titulo'].replace('|', '/')} | {enlace} |")
    (salida / "pendientes_UNMSM_TC.md").write_text("\n".join(lin) + "\n", encoding="utf-8", newline="\n")
    print(f"Obtenidos: {len(filas) - len(pend)} · pendientes UNMSM: {len(pend)}")


if __name__ == "__main__":
    main()
