# Sesiones anuladas (Lab 6, fase 7, v2)

| Estudio | Tarea | Motivo | Rastro |
|---|---|---|---|
| R0034 | R3_ciego | Salida incompleta: falta la fila M04 (21 de 22 filas); ceguera conservada (10 llamadas, 0 prohibidas). Se repite en una sesión nueva. | R0034_*_anulada1.* |
| R0134 | R3_ciego | Salida incompleta: falta la fila M04 (21 de 22 filas); ceguera conservada (12 llamadas, 0 prohibidas). Se repite en una sesión nueva. | R0134_*_anulada1.* |

Patrón para la auditoría de la fase 7: en las dos anulaciones falta M04, la única columna M sin términos de búsqueda de ausencias en la tarea 1 del prompt de R3 (que sí pide 22 filas, M02–M12). No se cambia el prompt congelado durante la etapa; se repite la sesión y se informa el número de anulaciones.

| R0192 | R3_ciego | Salida incompleta: falta la fila M04 (21 de 22 filas); ceguera conservada (12 llamadas, 0 prohibidas). Se repite en una sesión nueva. | R0192_*_anulada1.* |

Medida operativa desde la tercera anulación (04/12/2026, orquestador): el mensaje de lanzamiento de las sesiones de R3 ciego posteriores repite el requisito ya escrito en el prompt congelado («exactly 22 rows… M02–M12»), recordando que M02–M12 incluye M04. No añade ni cambia ningún criterio de codificación; se declara en el informe con el número de sesiones afectadas.
