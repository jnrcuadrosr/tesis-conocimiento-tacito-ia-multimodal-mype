"""Acuerdo ciego R2–R3 en la matriz (M02–M12) y en la calidad (Q01–Q11) (Lab 6, fase 7; modificación 14; plan EST-AC,
`analisis/revision_plan_acuerdo_EST-AC_20261204.md`; RS-P3-09). Solo descriptivo: sin umbrales de interpretación.

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 _HARNESS/herramientas/rsl/extraccion_acuerdo.py [opciones]
  … extraccion_acuerdo.py --prueba
Qué versión de las salidas se lee (una sola opción; por defecto --version HEAD):
  --version HEAD       la versión de HEAD de cada archivo; aborta si alguno no está versionado o tiene cambios sin
                       commit. Es el análisis principal (RS-P3-09): salidas finales de los 20 estudios, con los 3 del
                       piloto rehechos si hubo cambios tras el piloto.
  --version primera    la primera versión versionada del archivo que hoy ocupa cada ruta (el último commit que lo
                       añadió; si la ruta se borró y se volvió a añadir, las vidas anteriores no cuentan y se avisa).
                       En las rutas de siempre, para R0027, R0063 y R0105 es la primera versión de la v2, nunca la
                       v1: las salidas v1 del piloto se movieron con `git mv` a extraccion/_piloto_v1/.
  --commit <hash>      la versión de cada archivo en ese commit.
  --trabajo            los archivos de la carpeta tal como están (copias fuera del repositorio, pruebas).
Otras opciones:
  --ids <ID> …         solo esos estudios (por defecto, todos los que tienen salida de R2 o de R3 ciego)
  --parcial            usa los estudios con las dos salidas aunque alguno tenga solo una (sin esto, aborta)
  --rsl <carpeta>      carpeta de la RSL (por defecto 03_LITERATURA/05_RSL_PRISMA)
  --salida <base>      por defecto extraccion/acuerdo/acuerdo_ciego_R2_R3 (escribe <base>.csv, .md y .json)
  --sobrescribir       reemplaza las salidas si existen (sin esto, aborta)
Acuerdo del piloto con v1 (n = 3; se informa aparte y solo como recuento, RS-PI-07). Dos vías equivalentes:
  a) desde extraccion/_piloto_v1/ (así se calculó el 04/12/2026: --trabajo), sobre una copia temporal:
       T=<carpeta temporal>; mkdir -p "$T/extraccion"
       cp -r 03_LITERATURA/05_RSL_PRISMA/extraccion/_piloto_v1/R2 03_LITERATURA/05_RSL_PRISMA/extraccion/_piloto_v1/R3_ciego "$T/extraccion/"
       … extraccion_acuerdo.py --trabajo --rsl "$T" --ids R0027 R0063 R0105 --salida "$T/acuerdo_piloto_v1"
  b) desde git, en las rutas de siempre en el último commit con la v1 (d7156fe, antes del `git mv`):
       … extraccion_acuerdo.py --commit d7156fe --ids R0027 R0063 R0105 --salida <carpeta>/acuerdo_piloto_v1

Cálculo (convención de `analisis/kappa_TR.py`):
- Se compara solo `valor` (E/D/N; 0/1); «Límite:» no cuenta como desacuerdo. Todas las celdas son obligatorias
  (la lectura valida formato, filas y valores; si falta algo, aborta; nada se imputa). Un estudio con fila PROBLEMA
  en R2 o en R3 ciego queda fuera y se lista.
- Tres análisis sobre las celdas agrupadas (n estudios × 11): M en 3 categorías (E, D, N), M binaria (E frente a
  D + N) y Q (1 frente a 0). Cada uno: tabla de contingencia (filas R2, columnas R3), marginales de cada
  codificador, p0, pe, kappa de Cohen sin ponderar, PABAK = (k·p0 − 1)/(k − 1) con k = categorías posibles (3 o 2)
  y, en los 2 × 2, PI = (a − d)/n y BI = (b − c)/n de Byrt et al. (1993), con a = E/E (o 1/1), d = no/no, b = R2 sí
  y R3 no, c = R2 no y R3 sí.
- IC 95 % bootstrap percentil remuestreando estudios (cada estudio entra como bloque con sus 11 celdas): B = 2000,
  numpy.random.default_rng(20261204) (PCG64) reiniciado en cada análisis, así que los tres usan los mismos estudios
  remuestreados (rng.integers(0, n, n) por réplica); percentiles 2,5 y 97,5 con la interpolación lineal por
  defecto de numpy. IC de kappa (réplicas con pe = 1, kappa indefinido, se omiten y se cuentan; si superan el 1 %
  se declara) y de p0 (todas las réplicas); el IC de PABAK es la transformación lineal del de p0. Si el kappa del
  conjunto es indefinido, se informa «indefinido» con p0 y PABAK, sin IC de kappa.
- Con menos de N_MIN_IC = 5 estudios no hay bootstrap (RS-PI-07: con 3 estudios solo hay 10 remuestras distintas y
  el IC es degenerado): cada análisis da solo el recuento de acuerdos x/n, la tabla y las marginales, con una nota.
  p0, pe, kappa, PABAK y PI/BI quedan en el JSON, sin IC, y no se escriben en el CSV ni en el Markdown.
- Por columna o criterio: solo acuerdos x/n y los recuentos de cada codificador (sin kappa ni IC).
- Sensibilidad no registrada: lo mismo sin los 3 del piloto (R0027, R0063, R0105), si hay alguno y quedan ≥ 2.
Salidas: <base>.csv (una fila por análisis y por columna), <base>.md (legible) y <base>.json (todo, con la
procedencia: commit del script, semilla, B, versiones de Python y numpy, fecha, y el SHA-256 y el commit de cada
entrada). La fecha del JSON y del Markdown cambia en cada corrida; el resto es determinista.
"""
import argparse
import datetime
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extraccion_comun as ec  # noqa: E402

B = 2000
N_MIN_IC = 5  # RS-PI-07: con menos estudios no se calcula el IC por bootstrap
NOTA_SOLO_RECUENTO = (f"con n < {N_MIN_IC} estudios el IC por bootstrap que remuestrea estudios es degenerado y no se "
                      f"calcula; el acuerdo se informa solo como recuento (RS-PI-07)")
CAT_M3, CAT_M2, CAT_Q = ["E", "D", "N"], ["E", "D+N"], ["1", "0"]
CAB = ["conjunto", "analisis", "campo", "n_estudios", "n_pares", "acuerdos", "p0", "p0_IC_inf", "p0_IC_sup", "pe",
       "kappa", "kappa_IC_inf", "kappa_IC_sup", "replicas_indefinidas", "PABAK", "PABAK_IC_inf", "PABAK_IC_sup",
       "PI_Byrt", "BI_Byrt", "marginales_R2", "marginales_R3"]


# ---------------------------------------------------------------- cálculo

def kappa_de_tabla(t):
    n = t.sum()
    p0 = float(np.trace(t)) / n
    pe = float((t.sum(axis=1) * t.sum(axis=0)).sum()) / n ** 2
    return (None if math.isclose(pe, 1.0) else (p0 - pe) / (1 - pe)), p0, pe


def analizar(x, y, cats):
    """x, y: matrices (n_estudios × n_celdas) de etiquetas; filas = estudios (bloques del bootstrap)."""
    x, y = np.asarray(x), np.asarray(y)
    n, m = x.shape
    k = len(cats)
    xi = np.vectorize(cats.index)(x)
    yi = np.vectorize(cats.index)(y)
    por_estudio = np.zeros((n, k, k), dtype=int)
    for s in range(n):
        np.add.at(por_estudio[s], (xi[s], yi[s]), 1)
    t = por_estudio.sum(axis=0)
    kap, p0, pe = kappa_de_tabla(t)
    pab = lambda p: (k * p - 1) / (k - 1)  # noqa: E731
    if n < N_MIN_IC:
        r = {"categorias": cats, "n_estudios": n, "n_pares": int(n * m), "acuerdos": int(np.trace(t)),
             "tabla_filas_R2_columnas_R3": t.tolist(),
             "marginales": {"R2": dict(zip(cats, t.sum(axis=1).tolist())), "R3": dict(zip(cats, t.sum(axis=0).tolist()))},
             "solo_recuento": True, "nota": NOTA_SOLO_RECUENTO,
             "p0": p0, "p0_IC95": [None, None], "pe": pe, "kappa": kap, "kappa_IC95": [None, None],
             "replicas_indefinidas": None, "B": 0, "semilla": None, "PABAK": pab(p0), "PABAK_IC95": [None, None]}
        if k == 2:
            r["PI_Byrt"] = float((t[0, 0] - t[1, 1]) / (n * m))
            r["BI_Byrt"] = float((t[0, 1] - t[1, 0]) / (n * m))
        return r
    rng = np.random.default_rng(ec.SEMILLA)
    kb, p0b, indef = [], [], 0
    for _ in range(B):
        tb = por_estudio[rng.integers(0, n, n)].sum(axis=0)
        kr, pr, _ = kappa_de_tabla(tb)
        p0b.append(pr)
        if kr is None:
            indef += 1
        else:
            kb.append(kr)
    ic_k = [float(np.percentile(kb, 2.5)), float(np.percentile(kb, 97.5))] if kb else [None, None]
    ic_p = [float(np.percentile(p0b, 2.5)), float(np.percentile(p0b, 97.5))]
    r = {"categorias": cats, "n_estudios": n, "n_pares": int(n * m), "acuerdos": int(np.trace(t)),
         "tabla_filas_R2_columnas_R3": t.tolist(),
         "marginales": {"R2": dict(zip(cats, t.sum(axis=1).tolist())), "R3": dict(zip(cats, t.sum(axis=0).tolist()))},
         "solo_recuento": False, "p0": p0, "p0_IC95": ic_p, "pe": pe, "kappa": kap, "kappa_IC95": ic_k,
         "replicas_indefinidas": indef, "B": B, "semilla": ec.SEMILLA,
         "PABAK": pab(p0), "PABAK_IC95": [pab(ic_p[0]), pab(ic_p[1])]}
    if k == 2:
        a, b, c, d = t[0, 0], t[0, 1], t[1, 0], t[1, 1]
        r["PI_Byrt"] = float((a - d) / (n * m))
        r["BI_Byrt"] = float((b - c) / (n * m))
    return r


def por_columna(ids, d2, d3, campos, cats):
    out = []
    for c in campos:
        a = [d2[i][c] for i in ids]
        b = [d3[i][c] for i in ids]
        out.append({"campo": c, "n_estudios": len(ids), "acuerdos": sum(x == y for x, y in zip(a, b)),
                    "marginales": {"R2": {k: a.count(k) for k in cats}, "R3": {k: b.count(k) for k in cats}}})
    return out


def binaria(v):
    return "E" if v == "E" else "D+N"


def calcular(ids, d2, d3):
    """d2, d3: {id: {campo: valor}}. Devuelve el bloque de resultados del conjunto."""
    m2 = [[d2[i][c] for c in ec.CAMPOS_M] for i in ids]
    m3 = [[d3[i][c] for c in ec.CAMPOS_M] for i in ids]
    q2 = [[d2[i][c] for c in ec.CAMPOS_Q] for i in ids]
    q3 = [[d3[i][c] for c in ec.CAMPOS_Q] for i in ids]
    return {
        "ids": list(ids),
        "M_3_categorias": analizar(m2, m3, CAT_M3),
        "M_binaria": analizar([[binaria(v) for v in f] for f in m2], [[binaria(v) for v in f] for f in m3], CAT_M2),
        "Q": analizar(q2, q3, CAT_Q),
        "por_columna_M": por_columna(ids, d2, d3, ec.CAMPOS_M, CAT_M3),
        "por_criterio_Q": por_columna(ids, d2, d3, ec.CAMPOS_Q, ["1", "0"]),
    }


# ---------------------------------------------------------------- lectura

def listar(rsl, fuente, modo, commit):
    if modo in ("trabajo", "primera"):
        return ec.ids_en(rsl, fuente)
    d = (Path(rsl) / ec.CARPETAS[fuente]).resolve()
    top = ec.raiz_git(rsl)
    rel = d.relative_to(Path(top).resolve()).as_posix()  # existe o no en la copia de trabajo: se lista en el commit
    salida = subprocess.run(["git", "-C", top, "ls-tree", "--name-only", f"{commit}:{rel}"], capture_output=True, text=True)
    if salida.returncode != 0:
        return []
    suf = ec.SUFIJOS[fuente]
    return sorted(n[: -len(suf)] for n in salida.stdout.split() if n.endswith(suf) and ec.RX_ID.match(n[: -len(suf)]))


def cargar(rsl, fuente, id_, modo, commit):
    p = ec.ruta(rsl, fuente, id_)
    if modo == "trabajo":
        if not p.is_file():
            ec.abortar(f"no existe {p}.")
        datos, c = p.read_bytes(), None
    elif modo == "primera":
        datos, c = ec.primera_version_git(p, ec.raiz_git(rsl))
    else:
        top = ec.raiz_git(rsl)
        rel = p.resolve().relative_to(Path(top).resolve()).as_posix()
        if modo == "HEAD":
            r = subprocess.run(["git", "-C", top, "status", "--porcelain", "--", rel], capture_output=True, text=True)
            if r.stdout.strip():
                ec.abortar(f"{rel} tiene cambios sin commit o no está versionado (--version HEAD exige la versión "
                           f"versionada; haz commit o usa --trabajo).")
        c = subprocess.run(["git", "-C", top, "rev-parse", commit], capture_output=True, text=True,
                           check=True).stdout.strip()
        datos = ec.git_show(top, c, rel)
    d = ec.leer_bytes(datos, p.name, fuente, id_)
    d["commit"] = c
    return d


def reunir(rsl, ids, modo, commit, parcial):
    con2 = set(listar(rsl, "R2", modo, commit))
    con3 = set(listar(rsl, "R3_ciego", modo, commit))
    if ids:
        faltan = [i for i in ids if i not in con2 or i not in con3]
        if faltan:
            ec.abortar("estudios pedidos sin salida de R2 o de R3 ciego en esa versión:", faltan)
        con2, con3 = con2 & set(ids), con3 & set(ids)
    solo = sorted(con2 ^ con3)
    if solo and not parcial:
        ec.abortar("hay estudios con solo una de las dos salidas (usa --parcial para calcular con los demás):", solo)
    usados, problemas, entradas = [], [], {}
    d2, d3 = {}, {}
    for i in sorted(con2 & con3):
        a, b = cargar(rsl, "R2", i, modo, commit), cargar(rsl, "R3_ciego", i, modo, commit)
        entradas[i] = {"R2": {"sha256_lf": a["sha256_lf"], "commit": a["commit"]},
                       "R3_ciego": {"sha256_lf": b["sha256_lf"], "commit": b["commit"]}}
        if a["problema"] or b["problema"]:
            problemas.append(f"{i}: " + "; ".join(f"{f} {x['problema']}" for f, x in (("R2", a), ("R3 ciego", b))
                                                   if x["problema"]))
            continue
        usados.append(i)
        d2[i] = {c: a["filas"][c]["valor"] for c in ec.CAMPOS_M + ec.CAMPOS_Q}
        d3[i] = {c: b["filas"][c]["valor"] for c in ec.CAMPOS_M + ec.CAMPOS_Q}
    if len(usados) < 2:
        ec.abortar(f"hacen falta al menos 2 estudios con las dos salidas (hay {len(usados)}).")
    return usados, d2, d3, {"solo_una_salida": solo, "con_PROBLEMA": problemas, "entradas": entradas}


# ---------------------------------------------------------------- salidas

def procedencia():
    yo = Path(__file__).resolve()
    try:
        c = subprocess.run(["git", "-C", str(yo.parent), "log", "-1", "--format=%H", "--", yo.name],
                           capture_output=True, text=True, check=True).stdout.strip() or None
        sucio = bool(subprocess.run(["git", "-C", str(yo.parent), "status", "--porcelain", "--", yo.name],
                                    capture_output=True, text=True, check=True).stdout.strip())
    except (OSError, subprocess.CalledProcessError):
        c, sucio = None, None
    return {"fecha": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "script_commit": c,
            "script_con_cambios_sin_commit": sucio, "python": sys.version.split()[0], "numpy": np.__version__,
            "semilla": ec.SEMILLA, "B": B}


def filas_csv(nombre, res):
    out = []
    for an in ("M_3_categorias", "M_binaria", "Q"):
        r = res[an]
        if r.get("solo_recuento"):  # RS-PI-07: solo el recuento
            out.append([nombre, an, "", r["n_estudios"], r["n_pares"], r["acuerdos"]] + [""] * 13 +
                       [json.dumps(r["marginales"]["R2"]), json.dumps(r["marginales"]["R3"])])
            continue
        out.append([nombre, an, "", r["n_estudios"], r["n_pares"], r["acuerdos"], r["p0"], *r["p0_IC95"], r["pe"],
                    "indefinido" if r["kappa"] is None else r["kappa"],
                    *["" if v is None else v for v in r["kappa_IC95"]], r["replicas_indefinidas"], r["PABAK"],
                    *r["PABAK_IC95"], r.get("PI_Byrt", ""), r.get("BI_Byrt", ""),
                    json.dumps(r["marginales"]["R2"]), json.dumps(r["marginales"]["R3"])])
    for clave_, an in (("por_columna_M", "columna_M"), ("por_criterio_Q", "criterio_Q")):
        for c in res[clave_]:
            out.append([nombre, an, c["campo"], c["n_estudios"], c["n_estudios"], c["acuerdos"],
                        c["acuerdos"] / c["n_estudios"]] + [""] * 12 +
                       [json.dumps(c["marginales"]["R2"]), json.dumps(c["marginales"]["R3"])])
    return out


def md_analisis(titulo, r):
    if r.get("solo_recuento"):  # RS-PI-07
        lin = [f"### {titulo}", "",
               f"- {r['n_estudios']} estudios · acuerdos {r['acuerdos']}/{r['n_pares']} pares",
               f"- Nota: {r['nota']}."]
        return lin + _md_tabla(r)
    k = "indefinido (pe = 1; sin IC)" if r["kappa"] is None else (
        f"{ec.fmt(r['kappa'])} (IC 95 %: {ec.fmt(r['kappa_IC95'][0])} a {ec.fmt(r['kappa_IC95'][1])})")
    lin = [f"### {titulo}", "",
           f"- {r['n_estudios']} estudios · {r['n_pares']} pares · acuerdos {r['acuerdos']}",
           f"- p0 = {ec.fmt(r['p0'])} (IC 95 %: {ec.fmt(r['p0_IC95'][0])} a {ec.fmt(r['p0_IC95'][1])}) · "
           f"pe = {ec.fmt(r['pe'])}",
           f"- kappa = {k}; réplicas con kappa indefinido omitidas: {r['replicas_indefinidas']} de {r['B']}"
           + (" (más del 1 %: se declara como limitación del IC)" if r["replicas_indefinidas"] > r["B"] / 100 else ""),
           f"- PABAK = {ec.fmt(r['PABAK'])} (IC 95 %, transformación del de p0: {ec.fmt(r['PABAK_IC95'][0])} a "
           f"{ec.fmt(r['PABAK_IC95'][1])})"]
    if "PI_Byrt" in r:
        lin.append(f"- Byrt et al. (1993): índice de prevalencia = {ec.fmt(r['PI_Byrt'])} · índice de sesgo = "
                   f"{ec.fmt(r['BI_Byrt'])}")
    return lin + _md_tabla(r)


def _md_tabla(r):
    cats = r["categorias"]
    lin = ["", "| R2 \\ R3 | " + " | ".join(cats) + " | Total |", "|---|" + "---|" * (len(cats) + 1)]
    for c, f in zip(cats, r["tabla_filas_R2_columnas_R3"]):
        lin.append(f"| {c} | " + " | ".join(map(str, f)) + f" | {sum(f)} |")
    lin.append("| Total | " + " | ".join(str(r["marginales"]["R3"][c]) for c in cats) + f" | {r['n_pares']} |")
    return lin + [""]


def md_columnas(titulo, filas, cats):
    lin = [f"### {titulo}", "", "| Campo | Acuerdos | " + " | ".join(f"R2 {c}" for c in cats) + " | "
           + " | ".join(f"R3 {c}" for c in cats) + " |", "|---|---|" + "---|" * (2 * len(cats))]
    for f in filas:
        lin.append(f"| {f['campo']} · {ec.NOMBRES[f['campo']]} | {f['acuerdos']}/{f['n_estudios']} | "
                   + " | ".join(str(f["marginales"]["R2"][c]) for c in cats) + " | "
                   + " | ".join(str(f["marginales"]["R3"][c]) for c in cats) + " |")
    return lin + [""]


def texto_md(res):
    p = res["procedencia"]
    lin = ["# Acuerdo ciego R2–R3 en la matriz y la calidad (Lab 6, fase 7)", "",
           "Generado por `extraccion_acuerdo.py` (modificación 14; plan EST-AC). Solo descriptivo: sin umbrales de "
           "interpretación ni contrastes. R2 y R3 son el mismo modelo: el acuerdo es una estimación probablemente "
           "optimista de la fiabilidad y no dice si los valores son correctos.", "",
           f"- Versión de las entradas: {res['version_entradas']} · script en el commit `{p['script_commit']}` "
           f"(cambios sin commit: {p['script_con_cambios_sin_commit']}) · Python {p['python']} · numpy {p['numpy']} · "
           f"semilla {p['semilla']} · B = {p['B']} · {p['fecha']}",
           f"- Estudios: {', '.join(res['principal']['ids'])}",
           f"- Fuera por PROBLEMA: {'; '.join(res['con_PROBLEMA']) or 'ninguno'} · con una sola salida: "
           f"{', '.join(res['solo_una_salida']) or 'ninguno'}", "",
           "El kappa se calculó sobre las celdas agrupadas; su término de azar usa las marginales globales y no las de "
           "cada columna, por lo que no equivale al promedio de los kappas por columna, que no se calcularon.", ""]
    for nombre, clave_ in (("Conjunto principal", "principal"),
                           ("Sensibilidad no registrada: sin R0027, R0063 y R0105", "sin_piloto")):
        r = res.get(clave_)
        if not r:
            continue
        lin += [f"## {nombre} (n = {len(r['ids'])})", ""]
        lin += md_analisis("Matriz M02–M12, 3 categorías (E, D, N), sin ponderar", r["M_3_categorias"])
        lin += md_analisis("Matriz M02–M12, binaria (E frente a D + N)", r["M_binaria"])
        lin += md_analisis("Calidad Q01–Q11 (1 frente a 0)", r["Q"])
        if clave_ == "principal":
            lin += md_columnas("Por columna de la matriz (solo acuerdo observado)", r["por_columna_M"], CAT_M3)
            lin += md_columnas("Por criterio de calidad (solo acuerdo observado)", r["por_criterio_Q"], ["1", "0"])
    lin += ["## Entradas (SHA-256 con CRLF→LF y commit)", "", "| Estudio | R2 | R3 ciego |", "|---|---|---|"]
    for i, e in res["entradas"].items():
        lin.append(f"| {i} | `{e['R2']['sha256_lf'][:12]}…` {e['R2']['commit'] or 'copia de trabajo'} | "
                   f"`{e['R3_ciego']['sha256_lf'][:12]}…` {e['R3_ciego']['commit'] or 'copia de trabajo'} |")
    return "\n".join(lin) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--version", choices=["HEAD", "primera"])
    g.add_argument("--commit")
    g.add_argument("--trabajo", action="store_true")
    ap.add_argument("--ids", nargs="+")
    ap.add_argument("--parcial", action="store_true")
    ap.add_argument("--rsl")
    ap.add_argument("--salida")
    ap.add_argument("--sobrescribir", action="store_true")
    ap.add_argument("--prueba", action="store_true")
    a = ap.parse_args()
    if a.prueba:
        return prueba()
    rsl = ec.carpeta_rsl(a.rsl)
    if a.trabajo:
        modo, commit = "trabajo", None
    elif a.commit:
        modo, commit = "commit", a.commit
    elif a.version == "primera":
        modo, commit = "primera", None
    else:
        modo, commit = "HEAD", "HEAD"
    base = Path(a.salida) if a.salida else rsl / "extraccion" / "acuerdo" / "acuerdo_ciego_R2_R3"
    salidas = [base.with_name(base.name + s) for s in (".csv", ".md", ".json")]
    ec.comprobar_salidas(salidas, a.sobrescribir)
    ids, d2, d3, info = reunir(rsl, a.ids, modo, commit, a.parcial)
    res = {"version_entradas": {"trabajo": "copia de trabajo", "primera": "primera versión versionada",
                                "HEAD": "HEAD", "commit": f"commit {commit}"}[modo],
           **info, "principal": calcular(ids, d2, d3)}
    resto = [i for i in ids if i not in ec.PILOTO]
    if len(resto) < len(ids) and len(resto) >= 2:
        res["sin_piloto"] = calcular(resto, d2, d3)
    res["procedencia"] = procedencia()
    filas = filas_csv("principal", res["principal"]) + (filas_csv("sin_piloto", res["sin_piloto"])
                                                        if "sin_piloto" in res else [])
    ec.escribir_csv(salidas[0], CAB, filas)
    ec.escribir_texto(salidas[1], texto_md(res))
    ec.escribir_texto(salidas[2], json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    m = res["principal"]
    if m["Q"]["solo_recuento"]:
        resumen = " · ".join(f"{an} {m[x]['acuerdos']}/{m[x]['n_pares']}" for an, x in
                             (("M3", "M_3_categorias"), ("M2", "M_binaria"), ("Q", "Q")))
        print(f"n = {len(ids)} < {N_MIN_IC}: solo recuento (RS-PI-07) · {resumen}. Escrito: {', '.join(map(str, salidas))}")
    else:
        print(f"n = {len(ids)} · kappa M3 = {m['M_3_categorias']['kappa']} · M2 = {m['M_binaria']['kappa']} · "
              f"Q = {m['Q']['kappa']}. Escrito: {', '.join(map(str, salidas))}")


# ---------------------------------------------------------------- prueba

def _matriz(tabla, cats, por_fila=1):
    """Expande una tabla de contingencia a pares (x, y) y los reparte en estudios de `por_fila` celdas."""
    x, y = [], []
    for i, f in enumerate(tabla):
        for j, m in enumerate(f):
            x += [cats[i]] * m
            y += [cats[j]] * m
    n = len(x) // por_fila
    return [x[s * por_fila:(s + 1) * por_fila] for s in range(n)], [y[s * por_fila:(s + 1) * por_fila] for s in range(n)]


def prueba():
    # 1) 3 categorías, calculado a mano: tabla [[10,2,3],[1,8,1],[2,2,21]], n = 50; p0 = 39/50 = 0,78;
    #    marginales filas 15, 10, 25 y columnas 13, 12, 25 → pe = (15·13 + 10·12 + 25·25)/2500 = 940/2500 = 0,376;
    #    kappa = (0,78 − 0,376)/(1 − 0,376) = 0,404/0,624 = 0,647435…; PABAK = (3·0,78 − 1)/2 = 0,67.
    x, y = _matriz([[10, 2, 3], [1, 8, 1], [2, 2, 21]], CAT_M3, por_fila=5)
    r = analizar(x, y, CAT_M3)
    assert abs(r["p0"] - 0.78) < 1e-12 and abs(r["pe"] - 0.376) < 1e-12
    assert abs(r["kappa"] - 0.404 / 0.624) < 1e-12 and abs(r["PABAK"] - 0.67) < 1e-12
    assert r["marginales"] == {"R2": {"E": 15, "D": 10, "N": 25}, "R3": {"E": 13, "D": 12, "N": 25}}
    assert r["kappa_IC95"][0] < r["kappa"] < r["kappa_IC95"][1] and r["p0_IC95"][0] <= 0.78 <= r["p0_IC95"][1]
    assert abs(r["PABAK_IC95"][0] - (3 * r["p0_IC95"][0] - 1) / 2) < 1e-12
    # 2) 2 × 2 a mano: [[20,5],[10,15]] → p0 0,70; pe 0,50; kappa 0,40; PABAK 0,40; PI (20−15)/50 = 0,10; BI −0,10.
    x, y = _matriz([[20, 5], [10, 15]], CAT_M2, por_fila=5)
    r2 = analizar(x, y, CAT_M2)
    assert abs(r2["kappa"] - 0.40) < 1e-12 and abs(r2["PABAK"] - 0.40) < 1e-12
    assert abs(r2["PI_Byrt"] - 0.10) < 1e-12 and abs(r2["BI_Byrt"] + 0.10) < 1e-12
    # 3) Semilla: misma entrada → mismo resultado; los tres análisis usan los mismos estudios remuestreados.
    assert analizar(x, y, CAT_M2) == r2
    rng = np.random.default_rng(ec.SEMILLA)
    primera = rng.integers(0, 10, 10)
    assert primera.tolist() == np.random.default_rng(20261204).integers(0, 10, 10).tolist()
    # 4) pe = 1 (5 estudios): los dos dicen siempre N → kappa indefinido, todas las réplicas indefinidas, p0 = 1, PABAK = 1.
    rd = analizar([["N"] * 11] * 5, [["N"] * 11] * 5, CAT_M3)
    assert rd["kappa"] is None and rd["replicas_indefinidas"] == B and rd["kappa_IC95"] == [None, None]
    assert rd["p0"] == 1.0 and rd["PABAK"] == 1.0
    json.dumps(rd, allow_nan=False)
    # 5) Réplicas indefinidas parciales: un solo estudio con variación entre 5 → algunas réplicas sin él.
    rp = analizar([["E"] * 11] + [["N"] * 11] * 4, [["E"] * 11] + [["N"] * 11] * 4, CAT_M3)
    assert rp["kappa"] == 1.0 and 0 < rp["replicas_indefinidas"] < B
    # 5b) RS-PI-07: con n < 5 estudios no hay bootstrap; solo recuento (x/n), tabla y nota, en el CSV y en el MD.
    xs, ys = _matriz([[20, 5], [10, 9]], CAT_M2, por_fila=11)
    r4 = analizar(xs, ys, CAT_M2)
    assert r4["n_estudios"] == 4 and r4["solo_recuento"] and r4["acuerdos"] == 29 and r4["n_pares"] == 44
    assert r4["kappa_IC95"] == [None, None] and r4["p0_IC95"] == [None, None] and r4["replicas_indefinidas"] is None
    assert r4["B"] == 0 and "RS-PI-07" in r4["nota"]
    json.dumps(r4, allow_nan=False)
    r5 = analizar(xs + [xs[0]], ys + [ys[0]], CAT_M2)
    assert not r5["solo_recuento"] and r5["B"] == B and r5["kappa_IC95"][0] is not None
    md4 = "\n".join(md_analisis("t", r4))
    assert "acuerdos 29/44" in md4 and "kappa" not in md4 and "IC 95" not in md4 and "RS-PI-07" in md4
    f4 = filas_csv("principal", {"M_3_categorias": r4, "M_binaria": r4, "Q": r4, "por_columna_M": [],
                                 "por_criterio_Q": []})
    assert len(f4) == 3 and all(len(f) == len(CAB) for f in f4) and f4[0][5] == 29 and f4[0][6:19] == [""] * 13
    # 6) De punta a punta con datos sintéticos (copia de trabajo): 4 estudios, incluidos 2 del piloto.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from extraccion_paquete import escribir_sinteticos
    with tempfile.TemporaryDirectory() as tmp:
        for i, ciego in (("R0027", {"M02": "D"}), ("R0063", {}), ("R0200", {"Q01": "0", "M11": "E"}), ("R0300", {})):
            escribir_sinteticos(tmp, i, ciego=ciego)
        ids, d2, d3, info = reunir(Path(tmp), None, "trabajo", None, False)
        res = calcular(ids, d2, d3)
        assert ids == ["R0027", "R0063", "R0200", "R0300"] and res["M_3_categorias"]["n_pares"] == 44
        assert res["M_3_categorias"]["solo_recuento"] and res["Q"]["solo_recuento"]  # n = 4 < 5
        assert res["M_3_categorias"]["acuerdos"] == 42 and res["Q"]["acuerdos"] == 43
        assert [c["acuerdos"] for c in res["por_columna_M"] if c["campo"] == "M02"] == [3]
        res_sp = calcular([i for i in ids if i not in ec.PILOTO], d2, d3)
        assert res_sp["ids"] == ["R0200", "R0300"]
        # Un estudio con solo R2 aborta sin --parcial.
        d = Path(tmp) / "extraccion" / "R2"
        (d / "R0400_extraccion.csv").write_text(ec.sintetico_R2("R0400"), encoding="utf-8")
        try:
            reunir(Path(tmp), None, "trabajo", None, False)
            raise AssertionError("debía abortar")
        except SystemExit:
            pass
        assert reunir(Path(tmp), None, "trabajo", None, True)[3]["solo_una_salida"] == ["R0400"]
        texto_md({"version_entradas": "copia", **info, "principal": res, "sin_piloto": res_sp,
                  "procedencia": procedencia()})
        filas_csv("principal", res)
    prueba_git()
    print("Prueba superada: kappa 3 categorías y 2 × 2 contra el cálculo a mano, PABAK y su IC, PI y BI, semilla, "
          "pe = 1 (indefinido), réplicas indefinidas, solo recuento con n < 5 (RS-PI-07), punta a punta, sin piloto, "
          "control de estudios incompletos y «primera versión» tras un `git mv` y una reextracción.")


def prueba_git():
    """«primera versión» y --commit en un repositorio sintético que imita el piloto: v1 añadida, movida con git mv a
    extraccion/_piloto_v1/ y reextraída (v2) en la ruta de siempre, con commits intermedios."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from extraccion_paquete import escribir_sinteticos

    def git(*args):
        subprocess.run(["git", "-C", str(t), *args], check=True, capture_output=True, text=True)

    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        git("init", "-q")
        git("config", "user.email", "prueba@example.invalid")
        git("config", "user.name", "prueba")
        git("config", "core.autocrlf", "false")
        ids = ["R0027", "R0063", "R0105"]
        for i in ids:  # v1: R3 ciego discrepa en M02 en los tres
            escribir_sinteticos(t, i, ciego={"M02": "D"})
        git("add", "-A")
        git("commit", "-q", "-m", "v1")
        v1 = subprocess.run(["git", "-C", str(t), "rev-parse", "HEAD"], capture_output=True, text=True,
                            check=True).stdout.strip()
        (t / "extraccion" / "_piloto_v1").mkdir()
        for f in ("R2", "R3_ciego", "R3_verificacion"):
            git("mv", f"extraccion/{f}", f"extraccion/_piloto_v1/{f}")
        git("commit", "-q", "-m", "mover v1")
        # Tras el git mv, R3_ciego ya no existe en la copia de trabajo: --commit v1 debe listarlo igual.
        assert not (t / "extraccion" / "R3_ciego").exists()
        ids_c, a2, a3, _ = reunir(t, ids, "commit", v1, False)
        assert ids_c == ids and all(a3[i]["M02"] == "D" for i in ids)
        # Sin la v2 en la ruta de siempre, «primera» no encuentra estudios (no lee la v1 de la ruta vieja).
        try:
            reunir(t, ids, "primera", None, False)
            raise AssertionError("debía abortar: no hay v2")
        except SystemExit:
            pass
        # v2 sin commit en la ruta de siempre: «primera» aborta (el último movimiento en git es el borrado).
        for i in ids:  # v2: R3 ciego coincide en todo
            escribir_sinteticos(t, i)
        try:
            cargar(t, "R2", "R0027", "primera", None)
            raise AssertionError("debía abortar: v2 sin commit")
        except SystemExit:
            pass
        git("add", "-A")
        git("commit", "-q", "-m", "v2")
        # Se corrige un archivo v2 después: «primera» sigue siendo el commit «v2», no la v1 ni la corrección.
        p = ec.ruta(t, "R3_ciego", "R0027")
        p.write_text(p.read_text(encoding="utf-8").replace("R0027,M03,E", "R0027,M03,D"), encoding="utf-8")
        git("commit", "-q", "-am", "corrección v2")
        _, b2, b3, _ = reunir(t, ids, "primera", None, False)
        assert all(b3[i]["M02"] == "E" for i in ids) and b3["R0027"]["M03"] == "E"  # v2 primera, sin la v1
        assert cargar(t, "R3_ciego", "R0027", "primera", None)["commit"] != v1
        _, h2, h3, _ = reunir(t, ids, "HEAD", "HEAD", False)
        assert h3["R0027"]["M03"] == "D"
        # La v1 movida: --trabajo sobre una copia con extraccion/ = _piloto_v1/ da lo mismo que --commit v1.
        copia = t / "_copia"
        for f in ("R2", "R3_ciego"):
            shutil.copytree(t / "extraccion" / "_piloto_v1" / f, copia / "extraccion" / f)
        _, c2, c3, _ = reunir(copia, ids, "trabajo", None, False)
        assert calcular(ids, c2, c3) == calcular(ids, a2, a3)


if __name__ == "__main__":
    main()
