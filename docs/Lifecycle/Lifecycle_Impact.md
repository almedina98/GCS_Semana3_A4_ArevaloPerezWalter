# Lifecycle_Impact.md — Simulación de cambio y su impacto por fase

**Sistema:** E-commerce 🛒
**Cambio simulado:** Caso 1 (Rendimiento) — RNF-01 "≤ 2 segundos en búsquedas
de catálogo, en el 95% de los casos".

## Contexto del cambio

El equipo detecta, tras una campaña de marketing, que el catálogo tarda en
promedio 4.5 segundos en responder bajo carga. Se decide formalizar y
endurecer el requisito de rendimiento (RNF-01) y llevarlo a un cambio
controlado con evidencia de prueba.

## Impacto por fase

| Fase | ¿Qué cambia? | EC afectados | Riesgo si no se controla | Evidencia de validación |
|------|----------------|----------------|------------------------------|----------------------------|
| Requisitos | Se actualiza el criterio de aceptación de RNF-01 y se documenta el umbral de 2s | SRS_v1.md | Ambigüedad sobre qué se considera "rápido" → retrabajo y discusiones de alcance | Revisión y aprobación del PO, checklist de cambio |
| Diseño | Se decide agregar caché de resultados de búsqueda frecuente | Quality_Model.md (se referencia el nuevo diseño) | Diseño no documentado → decisiones no trazables a futuro | Diagrama/nota de diseño revisada por el líder técnico |
| Implementación | Se modifica `cart_service.py` para usar la caché | cart_service.py | Cambios directos en producción sin control → regresiones silenciosas | Pull request revisado + commit referenciando RNF-01 |
| Pruebas | Se agrega una prueba de rendimiento automatizada | test_checkout.py (y nueva prueba de catálogo) | "Funciona en mi PC", pero falla bajo carga real | Captura de ejecución de la prueba con tiempo medido |
| Despliegue | Se libera la nueva versión con la caché activa | config.example (parámetro de TTL de caché) | Configuración mal ajustada en producción → resultados desactualizados para el usuario | Monitoreo post-despliegue + captura de métricas |
| Mantenimiento | Se monitorea el tiempo de respuesta de forma continua | Quality_Model.md (métrica viva) | El requisito se cumple hoy pero se degrada con el tiempo sin nadie notarlo | Reporte periódico de métricas comparado contra el umbral |

## Fase más costosa para cambios

**La fase de Requisitos es la más costosa cuando el cambio se detecta
tarde.** Si un ajuste como este se descubre recién en producción (fase de
Mantenimiento), el costo de corregirlo se multiplica: hay que revisar
diseño, reimplementar, volver a probar y volver a desplegar, además de que
ya hubo impacto real en usuarios (pérdida de ventas por lentitud). Esto es
justamente lo que la Gestión de la Configuración busca evitar: al tener EC
versionados y trazables desde el requisito hasta la prueba, el cambio se
detecta y controla antes de escalar en costo.
<!-- revisado -->
