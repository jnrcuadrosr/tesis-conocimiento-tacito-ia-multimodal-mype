"""Test–retest de R2 (Lab 6, PROCEDIMIENTO_RSL.md, fase 5, punto 4): lista de 50 IDs y lote nuevo.

Uso (desde la raíz del proyecto):
  python preparar_retest_R2.py <revisado.csv> <carpeta_lotes_R2> <salida_lista.md> <salida_lote.md>

- Muestra preespecificada: random.Random(20261101).sample(sorted(ids_458), 50), con ids_458 = los
  IDs del CSV revisado (todas sus filas, también el duplicado confirmado).
- Cada bloque del lote es, byte a byte, el último bloque que R2 cribó para ese ID: el del lote de
  paridad si está en él; si no, el del lote de corrección; si no, el de los lotes 1–5. Así R2 recriba
  exactamente la información con la que tomó la decisión vigente (v3).
- Los bloques van en el orden del CSV revisado.
- No lee la hoja de R1 ni las decisiones de R2. Aborta si alguna salida ya existe.
"""
import csv
import random
import re
import sys
from pathlib import Path

SEMILLA, N = 20261101, 50
# Orden de prioridad: el último lote cribado manda (v3 = v2 + paridad; v2 = v1 + corrección).
LOTES = ["lote_paridad_20261101.md", "lote_correccion.md",
         "lote_1.md", "lote_2.md", "lote_3.md", "lote_4.md", "lote_5.md"]


def bloques(ruta):
    texto = ruta.read_text(encoding="utf-8")
    partes = re.split(r"(?m)^(?=### R\d{4}\s*$)", texto)
    out = {}
    for p in partes:
        m = re.match(r"### (R\d{4})\s*\n", p)
        if m:
            if m.group(1) in out:
                sys.exit(f"ABORTADO: {m.group(1)} repetido en {ruta.name}.")
            out[m.group(1)] = p.rstrip("\n")
    return out


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    csv_rev, carpeta, s_lista, s_lote = (Path(x) for x in sys.argv[1:])
    for s in (s_lista, s_lote):
        if s.exists():
            sys.exit(f"ABORTADO: {s} ya existe; la lista se versiona una sola vez.")
    with csv_rev.open(encoding="utf-8-sig", newline="") as f:
        orden = [r["id"] for r in csv.DictReader(f)]
    if len(orden) != len(set(orden)):
        sys.exit("ABORTADO: IDs repetidos en el CSV revisado.")
    muestra = random.Random(SEMILLA).sample(sorted(orden), N)
    elegidos = [i for i in orden if i in set(muestra)]  # orden del CSV

    vigente = {}
    for nombre in reversed(LOTES):  # los de menor prioridad primero; los últimos sobrescriben
        for i, b in bloques(carpeta / nombre).items():
            vigente[i] = (b, nombre)
    faltan = [i for i in elegidos if i not in vigente]
    if faltan:
        sys.exit(f"ABORTADO: sin bloque de lote para {faltan}.")

    s_lote.write_text("\n\n".join(vigente[i][0] for i in elegidos) + "\n", encoding="utf-8")
    filas = "\n".join(f"| {k} | {i} | `{vigente[i][1]}` |" for k, i in enumerate(elegidos, 1))
    s_lista.write_text(
        "# Test–retest de R2: lista de 50 registros (Lab 6)\n\n"
        "- **Regla preespecificada** (`_HARNESS/PROCEDIMIENTO_RSL.md`, fase 5, punto 4; decisión A-04 del 01/11/2026): "
        f"`random.Random({SEMILLA}).sample(sorted(ids_458), {N})`, con `ids_458` = los {len(orden)} IDs de "
        f"`{csv_rev.name}`.\n"
        "- **Generada por** `fuente/lab06/analisis/preparar_retest_R2.py`. Se versiona antes del recribado.\n"
        f"- **Lote:** `{s_lote.name}`, en el orden del CSV revisado. Cada bloque es el último que R2 cribó para "
        "ese ID (columna «Bloque tomado de»), sin cambios.\n"
        "- **Recribado:** un solo lote, en una sesión nueva, con el *prompt* `prompt_R2_cribado.md` sin cambios. "
        "No cambia ninguna decisión de R2: solo se compara con la v3.\n\n"
        "| n | ID | Bloque tomado de |\n|---|---|---|\n" + filas + "\n",
        encoding="utf-8")
    print(f"{len(elegidos)} IDs; lista: {s_lista}; lote: {s_lote}")


if __name__ == "__main__":
    main()
