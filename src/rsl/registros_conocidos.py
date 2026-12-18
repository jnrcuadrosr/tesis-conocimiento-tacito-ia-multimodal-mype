"""Registros identificados por «otras vías» (estudios conocidos) para la RSL del Lab 6.

Uso: python registros_conocidos.py <carpeta_exportaciones> <AAAAMMDD> <DOI> [<DOI> ...]
Toma los metadatos de Crossref, o de DataCite si Crossref no tiene el DOI, y el resumen
de la propia agencia o de OpenAlex. Escribe OT-01_<fecha>.ris y OT-01_<fecha>_meta.json.
"""
import html
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

UA = {"User-Agent": "tesis-rsl/1.0"}


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))


def limpiar(t):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", t or "")).split())


def openalex_resumen(doi):
    try:
        w = get("https://api.openalex.org/works/doi:" + urllib.parse.quote(doi))
    except Exception:
        return "", ""
    inv = w.get("abstract_inverted_index") or {}
    pos = sorted((p, palabra) for palabra, ps in inv.items() for p in ps)
    return " ".join(p for _, p in pos), w.get("id", "")


def registro(doi):
    meta = {"doi": doi}
    try:
        m = get("https://api.crossref.org/works/" + doi)["message"]
        meta.update(fuente_meta="Crossref", tipo="CONF" if "proceedings" in m.get("type", "") else "JOUR",
                    titulo=(m.get("title") or [""])[0], revista=(m.get("container-title") or [""])[0],
                    anio=str(m["issued"]["date-parts"][0][0]),
                    autores=[f"{a.get('family', '')}, {a.get('given', '')}".strip(", ") for a in m.get("author", [])],
                    resumen=limpiar(m.get("abstract")), url=m.get("URL", ""))
    except Exception:
        a = get("https://api.datacite.org/dois/" + doi)["data"]["attributes"]
        desc = next((d["description"] for d in a.get("descriptions", []) if d.get("descriptionType") == "Abstract"), "")
        meta.update(fuente_meta="DataCite", tipo="JOUR", titulo=a["titles"][0]["title"],
                    revista=(a.get("container") or {}).get("title", "") or a.get("publisher", ""),
                    anio=str(a.get("publicationYear", "")),
                    autores=[c.get("name", "") for c in a.get("creators", [])],
                    resumen=limpiar(desc), url=a.get("url", ""))
    if not meta["resumen"]:
        meta["resumen"], meta["openalex"] = openalex_resumen(doi)
        meta["fuente_resumen"] = "OpenAlex" if meta["resumen"] else "sin resumen"
    else:
        meta["fuente_resumen"] = meta["fuente_meta"]
    return meta


def ris(m):
    lin = [f"TY  - {m['tipo']}", f"TI  - {m['titulo']}"] + [f"AU  - {a}" for a in m["autores"]]
    lin += [f"PY  - {m['anio']}", f"T2  - {m['revista']}", f"DO  - {m['doi']}", f"UR  - {m['url']}"]
    if m["resumen"]:
        lin.append(f"AB  - {m['resumen']}")
    lin += ["N1  - Otras vías: estudio conocido (exploración del Lab 1, 31/10/2026); no indexado en Scopus (búsqueda por DOI, 01/11/2026)",
            "DB  - Otras vías", "ER  - "]
    return "\n".join(lin)


def main():
    carpeta, fecha, dois = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
    regs = [registro(d) for d in dois]
    (carpeta / f"OT-01_{fecha}_meta.json").write_text(json.dumps(regs, ensure_ascii=False, indent=1), encoding="utf-8")
    (carpeta / f"OT-01_{fecha}.ris").write_text("\n\n".join(ris(m) for m in regs) + "\n", encoding="utf-8")
    for m in regs:
        print(m["doi"], "|", m["titulo"][:70], "|", m["anio"], "| resumen:", m["fuente_resumen"], len(m["resumen"]))


if __name__ == "__main__":
    main()
