"""Búsqueda LR-01 en LA Referencia (API VuFind) para la RSL del Lab 6.

Uso: python buscar_lareferencia.py <carpeta_exportaciones> <AAAAMMDD>
Guarda la respuesta cruda (JSON) y un RIS con título, autores, año, tipo, resumen y enlace.
"""
import json, sys, urllib.parse, urllib.request
from pathlib import Path

BASE = "https://buscador.lareferencia.info/api/v1/search"
Q = ('("conocimiento tácito" OR "gestión del conocimiento" OR "conocimiento experto") AND '
     '("inteligencia artificial" OR "reconocimiento de voz" OR "modelo de lenguaje")')
FILTRO = 'publishDate:"[2016 TO 2026]"'
CAMPOS = ["id", "title", "authors", "formats", "languages", "publicationDates", "summary", "urls", "subjects", "institutions", "primaryAuthors"]
TIPOS = {"masterThesis": "THES", "doctoralThesis": "THES", "bachelorThesis": "THES", "article": "JOUR", "conferenceObject": "CONF"}


def pagina(n, limite=100, filtro=True):
    p = [("lookfor", Q), ("type", "AllFields"), ("limit", str(limite)), ("page", str(n))]
    if filtro:
        p.append(("filter[]", FILTRO))
    p += [("field[]", c) for c in CAMPOS]
    req = urllib.request.Request(BASE + "?" + urllib.parse.urlencode(p), headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=90).read().decode("utf-8"))


def autores(r):
    a = r.get("authors") or {}
    return list((a.get("primary") or {}).keys()) + list((a.get("secondary") or {}).keys())


def ris(r):
    lin = [f"TY  - {TIPOS.get((r.get('formats') or [''])[0], 'GEN')}", f"TI  - {r.get('title', '').strip()}"]
    lin += [f"AU  - {x}" for x in autores(r)]
    for f in r.get("publicationDates") or []:
        lin.append(f"PY  - {f}"); break
    for s in r.get("summary") or []:
        lin.append("AB  - " + " ".join(str(s).split())); break
    for s in r.get("subjects") or []:
        lin.append("KW  - " + " - ".join(s))
    for u in r.get("urls") or []:
        lin.append(f"UR  - {u.get('url')}")
    lin += [f"M3  - {', '.join(r.get('formats') or [])}", f"LA  - {', '.join(r.get('languages') or [])}", f"ID  - {r.get('id')}", "DB  - LA Referencia", "ER  - "]
    return "\n".join(lin)


def main():
    out, fecha = Path(sys.argv[1]), sys.argv[2]
    sin_filtro = pagina(1, 0, filtro=False).get("resultCount")
    recs, n, total = [], 1, None
    while True:
        d = pagina(n)
        total = d.get("resultCount", 0)
        recs += d.get("records", [])
        if len(recs) >= total or not d.get("records"):
            break
        n += 1
    (out / f"LR-01_{fecha}_api.json").write_text(json.dumps({"base": BASE, "lookfor": Q, "filter": FILTRO, "retrieved": fecha, "resultCount_sin_filtro": sin_filtro, "resultCount": total, "records": recs}, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / f"LR-01_{fecha}.ris").write_text("\n\n".join(ris(r) for r in recs) + "\n", encoding="utf-8")
    con_resumen = sum(1 for r in recs if r.get("summary"))
    print(f"sin filtro de años: {sin_filtro} | 2016-2026: {total} | recuperados: {len(recs)} | con resumen: {con_resumen}")


if __name__ == "__main__":
    main()
