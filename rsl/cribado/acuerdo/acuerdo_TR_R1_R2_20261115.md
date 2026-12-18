# Acuerdo del cribado T/R · R1 frente a R2

Generado por `kappa_TR.py` (plan preespecificado de la fase 5).

- Script en el commit `b5251a143597ad707a315f276b8b050efdde6901` (cambios sin commit: False) · Python 3.13.9 · numpy 2.5.4 · 2026-11-15T13:22:25-05:00
- Entradas (SHA-256): `CUADROS_JHUNIOR_Cribado_TR_R1.xlsx` a465b51207da…; `R2_cribado_TR_20261101_v3.csv` 3ac41aa6ddf7…; `RSL_unicos_20261101_revisado.csv` 0f738da8c1e5…

- Registros cribados: 457 · excluido por duplicado: R0456

## Análisis principal

### Primario: binario (Pasa = Incluir + Dudoso frente a Excluir)

- n = 457 · p0 = 0,772 · kappa = 0,374 (IC 95 % bootstrap percentil: 0,274 a 0,469; B = 2000, semilla 20261101, remuestras con kappa indefinido omitidas: 0)
- Nivel según McHugh (2012), solo descriptivo: mínimo · PABAK = 0,545
- Byrt et al. (1993): índice de prevalencia = -0,523 · índice de sesgo = -0,004

| R1 \ R2 | Pasa | Excluir | Total |
|---|---|---|---|
| Pasa | 57 | 51 | 108 |
| Excluir | 53 | 296 | 349 |
| Total | 110 | 347 | 457 |

- Prevalencia (distribución marginal): R1: Pasa 0,236, Excluir 0,764; R2: Pasa 0,241, Excluir 0,759

### Secundario: 3 categorías, sin ponderar

- n = 457 · p0 = 0,720 · kappa = 0,289 (IC 95 % bootstrap percentil: 0,204 a 0,373; B = 2000, semilla 20261101, remuestras con kappa indefinido omitidas: 0)
- Nivel según McHugh (2012), solo descriptivo: mínimo · PABAK = 0,580

| R1 \ R2 | Incluir | Dudoso | Excluir | Total |
|---|---|---|---|---|
| Incluir | 25 | 21 | 23 | 69 |
| Dudoso | 3 | 8 | 28 | 39 |
| Excluir | 10 | 43 | 296 | 349 |
| Total | 38 | 72 | 347 | 457 |

- Prevalencia (distribución marginal): R1: Incluir 0,151, Dudoso 0,085, Excluir 0,764; R2: Incluir 0,083, Dudoso 0,158, Excluir 0,759

## Sensibilidad (sin R0393, R0394, R0414)

### Binario

- n = 454 · p0 = 0,771 · kappa = 0,372 (IC 95 % bootstrap percentil: 0,278 a 0,470; B = 2000, semilla 20261101, remuestras con kappa indefinido omitidas: 0)
- Nivel según McHugh (2012), solo descriptivo: mínimo · PABAK = 0,542
- Byrt et al. (1993): índice de prevalencia = -0,520 · índice de sesgo = -0,004

| R1 \ R2 | Pasa | Excluir | Total |
|---|---|---|---|
| Pasa | 57 | 51 | 108 |
| Excluir | 53 | 293 | 346 |
| Total | 110 | 344 | 454 |

- Prevalencia (distribución marginal): R1: Pasa 0,238, Excluir 0,762; R2: Pasa 0,242, Excluir 0,758

### 3 categorías

- n = 454 · p0 = 0,718 · kappa = 0,288 (IC 95 % bootstrap percentil: 0,212 a 0,372; B = 2000, semilla 20261101, remuestras con kappa indefinido omitidas: 0)
- Nivel según McHugh (2012), solo descriptivo: mínimo · PABAK = 0,577

| R1 \ R2 | Incluir | Dudoso | Excluir | Total |
|---|---|---|---|---|
| Incluir | 25 | 21 | 23 | 69 |
| Dudoso | 3 | 8 | 28 | 39 |
| Excluir | 10 | 43 | 293 | 346 |
| Total | 38 | 72 | 344 | 454 |

- Prevalencia (distribución marginal): R1: Incluir 0,152, Dudoso 0,086, Excluir 0,762; R2: Incluir 0,084, Dudoso 0,159, Excluir 0,758

## Acuerdo por código (descriptivo)

- Ambos excluyen: 296 · mismo código: 186 (0,628)

## Paso a texto completo (regla liberal)

- Pasan (R1 o R2 ∈ {Incluir, Dudoso}): 161

## Decisiones de cálculo que se declaran en el informe

- Las remuestras *bootstrap* con kappa indefinido se omiten y se informa cuántas fueron; si superan el 1 %, se declara como limitación del IC.
- Generador `numpy.random.default_rng(20261101)` (PCG64), reiniciado en cada análisis; percentiles con la interpolación lineal por defecto de numpy.
- Prevalencia = distribución marginal de cada revisor. La sensibilidad repite solo el kappa.
- McHugh (2012): se clasifica el kappa redondeado a 2 decimales; «ninguno» incluye los valores negativos.
- El test–retest se informa con las mismas medidas descriptivas del punto 3, con el binario como principal; la interfaz, el modelo, la fecha y el tamaño de lote van en el informe.
