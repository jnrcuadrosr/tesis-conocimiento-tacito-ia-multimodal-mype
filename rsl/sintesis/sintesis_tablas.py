"""Cuadros de la síntesis de la revisión sistemática (Lab 6, fase 8, pasos 1-2).

Uso (desde la raíz del proyecto):
    .venv/Scripts/python.exe -I -X utf8 03_LITERATURA/05_RSL_PRISMA/sintesis/sintesis_tablas.py

Lee solo datos ya versionados (no los modifica):
- extraccion/final/extraccion_final.csv, matriz_conceptual.csv, calidad.csv, robustez_brecha.csv,
  adjudicaciones_resumen.csv;
- extraccion/acuerdo/acuerdo_ciego_R2_R3.csv, acuerdo_sensibilidad_sin_piloto.csv, correcciones_R3_F.csv;
- exportaciones/RSL_unicos_20261101_metadatos.csv (autores de cada registro, para la etiqueta «autor y año», y
  año de los registros identificados). [Repositorio público: sustituye a RSL_unicos_20261101.ris y
  RSL_unicos_20261101_revisado.csv, que llevan resúmenes de terceros y no se publican; mismos valores.]
- texto_completo/manifiesto_TC.csv (registros buscados en texto completo y su estado).

Escribe, en la carpeta de este script:
- sintesis_tablas.md: cuadros del mapeo, matriz conceptual (con la fila de la tesis), robustez de la brecha,
  calidad, sensibilidad, conjunciones de condiciones y fiabilidad;
- sintesis_tablas.csv: los mismos valores en formato largo (cuadro, fila, columna, valor).

Comprobaciones internas (el script aborta si fallan):
- la matriz recalculada desde extraccion_final.csv coincide con matriz_conceptual.csv;
- la robustez recalculada (precisión 7b y modificación 14) coincide con robustez_brecha.csv;
- el tercio inferior recalculado (precisión 7d) coincide con calidad.csv.

Solo biblioteca estándar. La fila de la tesis no sale de los CSV: resume lo que la tesis se propone evaluar
(Cap. I, objetivos e hipótesis) y no contiene resultados.
"""
import csv
import math
import re
import statistics
import sys
from collections import Counter, OrderedDict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RSL = AQUI.parent
FINAL = RSL / "extraccion" / "final"
ACUERDO = RSL / "extraccion" / "acuerdo"

CAMPOS_M = [f"M{i:02d}" for i in range(2, 13)]
NOMBRES_M = OrderedDict([
    ("M01", "Tipo de conocimiento"), ("M02", "Voz"), ("M03", "Imagen o video"), ("M04", "IA generativa"),
    ("M05", "Validación por el experto"), ("M06", "Ruido industrial"), ("M07", "Idioma distinto del inglés"),
    ("M08", "Micro o pequeña empresa"), ("M09", "Conectividad limitada"), ("M10", "Costo medido"),
    ("M11", "Transferencia medida"), ("M12", "Evaluación en campo"),
])
CAMPOS_Q = [f"Q{i:02d}" for i in range(1, 12)]
GRUPOS_Q = {"Q01": "Filtro", "Q02": "Filtro", "Q03": "Filtro", "Q04": "Rigor", "Q05": "Rigor", "Q06": "Rigor",
            "Q07": "Rigor", "Q08": "Rigor", "Q09": "Credibilidad", "Q10": "Credibilidad", "Q11": "Relevancia"}

# Duplicado confirmado por R1 (corrección de datos del protocolo, sección 9): no es un registro único.
DUPLICADO_CONFIRMADO = {"R0456"}

# Etiqueta «autor y año»: apellido(s) del registro (RIS). Excepciones, documentadas:
ETIQUETA_APELLIDO = {
    # El RIS trae el nombre completo sin coma («Arvind Badrinarayanan»).
    "R0458": "Badrinarayanan",
    # El registro dice «Uulu, C.U.»; el PDF (F01), «Ulan uulu, C.». Se usa la forma del PDF [VERIFICAR].
    "R0220": "Ulan uulu",
    # APA 7 (8.20): la tesis cita también a C. Liu et al. (2025); se antepone la inicial para distinguirlos.
    "R0105": "Y. Liu",
}

# Fila de la tesis (no es extracción; formulario v2, §3, «La última fila…»). Lo que la tesis se PROPONE evaluar
# según el Cap. I (objetivos OE1a-OE3 e hipótesis HE1a-HE3, desde la tesis v0.12, D32); «núcleo» = condiciones de taller
# controladas; «campo» = sujeto al consentimiento del experto; la transferencia al personal nuevo es trabajo futuro.
FILA_TESIS = OrderedDict([
    ("M01", "Procedimental (núcleo) ; Tácito y procedimental (campo)"),
    ("M02", "Prevista: núcleo y campo"),          # OE1a, OE1b (voz del investigador y del experto)
    ("M03", "Prevista: núcleo y campo"),          # HE1a (iii): aporte de las imágenes; fichas de imagen y video
    ("M04", "Prevista: núcleo y campo"),          # modelos generativos multimodales (E1-E2)
    ("M05", "Prevista: campo"),                   # HE1b: el experto valida las fichas; errores sembrados
    ("M06", "Prevista: núcleo (ruido del taller mezclado) y campo"),          # núcleo: ruido del taller grabado y mezclado (SNR); campo: rutina del taller
    ("M07", "Prevista: núcleo y campo"),          # español; español andino solo en el campo
    ("M08", "Prevista: campo"),                   # microempresa metalmecánica del caso
    ("M09", "Prevista: núcleo (cortes simulados; verificación) y campo"),  # OE4: cortes de conexión simulados; operación sin conexión en el campo
    ("M10", "Prevista: campo"),                   # HE2: costo por ficha frente a la documentación manual
    ("M11", "No (trabajo futuro)"),               # transferencia al personal nuevo (antigua HE3): trabajo futuro desde la v0.12 (D32)
    ("M12", "Prevista: campo"),                   # ocho semanas en la rutina del taller
])

RX_LIMITE = re.compile(r"^Límite:\s*")
RX_COMPARADOR = re.compile(r"^Comparador:\s*(práctica manual o humana|modelo o sistema base)\s*[.;,:]?\s*")


def abortar(msg):
    sys.exit(f"ERROR: {msg}")


def leer_csv(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def es_limite(evidencia):
    """«Límite:» al principio o justo detrás de «Comparador: <tipo>» (misma regla que extraccion_comun.prefijos)."""
    resto = (evidencia or "").strip()
    if RX_LIMITE.match(resto):
        return True
    m = RX_COMPARADOR.match(resto)
    return bool(m and RX_LIMITE.match(resto[m.end():]))


def items(v):
    """Lista separada por « ; », sin partir dentro de paréntesis."""
    out, actual, nivel = [], "", 0
    for ch in v or "":
        if ch == ";" and nivel == 0:
            out.append(actual)
            actual = ""
            continue
        nivel += (ch == "(") - (ch == ")" and nivel > 0)
        actual += ch
    out.append(actual)
    return [x.strip() for x in out if x.strip()]


def num(x, d=3):
    return f"{x:.{d}f}".replace(".", ",")


def pct(a, b, d=1):
    return num(100 * a / b, d) + " %"


def autores_ris(ruta, ids):
    txt = ruta.read_text(encoding="utf-8-sig")
    out = {}
    for rec in re.split(r"\n(?=TY  - )", txt):
        m = re.search(r"N1  - (R\d{4})", rec)
        if m and m.group(1) in ids:
            out[m.group(1)] = [l[6:].strip() for l in rec.splitlines() if l.startswith("AU  - ")]
    return out


def autores_csv(ruta, ids):
    """Repositorio público: los autores salen del CSV de metadatos (mismo orden que en el RIS)."""
    return {r["id"]: [a.strip() for a in r["autores"].split(";") if a.strip()]
            for r in leer_csv(ruta) if r["id"] in ids}


def etiqueta(id_, autores, anio):
    if not autores:
        abortar(f"{id_}: sin autores en el RIS")
    ap = [a.split(",")[0].strip() for a in autores]
    primero = ETIQUETA_APELLIDO.get(id_, ap[0])
    if len(autores) == 1:
        base = primero
    elif len(autores) == 2:
        base = f"{primero} y {ap[1]}"
    else:
        base = f"{primero} et al."
    return f"{base} ({anio})"


def main():
    filas = leer_csv(FINAL / "extraccion_final.csv")
    est = OrderedDict()
    for r in filas:
        est.setdefault(r["id"], {})[r["campo"]] = r
    ids = list(est)
    if len(ids) != 20 or any(len(v) != 43 for v in est.values()):
        abortar(f"se esperaban 20 estudios con 43 filas: {len(ids)}")
    val = {i: {c: est[i][c]["valor"] for c in est[i]} for i in ids}

    aut = autores_csv(RSL / "exportaciones" / "RSL_unicos_20261101_metadatos.csv", set(ids))
    etq = {i: etiqueta(i, aut.get(i), val[i]["F02"]) for i in ids}
    grupo = {i: "2022–2026" if int(val[i]["F02"]) >= 2022 else "2016–2021" for i in ids}

    largo = []  # (cuadro, fila, columna, valor)
    md = ["# Cuadros de la síntesis de la revisión sistemática (Lab 6, fase 8)", "",
          "Generado por `sintesis_tablas.py` desde los datos finales de la extracción (modificación 14). "
          "No editar a mano: se regenera. Las etiquetas «autor (año)» usan los autores del registro (RIS) y el año "
          "de F02, que es el año de publicación: coincide con el del registro en 19 estudios; en R0180 el registro "
          "daba 2026 y se corrigió a 2025 (`final/correcciones_coherencia.csv`, auditoría G2-cap02).", ""]

    def cuadro(nombre, titulo, cab, filas_c, nota=None):
        md.extend([f"## {titulo}", "", "| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)])
        for f in filas_c:
            md.append("| " + " | ".join(str(x) for x in f) + " |")
            for c, v in zip(cab[1:], f[1:]):
                largo.append((nombre, f[0], c, v))
        if nota:
            md.extend(["", nota])
        md.append("")

    # ---------- Comprobaciones contra los CSV finales ----------
    matriz_csv = {r["id"]: r for r in leer_csv(FINAL / "matriz_conceptual.csv")}
    for i in ids:
        for c in ["M01"] + CAMPOS_M:
            if matriz_csv[i][c] != val[i][c]:
                abortar(f"matriz distinta en {i} {c}")
        if matriz_csv[i]["grupo_sintesis"] != grupo[i]:
            abortar(f"grupo distinto en {i}")

    lim = {i: {c: es_limite(est[i][c]["evidencia"]) for c in CAMPOS_M} for i in ids}
    des = {i: {c: est[i][c]["desacuerdo"] == "sí" for c in CAMPOS_M} for i in ids}

    def robustez(sub):
        out = OrderedDict()
        for c in CAMPOS_M:
            n_e = sum(val[i][c] == "E" for i in sub)
            n_lim = sum(val[i][c] != "E" and lim[i][c] for i in sub)
            n_des = sum(val[i][c] != "E" and des[i][c] for i in sub)
            n_mod = sum(val[i][c] != "E" and (lim[i][c] or des[i][c]) for i in sub)
            e7b, e14 = n_e + n_lim, n_e + n_mod
            concl = ("no es brecha" if n_e else "brecha robusta" if e14 == 0
                     else "brecha no robusta: informar las dos lecturas")
            out[c] = [n_e, n_lim, n_des, e7b, e14, concl]
        return out

    rob = robustez(ids)
    for r in leer_csv(FINAL / "robustez_brecha.csv"):
        mio = [str(x) for x in rob[r["columna"]]]
        suyo = [r["n_E"], r["n_limite_no_E"], r["n_desacuerdo_no_E"], r["n_E_lectura_7b"], r["n_E_lectura_mod14"],
                r["conclusion"]]
        if mio != suyo:
            abortar(f"robustez distinta en {r['columna']}: {mio} frente a {suyo}")

    cal = {r["id"]: r for r in leer_csv(FINAL / "calidad.csv")}
    total = {i: sum(int(val[i][q]) for q in CAMPOS_Q) for i in ids}
    n = len(ids)
    k = math.ceil(n / 3)
    umbral = sorted(total.values())[k - 1]
    tercio = [i for i in ids if total[i] <= umbral]
    for i in ids:
        if int(cal[i]["total"]) != total[i] or (cal[i]["tercio_inferior"] == "sí") != (i in tercio):
            abortar(f"calidad distinta en {i}")
    variante = len(tercio) > n / 2

    # ---------- 1. Contexto: años a lo largo del flujo ----------
    reg = [r for r in leer_csv(RSL / "exportaciones" / "RSL_unicos_20261101_metadatos.csv")
           if r["id"] not in DUPLICADO_CONFIRMADO]
    man = leer_csv(RSL / "texto_completo" / "manifiesto_TC.csv")
    g = lambda y: "2022–2026" if int(y) >= 2022 else "2016–2021"  # noqa: E731
    etapas = [("Registros únicos cribados por título y resumen", Counter(g(r["anio"]) for r in reg)),
              ("Buscados en texto completo", Counter(g(r["anio"]) for r in man)),
              ("Texto completo obtenido y evaluado", Counter(g(r["anio"]) for r in man if r["estado"] == "obtenido")),
              ("No recuperados (modificación 11)", Counter(g(r["anio"]) for r in man if r["estado"] != "obtenido")),
              ("Incluidos", Counter(grupo.values()))]
    cuadro("flujo_por_grupo", "Cuadro A. Grupos de la síntesis a lo largo del flujo (modificación 4)",
           ["Etapa", "2016–2021", "2022–2026", "Total"],
           [[e, c["2016–2021"], c["2022–2026"], sum(c.values())] for e, c in etapas],
           "Fuentes: `exportaciones/RSL_unicos_20261101_revisado.csv` (sin R0456, duplicado confirmado) y "
           "`texto_completo/manifiesto_TC.csv` (estado «obtenido» o no). El año es el del registro; incluye los "
           "registros con fecha de 2027 (IC3, modificación 5) en 2022–2026.")

    # ---------- 2. Mapeo descriptivo ----------
    def frec(nombre, titulo, cont, orden=None, nota=None, multi=False):
        claves = orden or [k_ for k_, _ in sorted(cont.items(), key=lambda kv: (-kv[1], kv[0]))]
        filas_f = [[c, cont[c], pct(cont[c], n)] for c in claves if cont[c]]
        if not multi:
            filas_f.append(["Total", sum(cont[c] for c in claves), "100,0 %"])
        cuadro(nombre, titulo, ["Categoría", "Estudios", "%"], filas_f, nota)

    anios = Counter(val[i]["F02"] for i in ids)
    cuadro("mapeo_anio", "Cuadro B1. Estudios incluidos por año (F02) y grupo",
           ["Año", "Grupo", "Estudios", "%"],
           [[a, g(a), anios[a], pct(anios[a], n)] for a in sorted(anios)] + [["Total", "—", n, "100,0 %"]],
           "F02 = año de publicación. R0180 (Kaur et al.) pasa de 2026 (registro de Scopus) a 2025 (PDF y Crossref) "
           "por la corrección G2-cap02 de `final/correcciones_coherencia.csv`; no cambia su grupo.")
    frec("mapeo_tipo", "Cuadro B2. Tipo de publicación (F04)", Counter(val[i]["F04"] for i in ids),
         ["Artículo", "Ponencia", "Tesis de maestría", "Tesis de doctorado"])
    pais = Counter(("No informado" if val[i]["F03"].split(";")[0].strip() == "NI" else val[i]["F03"].split(";")[0].strip())
                   for i in ids)
    frec("mapeo_pais", "Cuadro B3. País de la afiliación del primer autor (F03)", pais,
         nota="F03 sigue la definición del formulario v2 (afiliación del primer autor); un estudio añade «caso: "
              "Australia» (R0217), que no cambia su país.")
    diseno = Counter("Otro" if val[i]["F05"].startswith("Otro") else val[i]["F05"] for i in ids)
    frec("mapeo_diseno", "Cuadro B4. Diseño del estudio (F05)", diseno,
         nota="«Otro»: " + "; ".join(f"{i}: {val[i]['F05'][6:]}" for i in ids if val[i]["F05"].startswith("Otro")))
    conoc = Counter()
    for i in ids:
        for x in items(val[i]["M01"]):
            conoc["Otro" if x.startswith("Otro") else x] += 1
    md.append("*Cuadro B5 y siguientes: un estudio puede tener varias categorías; el % es sobre 20 estudios y no suma 100.*")
    md.append("")
    frec("mapeo_conocimiento", "Cuadro B5. Tipo de conocimiento (M01 = F08)", conoc,
         ["Tácito", "Procedimental", "Experto o de dominio", "Otro"], multi=True)
    moda = Counter()
    for i in ids:
        for x in items(val[i]["F09"]):
            moda["Otro (sensores, gestos, trazas u otros)" if x.startswith("Otro") else x] += 1
    frec("mapeo_modalidades", "Cuadro B6. Modalidades de entrada (F09)", moda,
         ["Voz", "Texto", "Imagen", "Video", "Otro (sensores, gestos, trazas u otros)"], multi=True)
    tec = Counter()
    for i in ids:
        v = val[i]["F10"]
        tec["Reconocimiento de voz"] += "Reconocimiento de voz" in v
        tec["Modelo de lenguaje"] += "Modelo de lenguaje" in v
        tec["Modelo de visión y lenguaje"] += "Modelo de visión y lenguaje" in v
        tec["Algún modelo marcado «generativo»"] += "generativo" in v
    frec("mapeo_tecnicas", "Cuadro B7. Técnicas de IA (F10)", tec,
         ["Reconocimiento de voz", "Modelo de lenguaje", "Modelo de visión y lenguaje",
          "Algún modelo marcado «generativo»"], multi=True)
    frec("mapeo_entorno", "Cuadro B8. Entorno de evaluación (F15)", Counter(val[i]["F15"] for i in ids),
         ["Artificial", "Naturalista", "Ambos", "Sin evaluación"])
    tam = Counter(("Varias (14 empresas descritas solo por número de empleados)" if val[i]["F07"].startswith("Varias")
                   else "No informado" if val[i]["F07"] == "NI" else val[i]["F07"]) for i in ids)
    frec("mapeo_tamano", "Cuadro B9. Tamaño de empresa (F07)", tam,
         nota="«Varias» es R0457 tras la corrección de coherencia RS-F7-01 (`final/correcciones_coherencia.csv`).")
    c12, c14 = Counter(val[i]["F12"] for i in ids), Counter(val[i]["F14"] for i in ids)
    cuadro("mapeo_otros", "Cuadro B10. Otros campos descriptivos", ["Campo", "Valores (estudios)"],
           [["F12 Funcionamiento sin conexión", f"Sí {c12['Sí']} · No {c12['No']} · NI {c12['NI']}"],
            ["F14 Ruido", f"Evaluado {c14['Evaluado']} · Considerado {c14['Considerado']} · No {c14['No']}"],
            ["F18 Costo o esfuerzo de documentar medido",
             f"Sí {sum(val[i]['F18'].startswith('Sí') for i in ids)} · No {sum(val[i]['F18'] == 'No' for i in ids)}"],
            ["F19 Transferencia medida",
             f"Sí {sum(val[i]['F19'].startswith('Sí') for i in ids)} · No {sum(val[i]['F19'] == 'No' for i in ids)}"]])

    # ---------- 3. Matriz conceptual ----------
    cab = ["Estudio [ID]"] + [f"{c} {NOMBRES_M[c]}" for c in NOMBRES_M]
    filas_m = []
    for i in sorted(ids, key=lambda x: (int(val[x]["F02"]), etq[x].casefold())):
        f = [f"{etq[i]} [{i}]", val[i]["M01"]]
        for c in CAMPOS_M:
            s = val[i][c] + ("†" if lim[i][c] else "") + ("‡" if des[i][c] else "")
            f.append(s)
        filas_m.append(f)
    for v in ("E", "D", "N"):
        filas_m.append([f"Total {v} (n = 20)", "—"] + [sum(val[i][c] == v for i in ids) for c in CAMPOS_M])
    filas_m.append(["Esta tesis (lo que se propone evaluar; sin resultados)"] + list(FILA_TESIS.values()))
    md.append("## Cuadro C. Matriz conceptual (Webster y Watson, 2002). Grupo 2022–2026 (20 estudios); "
              "grupo 2016–2021: 0 estudios")
    md.append("")
    md.append("E = evaluada empíricamente; D = declarada o de diseño; N = ausente (precisión 7a). † = la evidencia "
              "final empieza con «Límite:» (caso dudoso); ‡ = R2 y R3 discreparon a ciegas y la fila se adjudicó. "
              "La última fila no es extracción: resume lo que la tesis se propone evaluar (Cap. I); «núcleo» = "
              "condiciones de taller controladas, «campo» = sujeto al consentimiento del experto, «extensión» = "
              "sujeta a sus condiciones antes del 31/10/2027. "
              "En la última fila, cada celda dice en qué nivel de alcance (núcleo, campo o extensión) prevé la tesis obtener datos en esa condición, con los mismos criterios de la extracción; las celdas de campo dependen del consentimiento del experto, y las de extensión, de que sus condiciones se cumplan antes del 31 de octubre de 2027.")
    md.append("")
    md.extend(["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)])
    for f in filas_m:
        md.append("| " + " | ".join(str(x) for x in f) + " |")
        for c, v in zip(cab[1:], f[1:]):
            largo.append(("matriz", f[0], c, v))
    md.append("")

    # ---------- 4. Robustez de la brecha y sensibilidad ----------
    sin_tercio = [i for i in ids if i not in tercio]
    tesis = [i for i in ids if val[i]["F04"].startswith("Tesis")]
    sin_tesis = [i for i in ids if i not in tesis]
    # Análisis no registrado (04/12/2026): Zenodo retiró el 24/11/2026 el depósito cuyo DOI daba el registro de
    # R0458, con el motivo «fraud» y la nota «User was blocked»; la revista mantiene el artículo, sin retractación.
    sin_r0458 = [i for i in ids if i != "R0458"]
    escenarios = [("Principal (n = 20)", ids), (f"Sin el tercio inferior (n = {len(sin_tercio)})", sin_tercio),
                  (f"Sin tesis sin revisión por pares (n = {len(sin_tesis)}; {len(tesis)} tesis)", sin_tesis),
                  (f"Sin R0458, depósito de Zenodo retirado; no registrado (n = {len(sin_r0458)})", sin_r0458)]
    for nombre, sub in escenarios:
        r_ = robustez(sub)
        cuadro("robustez · " + nombre, f"Cuadro D. Robustez de la brecha · {nombre}",
               ["Columna", "n E", "Límite (no E)", "Desacuerdo (no E)", "E lectura 7b", "E lectura mod. 14",
                "Conclusión"],
               [[f"{c} {NOMBRES_M[c]}", *r_[c]] for c in CAMPOS_M])
    md.append(f"Tercio inferior (precisión 7d): k = ⌈{n}/3⌉ = {k}; puntuación del {k}.º = {umbral}; estudios = "
              f"{len(tercio)} ({', '.join(sorted(tercio, key=lambda x: (total[x], x)))}); variante sin empatados: "
              f"{'sí' if variante else 'no aplica (no supera la mitad)'}. Tesis entre los incluidos: {len(tesis)}.")
    md.append("")

    # ---------- 5. Conjunciones de condiciones del caso ----------
    def es_e(i, c, lectura):
        if lectura == "principal":
            return val[i][c] == "E"
        return val[i][c] == "E" or lim[i][c] or des[i][c]

    conj = [("Voz y imagen o video (M02 y M03)", ["M02", "M03"], "todas"),
            ("Ruido, micro o pequeña empresa o conectividad (alguna de M06, M08, M09)", ["M06", "M08", "M09"], "alguna"),
            ("Voz en ruido industrial (M02 y M06)", ["M02", "M06"], "todas"),
            ("Voz en un idioma distinto del inglés (M02 y M07)", ["M02", "M07"], "todas"),
            ("Validación del experto en campo (M05 y M12)", ["M05", "M12"], "todas"),
            ("Costo medido en campo (M10 y M12)", ["M10", "M12"], "todas")]
    filas_c = []
    for nombre, cols, modo in conj:
        f = [nombre]
        for lectura in ("principal", "amplia"):
            ok = [i for i in ids if (all if modo == "todas" else any)(es_e(i, c, lectura) for c in cols)]
            f.append(f"{len(ok)} ({', '.join(ok)})" if ok else "0")
        filas_c.append(f)
    caso = ["M02", "M03", "M04", "M05", "M06", "M07", "M08", "M09", "M10", "M11", "M12"]
    for lectura in ("principal", "amplia"):
        mx = max(sum(es_e(i, c, lectura) for c in caso) for i in ids)
        quien = [i for i in ids if sum(es_e(i, c, lectura) for c in caso) == mx]
        filas_c.append([f"Máximo de las 11 condiciones M02–M12 con E en un estudio · lectura {lectura}", mx,
                        ", ".join(quien)])
    cuadro("conjunciones", "Cuadro E. Conjunciones de condiciones",
           ["Conjunción", "Lectura principal (solo E)", "Lectura amplia (E + Límite + desacuerdo)"], filas_c,
           "Análisis descriptivo no registrado: sirve para situar la brecha de la tesis, que es una combinación de "
           "condiciones; no cambia la regla registrada, que se aplica columna por columna (Cuadro D).")

    # ---------- 6. Calidad ----------
    filas_q = []
    for i in sorted(ids, key=lambda x: (total[x], x)):
        filas_q.append([f"{etq[i]} [{i}]", *[val[i][q] for q in CAMPOS_Q], total[i], cal[i]["filtro_Q01_Q03"],
                        cal[i]["rigor_Q04_Q08"], cal[i]["credibilidad_Q09_Q10"], cal[i]["relevancia_Q11"],
                        "sí" if i in tercio else "no"])
    filas_q.append(["Estudios con 1 punto", *[sum(int(val[i][q]) for i in ids) for q in CAMPOS_Q], "—", "—", "—",
                    "—", "—", "—"])
    cuadro("calidad", "Cuadro F1. Calidad (Dybå y Dingsøyr, 2008; 11 criterios 0/1)",
           ["Estudio [ID]", *CAMPOS_Q, "Total", "Filtro", "Rigor", "Credibilidad", "Relevancia", "Tercio inferior"],
           filas_q)
    tot = sorted(total.values())
    dist = Counter(tot)
    cuadro("calidad_distribucion", "Cuadro F2. Distribución de la puntuación total",
           ["Puntuación", "Estudios"], [[p, dist[p]] for p in range(0, 12) if dist[p]],
           f"n = {n}; mínimo {tot[0]}; mediana {num(statistics.median(tot), 1)}; máximo {tot[-1]}; "
           f"media {num(statistics.mean(tot), 2)}. Criterio con menos estudios con 1 punto: "
           f"{min(CAMPOS_Q, key=lambda q: sum(int(val[i][q]) for i in ids))} "
           f"({min(sum(int(val[i][q]) for i in ids) for q in CAMPOS_Q)} de 20).")

    # ---------- 7. Fiabilidad (copiada de los archivos de acuerdo; no se recalcula) ----------
    filas_f = []
    rotulo = {"principal": "Principal", "sin_piloto": "Sin los 3 del piloto (no registrado)"}
    sens = {r["analisis"]: r for r in leer_csv(ACUERDO / "acuerdo_sensibilidad_sin_piloto.csv")}
    for r in leer_csv(ACUERDO / "acuerdo_ciego_R2_R3.csv"):
        if r["conjunto"] == "sin_piloto" and r["analisis"] in ("M_3_categorias", "M_binaria", "Q") and r["acuerdos"] != sens[r["analisis"]]["acuerdos"]:
            abortar("la sensibilidad sin piloto no coincide entre los dos archivos de acuerdo")
    for r in leer_csv(ACUERDO / "acuerdo_ciego_R2_R3.csv"):
        conj_ = rotulo[r["conjunto"]]
        if r["analisis"] in ("M_3_categorias", "M_binaria", "Q"):
            f_ = lambda a, b, c: f"{num(float(a))} ({num(float(b))} a {num(float(c))})"  # noqa: E731
            filas_f.append([f"{conj_} · {r['analisis']}", r["n_estudios"], f"{r['acuerdos']}/{r['n_pares']}",
                            f_(r["p0"], r["p0_IC_inf"], r["p0_IC_sup"]),
                            f_(r["kappa"], r["kappa_IC_inf"], r["kappa_IC_sup"]),
                            f_(r["PABAK"], r["PABAK_IC_inf"], r["PABAK_IC_sup"])])
    cuadro("fiabilidad", "Cuadro G1. Acuerdo ciego R2–R3 (solo descriptivo; copiado de `extraccion/acuerdo/`)",
           ["Conjunto · análisis", "Estudios", "Acuerdos/pares", "p₀ (IC 95 %)", "κ (IC 95 %)", "PABAK (IC 95 %)"],
           filas_f, "IC por bootstrap percentil remuestreando estudios (B = 2000, semilla 20261204). Mismo modelo "
                    "en R2 y R3: estimación probablemente optimista de la fiabilidad, no de la exactitud.")
    corr = [r for r in leer_csv(ACUERDO / "correcciones_R3_F.csv") if r["nivel"] == "total"]
    adj = leer_csv(FINAL / "adjudicaciones_resumen.csv")
    cuadro("adjudicaciones", "Cuadro G2. Correcciones de R3 en F y adjudicaciones",
           ["Concepto", "Valor"],
           [[f"Filas F cambiadas por R3 · {r['conjunto']} (n = {r['n']})",
             f"{r['cualquiera']} ({pct(int(r['cualquiera']), int(r['n']))}): {r['corregir_valor']} «Corregir valor», "
             f"{r['corregir_pagina_evidencia']} «Corregir página o evidencia»"] for r in corr]
           + [[f"Adjudicaciones · bloque {a['bloque']}",
               f"{a['total']}: a favor de R2 {a['a_favor_R2']}, de R3 {a['a_favor_R3']}, tercer valor "
               f"{a['tercer_valor']}; elección A {a['eleccion_A']}, B {a['eleccion_B']}"] for a in adj])

    # ---------- Salida ----------
    (AQUI / "sintesis_tablas.md").write_text("\n".join(md).rstrip() + "\n", encoding="utf-8", newline="\n")
    with open(AQUI / "sintesis_tablas.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["cuadro", "fila", "columna", "valor"])
        w.writerows(largo)
    print(f"OK: {len(ids)} estudios; comprobaciones superadas (matriz, robustez, tercio inferior); "
          f"{len(largo)} celdas en sintesis_tablas.csv")


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()
