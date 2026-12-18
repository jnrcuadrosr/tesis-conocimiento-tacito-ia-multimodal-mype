"""Paso 3 de la RSL (Lab 6): une las exportaciones RIS y elimina duplicados.

Uso: python deduplicar.py <carpeta_exportaciones> <AAAAMMDD> [libro.xlsx] [--ids-previos <RSL_unicos_anterior.csv>]
                          [--capa <correcciones_metadatos.json>]

Reglas (protocolo, sección «Selección de estudios»):
  1. Mismo DOI normalizado  -> mismo registro.
  2. Mismo título normalizado (minúsculas, sin signos ni espacios) -> mismo registro.
  3. Títulos casi iguales (similitud >= 0,93) con el mismo año -> NO se unen solos:
     se listan en «posibles_duplicados» para que R1 decida.
Se conserva una fila por registro único, con un 1 en cada base donde aparece.
Los metadatos se toman de la base de mayor prioridad (Scopus > IEEE > ACM > LA Referencia > otras vías > ALICIA)
y el resumen más largo.

Salidas en la carpeta de exportaciones:
  RSL_unicos_<fecha>.ris     para Zotero y el cribado
  RSL_unicos_<fecha>.csv     id, bases, DOI, título, autor, año, fuente, resumen
  RSL_dedup_<fecha>.json     conteos, duplicados internos y entre bases, posibles duplicados
Si se pasa el libro Excel, escribe SOLO estos rangos (el resto del libro es plantilla y no se toca):
  - «Registros recuperados» A–L (datos y bases), filas 5 a 1504; L4;
  - «Registros recuperados» N (marca de duplicado), solo si se pasa --capa: la fórmula de DOI repetido
    en todas las filas y «Duplicado de Rxxxx (confirmado por R1)» en las que la capa marca con duplicado_de;
  - «Registro de ejecucion» G (duplicados internos) de la fila de cada base, localizada por su ID en la columna B;
  - «Flujo PRISMA» C5–C8 y D5–D7, con las filas localizadas por ID (nunca la fila TOTAL).

Estabilidad de los IDs: los IDs se asignan en el orden de BASES, así que una base nueva va
siempre AL FINAL de BASES (p. ej., ALICIA después de «Otras»). Antes de escribir, el script
compara con los registros ya numerados (el RSL_unicos_<fecha>.csv que exista en la carpeta y,
si se pasa, --ids-previos) y ABORTA si algún ID existente cambiaría de registro o desaparecería.
"""
import csv
import difflib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

BASES = [  # (código, prefijo de archivo, columna en «Registros recuperados», fila en «Registro de ejecucion»)
    ("Scopus", "SC-01", "G", 5),
    ("WoS", "WS-01", "H", 6),
    ("IEEE", "IE-01", "I", 7),
    ("ACM", "AC-01", "J", 8),
    ("LAReferencia", "LR-01", "K", 9),
    ("Otras", "OT-01", "L", None),  # otras vías: estudios conocidos y búsqueda por citas
    ("ALICIA", "AL-01", "K", 10),  # al final: si un día entra, no renumera los IDs existentes; comparte la columna K
]
PRIORIDAD = {b[0]: i for i, b in enumerate(BASES)}


def leer_ris(ruta):
    recs, actual = [], defaultdict(list)
    ultima = None
    for linea in ruta.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)$", linea)
        if m:
            etiqueta, valor = m.group(1), m.group(2).strip()
            if etiqueta == "ER":
                if actual:
                    recs.append(dict(actual))
                actual, ultima = defaultdict(list), None
                continue
            actual[etiqueta].append(valor)
            ultima = etiqueta
        elif linea.strip() and ultima:  # continuación de un campo largo
            actual[ultima][-1] += " " + linea.strip()
    if actual:
        recs.append(dict(actual))
    return recs


def primero(r, *etiquetas):
    for e in etiquetas:
        for v in r.get(e, []):
            if v:
                return v
    return ""


def norm_doi(d):
    d = d.strip().lower()
    d = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", d)
    return d.rstrip(".")


def norm_titulo(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", t)


def anio(r):
    m = re.search(r"(19|20)\d{2}", primero(r, "PY", "Y1", "DA"))
    return m.group(0) if m else ""


def comprobar_ids(unicos, previos):
    """Aborta si algún ID ya numerado cambiaría de registro (clave: DOI normalizado o título normalizado)."""
    clave = {u["id"]: (u["doi"] or norm_titulo(u["titulo"])) for u in unicos}
    for ruta in previos:
        for f in csv.DictReader(open(ruta, encoding="utf-8-sig")):
            k = norm_doi(f["doi"]) or norm_titulo(f["titulo"])
            if clave.get(f["id"]) != k:
                sys.exit(f"ABORTADO: el ID {f['id']} de {ruta.name} cambiaría de registro o desaparecería. "
                         "No se escribió nada. Las bases nuevas van al final de BASES.")


def main():
    args = sys.argv[1:]
    previos = []
    if "--ids-previos" in args:
        k = args.index("--ids-previos")
        previos.append(Path(args[k + 1]))
        del args[k:k + 2]
    capa = None
    if "--capa" in args:
        k = args.index("--capa")
        capa = json.loads(Path(args[k + 1]).read_text(encoding="utf-8"))
        del args[k:k + 2]
    carpeta, fecha = Path(args[0]), args[1]
    libro = Path(args[2]) if len(args) > 2 else None

    registros = []  # (base, registro)
    por_base = Counter()
    for base, prefijo, _, _ in BASES:
        ruta = carpeta / f"{prefijo}_{fecha}.ris"
        if not ruta.exists():
            continue
        for r in leer_ris(ruta):
            registros.append((base, r))
            por_base[base] += 1

    # Unión de registros por DOI y por título exacto normalizado (union-find)
    padre = list(range(len(registros)))

    def raiz(i):
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i

    def unir(a, b):
        ra, rb = raiz(a), raiz(b)
        if ra != rb:
            padre[max(ra, rb)] = min(ra, rb)

    vistos_doi, vistos_tit = {}, {}
    for i, (_, r) in enumerate(registros):
        doi = norm_doi(primero(r, "DO"))
        tit = norm_titulo(primero(r, "TI", "T1"))
        if doi:
            if doi in vistos_doi:
                unir(i, vistos_doi[doi])
            else:
                vistos_doi[doi] = i
        if len(tit) >= 20:
            if tit in vistos_tit:
                unir(i, vistos_tit[tit])
            else:
                vistos_tit[tit] = i

    grupos = defaultdict(list)
    for i in range(len(registros)):
        grupos[raiz(i)].append(i)

    internos = Counter()
    entre_bases = 0
    unicos = []
    for idx in sorted(grupos):
        miembros = grupos[idx]
        bases = Counter(registros[i][0] for i in miembros)
        for b, n in bases.items():
            internos[b] += n - 1
        if len(bases) > 1:
            entre_bases += 1
        mejor = min(miembros, key=lambda i: PRIORIDAD[registros[i][0]])
        r = registros[mejor][1]
        resumen = max((primero(registros[i][1], "AB", "N2") for i in miembros), key=len)
        doi = next((norm_doi(primero(registros[i][1], "DO")) for i in miembros if primero(registros[i][1], "DO")), "")
        unicos.append({
            "id": f"R{len(unicos) + 1:04d}",
            "bases": sorted(bases, key=PRIORIDAD.get),
            "doi": doi,
            "titulo": primero(r, "TI", "T1"),
            "autor": primero(r, "AU", "A1"),
            "autores": r.get("AU", []) or r.get("A1", []),
            "anio": anio(r),
            "fuente": primero(r, "T2", "JO", "JF", "SO", "BT"),
            "tipo": primero(r, "TY"),
            "resumen": resumen,
            "palabras": r.get("KW", []),
            "url": primero(r, "UR"),
            "n_copias": len(miembros),
        })

    # Posibles duplicados no unidos: títulos casi iguales del mismo año
    posibles = []
    por_anio = defaultdict(list)
    for u in unicos:
        por_anio[u["anio"]].append(u)
    for lista in por_anio.values():
        for a in range(len(lista)):
            ta = norm_titulo(lista[a]["titulo"])
            for b in range(a + 1, len(lista)):
                tb = norm_titulo(lista[b]["titulo"])
                if abs(len(ta) - len(tb)) > 15:
                    continue
                s = difflib.SequenceMatcher(None, ta, tb).ratio()
                if s >= 0.93:
                    posibles.append({"a": lista[a]["id"], "b": lista[b]["id"], "similitud": round(s, 3),
                                     "titulo_a": lista[a]["titulo"], "titulo_b": lista[b]["titulo"]})

    total = sum(por_base.values())
    resumen = {
        "fecha": fecha,
        "exportados_por_base": dict(por_base),
        "total_exportados": total,
        "duplicados_internos_por_base": {b: internos[b] for b in por_base},
        "registros_en_mas_de_una_base": entre_bases,
        "duplicados_eliminados": total - len(unicos),
        "registros_unicos": len(unicos),
        "unicos_con_resumen": sum(1 for u in unicos if len(u["resumen"]) > 50),
        "posibles_duplicados_para_R1": posibles,
    }

    existente = carpeta / f"RSL_unicos_{fecha}.csv"
    comprobar_ids(unicos, previos + ([existente] if existente.exists() else []))
    (carpeta / f"RSL_dedup_{fecha}.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(carpeta / f"RSL_unicos_{fecha}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "bases", "doi", "titulo", "primer_autor", "anio", "fuente", "tipo", "resumen", "url"])
        for u in unicos:
            w.writerow([u["id"], "; ".join(u["bases"]), u["doi"], u["titulo"], u["autor"], u["anio"], u["fuente"], u["tipo"], u["resumen"], u["url"]])
    bloques = []
    for u in unicos:
        lin = [f"TY  - {u['tipo'] or 'GEN'}", f"TI  - {u['titulo']}"] + [f"AU  - {a}" for a in u["autores"]]
        lin += [f"PY  - {u['anio']}", f"T2  - {u['fuente']}", f"DO  - {u['doi']}", f"UR  - {u['url']}", f"AB  - {u['resumen']}"]
        lin += [f"KW  - {k}" for k in u["palabras"]]
        lin += [f"N1  - {u['id']} | bases: {', '.join(u['bases'])}", "ER  - "]
        bloques.append("\n".join(l for l in lin if not l.endswith("-  ") and not re.match(r"^[A-Z0-9]{2}  - $", l)))
    (carpeta / f"RSL_unicos_{fecha}.ris").write_text("\n\n".join(bloques) + "\n", encoding="utf-8")

    if libro:
        from openpyxl import load_workbook
        wb = load_workbook(libro)
        ws = wb["Registros recuperados"]
        for fila in range(5, 1505):  # limpia datos previos sin tocar fórmulas
            for col in "ABCDEFGHIJKL":
                ws[f"{col}{fila}"] = None
        columnas = {b: c for b, _, c, _ in BASES}
        for k, u in enumerate(unicos):
            fila = 5 + k
            ws[f"A{fila}"] = u["id"]
            ws[f"B{fila}"] = u["doi"] or None
            ws[f"C{fila}"] = u["titulo"]
            ws[f"D{fila}"] = u["autor"]
            ws[f"E{fila}"] = int(u["anio"]) if u["anio"] else None
            ws[f"F{fila}"] = u["fuente"]
            for b in u["bases"]:
                ws[f"{columnas[b]}{fila}"] = 1
        if capa is not None:  # marca de duplicado desde la capa (una sola fuente: duplicado_de)
            dup = {i: c["duplicado_de"] for i, c in capa.items() if c.get("duplicado_de")}
            ids = {u["id"] for u in unicos}
            faltan = [i for i in list(dup) + list(dup.values()) if i not in ids]
            if faltan:
                sys.exit(f"ABORTADO: la capa marca duplicados con IDs que no existen: {faltan}")
            for fila in range(5, 1505):
                ws[f"N{fila}"] = f'=IF($B{fila}="","",IF(COUNTIF($B$5:$B{fila},$B{fila})>1,"Duplicado",""))'
            for k, u in enumerate(unicos):
                if u["id"] in dup:
                    ws[f"N{5 + k}"] = f"Duplicado de {dup[u['id']]} (confirmado por R1)"
        reg = wb["Registro de ejecucion"]
        fila_de = {}  # ID de corrida (columna B) -> fila; la fila TOTAL nunca entra
        for f in range(5, 60):
            v = reg[f"B{f}"].value
            if isinstance(v, str) and v.strip():
                fila_de[v.strip()] = f
        for b, prefijo, _, _ in BASES:
            if b in por_base and prefijo in fila_de:
                reg[f"G{fila_de[prefijo]}"] = internos[b]

        def suma(prefijos):
            filas = sorted(fila_de[x] for x in prefijos if x in fila_de)
            if not filas:
                return "0"
            if filas == list(range(filas[0], filas[-1] + 1)):
                return f"SUM('Registro de ejecucion'!F{filas[0]}:F{filas[-1]})"
            return "+".join(f"'Registro de ejecucion'!F{f}" for f in filas)

        flujo = wb["Flujo PRISMA"]
        ws["L4"] = "Otras vías (conocidos / citas)"
        flujo["C5"] = "=" + suma(["SC-01", "WS-01", "IE-01", "AC-01"])
        flujo["D5"] = "Exportados de Scopus, WoS, IEEE Xplore y ACM (Registro de ejecución)"
        otras = ["LR-01", "AL-01", "OT-01"]
        if "OT-01" in fila_de:
            flujo["C6"] = "=" + suma(otras)
        else:  # libros antiguos sin fila OT-01: los estudios conocidos se cuentan en la columna L
            flujo["C6"] = "=" + suma(otras) + "+COUNTIF('Registros recuperados'!L5:L1504,1)"
        flujo["D6"] = "Exportados de LA Referencia, ALICIA y estudios conocidos (Registro de ejecución); la búsqueda por citas se suma con su propia fila"
        flujo["C7"] = "=C5+C6-C8"
        flujo["D7"] = "Exportados menos registros cribados (deduplicar.py por DOI y título, más los duplicados que confirma R1)"
        flujo["C8"] = "=COUNTA('Registros recuperados'!C5:C1504)-COUNTIF('Registros recuperados'!N5:N1504,\"Duplicado de*\")"
        wb.save(libro)

    print(json.dumps({k: v for k, v in resumen.items() if k != "posibles_duplicados_para_R1"}, ensure_ascii=False, indent=1))
    print(f"posibles duplicados para revisar: {len(posibles)}")
    for p in posibles:
        print(f"  {p['a']} ~ {p['b']} ({p['similitud']}): {p['titulo_a'][:70]} | {p['titulo_b'][:70]}")


if __name__ == "__main__":
    main()
