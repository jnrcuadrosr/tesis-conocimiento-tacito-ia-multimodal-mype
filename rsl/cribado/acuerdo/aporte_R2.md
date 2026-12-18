# Aporte de R2 y patrón de los no recuperados (descriptivo)

Cuentas descriptivas pedidas por la auditoría (RS-F8-03, RS-F8-05) y por G5 (JC-13b); no es un análisis registrado.

Script: `01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/aporte_R2.py` (SHA-256 `a4860fd9854ccb12d04ba334054b65c54882418bc18602db31e2290ebaa871e0`) · commit `7b4c6c487c325dfa010e0947a970a8b07348c2de`.

Entradas (SHA-256; versionado; sin cambios locales):

- `01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/CUADROS_JHUNIOR_Lab06_Libro_busqueda.xlsx`: `b7e587c98f99a264dd4f7caa9d85dd3faaab6a76f3b7f5bd0d19ff9525b1795f` · True · True
- `03_LITERATURA/05_RSL_PRISMA/texto_completo/manifiesto_TC.csv`: `23bd2942bebe391e21ce44cbdd5cf576602d4041a3e16c18b96676727de35338` · True · True
- `03_LITERATURA/05_RSL_PRISMA/cribado/acuerdo/EC5_evidencia_20261203.md`: `ff332c3686c32ee5cd1ce29018fc06bd5ccf0ecde184e1e05e357126f423e519` · True · True
- `03_LITERATURA/05_RSL_PRISMA/cribado/R2_TC/R2_TC_verificacion_final.csv`: `e9210a463cc1ebfdab112dd8f8441f29ecf7e02fa3270d85269661eaec822ea2` · True · True
- `03_LITERATURA/05_RSL_PRISMA/cribado/CUADROS_JHUNIOR_Verificacion_TC_R1_final.xlsx`: `915cfbf45c997c86577d6d3053116a89bc39ebf0633b3946447c1a81d6a5cd0f` · True · True
- `03_LITERATURA/05_RSL_PRISMA/cribado/acuerdo/verificacion_TC_R1_20261203.md`: `cb95bf1ff57f3169105aba3bdbe969e676ce176db4043b0729fa8e2442e27d7d` · True · True

## (a) Pasaron a texto completo solo por R2 (R1 Excluir; R2 Incluir o Dudoso)

| Grupo | Total | Solo por R2 |
|---|---|---|
| Buscados | 161 | 53 |
| Evaluados | 80 | 23 |
| Incluidos | 20 | 5 |
| No recuperados | 81 | 30 |

Incluidos que pasaron solo por R2: R0134, R0180, R0183, R0214, R0358.

## (b) Los dos revisores marcaron Incluir en título y resumen

- No recuperados: **11 de 81**: R0021, R0039, R0046, R0070, R0085, R0089, R0099, R0116, R0196, R0271, R0272.
- Evaluados con ese patrón: 14; de ellos, incluidos: 11.

## (c) Exclusiones «Límite» de R2 entre los 70 verificados por R1

- **30 de 70** decisiones de R2 son exclusiones con motivo «Límite».
- R1 cambió a Incluir: R0220; confirmó la exclusión: 29.
- Excluidas por R1 con un código distinto del de R2: R0424 (EC2 → EC1).
- IDs: R0006, R0010, R0013, R0020, R0028, R0040, R0042, R0053, R0064, R0101, R0112, R0114, R0127, R0133, R0148, R0166, R0167, R0189, R0200, R0220, R0255, R0305, R0361, R0362, R0366, R0375, R0383, R0390, R0407, R0424.
- Filas de R2 con «Problema de PDF» fuera de los 70 (no recuperadas): R0196.
