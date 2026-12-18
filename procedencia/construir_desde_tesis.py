"""Arma el contenido de este repositorio a partir del repositorio de la investigación (privado).

Solo lo puede ejecutar el autor, que tiene ese repositorio. Se publica para documentar la procedencia de cada
archivo: qué se copió literalmente, qué se copió saneado, qué se derivó y qué se modificó.

Uso:
  python -I -X utf8 procedencia/construir_desde_tesis.py <repo_investigacion> <commit> <destino>

- <repo_investigacion>: raíz del repositorio de la investigación. Lee su paquete de datos abiertos de la revisión
  (03_LITERATURA/05_RSL_PRISMA/osf_datos_abiertos/, preparado el 04/12/2026), cuyo LEEME.md da, para cada archivo,
  su ruta de origen.
- <commit>: commit del que se toman las copias literales (`git show <commit>:<ruta>`, es decir, con fin de línea LF).
- <destino>: carpeta de este repositorio. Solo escribe dentro de rsl/, scripts/, src/ y procedencia/PROCEDENCIA.csv.

Tipos de archivo (columna `tipo` de procedencia/PROCEDENCIA.csv):
- literal: idéntico al archivo versionado en <commit> (mismo SHA-256 que su blob de git).
- saneada: copia del paquete de datos abiertos en la que solo se sustituyó el prefijo de las rutas locales del equipo
  por `<repo>`, `<temporal>` o `<proyecto>` (paquete, apartado 3; MANIFIESTO_SANEADOS.csv). Aquí, además, con fin de
  línea LF. El script comprueba que el original no cambió desde que se preparó el paquete.
- derivada: generada aquí desde archivos que no se publican (p. ej., los metadatos de los registros sin resúmenes).
- modificada: copia literal con un cambio mínimo, descrito en la columna `nota`.
Aborta si algo no cuadra; no deja salidas a medias en rutas que ya existan (exige que <destino>/rsl no exista).
"""
import csv
import hashlib
import io
import re
import subprocess
import sys
from pathlib import Path

RSL_ORIGEN = "03_LITERATURA/05_RSL_PRISMA/"
LAB06 = "01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/"
LIBRO = "01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/CUADROS_JHUNIOR_Lab06_Libro_busqueda.xlsx"
HERR = "_HARNESS/herramientas/rsl/"
PROTOCOLO = {"protocolo_RSL.md", "protocol_SR_en.md", "modificacion_14_20261204.md"}
BINARIOS = (".xlsx", ".png", ".pdf", ".docx")
FECHA = "20261101"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git_show(repo, commit, ruta):
    r = subprocess.run(["git", "-C", str(repo), "show", f"{commit}:{ruta}"], capture_output=True)
    if r.returncode:
        sys.exit(f"ERROR: {ruta} no está en {commit}")
    return r.stdout


def destino_de(origen):
    if origen.startswith(RSL_ORIGEN):
        return "rsl/" + origen[len(RSL_ORIGEN):]
    if origen == LIBRO:
        return "rsl/busqueda/" + Path(origen).name
    if origen.startswith(LAB06 + "analisis/"):
        return "scripts/analisis_rsl/" + Path(origen).name
    if origen.startswith(LAB06):
        nombre = origen[len(LAB06):]
        return ("rsl/protocolo/" if nombre in PROTOCOLO else "rsl/materiales/") + nombre
    if origen.startswith(HERR):
        return "src/rsl/" + origen[len(HERR):]
    return None


def lf(b):
    return b.replace(b"\r\n", b"\n")


def metadatos(repo, commit):
    """id, anio, autores y duplicado_de de cada registro único, sin títulos ni resúmenes."""
    rev = list(csv.DictReader(io.StringIO(git_show(repo, commit, f"{RSL_ORIGEN}exportaciones/RSL_unicos_{FECHA}_revisado.csv").decode("utf-8-sig"))))
    ris = git_show(repo, commit, f"{RSL_ORIGEN}exportaciones/RSL_unicos_{FECHA}.ris").decode("utf-8-sig")
    autores = {}
    for rec in re.split(r"\n(?=TY  - )", ris):
        m = re.search(r"N1  - (R\d{4})", rec)
        if m:
            aus = [l[6:].strip() for l in rec.splitlines() if l.startswith("AU  - ")]
            if any(";" in a for a in aus):
                sys.exit(f"ERROR: «;» dentro de un autor en {m.group(1)}")
            autores[m.group(1)] = aus
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["id", "anio", "autores", "duplicado_de"])
    for r in rev:
        w.writerow([r["id"], r["anio"], "; ".join(autores.get(r["id"], [])), r.get("duplicado_de", "")])
    return out.getvalue().encode("utf-8"), len(rev)


PARCHE_SINTESIS = [
    ("- exportaciones/RSL_unicos_20261101.ris (autores de cada registro, para la etiqueta «autor y año») y\n"
     "  RSL_unicos_20261101_revisado.csv (año de los registros identificados);",
     "- exportaciones/RSL_unicos_20261101_metadatos.csv (autores de cada registro, para la etiqueta «autor y año», y\n"
     "  año de los registros identificados). [Repositorio público: sustituye a RSL_unicos_20261101.ris y\n"
     "  RSL_unicos_20261101_revisado.csv, que llevan resúmenes de terceros y no se publican; mismos valores.]"),
    ("    aut = autores_ris(RSL / \"exportaciones\" / \"RSL_unicos_20261101.ris\", set(ids))",
     "    aut = autores_csv(RSL / \"exportaciones\" / \"RSL_unicos_20261101_metadatos.csv\", set(ids))"),
    ("    reg = [r for r in leer_csv(RSL / \"exportaciones\" / \"RSL_unicos_20261101_revisado.csv\")",
     "    reg = [r for r in leer_csv(RSL / \"exportaciones\" / \"RSL_unicos_20261101_metadatos.csv\")"),
    ("def etiqueta(id_, autores, anio):",
     "def autores_csv(ruta, ids):\n"
     "    \"\"\"Repositorio público: los autores salen del CSV de metadatos (mismo orden que en el RIS).\"\"\"\n"
     "    return {r[\"id\"]: [a.strip() for a in r[\"autores\"].split(\";\") if a.strip()]\n"
     "            for r in leer_csv(ruta) if r[\"id\"] in ids}\n\n\n"
     "def etiqueta(id_, autores, anio):"),
]


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    repo, commit, dst = Path(sys.argv[1]).resolve(), sys.argv[2], Path(sys.argv[3]).resolve()
    commit = subprocess.run(["git", "-C", str(repo), "rev-parse", commit], capture_output=True, text=True).stdout.strip()
    pkg = repo / RSL_ORIGEN / "osf_datos_abiertos"
    if (dst / "rsl").exists():
        sys.exit(f"ERROR: {dst / 'rsl'} ya existe")
    leeme = (pkg / "LEEME.md").read_text(encoding="utf-8")
    entradas = re.findall(r"^\| `([^`]+)` \| `([^`]+)` \| \d+ \| `[0-9a-f]{64}` \|", leeme, re.M)
    san = {r["ruta_en_paquete"]: r for r in csv.DictReader((pkg / "MANIFIESTO_SANEADOS.csv").open(encoding="utf-8"))}
    filas, vistos = [], set()
    for en_paquete, origen in entradas:
        if origen.startswith("("):
            continue  # LICENSE y MANIFIESTO del paquete: aquí se redactan de nuevo
        if origen == "copia saneada" or "saneada" in origen:
            origen = san[en_paquete]["origen_en_repositorio"]
            tipo = "saneada"
        else:
            tipo = "literal"
        if origen == "requirements.txt":
            continue  # se sustituye por el requirements.txt propio de este repositorio
        ruta = destino_de(origen)
        if ruta is None or ruta in vistos:
            sys.exit(f"ERROR: sin destino o destino repetido para {origen}")
        vistos.add(ruta)
        blob = git_show(repo, commit, origen)
        if tipo == "literal":
            datos = blob
        else:
            m = san[en_paquete]
            trabajo = (repo / origen).read_bytes()
            if sha(trabajo) != m["sha256_original"]:
                sys.exit(f"ERROR: {origen} cambió desde que se preparó el paquete")
            if lf(trabajo) != blob:
                sys.exit(f"ERROR: {origen} tiene cambios sin commit")
            datos = (pkg / en_paquete).read_bytes()
            if sha(datos) != m["sha256_saneado"]:
                sys.exit(f"ERROR: la copia saneada {en_paquete} no coincide con el manifiesto")
            datos = lf(datos)
        nota = ""
        if ruta == "rsl/sintesis/sintesis_tablas.py":
            texto = datos.decode("utf-8")
            for viejo, nuevo in PARCHE_SINTESIS:
                if texto.count(viejo) != 1:
                    sys.exit(f"ERROR: el parche de sintesis_tablas.py no aplica: {viejo[:60]!r}")
                texto = texto.replace(viejo, nuevo)
            datos, tipo = texto.encode("utf-8"), "modificada"
            nota = "lee RSL_unicos_20261101_metadatos.csv en lugar del .ris y del _revisado.csv (resúmenes de terceros)"
        p = dst / ruta
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(datos)
        filas.append([ruta, tipo, origen, commit[:12], sha(blob), sha(datos), nota])
    datos, n = metadatos(repo, commit)
    ruta = f"rsl/exportaciones/RSL_unicos_{FECHA}_metadatos.csv"
    (dst / ruta).parent.mkdir(parents=True, exist_ok=True)
    (dst / ruta).write_bytes(datos)
    filas.append([ruta, "derivada", f"{RSL_ORIGEN}exportaciones/RSL_unicos_{FECHA}_revisado.csv + .ris", commit[:12], "",
                  sha(datos), f"{n} registros: id, anio, autores (del RIS) y duplicado_de; sin título ni resumen"])
    filas.sort()
    (dst / "procedencia").mkdir(exist_ok=True)
    with (dst / "procedencia" / "PROCEDENCIA.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["ruta", "tipo", "origen", "commit", "sha256_origen_git", "sha256_aqui", "nota"])
        w.writerows(filas)
    cuenta = {}
    for fl in filas:
        cuenta[fl[1]] = cuenta.get(fl[1], 0) + 1
    print(f"OK: {len(filas)} archivos desde {commit[:12]}: {cuenta}")


if __name__ == "__main__":
    main()
