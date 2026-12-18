"""Hoja de cribado por título y resumen para R1 (Lab 6, paso 4).

Uso: python hoja_cribado.py <RSL_unicos.csv> <salida.xlsx> [carpeta_traduccion]
                              [--sobrescribir (--trasladar-de <hoja_anterior.xlsx> | --sin-trasladar)]
Una fila por registro único: ID, título y resumen originales y, si se pasa la carpeta con
los ES_lote_*.jsonl, su traducción al español al lado (apoyo; decide el original). R1 llena «Decisión»
(Incluir / Excluir / Dudoso), «Criterio» (código del primer criterio que falla) y «Nota».

Protección de la hoja de R1 (sus decisiones no se pueden regenerar):
  - aborta si existe el bloqueo de Excel ~$<nombre>.xlsx de la salida o de la hoja anterior (está abierta);
  - aborta si la salida ya existe, salvo con --sobrescribir; en ese caso, antes la copia a
    <nombre>_respaldo_<AAAAMMDD-HHMM>.xlsx en la misma carpeta;
  - --trasladar-de copia Decisión, Criterio y Nota por ID desde la hoja anterior (puede ser la misma
    salida), después de comprobar que los IDs de las dos hojas coinciden; si no coinciden, aborta.
    También aborta si en la hoja anterior hay filas sin ID con datos de R1 (se perderían);
  - --sobrescribir exige elegir: --trasladar-de (conserva las decisiones) o --sin-trasladar (la hoja nueva
    sale con Decisión, Criterio y Nota vacías; el respaldo conserva las anteriores).
"""
import argparse
import csv
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

NAVY, TEAL, AMARILLO, GRIS = "17324D", "1C8C8C", "FFF4CC", "EEF2F6"
CRITERIOS = [
    ("IC1", "Inclusión", "Estudio primario que propone, construye o evalúa un método o sistema basado en IA (reconocimiento de voz, modelos de lenguaje, modelos de visión y lenguaje o IA generativa) para capturar, elicitar, documentar o transferir conocimiento tácito, procedimental o experto."),
    ("IC2", "Inclusión", "Contexto de manufactura, producción industrial, mantenimiento o servicio técnico, oficios, o pequeñas y microempresas."),
    ("IC3", "Inclusión", "Publicado entre enero de 2016 y la fecha de búsqueda (noviembre de 2026), en inglés, español o portugués. Los registros que se publicaron en línea antes de su versión impresa (online-first) y que figuran con fecha de 2027 sí cumplen IC3."),
    ("IC4", "Inclusión", "Artículo de revista o ponencia de congreso con revisión por pares; tesis de posgrado (maestría o doctorado) de repositorios regionales. No cumplen IC4: los libros, los capítulos de libro, los informes, los sílabos y las tesis de pregrado. En esta búsqueda todas las tesis vienen de LA Referencia, que es un repositorio regional: decide cada tesis por su nivel (maestría o doctorado, frente a pregrado)."),
    ("EC1", "Exclusión", "No trata la captura de conocimiento. Ejemplos: voz para dar órdenes a máquinas; mantenimiento predictivo solo con sensores; detección de defectos; control de procesos; LLM usados para tareas en las que no se captura experiencia humana."),
    ("EC2", "Exclusión", "Fuera de contexto: salud, educación u oficina, sin componente de manufactura ni de oficio."),
    ("EC3", "Exclusión", "Estudio secundario (una revisión o un survey), editorial o artículo de posición sin método ni artefacto. Se guarda para la búsqueda por citas."),
    ("EC4", "Exclusión", "Captura sin IA: entrevistas, wikis o formularios manuales."),
]
CODIGOS = ["IC1", "IC2", "IC3", "IC4", "EC1", "EC2", "EC3", "EC4"]
CAPTURA = ("Qué cuenta como «captura de conocimiento» (IC1 y EC1): elicitar el saber hacer de los expertos para convertirlo en "
           "instrucciones, procedimientos operativos estándar (SOP), grafos de conocimiento o guías de solución de problemas; capturar "
           "la experiencia de operarios o técnicos mediante voz, video o texto; y asistentes basados en modelos de lenguaje (LLM) "
           "construidos a partir de conocimiento experto capturado, como bitácoras de mantenimiento o narraciones de expertos, cuando "
           "el artículo trata de hacer reutilizable esa experiencia.")
FECHA_ACLARACIONES = "01/11/2026"  # las aclaraciones de lab06/aclaraciones_R1_20261101.md, integradas en la hoja
COLS_R1 = ("Decisión", "Criterio", "Nota")  # las 3 últimas columnas de «Cribado», las llena R1


def abortar_si_abierta(ruta):
    """Sale con error si Excel tiene abierto el archivo (existe su bloqueo ~$)."""
    ruta = Path(ruta)
    for bloqueo in (ruta.parent / ("~$" + ruta.name), ruta.parent / ("~$" + ruta.name[2:])):
        if bloqueo.exists():
            sys.exit(f"ABORTADO: {ruta.name} está abierta en Excel (existe {bloqueo.name}). Ciérrala y vuelve a intentarlo.")


def leer_decisiones_r1(hoja):
    """Lee Decisión, Criterio y Nota por ID de una hoja de cribado anterior. No imprime nada."""
    from openpyxl import load_workbook
    ws = abrir_cribado(hoja, load_workbook)
    filas = ws.iter_rows(values_only=True)
    cab = list(next(filas, None) or [])
    i_id, *idx = indices_cabecera(cab, ("ID",) + COLS_R1, hoja)
    datos, repetidos, sin_id = {}, 0, 0
    for f in filas:
        if f is None:
            continue
        if f[i_id] in (None, ""):
            if any(f[k] not in (None, "") for k in idx):
                sin_id += 1
            continue
        if f[i_id] in datos:
            repetidos += 1
        datos[f[i_id]] = tuple(f[k] for k in idx)
    ws.parent.close()
    if sin_id:
        sys.exit(f"ABORTADO: la hoja anterior tiene {sin_id} filas sin ID con datos de R1; no se trasladó nada.")
    if repetidos:
        sys.exit(f"ABORTADO: la hoja anterior tiene {repetidos} IDs repetidos.")
    return datos


def abrir_cribado(hoja, load_workbook, read_only=True):
    """Abre la pestaña «Cribado» o sale con un mensaje claro (sin traceback)."""
    hoja = Path(hoja)
    if not hoja.is_file():
        sys.exit(f"ABORTADO: no existe el archivo {hoja}.")
    try:
        wb = load_workbook(hoja, read_only=read_only)
    except Exception as e:  # archivo dañado o que no es .xlsx
        sys.exit(f"ABORTADO: no se pudo leer {hoja.name} como libro de Excel ({type(e).__name__}).")
    if "Cribado" not in wb.sheetnames:
        sys.exit(f"ABORTADO: {hoja.name} no tiene la pestaña «Cribado».")
    return wb["Cribado"]


def indices_cabecera(cab, nombres, hoja):
    """Posición de cada columna pedida en la cabecera, o sale con un mensaje claro."""
    faltan = [n for n in nombres if n not in cab]
    if faltan:
        sys.exit(f"ABORTADO: a la pestaña «Cribado» de {Path(hoja).name} le faltan las columnas {', '.join(faltan)}.")
    return [cab.index(n) for n in nombres]


def main():
    ap = argparse.ArgumentParser(description="Hoja de cribado por título y resumen para R1.")
    ap.add_argument("entrada")
    ap.add_argument("salida")
    ap.add_argument("carpeta_traduccion", nargs="?")
    ap.add_argument("--sobrescribir", action="store_true", help="permite reemplazar una hoja existente (con respaldo previo)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--trasladar-de", dest="trasladar_de", help="hoja anterior de la que se copian Decisión, Criterio y Nota por ID")
    g.add_argument("--sin-trasladar", dest="sin_trasladar", action="store_true",
                   help="con --sobrescribir: confirma que la hoja nueva sale sin las decisiones anteriores")
    a = ap.parse_args()
    if a.sobrescribir and not (a.trasladar_de or a.sin_trasladar):
        sys.exit("ABORTADO: --sobrescribir exige --trasladar-de <hoja_anterior> (conserva Decisión, Criterio y Nota) "
                 "o --sin-trasladar (la hoja nueva sale sin ellas).")
    entrada, salida = Path(a.entrada), Path(a.salida)
    if not entrada.is_file():
        sys.exit(f"ABORTADO: no existe el CSV de entrada {entrada}.")
    abortar_si_abierta(salida)
    if salida.exists() and not a.sobrescribir:
        sys.exit(f"ABORTADO: {salida} ya existe y puede tener decisiones de R1. Usa --sobrescribir (hace un respaldo) "
                 "con --trasladar-de <hoja_anterior> (conserva las decisiones) o --sin-trasladar.")
    previas = None
    if a.trasladar_de:
        abortar_si_abierta(a.trasladar_de)
        previas = leer_decisiones_r1(a.trasladar_de)
    filas = list(csv.DictReader(open(entrada, encoding="utf-8-sig")))
    if previas is not None:
        nuevos, anteriores = {f["id"] for f in filas}, set(previas)
        if nuevos != anteriores or len(nuevos) != len(filas):
            sys.exit(f"ABORTADO: los IDs no coinciden (solo en la nueva: {len(nuevos - anteriores)}; "
                     f"solo en la anterior: {len(anteriores - nuevos)}; filas nuevas: {len(filas)}). No se trasladó nada.")
    trad = {}
    if a.carpeta_traduccion:
        archivos = sorted(Path(a.carpeta_traduccion).glob("ES_lote_*.jsonl"))  # ES_lote_correccion va después de los numerados
        archivos += [x for x in [Path(a.carpeta_traduccion) / "ES_correcciones.jsonl"] if x.exists()]  # correcciones manuales, al final
        for f in archivos:
            for linea in f.read_text(encoding="utf-8").splitlines():
                if linea.strip():
                    o = json.loads(linea)
                    trad[o["id"]] = o
        faltan = [f["id"] for f in filas if f["id"] not in trad]
        assert not faltan, f"faltan traducciones: {faltan[:10]}"
    wb = Workbook()
    borde = Border(bottom=Side(style="thin", color="C9D3DE"))

    # Hoja 1: instrucciones y criterios
    ins = wb.active
    ins.title = "Instrucciones"
    ins["A1"] = "Cribado por título y resumen: R1 (tesista)"
    ins["A1"].font = Font(bold=True, size=14, color=NAVY)
    pasos = [
        "1. Ve a la hoja «Cribado». Lee el título y el resumen de cada registro.",
        "2. En «Decisión» elige: Incluir (todos los criterios se cumplen de forma plausible con lo que dicen el título y el resumen), Excluir (al menos un criterio falla claramente) o Dudoso (el título y el resumen no bastan para decidir, o el caso es límite; pasa a texto completo).",
        "3. Si eliges Excluir, en «Criterio» pon el PRIMER código que falla, en este orden: IC4/IC3 (tipo, fecha, idioma) → EC2 → EC1 → EC4 → EC3 → IC1/IC2. Si eliges Incluir o Dudoso, «Criterio» queda vacío.",
        "4. «Nota» es opcional: una frase si dudas o si el caso es límite.",
        "5. Si dudas, Dudoso. Los registros Dudoso pasan a texto completo; si dudas entre Incluir y Excluir, elige Dudoso.",
        "6. Usa solo el título, el resumen, el año, el tipo de documento y la fuente que aparecen en la hoja. No uses lo que sepas de los autores ni de la revista o el congreso, y no busques el artículo en internet.",
        "7. Al lado del original tienes la traducción al español (hecha con IA, como apoyo). Si una frase te parece ambigua, decide por el original.",
        "8. No abras la carpeta «R2»: el cribado es independiente y el acuerdo se mide con el kappa de Cohen al final.",
        "9. Guarda cada tanto. Puedes filtrar la columna «Decisión» para ver lo que falta.",
        "10. Si ya tenías decisiones antes de que esta hoja incluyera las aclaraciones de los criterios, revísalas con ellas. Cambia solo lo que consideres.",
    ]
    for i, p in enumerate(pasos, start=3):
        ins[f"A{i}"] = p
        ins[f"A{i}"].alignment = Alignment(wrap_text=True, vertical="top")
    fila = 3 + len(pasos) + 1
    ins[f"A{fila}"] = ("Criterios (protocolo registrado en OSF: https://osf.io/usf8a/), con las aclaraciones de cómo aplicarlos "
                       f"integradas el {FECHA_ACLARACIONES}; son las mismas que recibe R2")
    ins[f"A{fila}"].font = Font(bold=True, color=NAVY)
    for j, (c, t, d) in enumerate(CRITERIOS, start=fila + 1):
        ins[f"A{j}"] = f"{c} · {t}: {d}"
        ins[f"A{j}"].alignment = Alignment(wrap_text=True, vertical="top")
    ins[f"A{fila + len(CRITERIOS) + 1}"] = CAPTURA
    ins[f"A{fila + len(CRITERIOS) + 1}"].alignment = Alignment(wrap_text=True, vertical="top")
    ins.column_dimensions["A"].width = 140

    # Hoja 2: cribado
    ws = wb.create_sheet("Cribado")
    if trad:
        cab = ["ID", "Título (original)", "Título (español)", "Año", "Tipo de documento", "Fuente", "Resumen (original)", "Resumen (español)", "Decisión", "Criterio", "Nota"]
        anchos = [8, 34, 34, 6, 12, 18, 70, 70, 11, 9, 26]
    else:
        cab = ["ID", "Título", "Año", "Tipo", "Fuente", "Resumen", "Decisión", "Criterio", "Nota"]
        anchos = [8, 45, 6, 7, 26, 95, 11, 9, 30]
    nd = len(cab) - 3  # columnas de datos; las 3 últimas las llena R1
    resumenes = {k for k, h in enumerate(cab, start=1) if h.startswith("Resumen")}
    titulos = {k for k, h in enumerate(cab, start=1) if h.startswith("Título")}
    for k, (h, w) in enumerate(zip(cab, anchos), start=1):
        c = ws.cell(row=1, column=k, value=h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=NAVY if k <= nd else TEAL)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[c.column_letter].width = w
    for i, f in enumerate(filas, start=2):
        anio = int(f["anio"]) if f["anio"].isdigit() else f["anio"]
        tipo = f.get("tipo_doc") or f["tipo"]
        original = f["resumen"] or "(sin resumen en la fuente)"
        if f.get("nota_resumen"):
            original += f"\n\n[Nota de revisión: {f['nota_resumen']}]"
        if trad:
            tr = trad[f["id"]]
            valores = [f["id"], f["titulo"], tr["titulo_es"], anio, tipo, f["fuente"], original, tr["resumen_es"]]
        else:
            valores = [f["id"], f["titulo"], anio, tipo, f["fuente"], original]
        for k, v in enumerate(valores, start=1):
            c = ws.cell(row=i, column=k, value=v)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = borde
            c.font = Font(size=9 if k in resumenes else 10, bold=(k in titulos))
        for k in (nd + 1, nd + 2, nd + 3):
            c = ws.cell(row=i, column=k)
            if previas is not None:
                c.value = previas[f["id"]][k - nd - 1]
            c.fill = PatternFill("solid", fgColor=AMARILLO)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = borde
        if i % 2 == 0:
            for k in range(1, nd + 1):
                ws.cell(row=i, column=k).fill = PatternFill("solid", fgColor=GRIS)
        ws.row_dimensions[i].height = 190 if trad else 150
    ultima = len(filas) + 1
    dv1 = DataValidation(type="list", formula1='"Incluir,Excluir,Dudoso"', allow_blank=True)
    dv2 = DataValidation(type="list", formula1='"' + ",".join(CODIGOS) + '"', allow_blank=True)
    ws.add_data_validation(dv1)
    ws.add_data_validation(dv2)
    from openpyxl.utils import get_column_letter as L
    cd, cc, cn = L(nd + 1), L(nd + 2), L(nd + 3)
    dv1.add(f"{cd}2:{cd}{ultima}")
    dv2.add(f"{cc}2:{cc}{ultima}")
    ws.freeze_panes = "C2"  # ID y título original fijos (preferencia del tesista, 01/11/2026)
    ws.auto_filter.ref = f"A1:{cn}{ultima}"

    # Hoja 3: avance
    av = wb.create_sheet("Avance")
    av["A1"] = "Avance del cribado"
    av["A1"].font = Font(bold=True, size=13, color=NAVY)
    for r, (et, fo) in enumerate([
        ("Registros", f"=COUNTA(Cribado!A2:A{ultima})"),
        ("Decididos", f"=COUNTA(Cribado!{cd}2:{cd}{ultima})"),
        ("Incluir", f'=COUNTIF(Cribado!{cd}2:{cd}{ultima},"Incluir")'),
        ("Dudoso", f'=COUNTIF(Cribado!{cd}2:{cd}{ultima},"Dudoso")'),
        ("Excluir", f'=COUNTIF(Cribado!{cd}2:{cd}{ultima},"Excluir")'),
        ("Faltan", "=B3-B4"),
    ], start=3):
        av[f"A{r}"], av[f"B{r}"] = et, fo
    av.column_dimensions["A"].width = 14
    salida.parent.mkdir(parents=True, exist_ok=True)
    if salida.exists():  # solo llega aquí con --sobrescribir
        respaldo = salida.with_name(f"{salida.stem}_respaldo_{datetime.now():%Y%m%d-%H%M}.xlsx")
        if respaldo.exists():
            sys.exit(f"ABORTADO: ya existe {respaldo.name}. Espera un minuto y repite.")
        shutil.copy2(salida, respaldo)
        print(f"respaldo -> {respaldo}")
    wb.save(salida)
    trasl = f"; Decisión, Criterio y Nota trasladadas por ID desde {Path(a.trasladar_de).name}" if previas is not None else ""
    print(f"{len(filas)} registros -> {salida}{trasl}")


if __name__ == "__main__":
    main()
