"""M01 y las 13 reglas de coherencia de la extracción (Lab 6, fase 7; formulario v1, apartado 3, «Data validation»).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 _HARNESS/herramientas/rsl/extraccion_coherencia.py --final [opciones]
  … extraccion_coherencia.py --R2 [<ID> …] [opciones]
  … extraccion_coherencia.py --tabla <csv_largo> [opciones]
  … extraccion_coherencia.py --prueba
Entradas:
  --final   extraccion/final/extraccion_final.csv (valores finales; lo escribe extraccion_final.py; 43 filas por
            estudio, con M01)
  --R2      las salidas de R2 (extraccion/R2/<ID>_extraccion.csv), todas o las de los IDs dados; M01 = F08
  --tabla   cualquier CSV largo con al menos id,campo,valor,evidencia y, por estudio, F01–F20, M02–M12 y Q01–Q11
            en el orden del formulario (M01 opcional, tras F20)
Opciones: --rsl <carpeta> (por defecto 03_LITERATURA/05_RSL_PRISMA) · --salida <base> (por defecto
  extraccion/coherencia/coherencia_<final|R2|tabla>) · --sobrescribir.
Salidas: <base>.csv (id,regla,tipo,campos,detalle; una fila por incoherencia) y <base>.md (resumen por estudio y
  por regla). Tipos: «incoherencia» (la regla no se cumple), «revisar» (la regla 8 no se puede decidir sin leer la
  evidencia) y «valor no admitido» (comprobación V de los campos F cerrados, que no es una de las 13 reglas pero
  condiciona su lectura). Las incoherencias se resuelven releyendo el texto (formulario, apartado 3); el script no
  corrige nada. Código de salida 0 aunque haya incoherencias.
Reglas (formulario v1, apartado 3): 1 M02=E ⇒ Voz en F09 · 2 M03=E ⇒ Imagen o Video en F09 · 3 M04=E ⇒ F10 contiene
  «generativo» · 4 M05=E ⇒ F11 = Sí: … · 5 M06=E ⇒ F14 = Evaluado · 6 M07=E ⇒ F13 con un idioma distinto del inglés
  · 7 M08=E ⇒ F07 Micro, Pequeña o Varias con una de ellas · 8 M09=E ⇒ F12 = Sí o la evidencia de M09 cita la
  medición del efecto de la conectividad (si F12 ≠ Sí: «revisar») · 9 M10=E ⇔ F18 = Sí: … · 10 M11=E ⇔ F19 = Sí: …
  · 11 M12=E ⇔ F15 Naturalista o Ambos · 12 alguna M = E ⇒ F15 ≠ Sin evaluación · 13 M01 = F08.
"""
import argparse
import csv
import re
import sys
import tempfile
from collections import Counter, OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extraccion_comun as ec  # noqa: E402

CAB = ["id", "regla", "tipo", "campos", "detalle"]
INGLES = {"inglés", "ingles", "english"}
F05 = ("Ciencia del diseño", "Caso", "Experimento", "Encuesta")
F07 = ("Micro", "Pequeña", "Mediana", "Grande", "PYME sin distinguir", "No aplica", "NI")
F08 = ("Tácito", "Procedimental", "Experto o de dominio")
F09 = ("Voz", "Texto", "Imagen", "Video")
F10 = ("Reconocimiento de voz", "Modelo de lenguaje", "Modelo de visión y lenguaje")
F15 = ("Artificial", "Naturalista", "Ambos", "Sin evaluación")


def valores_admitidos(v):
    """Comprobación V: valores cerrados de los campos F (formulario, apartado 2). Devuelve [(campo, detalle)]."""
    out = []

    def mal(c, txt):
        out.append((c, f"{c} = «{v[c]}»: {txt}"))

    if not re.fullmatch(r"\d{4}", v["F02"]):
        mal("F02", "no es un año aaaa")
    if v["F04"] not in ("Artículo", "Ponencia", "Tesis de maestría", "Tesis de doctorado"):
        mal("F04", "tipo no admitido")
    if v["F05"] not in F05 and not v["F05"].startswith("Otro:"):
        mal("F05", "diseño no admitido")
    f07 = v["F07"]
    if not (f07 in F07 or re.fullmatch(r"Varias:\s*\S.*", f07) or re.fullmatch(r"Número:\s*\d[\d.,\s]*trabajadores", f07)):
        mal("F07", "tamaño no admitido")
    for c, adm in (("F08", F08), ("F09", F09)):
        malos = [x for x in ec.items(v[c]) if x not in adm and not x.startswith("Otro:")]
        if malos or not ec.items(v[c]):
            mal(c, f"elementos no admitidos {malos}")
    malos = [x for x in ec.items(v["F10"]) if not x.startswith("Otro:") and not any(
        re.fullmatch(re.escape(p) + r"(\s*\(.*\))?", x) for p in F10)]
    if malos or not ec.items(v["F10"]):
        mal("F10", f"elementos no admitidos {malos}")
    for c in ("F11", "F18", "F19"):
        if not (ec.es_si(v[c]) or v[c] == "No"):
            mal(c, "se admite «Sí: <…>» o «No»")
    if v["F12"] not in ("Sí", "No", "NI"):
        mal("F12", "se admite Sí, No o NI")
    if v["F14"] not in ("Evaluado", "Considerado", "No"):
        mal("F14", "se admite Evaluado, Considerado o No")
    if v["F15"] not in F15:
        mal("F15", "entorno no admitido")
    for c in ("F16", "F17"):
        if (v["F15"] == "Sin evaluación") != (v[c] == "No aplica"):
            mal(c, "«No aplica» va si y solo si F15 = Sin evaluación")
    return out


def reglas(v, ev):
    """v: {campo: valor} con F01–F20, M01–M12, Q; ev: {campo: evidencia}. Devuelve [(regla, tipo, campos, detalle)]."""
    out = []
    E = lambda c: v[c] == "E"  # noqa: E731
    f09 = ec.items(v["F09"])

    def inc(n, campos, det, tipo="incoherencia"):
        out.append((n, tipo, campos, det))

    if E("M02") and "Voz" not in f09:
        inc(1, "M02 F09", f"M02 = E y F09 = «{v['F09']}» sin Voz")
    if E("M03") and not ({"Imagen", "Video"} & set(f09)):
        inc(2, "M03 F09", f"M03 = E y F09 = «{v['F09']}» sin Imagen ni Video")
    if E("M04") and "generativo" not in v["F10"]:
        inc(3, "M04 F10", f"M04 = E y F10 = «{v['F10']}» sin «generativo»")
    if E("M05") and not ec.es_si(v["F11"]):
        inc(4, "M05 F11", f"M05 = E y F11 = «{v['F11']}»")
    if E("M06") and v["F14"] != "Evaluado":
        inc(5, "M06 F14", f"M06 = E y F14 = «{v['F14']}»")
    idiomas = [x.casefold() for x in ec.items(v["F13"])]
    if E("M07") and (v["F13"] == "NI" or not [x for x in idiomas if x not in INGLES]):
        inc(6, "M07 F13", f"M07 = E y F13 = «{v['F13']}» sin un idioma distinto del inglés")
    f07 = v["F07"]
    if E("M08") and not (f07 in ("Micro", "Pequeña") or (f07.startswith("Varias:") and re.search(r"\b(Micro|Pequeña)\b", f07))):
        inc(7, "M08 F07", f"M08 = E y F07 = «{f07}»")
    if E("M09") and v["F12"] != "Sí":
        inc(8, "M09 F12", f"M09 = E y F12 = «{v['F12']}»: la evidencia de M09 debe citar la medición del efecto de la "
                          f"conectividad (evidencia: «{ev.get('M09', '')[:120]}»)", "revisar")
    for n, m, f in ((9, "M10", "F18"), (10, "M11", "F19")):
        if E(m) != ec.es_si(v[f]):
            inc(n, f"{m} {f}", f"{m} = {v[m]} y {f} = «{v[f]}» (deben ir juntos: E ⇔ Sí: …)")
    if E("M12") != (v["F15"] in ("Naturalista", "Ambos")):
        inc(11, "M12 F15", f"M12 = {v['M12']} y F15 = «{v['F15']}» (E ⇔ Naturalista o Ambos)")
    con_e = [c for c in ec.CAMPOS_M if E(c)]
    if con_e and v["F15"] == "Sin evaluación":
        inc(12, "M F15", f"{', '.join(con_e)} = E y F15 = Sin evaluación")
    if v["M01"] != v["F08"]:
        inc(13, "M01 F08", f"M01 = «{v['M01']}» ≠ F08 = «{v['F08']}»")
    return out


def evaluar(estudios):
    """estudios: {id: {campo: (valor, evidencia)}} → filas del CSV."""
    filas = []
    for id_, d in estudios.items():
        v = {c: x[0] for c, x in d.items()}
        ev = {c: x[1] for c, x in d.items()}
        for c, det in valores_admitidos(v):
            filas.append([id_, "V", "valor no admitido", c, det])
        for n, tipo, campos, det in reglas(v, ev):
            filas.append([id_, str(n), tipo, campos, det])
    return filas


def de_tabla(ruta):
    ruta = Path(ruta)
    if not ruta.is_file():
        ec.abortar(f"no existe {ruta}.")
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        falta = [k for k in ("id", "campo", "valor", "evidencia") if k not in (lector.fieldnames or [])]
        if falta:
            ec.abortar(f"{ruta.name}: faltan las columnas {falta}.")
        por_id = OrderedDict()
        for r in lector:
            por_id.setdefault(r["id"].strip(), []).append((r["campo"].strip(), r["valor"].strip(), r["evidencia"].strip()))
    err, out = [], OrderedDict()
    for id_, filas in por_id.items():
        campos = [c for c, _, _ in filas]
        esperado = ec.ORDEN_FINAL if "M01" in campos else ec.ORDEN_R2
        if campos != esperado:
            err.append(f"{id_}: {len(campos)} filas; se esperan {len(esperado)} en el orden del formulario")
            continue
        d = {c: (v, e) for c, v, e in filas}
        err += [e for c in ec.CAMPOS_M + ec.CAMPOS_Q for e in ec._error_valor(f"{ruta.name} {id_}", c, d[c][0])]
        if "M01" not in d:
            d["M01"] = (d["F08"][0], "")
        out[id_] = d
    if err:
        ec.abortar(f"formato no válido en {ruta.name}.", err)
    return out


def de_R2(rsl, ids):
    out = OrderedDict()
    for id_ in ids or ec.ids_en(rsl, "R2"):
        d = ec.leer(rsl, "R2", id_)
        if d["problema"]:
            print(f"AVISO: {id_}: R2 con fila PROBLEMA ({d['problema']}); queda fuera.", file=sys.stderr)
            continue
        v = {c: (r["valor"], r["evidencia"]) for c, r in d["filas"].items()}
        v["M01"] = (v["F08"][0], "")
        out[id_] = v
    return out


def informe_md(nombre, estudios, filas):
    por_regla = Counter(f[1] for f in filas)
    por_id = Counter(f[0] for f in filas)
    lin = [f"# Coherencia de la extracción · {nombre}", "",
           "Generado por `extraccion_coherencia.py` (formulario v1, apartado 3). Las incoherencias se resuelven "
           "releyendo el texto; el script no corrige nada.", "",
           f"- Estudios comprobados: {len(estudios)} · filas con hallazgos: {len(filas)} "
           f"(incoherencias {sum(f[2] == 'incoherencia' for f in filas)}, revisar {sum(f[2] == 'revisar' for f in filas)}, "
           f"valores no admitidos {sum(f[2] == 'valor no admitido' for f in filas)})", "",
           "## Por regla", "", "| Regla | Hallazgos |", "|---|---|"]
    lin += [f"| {r} | {por_regla.get(r, 0)} |" for r in ["V"] + [str(i) for i in range(1, 14)]]
    lin += ["", "## Por estudio", "", "| Estudio | Hallazgos | Detalle |", "|---|---|---|"]
    for id_ in estudios:
        det = "; ".join(f"[{f[1]}] {f[4]}" for f in filas if f[0] == id_).replace("|", "\\|")
        lin.append(f"| {id_} | {por_id.get(id_, 0)} | {det or '—'} |")
    return "\n".join(lin) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--final", action="store_true")
    g.add_argument("--R2", nargs="*", metavar="ID")
    g.add_argument("--tabla")
    g.add_argument("--prueba", action="store_true")
    ap.add_argument("--rsl")
    ap.add_argument("--salida")
    ap.add_argument("--sobrescribir", action="store_true")
    a = ap.parse_args()
    if a.prueba:
        return prueba()
    rsl = ec.carpeta_rsl(a.rsl)
    if a.final:
        nombre, estudios = "final", de_tabla(rsl / "extraccion" / "final" / "extraccion_final.csv")
    elif a.R2 is not None:
        nombre, estudios = "R2", de_R2(rsl, a.R2)
    else:
        nombre, estudios = "tabla", de_tabla(a.tabla)
    if not estudios:
        ec.abortar("ningún estudio que comprobar.")
    base = Path(a.salida) if a.salida else rsl / "extraccion" / "coherencia" / f"coherencia_{nombre}"
    sc, sm = base.with_name(base.name + ".csv"), base.with_name(base.name + ".md")
    ec.comprobar_salidas([sc, sm], a.sobrescribir)
    filas = evaluar(estudios)
    ec.escribir_csv(sc, CAB, filas)
    ec.escribir_texto(sm, informe_md(nombre, estudios, filas))
    print(f"{len(estudios)} estudios, {len(filas)} hallazgos. Escrito: {sc} y {sm}")


def prueba():
    def tabla(**cambios):
        d = {c: (v, ev) for c, v, ev in _filas_r2(ec.sintetico_R2("R0001"))}
        d["M01"] = (d["F08"][0], "")
        for c, v in cambios.items():
            d[c] = (v, d[c][1])
        return d

    def reglas_de(**c):
        return sorted({f[1] for f in evaluar({"R0001": tabla(**c)})})

    assert reglas_de() == [], reglas_de()  # el sintético base es coherente
    assert reglas_de(F09="Texto ; Imagen") == ["1"]
    assert reglas_de(M03="E", F09="Voz ; Texto") == ["2"]
    assert reglas_de(F10="Reconocimiento de voz (Whisper)") == ["3"]
    assert reglas_de(F11="No") == ["4"]
    assert reglas_de(F14="Considerado") == ["5"]
    assert reglas_de(F13="inglés") == ["6"] and reglas_de(F13="NI") == ["6"] and reglas_de(F13="Inglés ; alemán") == []
    assert reglas_de(F07="Mediana") == ["7"] and reglas_de(F07="Varias: Micro ; Mediana") == []
    assert reglas_de(F07="PYME sin distinguir") == ["7"]
    r8 = evaluar({"R0001": tabla(F12="NI")})
    assert [(f[1], f[2]) for f in r8] == [("8", "revisar")]
    assert reglas_de(F18="No") == ["9"] and reglas_de(M10="D") == ["9"]
    assert reglas_de(F19="Sí: desempeño de aprendices") == ["10"]
    assert reglas_de(F15="Artificial") == ["11"] and reglas_de(M12="D", F15="Ambos") == ["11"]
    assert "12" in reglas_de(F15="Sin evaluación", F16="No aplica", F17="No aplica")
    assert reglas_de(M01="Procedimental") == ["13"]
    assert reglas_de(F04="Libro") == ["V"] and reglas_de(F16="No aplica") == ["V"]
    assert reglas_de(F07="Número: 12 trabajadores", M08="D") == []
    assert reglas_de(F10="Modelo de lenguaje (Qwen; GLM, generativo) ; Otro: grafo") == []
    assert ec.items("A ; B (x; y) ; Otro: z") == ["A", "B (x; y)", "Otro: z"]
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp) / "extraccion" / "R2"
        d.mkdir(parents=True)
        (d / "R0001_extraccion.csv").write_text(ec.sintetico_R2("R0001", f={"F09": "Texto ; Imagen"}), encoding="utf-8")
        (d / "R0002_extraccion.csv").write_text("id,campo,valor,paginas,evidencia\nR0002,PROBLEMA,PDF ilegible,,\n",
                                                encoding="utf-8")
        est = de_R2(tmp, [])
        assert list(est) == ["R0001"] and [f[1] for f in evaluar(est)] == ["1"]
        (d / "R0003_extraccion.csv").write_text(ec.sintetico_R2("R0003", m={"M05": "X"}), encoding="utf-8")
        try:
            de_R2(tmp, ["R0003"])
            raise AssertionError("debía abortar por M05 = X")
        except SystemExit:
            pass
    print("Prueba superada: las 13 reglas (y la «revisar» de la 8), valores admitidos, PROBLEMA y validación de M.")


def _filas_r2(texto):
    import io
    r = csv.DictReader(io.StringIO(texto))
    return [(x["campo"], x["valor"], x["evidencia"]) for x in r]


if __name__ == "__main__":
    main()
