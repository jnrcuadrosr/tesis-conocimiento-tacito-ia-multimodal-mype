# R0458 · Registro de la codificación a ciegas (R3, tarea 1)

- **Modelo:** claude-opus-5-5
- **Interfaz:** subagente de Claude Code con la herramienta de lectura de archivos
- **Fecha y hora:** 2026-12-04 06:33 HPS
- **Instrucciones:** tarea 1 de `prompt_R3_extraccion_v2.md` (v2, SHA-256 e651d0d6e1875c940f852bc5c023e919e52f3532ab5c440556a2d61fe143625c)
- **Páginas leídas:** 1-10 (todo el PDF: texto, Tablas 1 y 2, Figura 1, conclusión y referencias). El PDF corresponde al registro (título, revista 14(1), 1198-1207).

## Términos buscados para cada `N`

- **M06:** noise, noisy, SNR, acoustic, sound, environment (solo aparece «environment(s)» en sentido de entorno organizativo o de TI; nada sobre ruido acústico).
- **M09:** offline, edge, on-device, local, cloud, API, internet, connectivity (aparecen «cloud-based, scalable pricing», «commercial application programming interface (API) model», «API-based data exchange» y «cloud-hosted deployments»; ninguna afirmación sobre funcionamiento sin conexión, en el borde ni sobre el efecto de la conectividad).

## Casos difíciles

1. **M11 y M12 (E con «Límite:»):** el caso se presenta como «representative case application» y la Figura 1 cita [2-9]; las cifras (incorporación de 12 a 7 semanas, adopción del 87 %) se informan sin método de recogida, lo que deja dudas sobre si son datos propios medidos.
2. **M04 (D con «Límite:»):** el LLM genera las respuestas en un despliegue real, pero solo se informan KPI de negocio; la salida generativa no se evalúa directamente.
3. **M09 (N):** se ofrece la opción de un modelo abierto ajustado, pero no se dice que sea local ni que funcione sin conexión; por eso N y no D.

## Archivos abiertos

- <temporal>/r3t1v2.md
- <temporal>/blk/R0458.md
- <repo>/01_SEMINARIO_CURSO/03_LABORATORIOS_PROPIOS/fuente/lab06/formulario_extraccion_v2.md
- <repo>/03_LITERATURA/05_RSL_PRISMA/texto_completo/R0458.pdf
