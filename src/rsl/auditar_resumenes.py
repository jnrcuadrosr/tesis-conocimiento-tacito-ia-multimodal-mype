"""Auditoría de calidad de títulos y resúmenes antes del cribado (Lab 6).

Uso: python auditar_resumenes.py <RSL_unicos.csv> <carpeta_traduccion> <salida.json>
Busca, por registro:
  - inicio_fragmento: el resumen empieza a mitad de frase (minúscula, conjunción o puntuación);
  - partes_desordenadas: Scopus unió partes con «; » y la primera no es el comienzo;
  - truncado: termina en «...» o «…», o sin puntuación final;
  - corto: menos de 400 caracteres;
  - sin_resumen;
  - igual_al_titulo;
  - etiquetas_html, mojibake (codificación rota);
  - traduccion_corta o traduccion_larga respecto del original;
  - traduccion_con_ingles: quedan frases en inglés en la traducción.
"""
import csv
import json
import re
import sys
from pathlib import Path

CONECTORES = r"^(and|or|but|which|that|with|while|whereas|as well|y|o|e|que|con|del|de la|en el)\b"


def problemas(o, t):
    p = []
    ab = (o["resumen"] or "").strip()
    if len(ab) < 20:
        return ["sin_resumen"]
    if re.match(r"^[a-záéíóúñ]", ab) or re.match(CONECTORES, ab, re.I) or re.match(r"^[,;:.)\]-]", ab):
        p.append("inicio_fragmento")
    partes = [s.strip() for s in ab.split("; ")]
    if len(partes) > 1 and any(re.match(r"^(This|In this|The|We|Abstract|Background|Purpose|Este|En este|O presente)\b", s) for s in partes[1:]) \
            and not re.match(r"^(This|In this|The|We|Abstract|Background|Purpose|Este|En este|O presente)\b", partes[0]):
        p.append("partes_desordenadas")
    if re.search(r"(\.\.\.|…)\s*$", ab):
        p.append("truncado")
    elif not re.search(r"[.!?)\]\"'”»]\s*$", re.sub(r"(©|Copyright).*$", "", ab).strip() or "."):
        p.append("sin_punto_final")
    if len(ab) < 400:
        p.append("corto")
    if re.sub(r"\W", "", ab.lower()) == re.sub(r"\W", "", o["titulo"].lower()):
        p.append("igual_al_titulo")
    if re.search(r"</?(jats:|p>|sup>|sub>|i>|b>|inf>)", ab):
        p.append("etiquetas_html")
    if re.search(r"Ã[©¡³±º­]|â€|Â", ab + o["titulo"]):
        p.append("mojibake")
    if t:
        a, b = len(ab), len(t["resumen_es"])
        if a > 200 and b / a < 0.85:
            p.append("traduccion_corta")
        if a > 200 and b / a > 1.6:
            p.append("traduccion_larga")
        ingles = re.findall(r"\b(the|and|of|with|which|this|that|is|are)\b", t["resumen_es"])
        if len(ingles) >= 6:
            p.append("traduccion_con_ingles")
    return p


def main():
    unicos = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
    trad = {}
    for f in sorted(Path(sys.argv[2]).glob("ES_lote_*.jsonl")):
        for linea in f.read_text(encoding="utf-8").splitlines():
            if linea.strip():
                x = json.loads(linea)
                trad[x["id"]] = x
    hallazgos = []
    for o in unicos:
        p = problemas(o, trad.get(o["id"]))
        if p:
            hallazgos.append({"id": o["id"], "bases": o["bases"], "doi": o["doi"], "problemas": p,
                              "inicio": o["resumen"][:90], "final": o["resumen"][-60:]})
    Path(sys.argv[3]).write_text(json.dumps(hallazgos, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    c = Counter(x for h in hallazgos for x in h["problemas"])
    print(f"registros con algún problema: {len(hallazgos)} de {len(unicos)}")
    for k, v in c.most_common():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
