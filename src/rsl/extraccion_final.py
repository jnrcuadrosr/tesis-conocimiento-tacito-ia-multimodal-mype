"""Valores finales de la extracción, matriz conceptual, calidad, robustez de la brecha y resumen de adjudicaciones
(Lab 6, fase 7; formulario v1, apartados 3 y 4; modificación 14; RS-P3-07, -08 y -13; EST-AC-10).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 _HARNESS/herramientas/rsl/extraccion_final.py [opciones]
  … extraccion_final.py --prueba
Opciones: --version HEAD | --commit <hash> | --trabajo (versión de R2, R3 ciego, verificación y adjudicación; por
  defecto HEAD, que aborta si alguna tiene cambios sin commit) · --ids <ID> … (por defecto, todos los que tienen
  salida de R2) · --rsl <carpeta> · --salida-dir <carpeta> (por defecto extraccion/final; p. ej.,
  extraccion/piloto_final para el piloto) · --sin-citas (no usa la comprobación de citas: toda fila sale con
  marca_cita «sin comprobar»; solo para ensayos) · --correcciones <csv> (capa de correcciones de coherencia; por
  defecto extraccion/final/correcciones_coherencia.csv de --rsl, si existe) · --sobrescribir.
Requisitos por estudio: R2, R3 ciego y verificación de R3; si hay filas en desacuerdo, la adjudicación y la clave
  (extraccion/claves/<ID>_clave_AB.csv, comprobada contra su .sha256 y recalculada desde las entradas); salvo
  --sin-citas, extraccion/citas/<ID>_citas.csv de esas mismas versiones (se compara sha256_fuente). Si falta algo,
  aborta. Un estudio con fila PROBLEMA queda fuera y se lista.

Valor final por fila (modificación 14; RS-P3-07 y -08):
- F con «Confirmar»: el de R2. Con «Complemento: …» (regla 8): el de R2 completado con el complemento (si este trae
  «valor: <v>», ese valor; «p. <n>» y «evidencia: <e>» dan página y evidencia), origen «R2 + complemento»; no cuenta
  como «Corregir valor». «Complemento no recuperado» se anota.
- F con «Corregir página o evidencia»: valor de R2 con la página o la evidencia de R3 (la que R3 dejó vacía queda
  la de R2).
- M y Q en que R2 y R3 ciego coinciden: el de R2; si la cita de R2 no se halla y la de R3 sí, la evidencia (y la
  página) de R3; si ninguna se halla, marca_cita = «cita no hallada».
- F con «Corregir valor» y M/Q en desacuerdo: el del adjudicador. A o B → el valor del revisor que indica la clave
  (si `valor_final` del adjudicador no coincide, aborta), con la página y la evidencia que escribió el adjudicador
  (o las del candidato si las dejó vacías); Tercero → su valor, página y evidencia. Si su cita no se halla:
  marca_cita = «cita no hallada».
- M01 = F08 final (regla 13).
- Capa de correcciones de coherencia (RS-F7-01 y RS-F7-05), si existe, después de todo lo anterior: cabecera
  id,campo,valor_anterior,valor_nuevo,paginas,evidencia,regla,motivo,fuente,autor,fecha,auditoria. Por fila, el valor
  final debe ser igual a valor_anterior (si no, aborta); se sustituyen valor, páginas y evidencia; origen
  «corrección de coherencia (<autor>)»; marca_cita = «sin comprobar» si la evidencia nueva trae citas entre comillas
  (no pasó por extraccion_citas.py) y vacía si no. Corregir F08 rehace M01. Una fila de un estudio que no está en
  esta ejecución se avisa y no se aplica. No toca R2/ ni R3_verificacion/; se informa aparte de las de R3.
«Se halla» = ninguna de sus citas está «no hallada» (las «hallada en otra página» cuentan como halladas).

Salidas (en --salida-dir):
- extraccion_final.csv: id,campo,valor,paginas,evidencia,origen,desacuerdo,complemento,marca_cita; 43 filas por
  estudio (F01–F20, M01–M12, Q01–Q11). desacuerdo = «sí» en las filas adjudicadas.
- matriz_conceptual.csv: id,grupo_sintesis,M01…M12; grupo 2022–2026 o 2016–2021 desde F02 (otro año aborta).
- calidad.csv: id,Q01…Q11,total,filtro_Q01_Q03,rigor_Q04_Q08,credibilidad_Q09_Q10,relevancia_Q11,tercio_inferior,
  tercio_inferior_sin_empates. Tercio inferior (precisión 7d): k = ⌈n/3⌉ (7 con 20); umbral = puntuación del
  k-ésimo de menor puntuación; entran todos los de total ≤ umbral (los k más los empatados con el k-ésimo). Si son
  más de la mitad de n, la variante sin empatados = los de total < umbral (estrictamente menor); si no, esa
  columna queda vacía.
- robustez_brecha.csv: por columna M02–M12, n_E, n_limite_no_E (evidencia final con «Límite:» al principio o justo
  detrás de «Comparador: <tipo>», RS-PI-06, y valor ≠ E), n_desacuerdo_no_E (R2 ≠ R3 ciego y valor final ≠ E),
  n_E_lectura_7b (E + Límite), n_E_lectura_mod14 (E + Límite + desacuerdos, sin contar dos veces) y la conclusión:
  «no es brecha» (n_E > 0), «brecha robusta» (también 0 en la lectura de la modificación 14) o «brecha no robusta:
  informar las dos lecturas».
- adjudicaciones_resumen.csv: por bloque F, M, Q y total: a favor de R2, de R3, tercer valor, y elecciones A, B y
  Tercero (sesgo de posición).
- informe_final.md: estudios, filas PROBLEMA, robustez, tercio inferior, adjudicaciones, comparador de Q06, citas
  no halladas por origen y por destino, complementos, «PYME sin distinguir» (F07) y correcciones de coherencia
  (tabla, recuento y SHA-256 de la capa; contadas aparte de las de R3).
  - Comparador de Q06 (RS-PI-06): el tipo se lee de la evidencia final con «Comparador: <tipo>» al principio o justo
    detrás de «Límite: » (ec.prefijos); una Q06 = 1 sin ese prefijo se avisa.
  - Citas no halladas (RS-PI-05): por origen = filas de cada fuente con alguna cita «no hallada» en
    extraccion/citas/<ID>_citas.csv; por destino = qué pasó con cada una en los datos finales: «pasa a los datos
    finales con la marca» (la fila final usa esa evidencia) o «no pasa: la fila final usa la evidencia de <fuente>»
    (p. ej., M o Q en que R2 = R3 y la cita de R2 no se halla: «R2 = R3 (evidencia de R3)»). También se cuentan los
    términos «…» de 1–2 palabras que la comprobación trató como comentario (RS-PI-04).
"""
import argparse
import csv
import json
import math
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extraccion_comun as ec  # noqa: E402
from extraccion_acuerdo import cargar, listar  # noqa: E402
from extraccion_citas import NOTA_TERMINO, citas_de  # noqa: E402
from extraccion_paquete import clave_texto, desacuerdos, leer_clave, sha_texto  # noqa: E402

CAB_FINAL = ["id", "campo", "valor", "paginas", "evidencia", "origen", "desacuerdo", "complemento", "marca_cita"]
GRUPOS = {"Q01": "filtro_Q01_Q03", "Q02": "filtro_Q01_Q03", "Q03": "filtro_Q01_Q03", "Q04": "rigor_Q04_Q08",
          "Q05": "rigor_Q04_Q08", "Q06": "rigor_Q04_Q08", "Q07": "rigor_Q04_Q08", "Q08": "rigor_Q04_Q08",
          "Q09": "credibilidad_Q09_Q10", "Q10": "credibilidad_Q09_Q10", "Q11": "relevancia_Q11"}
SUBTOTALES = ["filtro_Q01_Q03", "rigor_Q04_Q08", "credibilidad_Q09_Q10", "relevancia_Q11"]
CAB_CORR = ["id", "campo", "valor_anterior", "valor_nuevo", "paginas", "evidencia", "regla", "motivo", "fuente", "autor",
            "fecha", "auditoria"]
NOMBRE_CORR = "correcciones_coherencia.csv"


class Citas:
    """Estados de las citas por (fuente, campo), de las versiones dadas; None = sin comprobar."""

    def __init__(self, rsl, id_, shas, usar):
        self.estados, self.usar, self.terminos = {}, usar, Counter()
        if not usar:
            return
        p = Path(rsl) / "extraccion" / "citas" / f"{id_}_citas.csv"
        if not p.is_file():
            ec.abortar(f"{id_}: falta {p} (corre extraccion_citas.py {id_} con todas las fuentes, o usa --sin-citas).")
        with p.open(encoding="utf-8", newline="") as f:
            filas = list(csv.DictReader(f))
        for fuente, sha in shas.items():
            propias = [r for r in filas if r["fuente"] == fuente]
            if not propias or any(r["sha256_fuente"] != sha for r in propias):
                ec.abortar(f"{id_}: {p.name} no tiene la comprobación de {fuente} de la versión usada (vuelve a "
                           f"correr extraccion_citas.py {id_} --sobrescribir).")
            for r in propias:
                self.estados.setdefault((fuente, r["campo"]), set()).add(r["estado"])
                if r["estado"] == "no aplica" and r["nota"] == NOTA_TERMINO:
                    self.terminos[fuente] += 1

    def halla(self, fuente, campo):
        if not self.usar:
            return None
        return "no hallada" not in self.estados.get((fuente, campo), set())

    def no_halladas(self):
        return Counter(f for (f, _), s in self.estados.items() if "no hallada" in s)

    def no_halladas_filas(self):
        """[(fuente, campo)] con alguna cita «no hallada», en orden de fuente y del formulario."""
        return sorted(((f, c) for (f, c), s in self.estados.items() if "no hallada" in s),
                      key=lambda x: (ec.FUENTES.index(x[0]), ec.ORDEN_R2.index(x[1])))


def complemento(comp):
    """(valor, paginas, evidencia) del complemento, o None si no trae «valor:»."""
    m = re.search(r"valor:\s*([^;]+)", comp)
    if not m:
        return None
    p = re.search(r"(?<![a-z])p\.\s*([^;]+)", comp)
    e = re.search(r"evidencia:\s*(.+)$", comp)
    ref = re.match(r"Complemento:\s*([^;]+)", comp)
    pag = f"p. {p.group(1).strip()} ({ref.group(1).strip() if ref else 'otra publicación'})" if p else ""
    return m.group(1).strip(), pag, (e.group(1).strip() if e else comp)


def valores_estudio(rsl, id_, modo, commit, usar_citas):
    r2 = cargar(rsl, "R2", id_, modo, commit)
    if r2["problema"]:
        return None, f"R2: {r2['problema']}"
    r3c = cargar(rsl, "R3_ciego", id_, modo, commit)
    r3v = cargar(rsl, "R3_verificacion", id_, modo, commit)
    for f, d in (("R3_ciego", r3c), ("R3_verificacion", r3v)):
        if d["problema"]:
            return None, f"{f}: {d['problema']}"
    err, _ = ec.cruzar_verificacion(r2, r3v)
    if err:
        ec.abortar(f"{id_}: la verificación no casa con R2.", err)
    disp = desacuerdos(r2, r3c, r3v)
    campos_disp = [c for c, _, _ in disp]
    shas = {"R2": r2["sha256_lf"], "R3_ciego": r3c["sha256_lf"], "R3_verificacion": r3v["sha256_lf"]}
    adj, clave = None, {}
    if disp:
        adj = cargar(rsl, "adjudicacion", id_, modo, commit)
        if adj["orden"] != campos_disp:
            ec.abortar(f"{id_}: la adjudicación tiene {adj['orden']}; se esperan las filas en desacuerdo {campos_disp}.")
        clave = leer_clave(rsl, id_)
        ps = Path(rsl) / "extraccion" / "claves" / f"{id_}_clave_AB.sha256"
        if sha_texto(clave_texto(id_, disp, r2, r3c, r3v)) != ps.read_text(encoding="utf-8").split()[0]:
            ec.abortar(f"{id_}: la clave no corresponde a estas versiones de R2 y R3.")
        shas["adjudicacion"] = adj["sha256_lf"]
    citas = Citas(rsl, id_, shas, usar_citas)
    candidatos = {c: {"R2": a, "R3": b} for c, a, b in disp}
    out, eleccion, fuente_cita = {}, {}, {}  # fuente_cita: de qué fuente es la evidencia final (None: otra publicación)

    def marca(ok):
        return "sin comprobar" if ok is None else ("" if ok else "cita no hallada")

    for c in ec.ORDEN_R2:
        a = r2["filas"][c]
        base = [a["valor"], a["paginas"], a["evidencia"]]
        comp = ""
        if c in candidatos:
            j = adj["filas"][c]
            e = j["eleccion"]
            if e == "Tercero":
                fila = [j["valor_final"], j["paginas"], j["evidencia"], "adjudicación: tercer valor"]
                ok = citas.halla("adjudicacion", c)
                quien = "tercero"
                fuente_cita[c] = "adjudicacion"
            else:
                quien = clave[c][e]
                v, p, ev = candidatos[c][quien]
                if j["valor_final"] and j["valor_final"] != v:
                    ec.abortar(f"{id_}, {c}: elección {e} con valor_final «{j['valor_final']}» distinto del candidato "
                               f"«{v}».")
                propia = bool(j["evidencia"])
                fila = [v, j["paginas"] or p, j["evidencia"] or ev, f"adjudicación: {e} ({quien})"]
                fuente_cita[c] = "adjudicacion" if propia else ("R2" if quien == "R2" else
                                                                "R3_verificacion" if c in ec.CAMPOS_F else "R3_ciego")
                ok = citas.halla(fuente_cita[c], c)
            eleccion[c] = (e, quien)
            if c in ec.CAMPOS_F:
                comp = r3v["filas"][c]["complemento"]
            out[c] = fila + ["sí", comp, marca(ok)]
            continue
        if c in ec.CAMPOS_F:
            v3 = r3v["filas"][c]
            comp = v3["complemento"]
            if v3["marca"] == "Corregir página o evidencia":
                fila = [a["valor"], v3["paginas_R3"] or a["paginas"], v3["evidencia_R3"] or a["evidencia"],
                        "R2 (página o evidencia de R3)"]
                fuente_cita[c] = "R3_verificacion" if v3["evidencia_R3"] else "R2"
                ok = citas.halla(fuente_cita[c], c)
            elif comp.startswith("Complemento:"):
                x = complemento(comp)
                if x is None:
                    print(f"AVISO: {id_}, {c}: complemento sin «valor:»; se conserva el valor de R2.", file=sys.stderr)
                    fila = base + ["R2 + complemento (sin valor legible)"]
                else:
                    fila = list(x) + ["R2 + complemento"]
                ok = True if citas.usar else None  # la cita es de otra publicación
                fuente_cita[c] = None
            else:
                fila = base + ["R2"]
                ok = citas.halla("R2", c)
                fuente_cita[c] = "R2"
        else:
            b = r3c["filas"][c]
            ok2, ok3 = citas.halla("R2", c), citas.halla("R3_ciego", c)
            if ok2 is False and ok3:
                fila = [a["valor"], b["paginas"], b["evidencia"], "R2 = R3 (evidencia de R3)"]
                ok = True
                fuente_cita[c] = "R3_ciego"
            else:
                fila = base + ["R2 = R3"]
                ok = ok2
                fuente_cita[c] = "R2"
        out[c] = fila + ["no", comp, marca(ok)]
    out["M01"] = [out["F08"][0], out["F08"][1], "Copia de F08 (regla 13)", "copia de F08", "no", "", ""]
    desac_m = {c for c, _, _ in disp if c in ec.CAMPOS_M}
    destinos = []  # RS-PI-05: qué pasa en los datos finales con cada cita no hallada en las comprobaciones
    for fu, c in citas.no_halladas_filas():
        if fuente_cita.get(c) == fu:
            dest = "pasa a los datos finales con la marca «cita no hallada»"
        else:
            otra = fuente_cita.get(c)
            dest = (f"no pasa: la fila final usa la evidencia de {otra}" if otra else
                    "no pasa: la fila final usa la evidencia de otra publicación") + f" (origen «{out[c][3]}»)"
        destinos.append([id_, c, fu, dest])
    return {"filas": out, "eleccion": eleccion, "desacuerdo_M": desac_m,
            "citas_no_halladas": citas.no_halladas(), "destinos_no_halladas": destinos,
            "terminos_comentario": citas.terminos}, None


def leer_correcciones(ruta_):
    """Filas de la capa de correcciones de coherencia, comprobadas; [] si no existe."""
    p = Path(ruta_)
    if not p.is_file():
        return []
    with p.open(encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        if r.fieldnames != CAB_CORR:
            ec.abortar(f"{p}: cabecera {r.fieldnames}; se espera {CAB_CORR}.")
        filas = list(r)
    errores, vistos = [], set()
    for n, x in enumerate(filas, start=2):
        if any(v is None for v in x.values()) or None in x:
            errores.append(f"línea {n}: número de columnas distinto de la cabecera")
            continue
        if x["campo"] not in ec.ORDEN_R2:  # M01 no: es copia de F08 (regla 13)
            errores.append(f"línea {n}: campo «{x['campo']}» no corregible (se admiten F01–F20, M02–M12, Q01–Q11)")
        for k in ("id", "valor_nuevo", "regla", "motivo", "autor", "fecha", "auditoria"):
            if not x[k].strip():
                errores.append(f"línea {n}: «{k}» vacío")
        if (x["id"], x["campo"]) in vistos:
            errores.append(f"línea {n}: {x['id']} {x['campo']} repetido")
        vistos.add((x["id"], x["campo"]))
        if x["valor_nuevo"] == x["valor_anterior"]:
            errores.append(f"línea {n}: valor_nuevo igual a valor_anterior")
    if errores:
        ec.abortar(f"{p}: capa de correcciones mal formada.", errores)
    return filas


def aplicar_correcciones(finales, corr, usar_citas):
    """Aplica la capa sobre los valores finales. Devuelve (aplicadas, no aplicadas); aborta si valor_anterior no
    coincide con el valor final."""
    aplicadas, fuera, errores = [], [], []
    for x in corr:
        i, c = x["id"], x["campo"]
        if i not in finales:
            fuera.append(x)
            continue
        actual = finales[i]["filas"][c][0]
        if actual != x["valor_anterior"]:
            errores.append(f"{i} {c}: el valor final es «{actual}» y la capa espera «{x['valor_anterior']}»")
    if errores:
        ec.abortar("la capa de correcciones de coherencia no casa con los valores finales (nada escrito).", errores)
    for x in corr:
        i, c = x["id"], x["campo"]
        if i not in finales:
            continue
        d = finales[i]
        fila = d["filas"][c]
        citas = citas_de(x["evidencia"])[0]
        marca = "sin comprobar" if (citas or not usar_citas) else ""
        d["filas"][c] = [x["valor_nuevo"], x["paginas"], x["evidencia"], f"corrección de coherencia ({x['autor']})",
                         fila[4], fila[5], marca]
        if c == "F08":
            d["filas"]["M01"] = [x["valor_nuevo"], x["paginas"], "Copia de F08 (regla 13)", "copia de F08", "no", "", ""]
        for dst in d.get("destinos_no_halladas", []):
            if dst[1] == c and dst[3].startswith("pasa"):
                dst[3] = f"no pasa: la fila final usa la corrección de coherencia ({x['auditoria']})"
        aplicadas.append(x)
    for x in fuera:
        print(f"AVISO: corrección de coherencia de {x['id']} {x['campo']} no aplicada: el estudio no está en esta "
              f"ejecución.", file=sys.stderr)
    return aplicadas, fuera


def grupo(anio):
    if not re.fullmatch(r"\d{4}", anio):
        return None
    a = int(anio)
    return "2022–2026" if 2022 <= a <= 2026 else "2016–2021" if 2016 <= a <= 2021 else None


def calidad(finales):
    filas = []
    for i, d in finales.items():
        q = {c: int(d["filas"][c][0]) for c in ec.CAMPOS_Q}
        sub = {g: sum(v for c, v in q.items() if GRUPOS[c] == g) for g in SUBTOTALES}
        filas.append({"id": i, **{c: q[c] for c in ec.CAMPOS_Q}, "total": sum(q.values()), **sub})
    n = len(filas)
    k = math.ceil(n / 3)
    umbral = sorted(f["total"] for f in filas)[k - 1]
    tercio = [f for f in filas if f["total"] <= umbral]
    variante = len(tercio) > n / 2
    for f in filas:
        f["tercio_inferior"] = "sí" if f["total"] <= umbral else "no"
        f["tercio_inferior_sin_empates"] = ("sí" if f["total"] < umbral else "no") if variante else ""
    return filas, {"n": n, "k": k, "umbral": umbral, "n_tercio": len(tercio), "variante_sin_empates": variante,
                   "n_sin_empates": sum(f["total"] < umbral for f in filas) if variante else None}


def robustez(finales):
    out = []
    for c in ec.CAMPOS_M:
        n_e = n_lim = n_des = n_mod = 0
        for d in finales.values():
            v, _, ev = d["filas"][c][:3]
            if v == "E":
                n_e += 1
                continue
            lim, des = ec.es_limite(ev), c in d["desacuerdo_M"]
            n_lim += lim
            n_des += des
            n_mod += lim or des
        e7b, e14 = n_e + n_lim, n_e + n_mod
        concl = ("no es brecha" if n_e else "brecha robusta" if e14 == 0
                 else "brecha no robusta: informar las dos lecturas")
        out.append([c, ec.NOMBRES[c], n_e, n_lim, n_des, e7b, e14, concl])
    return out


def resumen_adj(finales):
    filas = []
    for blq in ("F", "M", "Q", "total"):
        el = [e for d in finales.values() for c, e in d["eleccion"].items() if blq == "total" or c[0] == blq]
        q = Counter(x[1] for x in el)
        e = Counter(x[0] for x in el)
        filas.append([blq, q["R2"], q["R3"], q["tercero"], e["A"], e["B"], e["Tercero"], len(el)])
    return filas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--version", choices=["HEAD"])
    g.add_argument("--commit")
    g.add_argument("--trabajo", action="store_true")
    ap.add_argument("--ids", nargs="+")
    ap.add_argument("--rsl")
    ap.add_argument("--salida-dir")
    ap.add_argument("--sin-citas", action="store_true")
    ap.add_argument("--correcciones")
    ap.add_argument("--sobrescribir", action="store_true")
    ap.add_argument("--prueba", action="store_true")
    a = ap.parse_args()
    if a.prueba:
        return prueba()
    rsl = ec.carpeta_rsl(a.rsl)
    modo, commit = ("trabajo", None) if a.trabajo else ("commit", a.commit) if a.commit else ("HEAD", "HEAD")
    sal = Path(a.salida_dir) if a.salida_dir else rsl / "extraccion" / "final"
    corr = Path(a.correcciones) if a.correcciones else rsl / "extraccion" / "final" / NOMBRE_CORR
    if a.correcciones and not corr.is_file():
        ec.abortar(f"no existe la capa de correcciones {corr}.")
    ejecutar(rsl, a.ids, modo, commit, sal, not a.sin_citas, a.sobrescribir, corr)


NOMBRES_SALIDA = ["extraccion_final.csv", "matriz_conceptual.csv", "calidad.csv", "robustez_brecha.csv",
                  "adjudicaciones_resumen.csv", "informe_final.md"]


def ejecutar(rsl, ids, modo, commit, sal, usar_citas, sobrescribir, corr=None):
    """corr: ruta de la capa de correcciones de coherencia (None o inexistente: sin capa)."""
    ec.comprobar_salidas([sal / n for n in NOMBRES_SALIDA], sobrescribir)
    capa = leer_correcciones(corr) if corr else []
    ids = sorted(ids) if ids else listar(rsl, "R2", modo, commit)
    finales, problemas = {}, []
    for i in ids:
        d, prob = valores_estudio(rsl, i, modo, commit, usar_citas)
        if prob:
            problemas.append(f"{i}: {prob}")
        else:
            finales[i] = d
    if not finales:
        ec.abortar("ningún estudio con valores finales.")
    aplicadas, fuera = aplicar_correcciones(finales, capa, usar_citas)
    info_corr = {"ruta": str(corr) if capa else None, "aplicadas": aplicadas, "fuera": fuera,
                 "sha256": ec.sha256_lf(Path(corr).read_bytes()) if capa else None}
    grupos = {i: grupo(d["filas"]["F02"][0]) for i, d in finales.items()}
    malos = [f"{i}: F02 = «{finales[i]['filas']['F02'][0]}»" for i, g in grupos.items() if g is None]
    if malos:
        ec.abortar("año fuera de 2016–2026 o no numérico (no se puede asignar grupo de síntesis):", malos)
    ec.escribir_csv(sal / "extraccion_final.csv", CAB_FINAL,
                    [[i, c, *d["filas"][c]] for i, d in finales.items() for c in ec.ORDEN_FINAL])
    ec.escribir_csv(sal / "matriz_conceptual.csv", ["id", "grupo_sintesis"] + ["M01"] + ec.CAMPOS_M,
                    [[i, grupos[i]] + [d["filas"][c][0] for c in ["M01"] + ec.CAMPOS_M] for i, d in finales.items()])
    cal, info_cal = calidad(finales)
    cab_cal = ["id"] + ec.CAMPOS_Q + ["total"] + SUBTOTALES + ["tercio_inferior", "tercio_inferior_sin_empates"]
    ec.escribir_csv(sal / "calidad.csv", cab_cal, [[f[k] for k in cab_cal] for f in cal])
    rob = robustez(finales)
    ec.escribir_csv(sal / "robustez_brecha.csv", ["columna", "condicion", "n_E", "n_limite_no_E", "n_desacuerdo_no_E",
                                                  "n_E_lectura_7b", "n_E_lectura_mod14", "conclusion"], rob)
    adj = resumen_adj(finales)
    ec.escribir_csv(sal / "adjudicaciones_resumen.csv", ["bloque", "a_favor_R2", "a_favor_R3", "tercer_valor",
                                                         "eleccion_A", "eleccion_B", "eleccion_Tercero", "total"], adj)
    ec.escribir_texto(sal / "informe_final.md", informe(finales, problemas, rob, info_cal, adj, modo, commit,
                                                       usar_citas, info_corr))
    print(f"{len(finales)} estudios con valores finales; fuera: {len(problemas)}; correcciones de coherencia "
          f"aplicadas: {len(aplicadas)}. Escrito en {sal}.")
    return finales


def informe(finales, problemas, rob, info_cal, adj, modo, commit, usar_citas, info_corr=None):
    n = len(finales)
    origen = Counter(d["filas"][c][3].split(" (")[0] if d["filas"][c][3].startswith("adjudicación") else
                     d["filas"][c][3] for d in finales.values() for c in ec.ORDEN_FINAL)
    marcas = Counter((d["filas"][c][3], d["filas"][c][6]) for d in finales.values() for c in ec.ORDEN_FINAL
                     if d["filas"][c][6] == "cita no hallada")
    nh = sum((d["citas_no_halladas"] for d in finales.values()), Counter())
    comp = sum(d["filas"][c][5].startswith("Complemento:") for d in finales.values() for c in ec.CAMPOS_F)
    no_rec = sum(d["filas"][c][5] == "Complemento no recuperado" for d in finales.values() for c in ec.CAMPOS_F)
    pyme = [i for i, d in finales.items() if d["filas"]["F07"][0] == "PYME sin distinguir"]
    destinos = [x for d in finales.values() for x in d.get("destinos_no_halladas", [])]
    por_destino = Counter("pasa a los datos finales" if x[3].startswith("pasa") else "no pasa a los datos finales"
                          for x in destinos)
    terminos = sum((d.get("terminos_comentario", Counter()) for d in finales.values()), Counter())
    lin = ["# Valores finales de la extracción (Lab 6, fase 7)", "",
           "Generado por `extraccion_final.py` (modificación 14). Los valores finales los fija la IA; ningún humano "
           "los revisa.", "",
           f"- Versión de las entradas: {modo if modo != 'commit' else 'commit ' + commit} · comprobación de citas: "
           f"{'sí' if usar_citas else 'no (--sin-citas)'}",
           f"- Estudios con valores finales: {n} ({', '.join(finales)})",
           f"- Fuera por PROBLEMA: {'; '.join(problemas) or 'ninguno'}", "",
           "## Robustez de la brecha (precisión 7b y modificación 14)", "",
           "| Columna | n E | Límite (no E) | Desacuerdo R2–R3 (no E) | E en lectura 7b | E en lectura mod. 14 | Conclusión |",
           "|---|---|---|---|---|---|---|"]
    lin += [f"| {r[0]} · {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |" for r in rob]
    lin += ["", f"- Estudios con F07 = «PYME sin distinguir» (se informan aparte en M08): {len(pyme)}"
            + (f" ({', '.join(pyme)})" if pyme else ""), "",
            "## Calidad: tercio inferior (precisión 7d)", "",
            f"- n = {info_cal['n']}; k = ⌈n/3⌉ = {info_cal['k']}; puntuación del {info_cal['k']}.º: {info_cal['umbral']}; "
            f"en el tercio inferior (con empatados): {info_cal['n_tercio']}"
            + (f"; supera la mitad: variante sin empatados (total < {info_cal['umbral']}) con {info_cal['n_sin_empates']}"
               if info_cal["variante_sin_empates"] else "; no supera la mitad: sin variante"), "",
            "## Adjudicaciones", "",
            "| Bloque | A favor de R2 | A favor de R3 | Tercer valor | Elección A | Elección B | Tercero | Total |",
            "|---|---|---|---|---|---|---|---|"]
    lin += ["| " + " | ".join(map(str, r)) + " |" for r in adj]
    lin += ["", "## Comparador de Q06 (prefijo de la evidencia final; RS-PI-06)", "",
            "| Estudio | Q06 | Comparador | Límite |", "|---|---|---|---|"]
    sin_prefijo = []
    for i, d in finales.items():
        v, _, ev = d["filas"]["Q06"][:3]
        pre = ec.prefijos(ev)
        lin.append(f"| {i} | {v} | {pre['comparador'] or '—'} | {'sí' if pre['limite'] else 'no'} |")
        if v == "1" and not pre["comparador"]:
            sin_prefijo.append(i)
    lin += ["", "- Q06 = 1 sin «Comparador: …» al principio ni detrás de «Límite: »: "
            + (", ".join(sin_prefijo) if sin_prefijo else "ninguno")]
    lin += ["", "## Origen de los valores finales", ""]
    lin += [f"- {k}: {v}" for k, v in sorted(origen.items())]
    lin += ["", "## Citas no halladas", "",
            "- En las comprobaciones (filas con alguna cita no hallada, por fuente): "
            + (", ".join(f"{k} {v}" for k, v in sorted(nh.items())) or "ninguna"),
            "- En los datos finales (marca «cita no hallada», por origen del valor): "
            + (", ".join(f"{k} {v}" for (k, _), v in sorted(marcas.items())) or "ninguna"),
            "- Por destino (cada fila de las comprobaciones con alguna cita no hallada): "
            + (", ".join(f"{k} {v}" for k, v in sorted(por_destino.items())) or "ninguna"),
            "- Términos «…» de 1–2 palabras no hallados, tratados como comentario y no como cita (RS-PI-04; "
            "«no aplica» en las comprobaciones): "
            + (", ".join(f"{k} {v}" for k, v in sorted(terminos.items())) or "ninguno")]
    if destinos:
        lin += ["", "| Estudio | Campo | Origen de la cita | Destino |", "|---|---|---|---|"]
        lin += [f"| {i} | {c} | {fu} | {dest} |" for i, c, fu, dest in destinos]
    lin += ["", f"- Complementos aplicados: {comp} · «Complemento no recuperado»: {no_rec}", ""]
    ic = info_corr or {"ruta": None, "aplicadas": [], "fuera": []}
    lin += ["## Correcciones de coherencia (RS-F7-01 y RS-F7-05)", "",
            "Capa aplicada después de fijar los valores finales; no modifica R2/ ni R3_verificacion/ y se cuenta aparte "
            "de las correcciones de R3 (no entra en la proporción corregida por R3).", ""]
    if ic["ruta"] is None:
        lin += ["- Sin capa de correcciones: 0 aplicadas.", ""]
    else:
        lin += [f"- Capa: `{Path(ic['ruta']).name}` · SHA-256 (LF): {ic['sha256']}",
                f"- Aplicadas: {len(ic['aplicadas'])} · no aplicadas (estudio fuera de esta ejecución): "
                f"{len(ic['fuera'])}" + (" (" + ", ".join(f"{x['id']} {x['campo']}" for x in ic["fuera"]) + ")"
                                         if ic["fuera"] else ""),
                f"- Por campo: " + (", ".join(f"{k} {v}" for k, v in sorted(Counter(x["campo"] for x in ic["aplicadas"])
                                                                           .items())) or "ninguno"), ""]
        if ic["aplicadas"]:
            def cel(t):
                return t.replace("|", "\\|").replace("\n", " ")
            lin += ["| Estudio | Campo | Valor anterior | Valor nuevo | Páginas | Regla | Motivo | Fuente | Autor | "
                    "Fecha | Auditoría |", "|---|---|---|---|---|---|---|---|---|---|---|"]
            lin += ["| " + " | ".join(cel(x[k]) for k in ("id", "campo", "valor_anterior", "valor_nuevo", "paginas",
                                                          "regla", "motivo", "fuente", "autor", "fecha", "auditoria"))
                    + " |" for x in ic["aplicadas"]]
            lin += [""]
    return "\n".join(lin)


# ---------------------------------------------------------------- prueba

def prueba():
    from extraccion_paquete import cmd_clave, cmd_paquete, escribir_sinteticos, rutas
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        # R0001: M03 en desacuerdo (R3 ciego D), Q06 en desacuerdo (R3 ciego 0), F05 «Corregir valor»,
        # F06 «Corregir página o evidencia», F13 complemento; M07 con «Límite:» en R2 (D).
        r2 = ec.sintetico_R2("R0001", m={"M07": ("D", "p. 1", 'Límite: "Synthetic quote one"')},
                             f={"F13": ("NI", "buscado en pp. 1-4", "Remite a: [12]")})
        escribir_sinteticos(t, "R0001", r2=r2, ciego={"M03": "D", "Q06": "0", "M07": "D"},
                            verif={"F05": ("Corregir valor", "Caso", "p. 3", '"case study"'),
                                   "F06": ("Corregir página o evidencia", "", "p. 4", '"welding"'),
                                   "F13": ("Confirmar", "", "", "COMP:Complemento: Otro 2024; versión: publicada; "
                                           "URL: x; valor: español; p. 3; evidencia: \"in Spanish\"")})
        # R0002..R0004 sin desacuerdos; calidades distintas para el tercio inferior.
        escribir_sinteticos(t, "R0002", r2=ec.sintetico_R2("R0002", q={"Q01": "0", "Q02": "0"}, f={"F02": "2019"}))
        escribir_sinteticos(t, "R0003", r2=ec.sintetico_R2("R0003", q={"Q01": "0", "Q02": "0"}))
        escribir_sinteticos(t, "R0004", r2=ec.sintetico_R2("R0004", m={"M06": "D"}))
        cmd_paquete(t, ["R0001", "R0002", "R0003", "R0004"])
        from extraccion_paquete import sorteos
        u = dict(zip(ec.ORDEN_R2, sorteos("R0001")))
        lado = {c: ("R2" if u[c][1] < 0.5 else "R3") for c in ("F05", "M03", "Q06")}
        # Adjudicación: F05 elige el candidato de R3; M03 un tercer valor; Q06 el de R2.
        rot = {c: ("A" if lado[c] == quien else "B") for c, quien in (("F05", "R3"), ("Q06", "R2"))}
        adj = [["R0001", "F05", rot["F05"], "Caso", "", "", "m"],
               ["R0001", "M03", "Tercero", "N", "buscado en pp. 1-4", "Ausencia: imagen", "m"],
               ["R0001", "Q06", rot["Q06"], "1", "p. 1", '"Synthetic quote one"', "m"]]
        ec.escribir_csv(rutas(t, "R0001")[3], ec.CABECERAS["adjudicacion"], adj)
        cmd_clave(t, ["R0001", "R0002", "R0003", "R0004"], True)
        fin = ejecutar(t, None, "trabajo", None, t / "final", False, False)
        f1 = fin["R0001"]["filas"]
        assert f1["F05"][:4] == ["Caso", "p. 3", '"case study"', f"adjudicación: {rot['F05']} (R3)"]
        assert f1["F06"][:4] == ["soldadura", "p. 4", '"welding"', "R2 (página o evidencia de R3)"]
        assert f1["F13"][0] == "español" and f1["F13"][3] == "R2 + complemento" and f1["F13"][1].startswith("p. 3")
        assert f1["M03"][:4] == ["N", "buscado en pp. 1-4", "Ausencia: imagen", "adjudicación: tercer valor"]
        assert f1["Q06"][0] == "1" and f1["Q06"][4] == "sí" and f1["M02"][3] == "R2 = R3"
        assert f1["M01"][0] == "Tácito" and f1["F05"][6] == "sin comprobar"
        filas = list(csv.reader((t / "final" / "extraccion_final.csv").open(encoding="utf-8")))
        assert len(filas) == 1 + 43 * 4 and [r[1] for r in filas[1:44]] == ec.ORDEN_FINAL
        mat = list(csv.DictReader((t / "final" / "matriz_conceptual.csv").open(encoding="utf-8")))
        assert [m["grupo_sintesis"] for m in mat] == ["2022–2026", "2016–2021", "2022–2026", "2022–2026"]
        # Calidad: totales 11, 9, 9, 11 → k = ⌈4/3⌉ = 2, umbral 9, tercio = R0002 y R0003 (2 de 4: no supera la mitad).
        cal = {r["id"]: r for r in csv.DictReader((t / "final" / "calidad.csv").open(encoding="utf-8"))}
        assert [cal[i]["total"] for i in sorted(cal)] == ["11", "9", "9", "11"]
        assert [cal[i]["tercio_inferior"] for i in sorted(cal)] == ["no", "sí", "sí", "no"]
        assert cal["R0002"]["filtro_Q01_Q03"] == "1" and cal["R0002"]["tercio_inferior_sin_empates"] == ""
        rob = {r["columna"]: r for r in csv.DictReader((t / "final" / "robustez_brecha.csv").open(encoding="utf-8"))}
        assert rob["M11"]["n_E"] == "0" and rob["M11"]["conclusion"] == "brecha robusta"
        assert rob["M07"]["n_E"] == "3" and rob["M07"]["n_limite_no_E"] == "1"
        assert rob["M03"]["n_E"] == "3" and rob["M03"]["n_desacuerdo_no_E"] == "1"
        res = list(csv.reader((t / "final" / "adjudicaciones_resumen.csv").open(encoding="utf-8")))
        assert res[-1] == ["total", "1", "1", "1", str(list(rot.values()).count("A")),
                           str(list(rot.values()).count("B")), "1", "3"]
        # Capa de correcciones de coherencia (RS-F7-01): aplica F07 de R0004 y F08 de R0003 (rehace M01); una fila de
        # un estudio fuera de la ejecución se avisa; matriz (salvo M01 por F08), calidad, robustez y adjudicaciones no
        # cambian con F07.
        def capa(nombre, filas):
            ec.escribir_csv(t / nombre, CAB_CORR, [[*x, "V", "m", "R2", "orquestador", "2026-12-04", "RS-X"]
                                                   for x in filas])
            return t / nombre
        f07 = ["R0004", "F07", "Micro", "Varias: Micro ; Pequeña", "p. 2, tabla 1", "Paráfrasis: tabla 1"]
        ruta_c = capa("corr.csv", [f07, ["R0099", "F07", "Micro", "Pequeña", "p. 1", "Paráfrasis: x"]])
        fc = ejecutar(t, None, "trabajo", None, t / "final_corr", False, False, ruta_c)
        assert fc["R0004"]["filas"]["F07"] == ["Varias: Micro ; Pequeña", "p. 2, tabla 1", "Paráfrasis: tabla 1",
                                               "corrección de coherencia (orquestador)", "no", "", "sin comprobar"]
        for n in ("matriz_conceptual.csv", "calidad.csv", "robustez_brecha.csv", "adjudicaciones_resumen.csv"):
            assert (t / "final_corr" / n).read_bytes() == (t / "final" / n).read_bytes(), n
        a_ = (t / "final" / "extraccion_final.csv").read_text(encoding="utf-8").splitlines()
        b_ = (t / "final_corr" / "extraccion_final.csv").read_text(encoding="utf-8").splitlines()
        assert [i for i, (x, y) in enumerate(zip(a_, b_)) if x != y] == [1 + 3 * 43 + ec.ORDEN_FINAL.index("F07")]
        inf_c = (t / "final_corr" / "informe_final.md").read_text(encoding="utf-8")
        assert "## Correcciones de coherencia" in inf_c and "- Aplicadas: 1 · no aplicadas (estudio fuera de esta "             "ejecución): 1 (R0099 F07)" in inf_c and "| R0004 | F07 | Micro | Varias: Micro ; Pequeña |" in inf_c
        assert "- corrección de coherencia (orquestador): 1" in inf_c
        f08 = ["R0003", "F08", "Tácito", "Explícito", "p. 5", 'Paráfrasis: x; "explicit"']
        fc8 = ejecutar(t, ["R0003"], "trabajo", None, t / "final_corr8", False, False, capa("c8.csv", [f08]))["R0003"]
        assert fc8["filas"]["M01"][:2] == ["Explícito", "p. 5"] and fc8["filas"]["F08"][3].startswith("corrección")
        # valor_anterior que no coincide con el valor final → aborta sin escribir.
        try:
            ejecutar(t, None, "trabajo", None, t / "final_mal", False, False,
                     capa("mal.csv", [["R0004", "F07", "Pequeña", "Mediana", "p. 1", "Paráfrasis: x"]]))
            raise AssertionError("debía abortar: valor_anterior no coincide")
        except SystemExit as e:
            assert "no casa con los valores finales" in str(e) and not (t / "final_mal").exists()
        try:  # capa mal formada (campo M01) → aborta
            ejecutar(t, None, "trabajo", None, t / "final_mal", False, False,
                     capa("mal2.csv", [["R0004", "M01", "Tácito", "Explícito", "p. 1", "x"]]))
            raise AssertionError("debía abortar: campo M01")
        except SystemExit as e:
            assert "mal formada" in str(e)
        # Sin capa (ruta inexistente o None) → igual que antes, byte a byte.
        ejecutar(t, None, "trabajo", None, t / "final_sin", False, False, t / "no_existe.csv")
        for n in NOMBRES_SALIDA:
            assert (t / "final_sin" / n).read_bytes() == (t / "final" / n).read_bytes(), n
        assert "- Sin capa de correcciones: 0 aplicadas." in (t / "final" / "informe_final.md").read_text(encoding="utf-8")
        # Con citas: en R0002, la cita de R2 en M02 no se halla y la de R3 sí → evidencia de R3; en M04 ninguna.
        cab_c = ["fuente", "id", "campo", "n_cita", "cita", "paginas_indicadas", "estado", "paginas_halladas", "nota",
                 "sha256_fuente"]
        filas_c = []
        for fu, campos in (("R2", ec.ORDEN_R2), ("R3_ciego", ec.CAMPOS_M + ec.CAMPOS_Q), ("R3_verificacion", ec.CAMPOS_F)):
            sha = ec.sha256_lf(ec.ruta(t, fu, "R0002").read_bytes())
            for c in campos:
                mal = (fu == "R2" and c in ("M02", "M04")) or (fu == "R3_ciego" and c == "M04")
                filas_c.append([fu, "R0002", c, 1, "q", "p. 1", "no hallada" if mal else "hallada", "", "", sha])
        ec.escribir_csv(t / "extraccion" / "citas" / "R0002_citas.csv", cab_c, filas_c)
        # RS-PI-04: una cita de R2 en F03 tratada como comentario («no aplica» con la nota) se cuenta aparte.
        filas_c.append(["R2", "R0002", "F03", 2, "tácito", "p. 1", "no aplica", "", NOTA_TERMINO,
                        ec.sha256_lf(ec.ruta(t, "R2", "R0002").read_bytes())])
        ec.escribir_csv(t / "extraccion" / "citas" / "R0002_citas.csv", cab_c, filas_c)
        d2 = ejecutar(t, ["R0002"], "trabajo", None, t / "final_citas", True, False)["R0002"]
        f2 = d2["filas"]
        assert f2["M02"][1:4] == ["p. 2", '"Synthetic quote one"', "R2 = R3 (evidencia de R3)"] and f2["M02"][6] == ""
        assert f2["M04"][6] == "cita no hallada" and f2["F01"][6] == "" and f2["F03"][6] == ""
        # RS-PI-05: destino de cada cita no hallada (M02 de R2 → no pasa, usa R3; M04 de R2 y de R3 → R2 pasa con marca).
        dest = {(x[1], x[2]): x[3] for x in d2["destinos_no_halladas"]}
        assert set(dest) == {("M02", "R2"), ("M04", "R2"), ("M04", "R3_ciego")}
        assert dest[("M02", "R2")] == "no pasa: la fila final usa la evidencia de R3_ciego (origen «R2 = R3 (evidencia de R3)»)"
        assert dest[("M04", "R2")].startswith("pasa a los datos finales") and dest[("M04", "R3_ciego")].startswith("no pasa")
        assert d2["terminos_comentario"] == Counter({"R2": 1})
        inf = (t / "final_citas" / "informe_final.md").read_text(encoding="utf-8")
        assert "Por destino (cada fila de las comprobaciones con alguna cita no hallada): no pasa a los datos finales 2, " \
               "pasa a los datos finales 1" in inf
        assert "| R0002 | M02 | R2 | no pasa: la fila final usa la evidencia de R3_ciego" in inf
        assert "tratados como comentario y no como cita (RS-PI-04; «no aplica» en las comprobaciones): R2 1" in inf
        assert "## Comparador de Q06" in inf and "Q06 = 1 sin «Comparador: …» al principio ni detrás de «Límite: »: R0002" in inf
        try:  # citas de otra versión de R2 → aborta
            ec.ruta(t, "R2", "R0002").write_text(ec.sintetico_R2("R0002", q={"Q01": "0", "Q02": "0"}, f={"F02": "2018"}),
                                                 encoding="utf-8")
            ejecutar(t, ["R0002"], "trabajo", None, t / "final_citas2", True, False)
            raise AssertionError("debía abortar por citas de otra versión")
        except SystemExit:
            pass
        # Se niega a sobrescribir.
        try:
            ejecutar(t, None, "trabajo", None, t / "final", False, False)
            raise AssertionError("debía negarse a sobrescribir")
        except SystemExit:
            pass
    # Robustez: una columna sin E pero con un desacuerdo deja de ser robusta; tercio con variante sin empates.
    fake = {f"R{i:04d}": {"filas": {c: ["N", "", "", ""] for c in ec.CAMPOS_M}, "desacuerdo_M": set()} for i in range(1, 4)}
    fake["R0002"]["desacuerdo_M"] = {"M02"}
    fake["R0003"]["filas"]["M03"] = ["D", "", "Límite: x", ""]
    fake["R0001"]["filas"]["M05"] = ["N", "", "Comparador: modelo o sistema base. Límite: x", ""]  # RS-PI-06
    r = {x[0]: x for x in robustez(fake)}
    assert r["M02"][7].startswith("brecha no robusta") and r["M03"][5] == 1 and r["M04"][7] == "brecha robusta"
    assert r["M05"][3] == 1 and r["M05"][7].startswith("brecha no robusta")
    # RS-PI-06: «Comparador:» al principio o detrás de «Límite: », y «Límite:» detrás de «Comparador: <tipo>».
    pr = ec.prefijos
    assert pr("Comparador: modelo o sistema base. \"x\"") == {"limite": False, "comparador": "modelo o sistema base",
                                                             "resto": '"x"'}
    assert pr("Límite: Comparador: modelo o sistema base. Paráfrasis: y") == {
        "limite": True, "comparador": "modelo o sistema base", "resto": "Paráfrasis: y"}
    assert pr("Comparador: práctica manual o humana; Límite: \"z\"") == {
        "limite": True, "comparador": "práctica manual o humana", "resto": '"z"'}
    assert pr("Comparador: Modelo o sistema base") ["comparador"] == "modelo o sistema base"
    assert pr("Comparador: grupo de expertos; \"z\"")["comparador"] == "otro: grupo de expertos"
    assert pr("Límite: \"a\"") == {"limite": True, "comparador": None, "resto": '"a"'}
    assert pr("Ausencia: no hay comparador") == {"limite": False, "comparador": None, "resto": "Ausencia: no hay comparador"}
    assert pr("texto con Comparador: modelo o sistema base")["comparador"] is None  # solo como prefijo
    assert not ec.es_limite("Paráfrasis: Límite: x") and ec.comparador("Límite: Comparador: modelo o sistema base")
    q = {f"R{i:04d}": {"filas": {c: [("1" if (j < 11 - t_) else "0")] for j, c in enumerate(ec.CAMPOS_Q)}}
         for i, t_ in zip(range(1, 21), [5] * 12 + [1] * 8)}
    cal, info = calidad(q)
    assert info["k"] == 7 and info["umbral"] == 6 and info["n_tercio"] == 12 and info["variante_sin_empates"]
    assert info["n_sin_empates"] == 0
    print("Prueba superada: valor final por cada vía (R2, página de R3, complemento, A/B según la clave, tercero), "
          "M01, 43 filas en orden, grupos de síntesis, calidad y tercio inferior (con y sin variante), robustez de "
          "la brecha, resumen de adjudicaciones, citas no halladas por destino (RS-PI-05) y términos tratados como "
          "comentario (RS-PI-04), prefijos «Comparador:» y «Límite:» en los dos órdenes (RS-PI-06), capa de "
          "correcciones de coherencia (aplica, rehace M01, avisa del estudio ausente, aborta si valor_anterior no "
          "coincide o la capa está mal formada, sin capa igual que antes) y negativa a sobrescribir.")


if __name__ == "__main__":
    main()
