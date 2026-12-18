# Kappa binario y PABAK del piloto de texto completo (solo descriptivos)

Plan: protocolo_RSL.md, ampliación de la modificación 7 (05/11/2026): n, p0, tabla, kappa de Cohen binario (Incluir frente a Excluir) y PABAK, solo descriptivos, sin IC ni nivel de McHugh; modificación 10: solo los 10 del piloto.

Script: `01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/analisis/acuerdo_TC_piloto_kappa.py` (SHA-256 `8dd83faff04d274c168d22964d84730fdcbf05331720beb93c565d0df25df0c3`) · commit `7b4c6c487c325dfa010e0947a970a8b07348c2de`.

Entradas (SHA-256; versionado; sin cambios locales):

- `03_LITERATURA/05_RSL_PRISMA/cribado/CUADROS_JHUNIOR_Cribado_TC_R1_piloto.xlsx`: `7dfa14c463d6c49a34ca668d7440bf8f50f6a7f13cf3fb76d02ffc3270ab00bb` · True · True
- `03_LITERATURA/05_RSL_PRISMA/cribado/R2_TC/R2_TC_piloto.csv`: `3138e454f1f1ff3a6ab138093e7cc0414165570504b81bc32139360d951844a7` · True · True
- `03_LITERATURA/05_RSL_PRISMA/texto_completo/piloto_TC_ids.txt`: `e5c7d50fc564b37bafbe24a11e722e0185e2bc425ef329ce5db0b3dc8d8d68d1` · True · True
- `03_LITERATURA/05_RSL_PRISMA/cribado/acuerdo/acuerdo_TC_piloto_20261130.json`: `ef24fab8fee7f21907124b3b468da6505833cc647fab04246cdf65a51bbf228b` · True · True

| R1 \ R2 | Incluir | Excluir | Total |
|---|---|---|---|
| Incluir | 3 | 2 | 5 |
| Excluir | 0 | 5 | 5 |
| Total | 3 | 7 | 10 |

- n = 10; acuerdos = 8; **p₀ = 0,800**
- pₑ = 0,500 (marginales de cada revisor)
- **κ = 0,600** (sin IC)
- **PABAK = 0,600** (2p₀ − 1)

Con n = 10 no se interpretan (sin IC ni nivel de McHugh, por plan).
