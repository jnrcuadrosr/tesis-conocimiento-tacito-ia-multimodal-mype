"""Paquete de adjudicación con rótulos A/B aleatorios y clave diferida (Lab 6, fase 7; modificación 14, paso 4;
auditoría RS-P3-01, -05 y -13).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 _HARNESS/herramientas/rsl/extraccion_paquete.py paquete <ID> [<ID> …] [--rsl <carpeta>]
  … extraccion_paquete.py clave <ID> [<ID> …] [--rsl <carpeta>] [--sin-git]
  … extraccion_paquete.py --prueba

paquete: para cada estudio lee y valida R2 (extraccion/R2/<ID>_extraccion.csv), R3 ciego (R3_ciego/<ID>_ciego.csv) y
  la verificación de R3 (R3_verificacion/<ID>_verificacion.csv) y elige las filas en desacuerdo, en el orden del
  formulario (F, M, Q):
  - F01–F20 que R3 marcó «Corregir valor» (los complementos con «Confirmar» no se adjudican: RS-P3-07);
  - M02–M12 y Q01–Q11 en que el `valor` de R2 y el de R3 ciego difieren (comparación literal tras quitar espacios
    de los extremos; «Límite:» en la evidencia no cuenta).
  Cada fila muestra los dos candidatos (valor, páginas y evidencia; ningún otro campo), rotulados A y B.
  Escribe extraccion/adjudicacion/<ID>_paquete.md (lo que ve el adjudicador; sin decir de quién es cada valor) y
  extraccion/claves/<ID>_clave_AB.sha256 (solo el SHA-256 de la clave; la clave NO se escribe todavía).
  Se niega a sobrescribir. Aborta si una evidencia copiada contiene «Buscado:» (huella de R3; RS-P3-01) y avisa,
  sin abortar, si un valor o una evidencia contiene «R2» o «R3» como palabra (puede ser una métrica, p. ej., R2 = R²;
  hay que comprobar que no identifique al revisor). Si no hay desacuerdos, el paquete lo dice: no hay sesión de
  adjudicación (no hace falta archivo de adjudicación) y la clave queda vacía.
clave: después de versionar extraccion/adjudicacion/<ID>_adjudicacion.csv (comprueba que está en git y sin cambios
  respecto de HEAD; --sin-git lo omite, solo para copias fuera del repositorio), recalcula la clave con las mismas
  entradas y la misma semilla, comprueba que su SHA-256 coincide con <ID>_clave_AB.sha256 y la escribe en
  extraccion/claves/<ID>_clave_AB.csv. Sin desacuerdos no exige el archivo de adjudicación. Se niega a sobrescribir.

Sorteo (reproducible sin depender de qué filas resulten en desacuerdo ni del orden en que se procesen los estudios):
  un único flujo random.Random(20261204) recorre todos los ID posibles en orden ascendente (R0001, R0002, …) y, en
  cada uno, las 42 filas del formulario en el orden F01–F20, M02–M12, Q01–Q11. La fila en la posición j (0–41) del
  estudio Rnnnn usa el valor u = random() número (nnnn − 1) · 42 + j del flujo (contando desde 0). A = R2 si u < 0,5;
  si no, A = R3. Las filas que no están en desacuerdo consumen su número igualmente.
Clave (CSV, LF): id,campo,bloque,sorteo,u,A,B,sha256_R2,sha256_R3 (A y B ∈ {R2, R3}; sha256_* = SHA-256 de los archivos
  de entrada con CRLF→LF; R3 = ciego en M y Q, verificación en F). El .sha256 guarda «<hash>  <ID>_clave_AB.csv».
"""
import argparse
import hashlib
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extraccion_comun as ec  # noqa: E402

CAB_CLAVE = ["id", "campo", "bloque", "sorteo", "u", "A", "B", "sha256_R2", "sha256_R3"]
N_FILAS = len(ec.ORDEN_R2)  # 42


def sorteos(id_):
    """Los 42 valores u del estudio (posiciones (n−1)·42 … (n−1)·42 + 41 del flujo random.Random(20261204))."""
    n = int(id_[1:])
    rng = random.Random(ec.SEMILLA)
    for _ in range((n - 1) * N_FILAS):
        rng.random()
    base = (n - 1) * N_FILAS
    return [(base + j, rng.random()) for j in range(N_FILAS)]


def entradas(rsl, id_):
    r2 = ec.leer(rsl, "R2", id_)
    r3c = ec.leer(rsl, "R3_ciego", id_)
    r3v = ec.leer(rsl, "R3_verificacion", id_)
    problemas = [f"{f}: {d['problema']}" for f, d in (("R2", r2), ("R3_ciego", r3c), ("R3_verificacion", r3v))
                 if d["problema"]]
    if problemas:
        ec.abortar(f"{id_} tiene filas PROBLEMA; se resuelven antes de adjudicar.", problemas)
    err, avisos = ec.cruzar_verificacion(r2, r3v)
    if err:
        ec.abortar(f"{id_}: la verificación de R3 no casa con R2.", err)
    for a in avisos:
        print(f"AVISO: {a}", file=sys.stderr)
    return r2, r3c, r3v


def desacuerdos(r2, r3c, r3v):
    """[(campo, candidato_R2, candidato_R3)] en el orden del formulario; candidato = (valor, paginas, evidencia)."""
    out = []
    for c in ec.ORDEN_R2:
        a = r2["filas"][c]
        c2 = (a["valor"], a["paginas"], a["evidencia"])
        if c in ec.CAMPOS_F:
            v = r3v["filas"][c]
            if v["marca"] == "Corregir valor":
                out.append((c, c2, (v["valor_R3"], v["paginas_R3"], v["evidencia_R3"])))
        else:
            b = r3c["filas"][c]
            if a["valor"] != b["valor"]:
                out.append((c, c2, (b["valor"], b["paginas"], b["evidencia"])))
    return out


def bloque(c):
    return c[0]


def clave_texto(id_, filas, r2, r3c, r3v):
    u = dict(zip(ec.ORDEN_R2, sorteos(id_)))
    lineas = []
    for c, _, _ in filas:
        k, x = u[c]
        a_es_r2 = x < 0.5
        sha3 = r3v["sha256_lf"] if c in ec.CAMPOS_F else r3c["sha256_lf"]
        lineas.append([id_, c, bloque(c), str(k), repr(x), "R2" if a_es_r2 else "R3", "R3" if a_es_r2 else "R2",
                       r2["sha256_lf"], sha3])
    return ec.csv_texto(CAB_CLAVE, lineas)


def sha_texto(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def _linea(t):
    return " ".join((t or "").split())


def paquete_md(id_, filas, clave):
    filas_clave = {f[1]: f for f in (ln.split(",") for ln in clave.strip().split("\n")[1:])}
    n = {b: sum(bloque(c) == b for c, _, _ in filas) for b in "FMQ"}
    lin = [f"# Paquete de adjudicación · {id_}", "",
           f"- Texto completo: `texto_completo/{id_}.pdf` (página = número de página del archivo).",
           f"- Filas en desacuerdo: {len(filas)} (F: {n['F']} · M: {n['M']} · Q: {n['Q']}).", ""]
    if not filas:
        lin += ["**Sin filas en desacuerdo: no hay sesión de adjudicación para este estudio.**", ""]
        return "\n".join(lin)
    lin += ["- Para cada fila hay dos candidatos, A y B, en orden aleatorio. Elige A, B o Tercero según el formulario.",
            f"- Salida: `extraccion/adjudicacion/{id_}_adjudicacion.csv`, cabecera "
            "`id,campo,eleccion,valor_final,paginas,evidencia,motivo`, una fila por campo, en este orden: "
            + ", ".join(c for c, _, _ in filas) + ".", ""]
    for c, cand2, cand3 in filas:
        lado = filas_clave[c][5]
        a, b = (cand2, cand3) if lado == "R2" else (cand3, cand2)
        lin += [f"## {c} · {ec.NOMBRES[c]}", ""]
        for rot, (v, p, e) in (("A", a), ("B", b)):
            lin += [f"**{rot}**", "", f"- Valor: {_linea(v)}", f"- Páginas: {_linea(p)}", f"- Evidencia: {_linea(e)}", ""]
    return "\n".join(lin)


def comprobar_huellas(id_, filas):
    err, avisos = [], []
    for c, a, b in filas:
        for v, p, e in (a, b):
            for t in (v, p, e):
                if "Buscado:" in t:
                    err.append(f"{id_}, {c}: un candidato contiene «Buscado:» («{_linea(t)[:80]}»)")
                if re.search(r"(?<![A-Za-z0-9])R[23](?![A-Za-z0-9])", t):
                    avisos.append(f"{id_}, {c}: un candidato contiene «R2» o «R3» como palabra («{_linea(t)[:80]}»); "
                                  f"comprueba que sea del PDF y no identifique al revisor")
    return err, avisos


def rutas(rsl, id_):
    a = Path(rsl) / "extraccion"
    return (a / "adjudicacion" / f"{id_}_paquete.md", a / "claves" / f"{id_}_clave_AB.sha256",
            a / "claves" / f"{id_}_clave_AB.csv", a / "adjudicacion" / f"{id_}_adjudicacion.csv")


def cmd_paquete(rsl, ids):
    for i in ids:
        ec.comprobar_salidas(rutas(rsl, i)[:3], False)
    hechos = []
    for i in ids:
        r2, r3c, r3v = entradas(rsl, i)
        filas = desacuerdos(r2, r3c, r3v)
        err, avisos = comprobar_huellas(i, filas)
        if err:
            ec.abortar(f"{i}: huella del revisor en el paquete (RS-P3-01); corrige la salida de origen, no el paquete.", err)
        for a in avisos:
            print(f"AVISO: {a}", file=sys.stderr)
        clave = clave_texto(i, filas, r2, r3c, r3v)
        md = paquete_md(i, filas, clave)
        assert not re.search(r"(?<![A-Za-z0-9])R[23](?![A-Za-z0-9])", paquete_md(i, [(c, ("", "", ""), ("", "", ""))
                                                                              for c, _, _ in filas], clave))
        hechos.append((i, filas, clave, md))
    for i, filas, clave, md in hechos:
        pm, ps, _, _ = rutas(rsl, i)
        ec.escribir_texto(pm, md)
        ec.escribir_texto(ps, f"{sha_texto(clave)}  {i}_clave_AB.csv\n")
        print(f"{i}: {len(filas)} filas en desacuerdo → {pm} y {ps} (clave sin escribir)")


def versionado_sin_cambios(p):
    top = ec.raiz_git(p.parent)
    rel = p.resolve().relative_to(Path(top).resolve()).as_posix()
    r1 = subprocess.run(["git", "-C", top, "ls-files", "--error-unmatch", "--", rel], capture_output=True)
    r2 = subprocess.run(["git", "-C", top, "diff", "--quiet", "HEAD", "--", rel], capture_output=True)
    return r1.returncode == 0 and r2.returncode == 0


def cmd_clave(rsl, ids, sin_git):
    hechos = []
    for i in ids:
        pm, ps, pc, pa = rutas(rsl, i)
        ec.comprobar_salidas([pc], False)
        if not ps.is_file():
            ec.abortar(f"{i}: no existe {ps}; genera antes el paquete.")
        r2, r3c, r3v = entradas(rsl, i)
        filas = desacuerdos(r2, r3c, r3v)
        if filas:
            if not pa.is_file():
                ec.abortar(f"{i}: no existe {pa}; la clave se escribe después de la adjudicación.")
            if not sin_git and not versionado_sin_cambios(pa):
                ec.abortar(f"{i}: {pa} no está versionado o tiene cambios sin commit; haz commit antes de escribir la clave.")
        clave = clave_texto(i, filas, r2, r3c, r3v)
        esperado = ps.read_text(encoding="utf-8").split()[0]
        if sha_texto(clave) != esperado:
            ec.abortar(f"{i}: el SHA-256 de la clave recalculada no coincide con {ps.name} (¿cambiaron las salidas de "
                       f"R2 o R3 desde el paquete?).")
        hechos.append((pc, clave))
    for pc, clave in hechos:
        ec.escribir_texto(pc, clave)
        print(f"Clave escrita y comprobada: {pc}")


def leer_clave(rsl, id_):
    """Clave ya escrita, comprobada contra su .sha256. {campo: fila}."""
    _, ps, pc, _ = rutas(rsl, id_)
    if not pc.is_file() or not ps.is_file():
        ec.abortar(f"{id_}: falta {pc} o {ps} (corre «extraccion_paquete.py clave {id_}» tras versionar la adjudicación).")
    texto = pc.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")
    if sha_texto(texto) != ps.read_text(encoding="utf-8").split()[0]:
        ec.abortar(f"{id_}: {pc.name} no coincide con {ps.name}.")
    import csv
    import io
    return {r["campo"]: r for r in csv.DictReader(io.StringIO(texto))}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("orden", nargs="?", choices=["paquete", "clave"])
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--rsl")
    ap.add_argument("--sin-git", action="store_true")
    ap.add_argument("--prueba", action="store_true")
    a = ap.parse_args()
    if a.prueba:
        return prueba()
    if not a.orden or not a.ids:
        ap.error("indica «paquete» o «clave» y uno o más IDs")
    for i in a.ids:
        if not ec.RX_ID.match(i):
            ec.abortar(f"ID «{i}» no tiene la forma Rnnnn.")
    ids = sorted(set(a.ids))
    rsl = ec.carpeta_rsl(a.rsl)
    if a.orden == "paquete":
        cmd_paquete(rsl, ids)
    else:
        cmd_clave(rsl, ids, a.sin_git)


# ---------------------------------------------------------------- prueba

def escribir_sinteticos(base, id_, r2=None, ciego=None, verif=None):
    """Escribe R2, R3 ciego y verificación sintéticos. ciego: {campo: valor o (valor, pags, evid)}; verif: {campo: (marca, valor_R3, pags,
    evid)}."""
    e = Path(base) / "extraccion"
    for d in ("R2", "R3_ciego", "R3_verificacion"):
        (e / d).mkdir(parents=True, exist_ok=True)
    texto_r2 = r2 or ec.sintetico_R2(id_)
    (e / "R2" / f"{id_}_extraccion.csv").write_text(texto_r2, encoding="utf-8")
    import csv
    import io
    filas_r2 = {r["campo"]: r for r in csv.DictReader(io.StringIO(texto_r2))}
    ciego = ciego or {}
    filas_c = []
    for c in ec.CAMPOS_M + ec.CAMPOS_Q:
        x = ciego.get(c, filas_r2[c]["valor"])
        filas_c.append([id_, c, *x] if isinstance(x, tuple) else [id_, c, x, "p. 2", '"Synthetic quote one"'])
    (e / "R3_ciego" / f"{id_}_ciego.csv").write_text(ec.csv_texto(ec.CAB_BASICA, filas_c), encoding="utf-8")
    verif = verif or {}
    filas_v = []
    for c in ec.CAMPOS_F:
        m, v, p, ev = verif.get(c, ("Confirmar", "", "", ""))
        comp = ev[len("COMP:"):] if ev.startswith("COMP:") else ""
        if comp:
            ev = ""
        filas_v.append([id_, c, m, v, p, ev, "", "" if m == "Confirmar" else "motivo sintético", comp])
    (e / "R3_verificacion" / f"{id_}_verificacion.csv").write_text(
        ec.csv_texto(ec.CABECERAS["R3_verificacion"], filas_v), encoding="utf-8")


def prueba():
    # 1) Semilla: el flujo random.Random(20261204) es el fijado (valores de Python 3, Mersenne Twister).
    u1 = sorteos("R0001")
    assert u1[0] == (0, 0.730603266434836) and u1[1] == (1, 0.007834668104850895)
    assert u1[2][1] == 0.08283943834984364 and u1[3][1] == 0.76992949971846
    r = random.Random(ec.SEMILLA)
    seq = [r.random() for _ in range(42 * 3)]
    assert [x for _, x in sorteos("R0003")] == seq[84:126] and sorteos("R0003")[0][0] == 84
    with tempfile.TemporaryDirectory() as tmp:
        escribir_sinteticos(tmp, "R0001", ciego={"M03": "D", "Q06": "0"},
                            verif={"F05": ("Corregir valor", "Caso", "p. 3", '"case study"'),
                                   "F06": ("Corregir página o evidencia", "", "p. 4", '"welding"'),
                                   "F13": ("Confirmar", "", "", "COMP:Complemento: Otro 2024; valor: español; p. 2")})
        escribir_sinteticos(tmp, "R0002")
        cmd_paquete(tmp, ["R0001", "R0002"])
        pm, ps, pc, pa = rutas(tmp, "R0001")
        md = pm.read_text(encoding="utf-8")
        assert [ln[3:6] for ln in md.splitlines() if ln.startswith("## ")] == ["F05", "M03", "Q06"]
        assert not re.search(r"(?<![A-Za-z0-9])R[23](?![A-Za-z0-9])", md) and "motivo sintético" not in md
        assert not (Path(tmp) / "extraccion" / "adjudicacion" / "R0001_clave_AB.csv").exists() and not pc.exists()
        # A/B según el sorteo: F05 es la posición 4, M03 la 21 y Q06 la 36 de R0001.
        esperado = {c: ("R2" if u1[j][1] < 0.5 else "R3") for j, c in enumerate(ec.ORDEN_R2)}
        bloques_md = md.split("## ")[1:]
        for blq in bloques_md:
            c = blq[:3]
            val_a = blq.split("**A**")[1].split("- Valor: ")[1].split("\n")[0]
            r2_val = {"F05": "Ciencia del diseño", "M03": "E", "Q06": "1"}[c]
            assert (val_a == r2_val) == (esperado[c] == "R2"), (c, val_a, esperado[c])
        assert "Sin filas en desacuerdo" in rutas(tmp, "R0002")[0].read_text(encoding="utf-8")
        # 2) Se niega a sobrescribir el paquete.
        try:
            cmd_paquete(tmp, ["R0001"])
            raise AssertionError("debía negarse a sobrescribir")
        except SystemExit:
            pass
        # 3) Clave: exige la adjudicación; luego coincide con el .sha256 y se niega a sobrescribir.
        try:
            cmd_clave(tmp, ["R0001"], True)
            raise AssertionError("debía exigir la adjudicación")
        except SystemExit:
            pass
        pa.write_text("id,campo,eleccion,valor_final,paginas,evidencia,motivo\n", encoding="utf-8")
        cmd_clave(tmp, ["R0001", "R0002"], True)
        k = leer_clave(tmp, "R0001")
        assert list(k) == ["F05", "M03", "Q06"] and k["F05"]["sorteo"] == "4" and k["F05"]["A"] == esperado["F05"]
        assert leer_clave(tmp, "R0002") == {}
        # 4) Si cambia una salida de origen tras el paquete, la clave no coincide y aborta.
        escribir_sinteticos(tmp, "R0003", ciego={"M02": "D"})
        cmd_paquete(tmp, ["R0003"])
        (Path(tmp) / "extraccion" / "adjudicacion" / "R0003_adjudicacion.csv").write_text("x", encoding="utf-8")
        escribir_sinteticos(tmp, "R0003", ciego={"M02": "N"})
        try:
            cmd_clave(tmp, ["R0003"], True)
            raise AssertionError("debía abortar por SHA-256 distinto")
        except SystemExit:
            pass
        # 5) «Buscado:» en una evidencia aborta el paquete.
        escribir_sinteticos(tmp, "R0004", ciego={"M02": ("N", "pp. 1-4", "Ausencia: voz. Buscado: speech")})
        try:
            cmd_paquete(tmp, ["R0004"])
            raise AssertionError("debía abortar por «Buscado:»")
        except SystemExit:
            pass
        # 6) Validación estricta: marca no admitida.
        escribir_sinteticos(tmp, "R0005", verif={"F01": ("Corregir", "x", "p. 1", '"x"')})
        try:
            cmd_paquete(tmp, ["R0005"])
            raise AssertionError("debía abortar por marca no admitida")
        except SystemExit:
            pass
    print("Prueba superada: semilla y posiciones del sorteo, filas en desacuerdo (F «Corregir valor», M y Q), "
          "complemento sin adjudicar, rótulos A/B según la clave, paquete sin rastros, sin desacuerdos, clave diferida "
          "y comprobada, negativa a sobrescribir, cambio de origen, «Buscado:» y marca no admitida.")


if __name__ == "__main__":
    main()
