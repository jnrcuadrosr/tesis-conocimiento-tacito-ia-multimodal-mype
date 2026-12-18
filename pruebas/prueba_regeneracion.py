"""Prueba de regeneración: vuelve a calcular los datos finales, el acuerdo, la coherencia y los cuadros de la
síntesis de la revisión sistemática y comprueba que salen iguales a los versionados.

Uso (desde la raíz del repositorio, con el entorno de requirements.txt):
  python -I -X utf8 pruebas/prueba_regeneracion.py [--conservar] [--sin-autopruebas]

Qué hace:
1. Copia rsl/ y src/ a una carpeta temporal del sistema (nunca escribe dentro del repositorio).
2. En la copia, aparta a referencia/ cada salida versionada que la cadena vuelve a escribir (así un paso que no
   escriba nada no pasa por bueno) y ejecuta, en este orden (cada salida alimenta a la siguiente):
   a. src/rsl/extraccion_final.py --trabajo        → extraccion/final/ (valores finales, matriz, calidad, robustez,
                                                     adjudicaciones; aplica la capa correcciones_coherencia.csv)
   b. src/rsl/extraccion_coherencia.py --final      → extraccion/coherencia/coherencia_final.{csv,md}
   c. src/rsl/extraccion_acuerdo.py --trabajo       → extraccion/acuerdo/acuerdo_ciego_R2_R3 (bootstrap, semilla
                                                     20261204, B = 2000) y la sensibilidad sin los 3 del piloto
   d. src/rsl/extraccion_acuerdo.py (piloto v1)     → extraccion/acuerdo/acuerdo_piloto_v1 (n = 3, solo recuento)
   e. src/rsl/extraccion_correcciones.py --trabajo  → extraccion/acuerdo/correcciones_R3_F
   f. rsl/sintesis/sintesis_tablas.py               → sintesis/sintesis_tablas.{md,csv} (con sus comprobaciones)
3. Compara cada salida con su referencia, sin los CR (forma LF):
   - .csv: idénticos byte a byte;
   - .md y .json: idénticos salvo la procedencia de la ejecución, que cambia por diseño: la versión de las entradas
     («HEAD» en el repositorio de la investigación, «trabajo» aquí), el commit de git, la marca de «cambios sin
     commit» y la fecha y hora. Esas líneas o claves se enmascaran y se listan.
4. Salvo --sin-autopruebas, corre además las autopruebas (--prueba) de los cinco scripts de extracción, que
   generan sus propios datos sintéticos (necesitan git en el PATH).
PASA = la última línea dice «PRUEBA DE REGENERACIÓN: PASA» y el código de salida es 0; si no, 1.
--conservar deja la carpeta temporal y muestra su ruta.

Lo que no regenera, y por qué (README, «Reproducibilidad»): la búsqueda, la deduplicación y la hoja de cribado
(necesitan las exportaciones de las bases, con resúmenes de terceros), los acuerdos del cribado (necesitan las hojas
de R1) y la comprobación de citas (necesita los PDF de los estudios).
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PILOTO = ["R0027", "R0063", "R0105"]

# Procedencia de la ejecución (cambia por diseño): se enmascara al comparar.
MD_LINEAS = [re.compile(r"^- Versión de las entradas: .*$"), re.compile(r"^- Fecha: .*$")]
MD_SUSTITUCIONES = [(re.compile(r"\b[0-9a-f]{40}\b"), "<commit>"), (re.compile(r"copia de trabajo"), "<commit>")]
JSON_CLAVES = {"version_entradas", "commit", "script_commit", "script_con_cambios_sin_commit", "fecha"}
SHA256 = re.compile(r"^[0-9a-f]{64}$")
COMMIT = re.compile(r"^[0-9a-f]{40}$")


def correr(args, cwd):
    print("  $ python " + " ".join(str(a) for a in args), flush=True)
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", *map(str, args)], cwd=cwd, capture_output=True,
                       text=True, encoding="utf-8", env={**__import__("os").environ, "PYTHONDONTWRITEBYTECODE": "1"})
    salida = (r.stdout + r.stderr).strip().splitlines()
    for linea in salida[-3:]:
        print("    " + linea[:300])
    if r.returncode:
        raise SystemExit(f"FALLA: código {r.returncode} en {Path(str(args[0])).name}")


def apartar(base, rel, ref):
    """Mueve base/rel a ref/rel y devuelve el par (regenerado, referencia)."""
    origen, destino = base / rel, ref / rel
    if not origen.exists():
        raise SystemExit(f"FALLA: falta la salida versionada {rel}")
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(origen), str(destino))
    return origen, destino


def texto(p):
    return p.read_bytes().replace(b"\r", b"").decode("utf-8")


def sin_procedencia_md(t):
    out, quitadas = [], 0
    for linea in t.split("\n"):
        if any(rx.match(linea) for rx in MD_LINEAS):
            quitadas += 1
            continue
        for rx, s in MD_SUSTITUCIONES:
            linea, k = rx.subn(s, linea)
            quitadas += bool(k)
        out.append(linea)
    return "\n".join(out), quitadas


def sin_procedencia_json(o):
    n = 0
    if isinstance(o, dict):
        limpio = {}
        for k, v in o.items():
            if k in JSON_CLAVES:
                n += 1
                continue
            limpio[k], m = sin_procedencia_json(v)
            n += m
        return limpio, n
    if isinstance(o, list):
        if len(o) == 2 and isinstance(o[0], str) and SHA256.match(o[0]) and (o[1] is None or isinstance(o[1], str)):
            return [o[0], "<commit>"], 1  # par [SHA-256 de la entrada, commit de git] (extraccion_correcciones.py)
        res = [sin_procedencia_json(v) for v in o]
        return [r[0] for r in res], sum(r[1] for r in res)
    if isinstance(o, str) and COMMIT.match(o):
        return "<commit>", 1
    return o, 0


def comparar(nuevo, ref):
    if not nuevo.exists():
        return False, "no se escribió"
    a, b = texto(nuevo), texto(ref)
    if nuevo.suffix == ".csv":
        return a == b, "idéntico" if a == b else "distinto"
    if nuevo.suffix == ".json":
        (ja, na), (jb, _) = sin_procedencia_json(json.loads(a)), sin_procedencia_json(json.loads(b))
        return ja == jb, f"idéntico salvo {na} claves de procedencia" if ja == jb else "distinto"
    (ma, na), (mb, _) = sin_procedencia_md(a), sin_procedencia_md(b)
    return ma == mb, f"idéntico salvo {na} líneas de procedencia" if ma == mb else "distinto"


def main():
    opciones = set(sys.argv[1:])
    if opciones - {"--conservar", "--sin-autopruebas"}:
        sys.exit(__doc__)
    tmp = Path(tempfile.mkdtemp(prefix="regeneracion_"))
    if RAIZ in tmp.parents:
        sys.exit("ERROR: la carpeta temporal está dentro del repositorio")
    print(f"Copia de trabajo temporal: {tmp if '--conservar' in opciones else '(carpeta temporal del sistema)'}")
    shutil.copytree(RAIZ / "rsl", tmp / "rsl", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(RAIZ / "src", tmp / "src", ignore=shutil.ignore_patterns("__pycache__"))
    rsl, ref, src = tmp / "rsl", tmp / "referencia", tmp / "src" / "rsl"
    pares = []
    try:
        print("a. Valores finales de la extracción")
        for f in ["extraccion_final.csv", "matriz_conceptual.csv", "calidad.csv", "robustez_brecha.csv",
                  "adjudicaciones_resumen.csv", "informe_final.md"]:
            pares.append(apartar(rsl, f"extraccion/final/{f}", ref))
        correr([src / "extraccion_final.py", "--trabajo", "--rsl", rsl], tmp)

        print("b. Reglas de coherencia sobre los valores finales regenerados")
        for f in ["coherencia_final.csv", "coherencia_final.md"]:
            pares.append(apartar(rsl, f"extraccion/coherencia/{f}", ref))
        correr([src / "extraccion_coherencia.py", "--final", "--rsl", rsl,
                "--salida", rsl / "extraccion/coherencia/coherencia_final"], tmp)

        print("c. Acuerdo ciego R2–R3 (principal y sin el piloto)")
        ac = "extraccion/acuerdo/"
        for base in ["acuerdo_ciego_R2_R3", "acuerdo_sensibilidad_sin_piloto", "acuerdo_piloto_v1", "correcciones_R3_F"]:
            for ext in [".csv", ".md", ".json"]:
                pares.append(apartar(rsl, ac + base + ext, ref))
        correr([src / "extraccion_acuerdo.py", "--trabajo", "--rsl", rsl, "--salida", rsl / ac / "acuerdo_ciego_R2_R3"], tmp)
        ids = sorted(p.name.split("_")[0] for p in (rsl / "extraccion" / "R2").glob("R*_extraccion.csv"))
        sin_piloto = [i for i in ids if i not in PILOTO]
        correr([src / "extraccion_acuerdo.py", "--trabajo", "--rsl", rsl, "--ids", *sin_piloto,
                "--salida", rsl / ac / "acuerdo_sensibilidad_sin_piloto"], tmp)

        print("d. Acuerdo del piloto con el formulario v1 (vía a del docstring de extraccion_acuerdo.py)")
        piloto = tmp / "piloto_v1"
        (piloto / "extraccion").mkdir(parents=True)
        for sub in ["R2", "R3_ciego"]:
            shutil.copytree(rsl / "extraccion" / "_piloto_v1" / sub, piloto / "extraccion" / sub)
        correr([src / "extraccion_acuerdo.py", "--trabajo", "--rsl", piloto, "--ids", *PILOTO,
                "--salida", rsl / ac / "acuerdo_piloto_v1"], tmp)

        print("e. Filas F corregidas por R3")
        correr([src / "extraccion_correcciones.py", "--trabajo", "--rsl", rsl, "--salida", rsl / ac / "correcciones_R3_F"], tmp)

        print("f. Cuadros de la síntesis")
        for f in ["sintesis_tablas.md", "sintesis_tablas.csv"]:
            pares.append(apartar(rsl, f"sintesis/{f}", ref))
        correr([rsl / "sintesis" / "sintesis_tablas.py"], tmp)

        print("\nComparación (forma LF):")
        fallos = 0
        for nuevo, referencia in pares:
            ok, detalle = comparar(nuevo, referencia)
            fallos += not ok
            print(f"  {'OK   ' if ok else 'FALLA'} {nuevo.relative_to(tmp).as_posix()}: {detalle}")

        if "--sin-autopruebas" not in opciones:
            print("\nAutopruebas de los scripts (datos sintéticos):")
            for s in ["extraccion_final", "extraccion_acuerdo", "extraccion_coherencia", "extraccion_correcciones",
                      "extraccion_citas"]:
                correr([src / f"{s}.py", "--prueba"], tmp)
    finally:
        if "--conservar" not in opciones:
            shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{len(pares)} salidas comparadas; {fallos} distintas.")
    if fallos:
        print("PRUEBA DE REGENERACIÓN: FALLA")
        sys.exit(1)
    print("PRUEBA DE REGENERACIÓN: PASA")


if __name__ == "__main__":
    main()
