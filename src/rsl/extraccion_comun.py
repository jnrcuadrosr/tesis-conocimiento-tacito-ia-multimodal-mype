"""Definiciones y lectura validada de las salidas de la extracción (Lab 6, fase 7).

Módulo común de `extraccion_citas.py`, `extraccion_coherencia.py`, `extraccion_acuerdo.py`,
`extraccion_correcciones.py`, `extraccion_paquete.py` y `extraccion_final.py`; no se ejecuta solo.
Fuentes: formulario de extracción v1 y v2 (`formulario_extraccion_v1.md` y `_v2.md`, con los mismos campos F01–F20,
M01–M12, Q01–Q11 y valores admitidos) y
modificación 14 (`modificacion_14_20261204.md`: R2 extrae; R3 ciego codifica M y Q; R3 verifica F; adjudicación).

Formatos (rutas relativas a la carpeta de la RSL, por defecto `03_LITERATURA/05_RSL_PRISMA`, o la de `--rsl`):
- R2:              extraccion/R2/<ID>_extraccion.csv          id,campo,valor,paginas,evidencia (42 filas F, M02–M12, Q)
- R3 ciego:        extraccion/R3_ciego/<ID>_ciego.csv         id,campo,valor,paginas,evidencia (22 filas M02–M12, Q)
- R3 verificación: extraccion/R3_verificacion/<ID>_verificacion.csv
                   id,campo,marca,valor_R3,paginas_R3,evidencia_R3,terminos_buscados,motivo,complemento (20 filas F)
- Adjudicación:    extraccion/adjudicacion/<ID>_adjudicacion.csv  id,campo,eleccion,valor_final,paginas,evidencia,motivo
R2, R3 ciego y R3 verificación admiten, en lugar de sus filas, una sola fila con campo = PROBLEMA (el estudio queda
fuera de los cálculos y se lista). Se leen en UTF-8 (con o sin BOM).
"""
import csv
import hashlib
import io
import re
import subprocess
import sys
from pathlib import Path

CAMPOS_F = [f"F{i:02d}" for i in range(1, 21)]
CAMPOS_M = [f"M{i:02d}" for i in range(2, 13)]  # M01 no la escribe nadie: la copia el script de F08
CAMPOS_Q = [f"Q{i:02d}" for i in range(1, 12)]
ORDEN_R2 = CAMPOS_F + CAMPOS_M + CAMPOS_Q
ORDEN_FINAL = CAMPOS_F + ["M01"] + CAMPOS_M + CAMPOS_Q
FUENTES = ("R2", "R3_ciego", "R3_verificacion", "adjudicacion")
ORDEN = {"R2": ORDEN_R2, "R3_ciego": CAMPOS_M + CAMPOS_Q, "R3_verificacion": CAMPOS_F}
CAB_BASICA = ["id", "campo", "valor", "paginas", "evidencia"]
CABECERAS = {
    "R2": CAB_BASICA,
    "R3_ciego": CAB_BASICA,
    "R3_verificacion": ["id", "campo", "marca", "valor_R3", "paginas_R3", "evidencia_R3", "terminos_buscados",
                        "motivo", "complemento"],
    "adjudicacion": ["id", "campo", "eleccion", "valor_final", "paginas", "evidencia", "motivo"],
}
CARPETAS = {"R2": "extraccion/R2", "R3_ciego": "extraccion/R3_ciego",
            "R3_verificacion": "extraccion/R3_verificacion", "adjudicacion": "extraccion/adjudicacion"}
SUFIJOS = {"R2": "_extraccion.csv", "R3_ciego": "_ciego.csv", "R3_verificacion": "_verificacion.csv",
           "adjudicacion": "_adjudicacion.csv"}
VALORES_M = ("E", "D", "N")
VALORES_Q = ("0", "1")
MARCAS = ("Confirmar", "Corregir valor", "Corregir página o evidencia")
ELECCIONES = ("A", "B", "Tercero")
PILOTO = ("R0027", "R0063", "R0105")
SEMILLA = 20261204
RSL_POR_DEFECTO = Path("03_LITERATURA/05_RSL_PRISMA")
RX_ID = re.compile(r"^R\d{4}$")

NOMBRES = {
    "F01": "Referencia", "F02": "Año", "F03": "País", "F04": "Tipo de publicación", "F05": "Diseño del estudio",
    "F06": "Sector", "F07": "Tamaño de empresa", "F08": "Tipo de conocimiento", "F09": "Modalidades",
    "F10": "Técnicas de IA", "F11": "Validación por el experto", "F12": "Funcionamiento sin conexión",
    "F13": "Idiomas", "F14": "Ruido", "F15": "Entorno de evaluación", "F16": "Métricas", "F17": "Resultados",
    "F18": "Costo o esfuerzo medido", "F19": "Transferencia medida", "F20": "Limitaciones",
    "M01": "Tipo de conocimiento (copia de F08)", "M02": "Voz", "M03": "Imagen o video", "M04": "IA generativa",
    "M05": "Validación por el experto", "M06": "Ruido industrial", "M07": "Idioma distinto del inglés",
    "M08": "Micro o pequeña empresa", "M09": "Conectividad limitada", "M10": "Costo medido",
    "M11": "Transferencia medida", "M12": "Evaluación en campo",
    "Q01": "Filtro · ¿se basa en una investigación?", "Q02": "Filtro · objetivos claros",
    "Q03": "Filtro · contexto descrito", "Q04": "Rigor · diseño apropiado", "Q05": "Rigor · reclutamiento",
    "Q06": "Rigor · grupo de control o comparador", "Q07": "Rigor · recogida de datos",
    "Q08": "Rigor · análisis riguroso", "Q09": "Credibilidad · relación investigador–participantes",
    "Q10": "Credibilidad · enunciado claro de hallazgos", "Q11": "Relevancia · valor para la investigación o la práctica",
}


class ErrorFormato(Exception):
    """Lista de errores de formato de un archivo (se informan todos juntos)."""

    def __init__(self, errores):
        super().__init__("\n".join(errores))
        self.errores = list(errores)


def abortar(titulo, errores=()):
    lin = [f"ABORTADO: {titulo}"] + [f"  - {e}" for e in errores]
    sys.exit("\n".join(lin))


def carpeta_rsl(valor):
    """Carpeta de la RSL (la versionada o una copia). Aborta con un mensaje si no existe."""
    p = Path(valor) if valor else RSL_POR_DEFECTO
    if not p.is_dir():
        abortar(f"no existe la carpeta de la RSL {p}. Corre el script desde la raíz del proyecto o pasa --rsl <carpeta>.")
    return p


def ruta(rsl, fuente, id_):
    return Path(rsl) / CARPETAS[fuente] / f"{id_}{SUFIJOS[fuente]}"


def ids_en(rsl, fuente):
    """IDs con archivo de esa fuente, en orden ascendente (no depende del orden de listado del sistema)."""
    d = Path(rsl) / CARPETAS[fuente]
    if not d.is_dir():
        return []
    suf = SUFIJOS[fuente]
    out = [p.name[: -len(suf)] for p in d.iterdir() if p.is_file() and p.name.endswith(suf)]
    return sorted(i for i in out if RX_ID.match(i))


def sha256_lf(datos):
    """SHA-256 del contenido con los CRLF pasados a LF (no depende de core.autocrlf)."""
    return hashlib.sha256(datos.replace(b"\r\n", b"\n")).hexdigest()


def sha256(ruta_):
    return hashlib.sha256(Path(ruta_).read_bytes()).hexdigest()


def es_si(v):
    """«Sí: <texto>» con texto no vacío."""
    return bool(re.match(r"^Sí:\s*\S", v or ""))


TIPOS_COMPARADOR = ("práctica manual o humana", "modelo o sistema base")
RX_LIMITE = re.compile(r"^Límite:\s*")
RX_COMPARADOR = re.compile(r"^Comparador:\s*")


def prefijos(evidencia):
    """Prefijos de la evidencia (RS-PI-06). Devuelve {"limite": bool, "comparador": tipo | None, "resto": texto}.
    «Comparador: <tipo>» (Q06, formulario v2) se reconoce al principio o justo detrás de «Límite: », y «Límite:» al
    principio o justo detrás del prefijo del comparador (el orden del formulario v2 es «Comparador: …» → «Límite:»;
    la adjudicación del piloto v1 escribió «Límite: Comparador: …»). Tras el tipo se admite «.», «;», «,» o «:».
    tipo = uno de TIPOS_COMPARADOR, u «otro: <texto hasta el primer . ; ,>» si el prefijo trae un tipo no previsto."""
    resto, limite, comp = (evidencia or "").strip(), False, None
    while True:
        m = RX_LIMITE.match(resto)
        if m and not limite:
            limite, resto = True, resto[m.end():]
            continue
        m = RX_COMPARADOR.match(resto)
        if m and comp is None:
            resto = resto[m.end():]
            tipo = next((x for x in TIPOS_COMPARADOR if resto.casefold().startswith(x)), None)
            if tipo:
                comp, resto = tipo, resto[len(tipo):]
            else:
                bruto = re.split(r"[.;,]", resto, maxsplit=1)[0]
                comp, resto = "otro: " + bruto.strip(), resto[len(bruto):]
            resto = re.sub(r"^[.;,:]?\s*", "", resto)
            continue
        break
    return {"limite": limite, "comparador": comp, "resto": resto}


def es_limite(evidencia):
    """«Límite:» al principio o detrás de «Comparador: <tipo>» (RS-PI-06)."""
    return prefijos(evidencia)["limite"]


def comparador(evidencia):
    """Tipo de comparador de Q06 («Comparador: …» al principio o detrás de «Límite: »), o None (RS-PI-06)."""
    return prefijos(evidencia)["comparador"]


def items(v):
    """Lista separada por « ; » (se tolera cualquier espacio alrededor); un «;» dentro de paréntesis no separa
    (p. ej., «Modelo de lenguaje (A; B, generativo)» es un solo elemento)."""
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


def leer_texto(texto, nombre, fuente, id_esperado=None):
    """Valida el CSV de una fuente. Devuelve {"id", "problema", "filas": {campo: fila}, "orden": [campos]}.
    Lanza ErrorFormato con todos los errores encontrados."""
    if fuente not in CABECERAS:
        raise ErrorFormato([f"{nombre}: fuente desconocida «{fuente}»"])
    if texto.startswith("﻿"):
        texto = texto[1:]
    lector = csv.reader(io.StringIO(texto, newline=""))
    try:
        filas = [f for f in lector if any(c.strip() for c in f)]
    except csv.Error as e:
        raise ErrorFormato([f"{nombre}: CSV mal formado ({e})"])
    if not filas:
        raise ErrorFormato([f"{nombre}: archivo vacío"])
    cab, filas = filas[0], filas[1:]
    if cab != CABECERAS[fuente]:
        raise ErrorFormato([f"{nombre}: cabecera {cab} ≠ {CABECERAS[fuente]}"])
    err = []
    dic = []
    for n, f in enumerate(filas, start=2):
        if len(f) != len(cab):
            err.append(f"{nombre}, línea {n}: {len(f)} columnas (se esperan {len(cab)})")
            continue
        dic.append({k: v.strip() for k, v in zip(cab, f)})
    if err:
        raise ErrorFormato(err)
    ids = {r["id"] for r in dic}
    if len(ids) != 1:
        raise ErrorFormato([f"{nombre}: la columna id no tiene un único valor ({sorted(ids)})"])
    id_ = ids.pop()
    if not RX_ID.match(id_):
        err.append(f"{nombre}: id «{id_}» no tiene la forma Rnnnn")
    if id_esperado and id_ != id_esperado:
        err.append(f"{nombre}: id «{id_}» ≠ «{id_esperado}» (nombre del archivo)")
    if fuente != "adjudicacion" and len(dic) == 1 and dic[0]["campo"] == "PROBLEMA":
        if err:
            raise ErrorFormato(err)
        r = dic[0]
        motivo = " ".join(x for x in (r.get("valor"), r.get("motivo"), r.get("evidencia"), r.get("evidencia_R3")) if x)
        return {"id": id_, "problema": motivo or "(sin motivo)", "filas": {}, "orden": []}
    campos = [r["campo"] for r in dic]
    if len(set(campos)) != len(campos):
        err.append(f"{nombre}: campos repetidos: {sorted({c for c in campos if campos.count(c) > 1})}")
    if fuente == "adjudicacion":
        ajenos = [c for c in campos if c not in ORDEN_R2]
        if ajenos:
            err.append(f"{nombre}: campos no adjudicables {ajenos} (se admiten F01–F20, M02–M12, Q01–Q11)")
        elif campos != sorted(campos, key=ORDEN_R2.index):
            err.append(f"{nombre}: los campos no siguen el orden del formulario")
    else:
        esperado = ORDEN[fuente]
        if campos != esperado:
            primero = next((i for i, (a, b) in enumerate(zip(campos, esperado)) if a != b), min(len(campos), len(esperado)))
            err.append(f"{nombre}: {len(campos)} filas (se esperan {len(esperado)}: {esperado[0]}–{esperado[-1]} en el "
                       f"orden del formulario); primera diferencia en la posición {primero + 1}")
    for r in dic:
        c = r["campo"]
        if fuente in ("R2", "R3_ciego"):
            for k in ("valor", "paginas", "evidencia"):
                if not r[k]:
                    err.append(f"{nombre}, {c}: «{k}» vacío")
            err += _error_valor(nombre, c, r["valor"])
        elif fuente == "R3_verificacion":
            m = r["marca"]
            if m not in MARCAS:
                err.append(f"{nombre}, {c}: marca «{m}» no admitida ({' | '.join(MARCAS)})")
            if m != "Confirmar" and not r["motivo"]:
                err.append(f"{nombre}, {c}: «{m}» sin motivo")
            if m == "Corregir valor" and not r["valor_R3"]:
                err.append(f"{nombre}, {c}: «Corregir valor» sin valor_R3")
            if m == "Corregir valor" and (not r["paginas_R3"] or not r["evidencia_R3"]):
                err.append(f"{nombre}, {c}: «Corregir valor» sin paginas_R3 o evidencia_R3")
            if m == "Corregir página o evidencia" and not (r["paginas_R3"] or r["evidencia_R3"]):
                err.append(f"{nombre}, {c}: «Corregir página o evidencia» sin paginas_R3 ni evidencia_R3")
            comp = r["complemento"]
            if comp and comp != "Complemento no recuperado" and not re.match(r"^Complemento:\s*\S", comp):
                err.append(f"{nombre}, {c}: complemento «{comp}» no admitido (vacío, «Complemento: <ref>» o "
                           f"«Complemento no recuperado»)")
        else:  # adjudicación
            e = r["eleccion"]
            if e not in ELECCIONES:
                err.append(f"{nombre}, {c}: elección «{e}» no admitida ({' | '.join(ELECCIONES)})")
            if not r["motivo"]:
                err.append(f"{nombre}, {c}: sin motivo")
            if e == "Tercero":
                for k in ("valor_final", "paginas", "evidencia"):
                    if not r[k]:
                        err.append(f"{nombre}, {c}: «Tercero» con «{k}» vacío")
            if r["valor_final"]:
                err += _error_valor(nombre, c, r["valor_final"])
    if err:
        raise ErrorFormato(err)
    return {"id": id_, "problema": None, "filas": {r["campo"]: r for r in dic}, "orden": campos}


def _error_valor(nombre, campo, v):
    if campo in CAMPOS_M and v not in VALORES_M:
        return [f"{nombre}, {campo}: valor «{v}» no admitido (E, D o N)"]
    if campo in CAMPOS_Q and v not in VALORES_Q:
        return [f"{nombre}, {campo}: valor «{v}» no admitido (0 o 1)"]
    return []


def leer(rsl, fuente, id_, obligatorio=True):
    """Lee y valida el archivo de una fuente para un estudio. None si no existe y no es obligatorio."""
    p = ruta(rsl, fuente, id_)
    if not p.is_file():
        if obligatorio:
            abortar(f"no existe {p}.")
        return None
    return leer_bytes(p.read_bytes(), p.name, fuente, id_)


def leer_bytes(datos, nombre, fuente, id_esperado):
    try:
        texto = datos.decode("utf-8")
    except UnicodeDecodeError:
        abortar(f"{nombre} no está en UTF-8.")
    try:
        d = leer_texto(texto, nombre, fuente, id_esperado)
    except ErrorFormato as e:
        abortar(f"formato no válido en {nombre}.", e.errores)
    d["sha256_lf"] = sha256_lf(datos)
    return d


def cruzar_verificacion(r2, ver):
    """Comprueba la verificación de R3 contra la salida de R2 del mismo estudio. Devuelve (errores, avisos)."""
    err, avisos = [], []
    for c in CAMPOS_F:
        a, v = r2["filas"][c], ver["filas"][c]
        m, val3 = v["marca"], v["valor_R3"]
        if m == "Corregir valor" and val3 == a["valor"]:
            err.append(f"{ver['id']}, {c}: «Corregir valor» con valor_R3 igual al de R2")
        if m in ("Confirmar", "Corregir página o evidencia") and val3 and val3 != a["valor"]:
            err.append(f"{ver['id']}, {c}: «{m}» con un valor_R3 distinto del de R2 (debería ser «Corregir valor»)")
        if a["evidencia"].startswith("Ausencia:") and not v["terminos_buscados"]:
            avisos.append(f"{ver['id']}, {c}: R2 da una ausencia y R3 no anotó los términos buscados")
    return err, avisos


def primera_version_git(p, top=None):
    """(bytes, commit) de la primera versión versionada del archivo que hoy ocupa esa ruta: el commit que lo añadió
    por última vez. Si la ruta se borró y se volvió a añadir (p. ej., el piloto v1, movido con `git mv` a
    extraccion/_piloto_v1/, y su reextracción v2 en la ruta de siempre), las vidas anteriores no cuentan: «primera»
    es la primera versión de la v2, nunca la v1 (que se lee en su ruta nueva o con --commit). Aborta si el último
    movimiento de la ruta en git es un borrado (la versión actual aún no tiene commit). Se usa --no-renames: un
    `git mv` cuenta como borrado en la ruta vieja y alta en la nueva."""
    p = Path(p).resolve()
    top = top or raiz_git(p.parent)
    rel = p.relative_to(Path(top).resolve()).as_posix()
    salida = subprocess.run(["git", "-C", str(top), "log", "--no-renames", "--diff-filter=AD", "--format=@%H",
                             "--name-status", "--", rel], capture_output=True, text=True, check=True).stdout
    eventos, commit = [], None  # del más reciente al más antiguo: (commit, A|D)
    for lin in salida.splitlines():
        if lin.startswith("@"):
            commit = lin[1:].strip()
        elif lin[:1] in ("A", "D") and commit:
            eventos.append((commit, lin[:1]))
    if not eventos:
        abortar(f"{rel} no tiene ninguna versión en git: haz commit antes o usa --trabajo.")
    if eventos[0][1] == "D":
        abortar(f"{rel} se borró en git en {eventos[0][0][:7]} y su versión actual no tiene commit: haz commit antes, "
                f"usa --trabajo o --commit <hash> (las versiones anteriores al borrado no son la «primera» de la actual).")
    commit = eventos[0][0]
    if len(eventos) > 1:
        print(f"AVISO: {rel} tuvo una vida anterior en esa ruta (altas y bajas: "
              f"{', '.join(f'{e} {c[:7]}' for c, e in reversed(eventos))}); se usa la primera versión de la actual "
              f"({commit[:7]}).", file=sys.stderr)
    return git_show(top, commit, rel), commit


def git_show(top, commit, rel):
    r = subprocess.run(["git", "-C", str(top), "show", f"{commit}:{rel}"], capture_output=True)
    if r.returncode != 0:
        abortar(f"no se pudo leer {rel} en el commit {commit}: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout


def raiz_git(p):
    """Raíz del repositorio que contiene p. Si p no existe en la copia de trabajo (p. ej., una carpeta que solo
    existe en un commit anterior, como extraccion/R3_ciego tras el `git mv` del piloto), sube hasta el primer
    antecesor que exista."""
    p = Path(p).resolve()
    while not p.is_dir() and p.parent != p:
        p = p.parent
    try:
        return subprocess.run(["git", "-C", str(p), "rev-parse", "--show-toplevel"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        abortar(f"{p} no está en un repositorio git.")


def comprobar_salidas(rutas, sobrescribir):
    """Aborta si alguna salida existe y no se pasó --sobrescribir (se comprueba antes de escribir nada)."""
    existen = [str(r) for r in rutas if Path(r).exists()]
    if existen and not sobrescribir:
        abortar("ya existen salidas (usa --sobrescribir si de verdad quieres reemplazarlas):", existen)


def escribir_csv(ruta_, cabecera, filas):
    ruta_ = Path(ruta_)
    ruta_.parent.mkdir(parents=True, exist_ok=True)
    with ruta_.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cabecera)
        w.writerows(filas)


def escribir_texto(ruta_, texto):
    ruta_ = Path(ruta_)
    ruta_.parent.mkdir(parents=True, exist_ok=True)
    ruta_.write_text(texto, encoding="utf-8", newline="\n")


def fmt(x, d=3):
    """Número con coma decimal; «—» si no hay valor."""
    return "—" if x is None else f"{x:.{d}f}".replace(".", ",")


# ---------------------------------------------------------------- datos sintéticos para las pruebas (--prueba)

def _fila(id_, c, v, p="p. 1", e='"Synthetic quote one"'):
    return [id_, c, v, p, e]


def csv_texto(cab, filas):
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(cab)
    w.writerows(filas)
    return s.getvalue()


def sintetico_R2(id_, m=None, q=None, f=None):
    """CSV de R2 coherente y válido; m, q y f reemplazan valores ({campo: valor} o {campo: (valor, pags, evid)})."""
    base = {"F01": "Pérez J.; Synthetic title; Journal", "F02": "2024", "F03": "Perú", "F04": "Artículo",
            "F05": "Ciencia del diseño", "F06": "soldadura", "F07": "Micro", "F08": "Tácito", "F09": "Voz ; Texto ; Imagen",
            "F10": "Reconocimiento de voz (Whisper) ; Modelo de lenguaje (Llama, generativo)",
            "F11": "Sí: el maestro revisa", "F12": "Sí", "F13": "español", "F14": "Evaluado",
            "F15": "Naturalista", "F16": "WER", "F17": "WER 12 %", "F18": "Sí: horas de documentación",
            "F19": "No", "F20": "NI"}
    base.update({c: "E" for c in CAMPOS_M})
    base.update({"M11": "N"})
    base.update({c: "1" for c in CAMPOS_Q})
    for d in (f, m, q):
        base.update(d or {})
    filas = []
    for c in ORDEN_R2:
        v = base[c]
        filas.append([id_, c, *v] if isinstance(v, tuple) else _fila(id_, c, v))
    return csv_texto(CAB_BASICA, filas)
