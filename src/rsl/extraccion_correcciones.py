"""Proporción de filas F corregidas por R3 (Lab 6, fase 7; modificación 14; plan EST-AC-09; RS-P3-07 y -08).
Solo descriptivo, sin IC: describe cuánto cambió R3 a R2, no una tasa de error (R3 es el mismo modelo).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 _HARNESS/herramientas/rsl/extraccion_correcciones.py [opciones]
  … extraccion_correcciones.py --prueba
Opciones: --version HEAD | --version primera | --commit <hash> | --trabajo (igual que extraccion_acuerdo.py; por
  defecto HEAD: aborta si una entrada tiene cambios sin commit) · --ids <ID> … · --rsl <carpeta> ·
  --salida <base> (por defecto extraccion/acuerdo/correcciones_R3_F) · --sobrescribir.
Entradas por estudio: R2 (filas F) y la verificación de R3 (extraccion/R3_verificacion/<ID>_verificacion.csv), en la
  versión pedida; si existen, en la copia de trabajo: extraccion/citas/<ID>_citas.csv (debe ser de la misma versión
  de R2: se compara sha256_fuente) y, para las filas «Corregir valor», la adjudicación con su clave
  (extraccion/claves/<ID>_clave_AB.csv, comprobada contra su .sha256).
Qué informa:
- Conjunto principal (todos los estudios: 400 = 20 × 20 si están los 20) y sin el piloto (R0027, R0063, R0105;
  340 = 17 × 20). Denominador = estudios presentes × 20; si no son 20 (o 17), se avisa.
- Recuento y proporción de «Corregir valor», «Corregir página o evidencia» y cualquiera de las dos; por campo
  (x/n estudios) y distribución por estudio (mínimo, mediana, máximo de filas corregidas).
- Complementos (regla 8): «Complemento: …» y «Complemento no recuperado»; filas F de R2 con «Remite a:».
- Citas de R2 en F: filas con alguna cita «no hallada» y con alguna «hallada en otra página», y cuántas de ellas
  corrigió R3 (cualquier marca de corrección).
- «Corregir valor» adjudicadas: a favor de R2, de R3 o de un tercer valor (si ya hay clave y adjudicación).
Un estudio con fila PROBLEMA en R2 o en la verificación queda fuera y se lista.
Salidas: <base>.csv (conjunto,nivel,campo_o_id,n,corregir_valor,corregir_pagina_evidencia,cualquiera,proporcion),
  <base>.md y <base>.json (con procedencia).
"""
import argparse
import csv
import json
import statistics
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extraccion_comun as ec  # noqa: E402
from extraccion_acuerdo import cargar, listar, procedencia  # noqa: E402

CAB = ["conjunto", "nivel", "campo_o_id", "n", "corregir_valor", "corregir_pagina_evidencia", "cualquiera", "proporcion"]
CV, CP = "Corregir valor", "Corregir página o evidencia"


def estado_citas(rsl, id_, sha_r2):
    """{campo F: set(estados)} de las citas de R2, o None si no hay comprobación vigente."""
    p = Path(rsl) / "extraccion" / "citas" / f"{id_}_citas.csv"
    if not p.is_file():
        return None
    with p.open(encoding="utf-8", newline="") as f:
        filas = [r for r in csv.DictReader(f) if r["fuente"] == "R2" and r["campo"] in ec.CAMPOS_F]
    if not filas or any(r["sha256_fuente"] != sha_r2 for r in filas):
        return None
    out = {}
    for r in filas:
        e = "hallada en otra página" if r["estado"].startswith("hallada en otra") else r["estado"]
        out.setdefault(r["campo"], set()).add(e)
    return out


def adjudicadas(rsl, id_, campos_cv):
    """{campo: 'R2'|'R3'|'tercero'} de las filas «Corregir valor», o None si aún no hay clave o adjudicación."""
    from extraccion_paquete import leer_clave, rutas
    _, ps, pc, pa = rutas(rsl, id_)
    if not campos_cv or not pc.is_file() or not pa.is_file():
        return None
    clave = leer_clave(rsl, id_)
    adj = ec.leer(rsl, "adjudicacion", id_)
    out = {}
    for c in campos_cv:
        if c not in adj["filas"] or c not in clave:
            ec.abortar(f"{id_}, {c}: falta en la adjudicación o en la clave.")
        e = adj["filas"][c]["eleccion"]
        out[c] = "tercero" if e == "Tercero" else clave[c][e]
    return out


def resumen(nombre, ids, datos):
    n = len(ids)
    filas, por_campo, por_estudio = [], {}, {}
    for c in ec.CAMPOS_F:
        cv = sum(datos[i]["ver"][c]["marca"] == CV for i in ids)
        cp = sum(datos[i]["ver"][c]["marca"] == CP for i in ids)
        por_campo[c] = {"n": n, "corregir_valor": cv, "corregir_pagina_evidencia": cp}
        filas.append([nombre, "campo", c, n, cv, cp, cv + cp, (cv + cp) / n])
    for i in ids:
        cv = sum(datos[i]["ver"][c]["marca"] == CV for c in ec.CAMPOS_F)
        cp = sum(datos[i]["ver"][c]["marca"] == CP for c in ec.CAMPOS_F)
        por_estudio[i] = {"corregir_valor": cv, "corregir_pagina_evidencia": cp, "cualquiera": cv + cp}
        filas.append([nombre, "estudio", i, 20, cv, cp, cv + cp, (cv + cp) / 20])
    tcv = sum(v["corregir_valor"] for v in por_estudio.values())
    tcp = sum(v["corregir_pagina_evidencia"] for v in por_estudio.values())
    den = 20 * n
    filas.insert(0, [nombre, "total", "", den, tcv, tcp, tcv + tcp, (tcv + tcp) / den])
    dist = [v["cualquiera"] for v in por_estudio.values()]
    comp = sum(datos[i]["ver"][c]["complemento"].startswith("Complemento:") for i in ids for c in ec.CAMPOS_F)
    no_rec = sum(datos[i]["ver"][c]["complemento"] == "Complemento no recuperado" for i in ids for c in ec.CAMPOS_F)
    remite = sum(datos[i]["r2"][c]["evidencia"].startswith("Remite a:") for i in ids for c in ec.CAMPOS_F)
    citas = {"estudios_sin_comprobacion_vigente": [i for i in ids if datos[i]["citas"] is None]}
    for est in ("no hallada", "hallada en otra página"):
        filas_est = [(i, c) for i in ids if datos[i]["citas"] for c, s in datos[i]["citas"].items() if est in s]
        citas[est] = {"filas": len(filas_est),
                      "corregidas_por_R3": sum(datos[i]["ver"][c]["marca"] != "Confirmar" for i, c in filas_est)}
    adj = {"R2": 0, "R3": 0, "tercero": 0, "pendientes": 0}
    for i in ids:
        cvs = [c for c in ec.CAMPOS_F if datos[i]["ver"][c]["marca"] == CV]
        a = datos[i]["adj"]
        if a is None:
            adj["pendientes"] += len(cvs)
        else:
            for c in cvs:
                adj[a[c]] += 1
    return filas, {"ids": ids, "n_estudios": n, "denominador": den, "corregir_valor": tcv,
                   "corregir_pagina_evidencia": tcp, "proporcion_corregir_valor": tcv / den,
                   "proporcion_corregir_pagina_evidencia": tcp / den, "proporcion_cualquiera": (tcv + tcp) / den,
                   "por_estudio_min_mediana_max": [min(dist), statistics.median(dist), max(dist)],
                   "por_campo": por_campo, "por_estudio": por_estudio,
                   "complementos": comp, "complemento_no_recuperado": no_rec, "R2_remite_a_en_F": remite,
                   "citas_R2_en_F": citas, "corregir_valor_adjudicadas": adj}


def reunir(rsl, ids, modo, commit):
    con = sorted(set(listar(rsl, "R3_verificacion", modo, commit)) & set(listar(rsl, "R2", modo, commit)))
    if ids:
        faltan = [i for i in ids if i not in con]
        if faltan:
            ec.abortar("estudios sin R2 o sin verificación de R3 en esa versión:", faltan)
        con = sorted(ids)
    datos, problemas, entradas = {}, [], {}
    for i in con:
        r2 = cargar(rsl, "R2", i, modo, commit)
        ver = cargar(rsl, "R3_verificacion", i, modo, commit)
        entradas[i] = {"R2": [r2["sha256_lf"], r2["commit"]], "R3_verificacion": [ver["sha256_lf"], ver["commit"]]}
        if r2["problema"] or ver["problema"]:
            problemas.append(f"{i}: {r2['problema'] or ''} {ver['problema'] or ''}".strip())
            continue
        err, avisos = ec.cruzar_verificacion(r2, ver)
        if err:
            ec.abortar(f"{i}: la verificación no casa con R2.", err)
        for a in avisos:
            print(f"AVISO: {a}", file=sys.stderr)
        cvs = [c for c in ec.CAMPOS_F if ver["filas"][c]["marca"] == CV]
        datos[i] = {"r2": r2["filas"], "ver": ver["filas"], "citas": estado_citas(rsl, i, r2["sha256_lf"]),
                    "adj": adjudicadas(rsl, i, cvs)}
    if not datos:
        ec.abortar("ningún estudio con R2 y verificación de R3 utilizables.")
    return datos, problemas, entradas


def pct(x):
    return f"{100 * x:.1f} %".replace(".", ",")


def texto_md(res):
    lin = ["# Filas F corregidas por R3 (Lab 6, fase 7)", "",
           "Generado por `extraccion_correcciones.py` (modificación 14; EST-AC-09). Solo descriptivo, sin IC: la "
           "proporción describe cuánto cambió R3 a R2; no es una tasa de error, porque R3 es el mismo modelo.", "",
           f"- Versión de las entradas: {res['version_entradas']} · fuera por PROBLEMA: "
           f"{'; '.join(res['con_PROBLEMA']) or 'ninguno'} · {res['procedencia']['fecha']}", ""]
    for nombre in ("principal", "sin_piloto"):
        r = res.get(nombre)
        if not r:
            continue
        esperado = 400 if nombre == "principal" else 340
        lin += [f"## {'Todos los estudios' if nombre == 'principal' else 'Sin el piloto (R0027, R0063, R0105)'} "
                f"(n = {r['n_estudios']}; {r['denominador']} filas)", ""]
        if r["denominador"] != esperado:
            lin += [f"**Aviso:** el denominador previsto es {esperado}; aquí hay {r['denominador']} filas "
                    f"({r['n_estudios']} estudios).", ""]
        lin += [f"- «Corregir valor»: {r['corregir_valor']}/{r['denominador']} ({pct(r['proporcion_corregir_valor'])})",
                f"- «Corregir página o evidencia»: {r['corregir_pagina_evidencia']}/{r['denominador']} "
                f"({pct(r['proporcion_corregir_pagina_evidencia'])})",
                f"- Cualquiera de las dos: {r['corregir_valor'] + r['corregir_pagina_evidencia']}/{r['denominador']} "
                f"({pct(r['proporcion_cualquiera'])})",
                "- Filas corregidas por estudio (mínimo, mediana, máximo): "
                + ", ".join(str(x).replace(".", ",") for x in r["por_estudio_min_mediana_max"]),
                f"- Complementos: {r['complementos']} · «Complemento no recuperado»: {r['complemento_no_recuperado']} · "
                f"filas F de R2 con «Remite a:»: {r['R2_remite_a_en_F']}"]
        c = r["citas_R2_en_F"]
        lin.append(f"- Citas de R2 en F: filas con alguna cita no hallada {c['no hallada']['filas']} (corregidas por R3: "
                   f"{c['no hallada']['corregidas_por_R3']}); con alguna hallada en otra página "
                   f"{c['hallada en otra página']['filas']} (corregidas: {c['hallada en otra página']['corregidas_por_R3']})"
                   + (f"; sin comprobación de citas vigente: {', '.join(c['estudios_sin_comprobacion_vigente'])}"
                      if c["estudios_sin_comprobacion_vigente"] else ""))
        a = r["corregir_valor_adjudicadas"]
        lin += [f"- «Corregir valor» adjudicadas: a favor de R2 {a['R2']} · de R3 {a['R3']} · tercer valor "
                f"{a['tercero']} · pendientes {a['pendientes']}", ""]
        if nombre == "principal":
            lin += ["| Campo | Corregir valor | Corregir página o evidencia |", "|---|---|---|"]
            for campo, v in r["por_campo"].items():
                lin.append(f"| {campo} · {ec.NOMBRES[campo]} | {v['corregir_valor']}/{v['n']} | "
                           f"{v['corregir_pagina_evidencia']}/{v['n']} |")
            lin += ["", "| Estudio | Corregir valor | Corregir página o evidencia |", "|---|---|---|"]
            for i, v in r["por_estudio"].items():
                lin.append(f"| {i} | {v['corregir_valor']}/20 | {v['corregir_pagina_evidencia']}/20 |")
            lin.append("")
    return "\n".join(lin) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--version", choices=["HEAD", "primera"])
    g.add_argument("--commit")
    g.add_argument("--trabajo", action="store_true")
    ap.add_argument("--ids", nargs="+")
    ap.add_argument("--rsl")
    ap.add_argument("--salida")
    ap.add_argument("--sobrescribir", action="store_true")
    ap.add_argument("--prueba", action="store_true")
    a = ap.parse_args()
    if a.prueba:
        return prueba()
    rsl = ec.carpeta_rsl(a.rsl)
    modo, commit = (("trabajo", None) if a.trabajo else ("commit", a.commit) if a.commit else
                    ("primera", None) if a.version == "primera" else ("HEAD", "HEAD"))
    base = Path(a.salida) if a.salida else rsl / "extraccion" / "acuerdo" / "correcciones_R3_F"
    salidas = [base.with_name(base.name + s) for s in (".csv", ".md", ".json")]
    ec.comprobar_salidas(salidas, a.sobrescribir)
    res, filas = calcular(rsl, a.ids, modo, commit)
    ec.escribir_csv(salidas[0], CAB, filas)
    ec.escribir_texto(salidas[1], texto_md(res))
    ec.escribir_texto(salidas[2], json.dumps(res, ensure_ascii=False, indent=2) + "\n")
    p = res["principal"]
    print(f"{p['n_estudios']} estudios: Corregir valor {p['corregir_valor']}/{p['denominador']}, Corregir página o "
          f"evidencia {p['corregir_pagina_evidencia']}/{p['denominador']}. Escrito: {', '.join(map(str, salidas))}")


def calcular(rsl, ids, modo, commit):
    datos, problemas, entradas = reunir(rsl, ids, modo, commit)
    todos = sorted(datos)
    f1, r1 = resumen("principal", todos, datos)
    res = {"version_entradas": modo if modo != "commit" else f"commit {commit}", "con_PROBLEMA": problemas,
           "entradas": entradas, "principal": r1}
    filas = f1
    resto = [i for i in todos if i not in ec.PILOTO]
    if resto and len(resto) < len(todos):
        f2, r2 = resumen("sin_piloto", resto, datos)
        res["sin_piloto"] = r2
        filas += f2
    res["procedencia"] = procedencia()
    return res, filas


def prueba():
    from extraccion_paquete import escribir_sinteticos
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        escribir_sinteticos(t, "R0027", verif={"F05": (CV, "Caso", "p. 3", '"case"'), "F06": (CP, "", "p. 4", '"w"')})
        escribir_sinteticos(t, "R0100", verif={"F13": ("Confirmar", "", "", "COMP:Complemento: X 2024; valor: inglés")})
        escribir_sinteticos(t, "R0200", verif={"F01": (CV, "Otro", "p. 1", '"o"'), "F02": (CV, "2023", "p. 1", '"2023"'),
                                               "F03": (CP, "", "p. 9", '"x"')})
        # Citas de R2 sintéticas para R0200: F01 no hallada (corregida), F04 no hallada (no corregida).
        import extraccion_comun as e2
        sha = e2.sha256_lf((t / "extraccion" / "R2" / "R0200_extraccion.csv").read_bytes())
        filas = [["R2", "R0200", c, 1, "q", "p. 1", "no hallada" if c in ("F01", "F04") else "hallada", "", "", sha]
                 for c in ec.CAMPOS_F]
        e2.escribir_csv(t / "extraccion" / "citas" / "R0200_citas.csv",
                        ["fuente", "id", "campo", "n_cita", "cita", "paginas_indicadas", "estado", "paginas_halladas",
                         "nota", "sha256_fuente"], filas)
        res, filas = calcular(t, None, "trabajo", None)
        p = res["principal"]
        assert p["denominador"] == 60 and p["corregir_valor"] == 3 and p["corregir_pagina_evidencia"] == 2
        assert p["por_estudio_min_mediana_max"] == [0, 2, 3] and p["complementos"] == 1
        assert p["por_campo"]["F05"] == {"n": 3, "corregir_valor": 1, "corregir_pagina_evidencia": 0}
        assert p["citas_R2_en_F"]["no hallada"] == {"filas": 2, "corregidas_por_R3": 1}
        assert p["citas_R2_en_F"]["estudios_sin_comprobacion_vigente"] == ["R0027", "R0100"]
        assert p["corregir_valor_adjudicadas"]["pendientes"] == 3
        s = res["sin_piloto"]
        assert s["denominador"] == 40 and s["corregir_valor"] == 2 and s["ids"] == ["R0100", "R0200"]
        assert filas[0] == ["principal", "total", "", 60, 3, 2, 5, 5 / 60]
        assert "previsto es 400" in texto_md(res)
        # Una verificación incoherente con R2 («Corregir valor» con el mismo valor) aborta.
        escribir_sinteticos(t, "R0300", verif={"F02": (CV, "2024", "p. 1", '"x"')})
        try:
            calcular(t, None, "trabajo", None)
            raise AssertionError("debía abortar")
        except SystemExit:
            pass
    print("Prueba superada: recuentos sobre el total y sin piloto, por campo y por estudio, distribución, "
          "complementos, citas no halladas corregidas, adjudicaciones pendientes y verificación incoherente.")


if __name__ == "__main__":
    main()
