"""Comprobación mecánica de las citas de la extracción contra el texto del PDF (Lab 6, fase 7; modificación 14, paso 3).

Uso (desde la raíz del proyecto):
  .venv/Scripts/python.exe -I -X utf8 _HARNESS/herramientas/rsl/extraccion_citas.py <ID> [<ID> …] [opciones]
  … extraccion_citas.py --todos [opciones]
  … extraccion_citas.py --prueba
Opciones:
  --fuentes R2,R3_ciego,R3_verificacion,adjudicacion   fuentes que se comprueban (por defecto, todas las que existan)
  --bloques F,M,Q      bloques de campos que se comprueban (por defecto, todos). Para la tarea 2 de R3, que solo
                       recibe las filas F de R2: --fuentes R2 --bloques F (salida extraccion/citas/<ID>_citas_R2_F.csv)
  --rsl <carpeta>      carpeta de la RSL (por defecto 03_LITERATURA/05_RSL_PRISMA; una copia para las pruebas)
  --stdout             imprime el CSV y no escribe nada (p. ej., para comprobar un borrador antes de entregarlo)
  --sobrescribir       reemplaza extraccion/citas/<ID>_citas.csv si ya existe (sin esta opción, aborta)

Qué hace, por estudio:
1. Comprueba el SHA-256 de texto_completo/<ID>.pdf contra texto_completo/manifiesto_TC.csv (aborta si no coincide)
   y extrae el texto de cada página con pypdf (página = número de página del archivo, desde 1).
2. En cada fila de cada fuente toma la evidencia y sus páginas:
   - R2 y R3 ciego: `evidencia` y `paginas`;
   - R3 verificación: `evidencia_R3` y `paginas_R3`, es decir, solo las correcciones (si están vacías: «no aplica»,
     vale la de R2; con «Complemento: …» la cita viene de otra publicación: «no aplica»);
   - adjudicación: `evidencia` y `paginas` (vacías con A/B: «no aplica», vale la del valor elegido).
3. Citas: los tramos entre comillas rectas "…", tipográficas “…” o angulares «…» (lo que haya antes de la primera
   comilla, p. ej. «Límite: », es un prefijo y no se busca). Si antes de la primera comilla (o sin comillas) aparece
   «Ausencia:», «Remite a:» o «Paráfrasis:», la fila es «no aplica». Una evidencia sin comillas y sin esos marcadores
   da «no hallada» con la nota «sin cita entre comillas», salvo si es un dato de la línea del registro (`paginas` o
   la evidencia dicen «línea del registro»: F02 y F04), que es «no aplica». Una cita con elipsis («…», «...», «[…]», «(...)») se parte
   en fragmentos y cada uno debe aparecer.
   Término entre comillas latinas (RS-PI-04, corrección de la herramienta tras el piloto): un tramo «…» de 1 o 2
   palabras que no aparece en ninguna página del PDF, ni siquiera sin distinguir mayúsculas, es «no aplica» con la
   nota «término entre comillas latinas (1–2 palabras) no hallado: se trata como comentario, no como cita» (p. ej.,
   «tácito» en un comentario de R2). Si aparece, sigue la regla general. Las comillas rectas y tipográficas, y los
   tramos «…» de 3 o más palabras, no cambian.
4. Normalización (igual en la cita y en el PDF): NFKC (ligaduras ﬁ/ﬂ, anchos completos), se quitan el guion
   blando, todo espacio y salto de línea, todo guion o raya (así «manu-\\nfacturing» = «manufacturing» y
   «real-\\ntime» = «real-time») y toda comilla o apóstrofo (rectos o tipográficos); después NFC (recompone los
   acentos que pypdf separa, también cuando el acento suelto va delante de la letra: «Prot´eg´e» = «Protégé»). En los extremos de cada fragmento se ignoran «. , ; :». **No** se normalizan las
   mayúsculas; si la cita solo aparece sin distinguirlas, la nota lo dice.
5. Páginas: se leen los números tras «p.», «pp.», «pág.», «págs.», «página(s)», con rangos (3-5) y listas
   (3, 5 y 7); «p. 4, sec. 3.1» → 4. Busca primero en las páginas indicadas (las de un rango, concatenadas, y la
   siguiente, por si la cita cruza el salto de página); si no está, en todo el documento.
Estados: «hallada» · «hallada en otra página (n)» · «no hallada» · «no aplica». Sin página en `paginas`
(p. ej., «línea del registro»): «hallada» con la página real y la nota «sin página en paginas», o «no hallada».
Salida: extraccion/citas/<ID>_citas.csv (todas las fuentes y bloques; es la que lee extraccion_final.py) o, con
--fuentes o --bloques no completos, extraccion/citas/<ID>_citas_<fuentes>_<bloques>.csv (p. ej., _R2_F). Columnas:
fuente,id,campo,n_cita,cita,paginas_indicadas,estado,paginas_halladas,nota,sha256_fuente (una fila por cita; una
por campo si no hay cita; sha256_fuente = SHA-256 del CSV de origen con CRLF→LF, para que extraccion_final.py
compruebe que las citas son de la versión vigente). Código de salida 0 aunque haya citas no halladas (el CSV es el
informe); 1 si algo aborta.
Independencia: <ID>_citas.csv mezcla fuentes y bloques. La sesión de R3 ciego no lee extraccion/citas/; la tarea 2
de R3 recibe solo el archivo _R2_F; el adjudicador no recibe ninguno.
"""
import argparse
import csv
import io
import re
import sys
import tempfile
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extraccion_comun as ec  # noqa: E402

CAB_SALIDA = ["fuente", "id", "campo", "n_cita", "cita", "paginas_indicadas", "estado", "paginas_halladas", "nota",
              "sha256_fuente"]
MARCADORES = ("Ausencia:", "Remite a:", "Paráfrasis:")
PARES = {'"': '"', "“": "”", "«": "»"}
LATINA, MAX_PALABRAS_TERMINO = "«", 2  # RS-PI-04
NOTA_TERMINO = "término entre comillas latinas (1–2 palabras) no hallado: se trata como comentario, no como cita"
RX_ELIPSIS = re.compile(r"\s*(?:\[\s*(?:…|\.\.\.)\s*\]|\(\s*(?:…|\.\.\.)\s*\)|…|\.\.\.)\s*")
RX_QUITAR = re.compile(r"[\s\u00ad\"'`“”„‟″‶«»‹›‘’‚‛′‵\-‐‑‒–—―−]")
RX_PAG = re.compile(r"(?<![A-Za-zÀ-ÿ])(?:pp?\.|p[áa]gs?\.|p[áa]ginas?)\s*"
                    r"(\d+(?:\s*[-–]\s*\d+)?(?:\s*(?:,|y)\s*\d+(?:\s*[-–]\s*\d+)?)*)")


DIACRITICOS = {"\u00b4": "\u0301", "`": "\u0300", "\u00a8": "\u0308", "\u02dc": "\u0303", "\u02c6": "\u0302",
               "\u00b8": "\u0327"}  # acento suelto -> combinante
RX_DIACRITICO_ANTES = re.compile(r"([\u00b4`\u00a8\u02dc\u02c6\u00b8])\s*([AaEeIiOoUuNnCcYy])")


def clave(texto):
    # Acento suelto delante de la letra, como lo da pypdf en PDF de LaTeX («Prot´eg´e» → «Protégé»).
    t = RX_DIACRITICO_ANTES.sub(lambda m: m.group(2) + DIACRITICOS[m.group(1)], texto)
    t = unicodedata.normalize("NFKC", t)
    t = RX_QUITAR.sub("", t)
    return unicodedata.normalize("NFC", t)


def clave_fragmento(texto):
    return clave(texto).strip(".,;:")


def citas_de(evidencia):
    """(lista de citas, motivo de «no aplica» o None)."""
    citas, na = citas_con_comilla(evidencia)
    return [c for c, _ in citas], na


def citas_con_comilla(evidencia):
    """(lista de (cita, comilla de apertura), motivo de «no aplica» o None)."""
    ev = evidencia or ""
    pos = [ev.find(a) for a in PARES if ev.find(a) >= 0]
    primera = min(pos) if pos else len(ev)
    prefijo = ev[:primera]
    for m in MARCADORES:
        if m in prefijo:
            return [], f"evidencia «{m}…» (no se busca)"
    out, i = [], 0
    while i < len(ev):
        if ev[i] in PARES:
            j = ev.find(PARES[ev[i]], i + 1)
            if j < 0:  # comilla sin cerrar: el resto es la cita
                if ev[i + 1:].strip():
                    out.append((ev[i + 1:], ev[i]))
                break
            if ev[i + 1:j].strip():
                out.append((ev[i + 1:j], ev[i]))
            i = j + 1
        else:
            i += 1
    return out, None


def es_termino_latino(cita, comilla):
    """Tramo «…» de 1 o 2 palabras (RS-PI-04)."""
    return comilla == LATINA and 1 <= len(cita.split()) <= MAX_PALABRAS_TERMINO


def paginas_de(texto):
    out = []
    for grupo in RX_PAG.findall(texto or ""):
        for parte in re.split(r"\s*(?:,|y)\s*", grupo):
            m = re.match(r"(\d+)(?:\s*[-–]\s*(\d+))?$", parte.strip())
            if not m:
                continue
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            a, b = min(a, b), max(a, b)
            out += range(a, min(b, a + 500) + 1)
    return sorted(set(out))


class Documento:
    def __init__(self, paginas_texto):
        self.n = len(paginas_texto)
        self.claves = [clave(t) for t in paginas_texto]
        self.claves_min = [c.casefold() for c in self.claves]

    def _tramos(self, paginas):
        """Tramos de páginas consecutivas indicadas (dentro del PDF)."""
        ps = [p for p in paginas if 1 <= p <= self.n]
        tramos, actual = [], []
        for p in ps:
            if actual and p == actual[-1] + 1:
                actual.append(p)
            else:
                if actual:
                    tramos.append(actual)
                actual = [p]
        if actual:
            tramos.append(actual)
        return tramos

    def _en(self, frags, paginas, minus=False):
        """Cada fragmento está en un tramo indicado, o cruza del último de un tramo a la página siguiente
        (está en el tramo + la siguiente, pero no entero en la siguiente)."""
        cl = self.claves_min if minus else self.claves

        def en_tramo(f, t):
            if f in "".join(cl[p - 1] for p in t):
                return True
            sig = t[-1] + 1
            return sig <= self.n and f in "".join(cl[p - 1] for p in t + [sig]) and f not in cl[sig - 1]

        return all(any(en_tramo(f, t) for t in self._tramos(paginas)) for f in frags)

    def donde(self, frags, minus=False):
        """Páginas donde aparece cada fragmento (o el par de páginas si cruza el salto); [] si alguno falta."""
        cl = self.claves_min if minus else self.claves
        res = set()
        for f in frags:
            ps = [i + 1 for i, t in enumerate(cl) if f in t]
            if not ps:
                ps = [i + 1 for i in range(self.n - 1) if f in cl[i] + cl[i + 1]]
                ps = [p for p in ps for p in (p, p + 1)]
            if not ps:
                return []
            res.update(ps)
        return sorted(res)

    def en_alguna_pagina(self, cita):
        """¿Aparece en alguna página (o cruzando un salto), aunque sea sin distinguir mayúsculas?"""
        frags = [f for f in (clave_fragmento(x) for x in RX_ELIPSIS.split(cita)) if f]
        return bool(frags) and bool(self.donde(frags) or self.donde([f.casefold() for f in frags], minus=True))

    def buscar(self, cita, paginas):
        frags = [clave_fragmento(x) for x in RX_ELIPSIS.split(cita)]
        frags = [f for f in frags if f]
        if not frags:
            return "no aplica", "", "cita vacía tras normalizar"
        indicadas = paginas_de(paginas)
        fuera = [p for p in indicadas if p > self.n]
        nota = f"páginas fuera del PDF ({self.n} pp.): {fuera}; " if fuera else ""
        if indicadas and self._en(frags, indicadas):
            reales = self.donde(frags)  # todas las apariciones, también fuera de las indicadas
            if reales and not any(p in indicadas for p in reales):
                nota += "continúa en la página siguiente; "
            return "hallada", _pp(reales), nota.rstrip("; ")
        reales = self.donde(frags)
        if reales:
            if not indicadas:
                return "hallada", _pp(reales), (nota + "sin página en paginas").rstrip("; ")
            return f"hallada en otra página ({_pp(reales)})", _pp(reales), nota.rstrip("; ")
        fm = [f.casefold() for f in frags]
        if self.donde(fm, minus=True):
            nota += f"solo aparece sin distinguir mayúsculas (pp. {_pp(self.donde(fm, minus=True))})"
        elif len(frags) > 1:
            faltan = [i + 1 for i, f in enumerate(frags) if not self.donde([f])]
            nota += f"fragmentos no hallados: {faltan} de {len(frags)}"
        if not indicadas:
            nota += ("; " if nota else "") + "sin página en paginas"
        return "no hallada", "", nota.rstrip("; ")


def _pp(ps):
    return ", ".join(map(str, ps))


def texto_pdf(ruta):
    from pypdf import PdfReader
    try:
        r = PdfReader(str(ruta))
        if r.is_encrypted:
            r.decrypt("")
        out = []
        for i, pg in enumerate(r.pages, start=1):
            try:
                out.append(pg.extract_text() or "")
            except Exception as e:  # una página ilegible no tumba el resto; se avisa
                print(f"AVISO: {ruta.name}, p. {i}: no se pudo extraer el texto ({type(e).__name__}).", file=sys.stderr)
                out.append("")
        return out
    except Exception as e:
        ec.abortar(f"no se pudo leer {ruta} con pypdf ({type(e).__name__}: {e}).")


def documento(rsl, id_):
    tc = Path(rsl) / "texto_completo"
    pdf, man = tc / f"{id_}.pdf", tc / "manifiesto_TC.csv"
    if not pdf.is_file():
        ec.abortar(f"no existe {pdf}.")
    if not man.is_file():
        ec.abortar(f"no existe {man}.")
    with man.open(encoding="utf-8-sig", newline="") as f:
        filas = {r["id"]: r for r in csv.DictReader(f)}
    if id_ not in filas or not filas[id_].get("sha256"):
        ec.abortar(f"{id_} sin SHA-256 en {man}.")
    if ec.sha256(pdf) != filas[id_]["sha256"].strip().lower():
        ec.abortar(f"el SHA-256 de {pdf.name} no coincide con {man.name}.")
    paginas = texto_pdf(pdf)
    if not any(p.strip() for p in paginas):
        print(f"AVISO: {pdf.name} no tiene texto extraíble (¿escaneado?): todas las citas saldrán «no hallada».",
              file=sys.stderr)
    return Documento(paginas)


def filas_a_comprobar(fuente, datos):
    """(campo, evidencia, paginas, motivo «no aplica» o None) de cada fila."""
    for c in datos["orden"]:
        r = datos["filas"][c]
        if fuente in ("R2", "R3_ciego"):
            yield c, r["evidencia"], r["paginas"], None
        elif fuente == "R3_verificacion":
            if r["complemento"].startswith("Complemento:"):
                yield c, r["evidencia_R3"], r["paginas_R3"], "evidencia de otra publicación (complemento)"
            elif not r["evidencia_R3"]:
                yield c, "", r["paginas_R3"], f"sin evidencia propia ({r['marca']}): vale la de R2"
            else:
                yield c, r["evidencia_R3"], r["paginas_R3"], None
        else:
            if not r["evidencia"]:
                yield c, "", r["paginas"], f"sin evidencia propia (elección {r['eleccion']})"
            else:
                yield c, r["evidencia"], r["paginas"], None


def comprobar(doc, fuente, datos):
    return [f + [datos["sha256_lf"]] for f in _comprobar(doc, fuente, datos)]


def _comprobar(doc, fuente, datos):
    out = []
    for campo, ev, pags, motivo in filas_a_comprobar(fuente, datos):
        base = [fuente, datos["id"], campo]
        if motivo:
            out.append(base + [0, "", pags, "no aplica", "", motivo])
            continue
        citas, na = citas_con_comilla(ev)
        if na:
            out.append(base + [0, "", pags, "no aplica", "", na])
            continue
        if not citas and ("línea del registro" in pags.lower() or ev.lower().startswith("línea del registro")):
            out.append(base + [0, "", pags, "no aplica", "", "dato de la línea del registro (F02 y F04)"])
            continue
        if not citas:
            out.append(base + [0, "", pags, "no hallada", "", "sin cita entre comillas"])
            continue
        for n, (cita, comilla) in enumerate(citas, start=1):
            estado, halladas, nota = doc.buscar(cita, pags)
            if estado == "no hallada" and es_termino_latino(cita, comilla) and not doc.en_alguna_pagina(cita):
                estado, nota = "no aplica", NOTA_TERMINO
            out.append(base + [n, cita, pags, estado, halladas, nota])
    return out


def procesar(rsl, id_, fuentes, salida, sobrescribir, stdout, bloques="FMQ"):
    datos = []
    for f in fuentes:
        d = ec.leer(rsl, f, id_, obligatorio=False)
        if d is None:
            continue
        if d["problema"]:
            print(f"AVISO: {id_}, {f}: fila PROBLEMA ({d['problema']}); no hay citas que comprobar.", file=sys.stderr)
            continue
        datos.append((f, d))
    if not datos:
        ec.abortar(f"{id_}: ninguna salida de {', '.join(fuentes)} que comprobar.")
    doc = documento(rsl, id_)
    filas = [f for fu, d in datos for f in comprobar(doc, fu, d) if f[2][0] in bloques]
    if stdout:
        w = csv.writer(sys.stdout, lineterminator="\n")
        w.writerow(CAB_SALIDA)
        w.writerows(filas)
    else:
        ec.escribir_csv(salida, CAB_SALIDA, filas)
    cuenta = {}
    for f in filas:
        e = "hallada en otra página" if f[6].startswith("hallada en otra") else f[6]
        cuenta[e] = cuenta.get(e, 0) + 1
    print(f"{id_}: " + " · ".join(f"{k} {v}" for k, v in sorted(cuenta.items())), file=sys.stderr)
    return filas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--todos", action="store_true")
    ap.add_argument("--fuentes", default=",".join(ec.FUENTES))
    ap.add_argument("--bloques", default="F,M,Q")
    ap.add_argument("--rsl")
    ap.add_argument("--stdout", action="store_true")
    ap.add_argument("--sobrescribir", action="store_true")
    ap.add_argument("--prueba", action="store_true")
    a = ap.parse_args()
    if a.prueba:
        return prueba()
    fuentes = [f.strip() for f in a.fuentes.split(",") if f.strip()]
    malas = [f for f in fuentes if f not in ec.FUENTES]
    if malas:
        ec.abortar(f"fuentes desconocidas {malas} (admitidas: {', '.join(ec.FUENTES)}).")
    rsl = ec.carpeta_rsl(a.rsl)
    if a.todos == bool(a.ids):
        ec.abortar("pasa uno o más IDs o --todos (no las dos cosas).")
    ids = sorted({i for f in fuentes for i in ec.ids_en(rsl, f)}) if a.todos else a.ids
    for i in ids:
        if not ec.RX_ID.match(i):
            ec.abortar(f"ID «{i}» no tiene la forma Rnnnn.")
    bloques = "".join(sorted({b.strip() for b in a.bloques.split(",") if b.strip()}, key="FMQ".index))         if set(a.bloques.replace(",", "").replace(" ", "")) <= set("FMQ") else None
    if not bloques:
        ec.abortar(f"--bloques «{a.bloques}» no válido (F, M, Q separados por comas).")
    completo = bloques == "FMQ" and set(fuentes) == set(ec.FUENTES)
    sufijo = "" if completo else "_" + "+".join(fuentes) + "_" + bloques
    salidas = {i: rsl / "extraccion" / "citas" / f"{i}_citas{sufijo}.csv" for i in ids}
    if not a.stdout:
        ec.comprobar_salidas(salidas.values(), a.sobrescribir)
    for i in ids:
        procesar(rsl, i, fuentes, salidas[i], a.sobrescribir, a.stdout, bloques)


# ---------------------------------------------------------------- prueba con datos sintéticos

def pdf_sintetico(paginas):
    """PDF mínimo (Helvetica, una línea por elemento de cada página); solo ASCII."""
    objetos = ["<< /Type /Catalog /Pages 2 0 R >>", None, "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    kids = []
    for lineas in paginas:
        ops = ["BT /F1 11 Tf 72 760 Td 14 TL"]
        for ln in lineas:
            s = ln.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
            ops.append(f"({s}) Tj T*")
        ops.append("ET")
        flujo = "\n".join(ops).encode("latin-1")
        n_cont = len(objetos) + 2
        objetos.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> "
                       f"/Contents {n_cont} 0 R >>")
        kids.append(len(objetos))
        objetos.append(b"<< /Length %d >>\nstream\n" % len(flujo) + flujo + b"\nendstream")
    objetos[1] = f"<< /Type /Pages /Kids [{' '.join(f'{k} 0 R' for k in kids)}] /Count {len(kids)} >>"
    out = io.BytesIO()
    out.write(b"%PDF-1.4\n")
    offs = []
    for n, o in enumerate(objetos, start=1):
        offs.append(out.tell())
        cuerpo = o if isinstance(o, bytes) else o.encode("latin-1")
        out.write(b"%d 0 obj\n" % n + cuerpo + b"\nendobj\n")
    x = out.tell()
    out.write(b"xref\n0 %d\n0000000000 65535 f \n" % (len(objetos) + 1))
    for o in offs:
        out.write(b"%010d 00000 n \n" % o)
    out.write(b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objetos) + 1, x))
    return out.getvalue()


PAGINAS_PRUEBA = [
    ["Introduction to the synthetic study.", "Synthetic quote one appears here."],
    ["The system was evaluated in a manu-", "facturing plant with real-", "time feedback from experts."],
    ["Results show a word error rate of 12 percent", "in the workshop. Further work is needed."],
    ["Limitations: small sample and one", "company only."],
]


def preparar_rsl(base, id_, paginas=PAGINAS_PRUEBA):
    tc = Path(base) / "texto_completo"
    tc.mkdir(parents=True, exist_ok=True)
    (tc / f"{id_}.pdf").write_bytes(pdf_sintetico(paginas))
    with (tc / "manifiesto_TC.csv").open("a", encoding="utf-8", newline="") as f:
        if f.tell() == 0:
            f.write("id,titulo,anio,tipo,doi,url,estado,origen_pdf,sha256\n")
        f.write(f"{id_},t,2024,Artículo,,,obtenido,sintético,{ec.sha256(tc / f'{id_}.pdf')}\n")


def prueba():
    # 1) Normalización: ligaduras, comillas tipográficas, guion de corte, espacios; mayúsculas no.
    assert clave("e\ufb03cient \ufb02ow") == clave("efficient flow")
    assert clave("manu-\nfacturing") == clave("manufacturing") and clave("real-\ntime") == clave("real-time")
    assert clave("the “expert’s” view") == clave('the "expert\'s" view')
    assert clave("Cafe\u0301") == clave("Café") and clave("Caf e\u0301") == clave("Café")
    assert clave("Word") != clave("word")
    assert clave("Prot´eg´e reasoner") == clave("Protégé reasoner") and clave("Prote´ge´") == clave("Protégé")
    # 2) Extracción de citas y prefijos.
    assert citas_de('Límite: "a b" y “c d” y «e f»') == (["a b", "c d", "e f"], None)
    assert citas_de("Ausencia: no informa el país")[0] == [] and citas_de("Ausencia: x")[1]
    assert citas_de('Límite: Paráfrasis: Tabla 2 "x"')[1]
    assert citas_de("Comparador: práctica manual o humana; “baseline”") == (["baseline"], None)
    assert citas_de("sin comillas") == ([], None)
    assert citas_con_comilla('"a" «b c»')[0] == [("a", '"'), ("b c", "«")]
    assert es_termino_latino("tácito", "«") and es_termino_latino("conocimiento tácito", "«")
    assert not es_termino_latino("tres palabras aquí", "«") and not es_termino_latino("tácito", '"')
    # 3) Páginas.
    assert paginas_de("p. 4, sec. 3.1") == [4] and paginas_de("pp. 3-5") == [3, 4, 5]
    assert paginas_de("p. 2; p. 7") == [2, 7] and paginas_de("buscado en pp. 1-12")[-1] == 12
    assert paginas_de("línea del registro") == [] and paginas_de("pp. 3, 5 y 7") == [3, 5, 7]
    with tempfile.TemporaryDirectory() as tmp:
        preparar_rsl(tmp, "R0001")
        doc = documento(tmp, "R0001")
        assert doc.n == 4
        b = doc.buscar
        assert b("Synthetic quote one appears here.", "p. 1")[0] == "hallada"
        assert b("evaluated in a manufacturing plant with real-time feedback", "p. 2")[0] == "hallada"
        assert b("word error rate of 12 percent", "p. 2") == ("hallada en otra página (3)", "3", "")
        assert b("Synthetic quote ONE", "p. 1")[0] == "no hallada" and "mayúsculas" in b("Synthetic quote ONE", "p. 1")[2]
        assert b("Further work is needed … small sample and one company only", "pp. 3-4")[0] == "hallada"
        assert b("one company only", "p. 4")[0] == "hallada"  # cruza línea
        assert b("Further work is needed. Limitations", "p. 3")[0] == "hallada"  # cruza el salto de página
        assert b("not in the document", "p. 1")[0] == "no hallada"
        assert b("time feedback from experts", "línea del registro")[:2] == ("hallada", "2")
        assert doc.en_alguna_pagina("WORKSHOP") and not doc.en_alguna_pagina("tácito")
        # 4) De punta a punta sobre un CSV de R2 sintético con una cita mala y una ausencia.
        d = Path(tmp) / "extraccion" / "R2"
        d.mkdir(parents=True)
        (d / "R0001_extraccion.csv").write_text(ec.sintetico_R2("R0001", f={
            "F03": ("NI", "buscado en pp. 1-4", "Ausencia: país"),
            "F17": ("WER 12 %", "p. 1", "Límite: “word error rate of 12 percent”"),
            "F20": ("x", "p. 4", '"invented quote"'),
            # RS-PI-04: término «…» de 1 palabra no hallado en ningún sitio → no aplica (la cita recta sí se halla).
            "F08": ("Tácito", "p. 4", 'Límite: "small sample and one" (comentario: «tácito»)'),
            # «…» de 2 palabras no hallado → no aplica; «…» de 2 palabras que sí aparece → hallada.
            "F09": ("Voz", "p. 3", "«conocimiento tácito» y «Further work»"),
            # «…» de 3 palabras no hallado → sigue «no hallada»; «…» de 1 palabra solo en mayúsculas distintas → no
            # hallada (aparece en el PDF sin distinguir mayúsculas: regla general).
            "F10": ("x", "p. 3", "«three invented words»"),
            "F11": ("Sí: x", "p. 3", "«WORKSHOP»"),
            # Comillas rectas o tipográficas de 1 palabra no hallada → sigue «no hallada».
            "F12": ("Sí", "p. 3", '"tácito" y “tácito”')}), encoding="utf-8")
        filas = procesar(tmp, "R0001", ["R2"], Path(tmp) / "c.csv", False, False)
        est = {f[2]: f[6] for f in filas}
        assert est["F03"] == "no aplica" and est["F17"] == "hallada en otra página (3)"
        assert est["F20"] == "no hallada" and est["F01"] == "hallada" and est["M02"] == "hallada"
        por_cita = {(f[2], f[3]): (f[6], f[8]) for f in filas}
        assert por_cita[("F08", 1)][0] == "hallada" and por_cita[("F08", 2)] == ("no aplica", NOTA_TERMINO)
        assert por_cita[("F09", 1)] == ("no aplica", NOTA_TERMINO) and por_cita[("F09", 2)][0] == "hallada"
        assert por_cita[("F10", 1)][0] == "no hallada"
        assert por_cita[("F11", 1)][0] == "no hallada" and "mayúsculas" in por_cita[("F11", 1)][1]
        assert por_cita[("F12", 1)][0] == "no hallada" and por_cita[("F12", 2)][0] == "no hallada"
        solo_f = procesar(tmp, "R0001", ["R2"], Path(tmp) / "f.csv", False, False, "F")
        assert {f[2][0] for f in solo_f} == {"F"} and len({f[2] for f in solo_f}) == 20
        # 5) Manifiesto: un PDF alterado aborta.
        (Path(tmp) / "texto_completo" / "R0001.pdf").write_bytes(pdf_sintetico([["x"]]))
        try:
            documento(tmp, "R0001")
            raise AssertionError("debía abortar por SHA-256")
        except SystemExit:
            pass
    print("Prueba superada: normalización, citas y prefijos, páginas, búsqueda por página y en todo el PDF, "
          "elipsis, salto de línea y de página, mayúsculas, término «…» de 1–2 palabras (RS-PI-04), extremo a extremo "
          "y control del SHA-256.")


if __name__ == "__main__":
    main()
