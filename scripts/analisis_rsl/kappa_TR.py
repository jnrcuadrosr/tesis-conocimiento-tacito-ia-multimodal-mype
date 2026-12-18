"""Acuerdo del cribado por título y resumen (Lab 6, PROCEDIMIENTO_RSL.md, fase 5, puntos 1 a 4).

Plan preespecificado el 01/11/2026 (decisiones A-03 y A-04 del mantenimiento M1; ESTADO_TESIS.md).
Este script solo lo aplica; no añade análisis inferenciales nuevos.

Usos (desde la raíz del proyecto; con -X utf8 para que la consola muestre bien las tildes):
  .venv/Scripts/python.exe -I -X utf8 01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/kappa_TR.py \
      r1r2 <hoja_R1.xlsx> <R2_vigente.csv> <revisado.csv> <salida_base>
  ... kappa_TR.py retest <R2_vigente.csv> <R2_retest.csv> <revisado.csv> <lista_retest.md> <salida_base>
  ... kappa_TR.py --prueba
Escribe <salida_base>.json y <salida_base>.md (LF, UTF-8); aborta si alguno ya existe.
Requisito: la hoja de R1 pasó antes `_HARNESS/herramientas/rsl/validar_formato_R1.py` sin errores; aquí
las decisiones y los códigos se exigen literales (sin normalizar espacios).

r1r2 (R1 frente a la versión vigente de R2):
  - n = registros del CSV revisado sin `duplicado_de` (457 en el Lab 6). Exige decisión de R1 válida en
    todos (no imputa vacíos) y que todo Excluir de R1 y de R2 tenga un código válido; si no, aborta.
  - Primario: kappa de Cohen binario, Pasa (Incluir + Dudoso) frente a Excluir.
  - Secundario: kappa de Cohen en 3 categorías (Incluir, Dudoso, Excluir), sin ponderar.
  - En ambos: n, p0, kappa, IC 95 % bootstrap percentil (B = 2000 remuestras de registros con reemplazo;
    numpy.random.default_rng(20261101) (PCG64), reiniciado en cada análisis, así que el binario y el de
    3 categorías usan las mismas remuestras; percentiles 2,5 y 97,5 con la interpolación lineal por
    defecto de numpy; las remuestras con kappa indefinido se omiten y se informa cuántas fueron),
    tabla de contingencia, prevalencia (= distribución marginal de cada revisor) y
    PABAK = (k·p0 − 1)/(k − 1).
  - Binario: índice de prevalencia PI = (a − d)/n y de sesgo BI = (b − c)/n de Byrt, Bishop y Carlin
    (1993), con a = Pasa/Pasa, d = Excluir/Excluir, b = R1 Pasa y R2 Excluir, c = R1 Excluir y R2 Pasa.
  - Sensibilidad: el mismo kappa (binario y 3 categorías) sin los 3 registros cuya elegibilidad adelantó
    el registro de búsquedas (RS-03 / M1-02): R0393 y R0394 (línea 43 de registro_busquedas_20261101.md,
    de e22c35b a f959590) y R0414 (línea 104 en f959590).
  - Descriptivo: acuerdo por código entre los registros que ambos excluyen (IC4/IC3 e IC1/IC2 como una
    clase cada uno).
  - Regla de paso a texto completo (A-03, punto 2): pasa si R1 o R2 ∈ {Incluir, Dudoso}.
retest (punto 4, estabilidad de R2): exige que los IDs del retest sean exactamente la muestra
  random.Random(20261101).sample(sorted(ids_458), 50), en el orden de la lista versionada. Informa el
  binario (medida principal) y el de 3 categorías con las mismas medidas del punto 3 (descriptivo).
McHugh (2012, Tabla 3) se usa solo como etiqueta descriptiva: se clasifica el kappa redondeado a
  2 decimales (así cubre los huecos de la tabla) y «ninguno» incluye los valores negativos.
El JSON guarda el SHA-256 de cada entrada, el commit de git del script, las versiones y la fecha.
"""
import csv
import datetime
import hashlib
import json
import math
import random
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(RAIZ / "_HARNESS" / "herramientas" / "rsl"))
from hoja_cribado import abortar_si_abierta, abrir_cribado, indices_cabecera  # noqa: E402

SEMILLA, B, N_RETEST = 20261101, 2000, 50
CAT3 = ["Incluir", "Dudoso", "Excluir"]
CAT2 = ["Pasa", "Excluir"]
SENSIBILIDAD = ["R0393", "R0394", "R0414"]
CODIGOS = {"IC1", "IC2", "IC3", "IC4", "EC1", "EC2", "EC3", "EC4"}
CLASE_COD = {"IC3": "IC4/IC3", "IC4": "IC4/IC3", "IC1": "IC1/IC2", "IC2": "IC1/IC2"}


def binaria(d):
    return "Excluir" if d == "Excluir" else "Pasa"


def num(x):
    """NaN → None, para que el JSON sea estándar."""
    return None if (x is None or (isinstance(x, float) and math.isnan(x))) else float(x)


def tabla(x, y, cats):
    idx = {c: i for i, c in enumerate(cats)}
    t = np.zeros((len(cats), len(cats)), dtype=int)
    for a, b in zip(x, y):
        t[idx[a], idx[b]] += 1
    return t


def kappa_de_tabla(t):
    n = t.sum()
    p0 = np.trace(t) / n
    pe = float((t.sum(axis=1) * t.sum(axis=0)).sum()) / n**2
    return (float("nan") if pe == 1 else (p0 - pe) / (1 - pe)), float(p0), pe


def mchugh(k):
    # McHugh (2012), Biochemia Medica 22(3):276-282, Tabla 3 (solo descriptivo). Se clasifica round(k, 2).
    if k is None or (isinstance(k, float) and math.isnan(k)):
        return "indefinido"
    k = round(k, 2)
    for lim, txt in ((0.20, "ninguno"), (0.39, "mínimo"), (0.59, "débil"), (0.79, "moderado"), (0.90, "fuerte")):
        if k <= lim:
            return txt
    return "casi perfecto"


def analizar(x, y, cats, etiquetas=("R1", "R2")):
    x, y = list(x), list(y)
    n, k = len(x), len(cats)
    t = tabla(x, y, cats)
    kap, p0, pe = kappa_de_tabla(t)
    rng = np.random.default_rng(SEMILLA)
    xi = np.array([cats.index(v) for v in x])
    yi = np.array([cats.index(v) for v in y])
    boot, indef = [], 0
    for _ in range(B):
        s = rng.integers(0, n, n)
        tb = np.zeros((k, k), dtype=int)
        np.add.at(tb, (xi[s], yi[s]), 1)
        kb = kappa_de_tabla(tb)[0]
        if math.isnan(kb):
            indef += 1
        else:
            boot.append(kb)
    ic = [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))] if boot else [None, None]
    r = {
        "n": n, "categorias": cats, "filas": etiquetas[0], "columnas": etiquetas[1],
        "p0": p0, "pe": pe, "kappa": num(kap), "nivel_McHugh": mchugh(num(kap)),
        "IC95_bootstrap_percentil": ic, "B": B, "semilla": SEMILLA, "remuestras_indefinidas": indef,
        "tabla": t.tolist(),
        "prevalencia": {etiquetas[0]: dict(zip(cats, (t.sum(axis=1) / n).round(4).tolist())),
                        etiquetas[1]: dict(zip(cats, (t.sum(axis=0) / n).round(4).tolist()))},
        "PABAK": (k * p0 - 1) / (k - 1),
    }
    if k == 2:
        a, b, c, d = t[0, 0], t[0, 1], t[1, 0], t[1, 1]
        r["Byrt_indice_prevalencia"] = float((a - d) / n)
        r["Byrt_indice_sesgo"] = float((b - c) / n)
    return r


def leer_R2(ruta):
    ruta = Path(ruta)
    if not ruta.is_file():
        sys.exit(f"ABORTADO: no existe {ruta}.")
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    out, malos = {}, 0
    for r in filas:
        if r["id"] in out:
            sys.exit(f"ABORTADO: {r['id']} repetido en {ruta.name}.")
        dec, cri = r["decision"], (r.get("criterio") or "")
        if dec not in CAT3 or (dec == "Excluir" and cri not in CODIGOS) or (dec != "Excluir" and cri):
            malos += 1
        out[r["id"]] = (dec, cri)
    if malos:
        sys.exit(f"ABORTADO: {malos} filas de {ruta.name} con decisión o código no válidos.")
    return out


def leer_R1(ruta):
    from openpyxl import load_workbook
    ruta = Path(ruta)
    abortar_si_abierta(ruta)
    ws = abrir_cribado(ruta, load_workbook)
    filas = ws.iter_rows(values_only=True)
    cab = list(next(filas, None) or [])
    i_id, i_dec, i_cri = indices_cabecera(cab, ("ID", "Decisión", "Criterio"), ruta)
    out = {}
    for f in filas:
        if f is None or f[i_id] in (None, ""):
            continue
        i = str(f[i_id])
        if i in out:
            sys.exit(f"ABORTADO: un ID está repetido en la hoja de R1 (corre validar_formato_R1.py).")
        out[i] = (f[i_dec] if f[i_dec] is not None else "", f[i_cri] if f[i_cri] is not None else "")
    ws.parent.close()
    return out


def leer_revisado(ruta):
    with Path(ruta).open(encoding="utf-8-sig", newline="") as f:
        rev = list(csv.DictReader(f))
    todos = [r["id"] for r in rev]
    if len(todos) != len(set(todos)):
        sys.exit("ABORTADO: IDs repetidos en el CSV revisado.")
    ids = [r["id"] for r in rev if not (r.get("duplicado_de") or "").strip()]
    dups = [r["id"] for r in rev if (r.get("duplicado_de") or "").strip()]
    return todos, ids, dups


def acuerdo_codigos(r1, r2, ids):
    ambos = [i for i in ids if r1[i][0] == "Excluir" and r2[i][0] == "Excluir"]
    cl = lambda c: CLASE_COD.get(c, c)  # noqa: E731
    iguales = sum(cl(r1[i][1]) == cl(r2[i][1]) for i in ambos)
    pares = Counter(f"{cl(r1[i][1])}|{cl(r2[i][1])}" for i in ambos)
    return {"n_ambos_excluyen": len(ambos), "mismo_codigo": iguales,
            "proporcion": (iguales / len(ambos)) if ambos else None,
            "pares_R1|R2": dict(sorted(pares.items()))}


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def procedencia(entradas):
    try:
        commit = subprocess.run(["git", "-C", str(RAIZ), "log", "-1", "--format=%H", "--", str(Path(__file__).resolve())],
                                capture_output=True, text=True, check=True).stdout.strip() or None
        sucio = bool(subprocess.run(["git", "-C", str(RAIZ), "status", "--porcelain", "--", str(Path(__file__).resolve())],
                                    capture_output=True, text=True, check=True).stdout.strip())
    except (OSError, subprocess.CalledProcessError):
        commit, sucio = None, None
    return {"fecha": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
            "script_commit": commit, "script_con_cambios_sin_commit": sucio,
            "python": sys.version.split()[0], "numpy": np.__version__,
            "entradas_sha256": {Path(p).name: sha256(p) for p in entradas}}


def calcular_r1r2(r1, r2, todos, ids, dups):
    for nombre, d in (("R1", r1), ("R2", r2)):
        faltan = [i for i in ids if i not in d]
        if faltan:
            sys.exit(f"ABORTADO: {len(faltan)} IDs sin fila en {nombre}: {faltan[:10]}")
    if sum(r1[i][0] not in CAT3 for i in ids):
        sys.exit("ABORTADO: hay decisiones de R1 vacías o no válidas (no se imputan). Corre validar_formato_R1.py.")
    if sum(r1[i][0] == "Excluir" and r1[i][1] not in CODIGOS for i in ids):
        sys.exit("ABORTADO: hay Excluir de R1 sin código válido. Corre validar_formato_R1.py.")
    if any(s not in ids for s in SENSIBILIDAD):
        sys.exit("ABORTADO: algún ID de sensibilidad no está entre los cribados.")

    def bloque(sub):
        a3 = [r1[i][0] for i in sub]
        b3 = [r2[i][0] for i in sub]
        return {"binario_primario": analizar(map(binaria, a3), map(binaria, b3), CAT2),
                "tres_categorias_secundario": analizar(a3, b3, CAT3)}

    pasa = [i for i in ids if r1[i][0] != "Excluir" or r2[i][0] != "Excluir"]
    return {
        "modo": "R1 frente a R2", "n_cribados": len(ids), "excluidos_por_duplicado": dups,
        "filas_no_usadas": {"R1": sorted(set(r1) - set(ids)), "R2": sorted(set(r2) - set(ids))},
        "principal": bloque(ids),
        "sensibilidad_sin": SENSIBILIDAD,
        "sensibilidad": bloque([i for i in ids if i not in SENSIBILIDAD]),
        "acuerdo_por_codigo_descriptivo": acuerdo_codigos(r1, r2, ids),
        "pasan_a_texto_completo_regla_liberal": len(pasa),
        "ids_pasan_a_texto_completo": pasa,
    }


def muestra_retest(todos):
    return random.Random(SEMILLA).sample(sorted(todos), N_RETEST)


def calcular_retest(a, b, todos, lista_ids):
    ids = list(b)
    if set(ids) != set(muestra_retest(todos)) or set(lista_ids) != set(ids):
        sys.exit("ABORTADO: los IDs del retest no son la muestra preespecificada de la lista versionada.")
    if ids != lista_ids:
        sys.exit("ABORTADO: el retest no está en el orden de la lista versionada.")
    if any(i not in a for i in ids):
        sys.exit("ABORTADO: algún ID del retest no está en la versión vigente de R2.")
    a3, b3 = [a[i][0] for i in ids], [b[i][0] for i in ids]
    return {"modo": "test-retest de R2", "n": len(ids),
            "binario_principal": analizar(map(binaria, a3), map(binaria, b3), CAT2, ("R2 vigente", "R2 retest")),
            "tres_categorias": analizar(a3, b3, CAT3, ("R2 vigente", "R2 retest"))}


def fmt(x, d=3):
    return "—" if x is None else (f"{x:.{d}f}".replace(".", ","))


def md_bloque(nombre, r):
    lin = [f"### {nombre}", "",
           f"- n = {r['n']} · p0 = {fmt(r['p0'])} · kappa = {fmt(r['kappa']) if r['kappa'] is not None else 'indefinido'} "
           f"(IC 95 % bootstrap percentil: {fmt(r['IC95_bootstrap_percentil'][0])} a {fmt(r['IC95_bootstrap_percentil'][1])}; "
           f"B = {r['B']}, semilla {r['semilla']}, remuestras con kappa indefinido omitidas: {r['remuestras_indefinidas']})",
           f"- Nivel según McHugh (2012), solo descriptivo: {r['nivel_McHugh']} · PABAK = {fmt(r['PABAK'])}"]
    if "Byrt_indice_prevalencia" in r:
        lin.append(f"- Byrt et al. (1993): índice de prevalencia = {fmt(r['Byrt_indice_prevalencia'])} · "
                   f"índice de sesgo = {fmt(r['Byrt_indice_sesgo'])}")
    cats = r["categorias"]
    lin += ["", f"| {r['filas']} \\ {r['columnas']} | " + " | ".join(cats) + " | Total |",
            "|---|" + "---|" * (len(cats) + 1)]
    for c, fila in zip(cats, r["tabla"]):
        lin.append(f"| {c} | " + " | ".join(map(str, fila)) + f" | {sum(fila)} |")
    cols = [sum(f[j] for f in r["tabla"]) for j in range(len(cats))]
    lin.append("| Total | " + " | ".join(map(str, cols)) + f" | {r['n']} |")
    prev = "; ".join(f"{q}: " + ", ".join(f"{c} {fmt(v)}" for c, v in p.items()) for q, p in r["prevalencia"].items())
    lin += ["", f"- Prevalencia (distribución marginal): {prev}", ""]
    return lin


def texto_md(res):
    lin = [f"# Acuerdo del cribado T/R · {res['modo']}", "",
           "Generado por `kappa_TR.py` (plan preespecificado de la fase 5).", ""]
    p = res["procedencia"]
    lin += [f"- Script en el commit `{p['script_commit']}` (cambios sin commit: {p['script_con_cambios_sin_commit']}) · "
            f"Python {p['python']} · numpy {p['numpy']} · {p['fecha']}",
            "- Entradas (SHA-256): " + "; ".join(f"`{k}` {v[:12]}…" for k, v in p["entradas_sha256"].items()), ""]
    if res["modo"] == "R1 frente a R2":
        dup = ", ".join(res["excluidos_por_duplicado"]) or "ninguno"
        lin += [f"- Registros cribados: {res['n_cribados']} · excluido por duplicado: {dup}", ""]
        lin += ["## Análisis principal", ""]
        lin += md_bloque("Primario: binario (Pasa = Incluir + Dudoso frente a Excluir)", res["principal"]["binario_primario"])
        lin += md_bloque("Secundario: 3 categorías, sin ponderar", res["principal"]["tres_categorias_secundario"])
        lin += [f"## Sensibilidad (sin {', '.join(res['sensibilidad_sin'])})", ""]
        lin += md_bloque("Binario", res["sensibilidad"]["binario_primario"])
        lin += md_bloque("3 categorías", res["sensibilidad"]["tres_categorias_secundario"])
        c = res["acuerdo_por_codigo_descriptivo"]
        lin += ["## Acuerdo por código (descriptivo)", "",
                f"- Ambos excluyen: {c['n_ambos_excluyen']} · mismo código: {c['mismo_codigo']} ({fmt(c['proporcion'])})",
                "", "## Paso a texto completo (regla liberal)", "",
                f"- Pasan (R1 o R2 ∈ {{Incluir, Dudoso}}): {res['pasan_a_texto_completo_regla_liberal']}", ""]
    else:
        lin += [f"- n = {res['n']} (muestra preespecificada, en el orden de la lista versionada)", ""]
        lin += md_bloque("Binario (medida principal)", res["binario_principal"])
        lin += md_bloque("3 categorías", res["tres_categorias"])
    lin += ["## Decisiones de cálculo que se declaran en el informe", "",
            "- Las remuestras *bootstrap* con kappa indefinido se omiten y se informa cuántas fueron; si superan el 1 %, "
            "se declara como limitación del IC.",
            "- Generador `numpy.random.default_rng(20261101)` (PCG64), reiniciado en cada análisis; percentiles con la "
            "interpolación lineal por defecto de numpy.",
            "- Prevalencia = distribución marginal de cada revisor. La sensibilidad repite solo el kappa.",
            "- McHugh (2012): se clasifica el kappa redondeado a 2 decimales; «ninguno» incluye los valores negativos.",
            "- El test–retest se informa con las mismas medidas descriptivas del punto 3, con el binario como principal; "
            "la interfaz, el modelo, la fecha y el tamaño de lote van en el informe.", ""]
    return "\n".join(lin)


def escribir(res, base):
    base = Path(base)
    sj, sm = base.with_name(base.name + ".json"), base.with_name(base.name + ".md")
    for s in (sj, sm):
        if s.exists():
            sys.exit(f"ABORTADO: {s} ya existe.")
    sj.write_text(json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8", newline="\n")
    sm.write_text(texto_md(res), encoding="utf-8", newline="\n")
    print(f"Escrito: {sj} y {sm}")


def leer_lista(ruta):
    return re.findall(r"(?m)^\| \d+ \| (R\d{4}) \|", Path(ruta).read_text(encoding="utf-8"))


def prueba():
    # 1) Tabla 2x2 [[20,5],[10,15]]: p0 = 0,70; pe = 0,50; kappa = 0,40; PABAK = 0,40; PI = 0,10; BI = -0,10.
    x = ["Pasa"] * 25 + ["Excluir"] * 25
    y = ["Pasa"] * 20 + ["Excluir"] * 5 + ["Pasa"] * 10 + ["Excluir"] * 15
    r = analizar(x, y, CAT2)
    assert abs(r["kappa"] - 0.40) < 1e-12 and abs(r["p0"] - 0.70) < 1e-12 and abs(r["PABAK"] - 0.40) < 1e-12
    assert abs(r["Byrt_indice_prevalencia"] - 0.10) < 1e-12 and abs(r["Byrt_indice_sesgo"] + 0.10) < 1e-12
    assert r["IC95_bootstrap_percentil"][0] < 0.40 < r["IC95_bootstrap_percentil"][1]
    assert analizar(x, y, CAT2) == r  # reproducible con la misma semilla
    # 2) 3 categorías [[10,2,3],[1,8,1],[2,2,21]]: p0 = 0,78; pe = 940/2500 = 0,376; kappa = 0,404/0,624.
    t = [[10, 2, 3], [1, 8, 1], [2, 2, 21]]
    a3, b3 = [], []
    for i, f in enumerate(t):
        for j, m in enumerate(f):
            a3 += [CAT3[i]] * m
            b3 += [CAT3[j]] * m
    r3 = analizar(a3, b3, CAT3)
    assert abs(r3["kappa"] - (0.78 - 0.376) / 0.624) < 1e-12
    assert abs(r3["PABAK"] - (3 * 0.78 - 1) / 2) < 1e-12
    # 3) Bordes de McHugh (redondeo a 2 decimales).
    for k, e in ((-0.1, "ninguno"), (0.2, "ninguno"), (0.204, "ninguno"), (0.39, "mínimo"), (0.3949, "mínimo"),
                 (0.40, "débil"), (0.795, "fuerte"), (0.90, "fuerte"), (0.905, "casi perfecto"), (None, "indefinido")):
        assert mchugh(k) == e, (k, mchugh(k))
    # 4) Kappa indefinido (los dos dicen siempre Excluir) → None, y remuestras indefinidas contadas.
    rd = analizar(["Excluir"] * 10, ["Excluir"] * 10, CAT2)
    assert rd["kappa"] is None and rd["remuestras_indefinidas"] == B and rd["IC95_bootstrap_percentil"] == [None, None]
    json.dumps(rd, allow_nan=False)
    # 5) Acuerdo por código: IC3 frente a IC4 cuenta como acuerdo; EC1 frente a EC2 no.
    r1 = {"A": ("Excluir", "IC3"), "B": ("Excluir", "EC1"), "C": ("Incluir", "")}
    r2 = {"A": ("Excluir", "IC4"), "B": ("Excluir", "EC2"), "C": ("Excluir", "EC1")}
    c = acuerdo_codigos(r1, r2, ["A", "B", "C"])
    assert c["n_ambos_excluyen"] == 2 and c["mismo_codigo"] == 1
    # 6) r1r2 de punta a punta: duplicado fuera, sensibilidad, regla liberal.
    todos = [f"R{n:04d}" for n in range(1, 460)]
    ids = [i for i in todos if i != "R0456"]
    r1 = {i: (("Excluir", "EC1") if n % 3 else ("Incluir", "")) for n, i in enumerate(todos)}
    r2 = {i: (("Excluir", "EC2") if n % 4 else ("Dudoso", "")) for n, i in enumerate(todos)}
    res = calcular_r1r2(r1, r2, todos, ids, ["R0456"])
    assert res["n_cribados"] == 458 and res["principal"]["binario_primario"]["n"] == 458
    assert res["sensibilidad"]["binario_primario"]["n"] == 455
    assert res["pasan_a_texto_completo_regla_liberal"] == sum(
        r1[i][0] != "Excluir" or r2[i][0] != "Excluir" for i in ids)
    # 7) retest: acepta solo la muestra preespecificada, en el orden de la lista.
    m = muestra_retest(todos)
    orden = [i for i in todos if i in set(m)]
    calcular_retest(r2, {i: r2[i] for i in orden}, todos, orden)
    otros = [i for i in todos if i not in set(m)][:N_RETEST]
    for b_ids, lista in ((otros, orden), (list(reversed(orden)), orden)):
        try:
            calcular_retest(r2, {i: r2[i] for i in b_ids}, todos, lista)
            raise AssertionError("el retest debía abortar")
        except SystemExit:
            pass
    print("Prueba superada: kappa binario y 3 categorías, PABAK, Byrt, IC, reproducibilidad, McHugh, kappa "
          "indefinido, acuerdo por código, r1r2 de punta a punta y controles del retest.")


def main():
    a = sys.argv[1:]
    if a == ["--prueba"]:
        prueba()
    elif len(a) == 5 and a[0] == "r1r2":
        hoja, r2csv, revisado, base = a[1:]
        todos, ids, dups = leer_revisado(revisado)
        res = calcular_r1r2(leer_R1(hoja), leer_R2(r2csv), todos, ids, dups)
        res["procedencia"] = procedencia([hoja, r2csv, revisado])
        escribir(res, base)
    elif len(a) == 6 and a[0] == "retest":
        v3, rt, revisado, lista, base = a[1:]
        todos, _, _ = leer_revisado(revisado)
        res = calcular_retest(leer_R2(v3), leer_R2(rt), todos, leer_lista(lista))
        res["procedencia"] = procedencia([v3, rt, revisado, lista])
        escribir(res, base)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
