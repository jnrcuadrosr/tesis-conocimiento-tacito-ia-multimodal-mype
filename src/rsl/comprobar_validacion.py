"""Comprueba si los estudios de validación cumplen la cadena B1 ∧ B2 ∧ B3 (Lab 6, fase 1).

Uso: python comprobar_validacion.py <OT-01_<fecha>_meta.json> [--salida <informe.json>]

Aplica a título + resumen de cada estudio los términos de los tres bloques del protocolo
(`protocolo_RSL.md`, sección 4; la forma general, la misma de la cadena de Scopus).
Los términos de BLOQUES son una copia a mano de la forma general de los bloques (`protocolo_RSL.md`,
sección 4, tabla de bloques, y la cadena de Scopus del Apéndice A): si el protocolo cambia, se actualizan aquí.
Solo mira título y resumen, no las palabras clave (la cadena de Scopus sí las incluye: TITLE-ABS-KEY), así que
un «NO CUMPLE» no prueba que la cadena no lo recupere en Scopus.
El comodín «*» se interpreta como cualquier terminación de palabra y la comparación no
distingue mayúsculas. Sirve para separar dos preguntas:
  - ¿el estudio está fuera porque la cadena no lo encuentra? (falla algún bloque) o
  - ¿está fuera porque la base no lo indexa? (cumple los tres bloques).
No decide elegibilidad: solo dice qué términos de cada bloque aparecen.
"""
import argparse
import json
import re
import sys
from pathlib import Path

BLOQUES = {
    "B1": ['"tacit knowledge"', '"know-how"', '"procedural knowledge"', '"expert knowledge"', '"knowledge capture"',
           '"knowledge elicitation"', '"knowledge externalization"', '"work instruction*"', '"standard operating procedure*"'],
    "B2": ["manufactur*", '"shop floor"', "shopfloor", '"machine shop"', "metalworking", "industrial", "SME*",
           '"small business*"', '"micro-enterprise*"', "microenterprise*", "craft*", "maintenance", "technician*"],
    "B3": ['"speech recognition"', "ASR", "Whisper", '"voice assistant*"', '"large language model*"', "LLM*",
           '"generative AI"', '"generative artificial intelligence"', '"vision-language"', "multimodal"],
}


def patron(termino):
    t = termino.strip('"')
    partes = [re.escape(p) for p in re.split(r"\s+", t)]
    rx = r"[\s\-]+".join(partes).replace(r"\*", r"\w*")
    return re.compile(r"(?<!\w)" + rx + r"(?!\w)", re.I)


def main():
    ap = argparse.ArgumentParser(description="Comprueba B1 ∧ B2 ∧ B3 en los estudios de validación.")
    ap.add_argument("meta", help="OT-01_<fecha>_meta.json (lista con titulo y resumen)")
    ap.add_argument("--salida", help="guarda el resultado en JSON")
    a = ap.parse_args()
    ruta = Path(a.meta)
    if not ruta.is_file():
        sys.exit(f"ABORTADO: no existe {ruta}.")
    estudios = json.loads(ruta.read_text(encoding="utf-8"))
    pat = {b: [(t, patron(t)) for t in ts] for b, ts in BLOQUES.items()}
    resultado = []
    for e in estudios:
        texto = f"{e.get('titulo', '')} {e.get('resumen', '')}"
        hallados = {b: [t for t, p in ps if p.search(texto)] for b, ps in pat.items()}
        cumple = all(hallados.values())
        resultado.append({"doi": e.get("doi"), "titulo": e.get("titulo"), "terminos": hallados, "cumple_B1_B2_B3": cumple})
        print(f"{e.get('doi')}: {'CUMPLE' if cumple else 'NO CUMPLE'} B1∧B2∧B3")
        for b, ts in hallados.items():
            print(f"  {b}: {', '.join(ts) if ts else '(ninguno)'}")
    if a.salida:
        Path(a.salida).write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"-> {a.salida}")


if __name__ == "__main__":
    main()
