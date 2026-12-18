"""Convierte una exportación CSL-JSON (ACM Digital Library) a RIS para la RSL del Lab 6.

Uso: python csl_a_ris.py <entrada_csl.json> <salida.ris>
La entrada es el JSON guardado desde dl.acm.org (/action/exportCiteProcCitation),
con la forma {"source", "query_url", "retrieved", "results_shown", "items": [...]}.
"""
import json
import sys
from pathlib import Path

TIPOS = {"ARTICLE": "JOUR", "ARTICLE_JOURNAL": "JOUR", "PAPER_CONFERENCE": "CONF", "CHAPTER": "CHAP", "BOOK": "BOOK"}


def ris(item):
    lin = [f"TY  - {TIPOS.get(str(item.get('type', '')).upper(), 'GEN')}"]
    lin.append(f"TI  - {item.get('title', '').strip()}")
    for a in item.get("author", []):
        nombre = ", ".join(x for x in (a.get("family", ""), a.get("given", "")) if x)
        lin.append(f"AU  - {nombre}")
    if item.get("container-title"):
        lin.append(f"T2  - {item['container-title']}")
    anio = (item.get("issued") or {}).get("date-parts", [[None]])[0][0]
    if anio:
        lin.append(f"PY  - {anio}")
    if item.get("page"):
        partes = str(item["page"]).split("–") if "–" in str(item["page"]) else str(item["page"]).split("-")
        lin.append(f"SP  - {partes[0]}")
        if len(partes) > 1:
            lin.append(f"EP  - {partes[1]}")
    for campo, etiqueta in (("publisher", "PB"), ("event-place", "CY"), ("ISBN", "SN"), ("DOI", "DO"), ("URL", "UR")):
        if item.get(campo):
            lin.append(f"{etiqueta}  - {item[campo]}")
    for kw in [k.strip() for k in str(item.get("keyword", "")).split(",") if k.strip()]:
        lin.append(f"KW  - {kw}")
    if item.get("abstract"):
        lin.append("AB  - " + " ".join(str(item["abstract"]).split()))
    lin.append("DB  - ACM Digital Library")
    lin.append("ER  - ")
    return "\n".join(lin)


def main():
    entrada, salida = Path(sys.argv[1]), Path(sys.argv[2])
    datos = json.loads(entrada.read_text(encoding="utf-8"))
    if isinstance(datos, str):  # guardado como cadena JSON por el navegador
        datos = json.loads(datos)
        entrada.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    items = datos["items"]
    salida.write_text("\n\n".join(ris(i) for i in items) + "\n", encoding="utf-8")
    print(f"{len(items)} registros -> {salida.name} (resultados mostrados por ACM: {datos.get('results_shown')})")


if __name__ == "__main__":
    main()
