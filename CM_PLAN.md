# CM_PLAN.md — Plan de Gestión de la Configuración

**Caso:** Sistema de E-commerce 🛒
**Autor:** Walter Alexander Arevalo Perez

## Propósito

Identificar y justificar los Elementos de Configuración (EC) del sistema, de
forma que todo artefacto que afecte al producto quede controlado, versionado
y trazable dentro del repositorio.

## Lista de Elementos de Configuración (EC)

| # | EC | Ubicación | ¿Por qué es EC? | Quién lo modifica |
|---|----|-----------|------------------|--------------------|
| 1 | SRS_v1.md | /docs/SRS/ | Define los requisitos funcionales y no funcionales; cualquier cambio aquí afecta el alcance, el diseño y las pruebas | Analista de negocio / Product Owner |
| 2 | Quality_Model.md | /docs/Quality/ | Fija los atributos de calidad y las métricas que el sistema debe cumplir; guía las pruebas de aceptación | QA Lead |
| 3 | Lifecycle_Impact.md | /docs/Lifecycle/ | Documenta el impacto de un cambio en cada fase; sirve de referencia para futuras solicitudes de cambio | Líder técnico |
| 4 | config.example | /config/ | Parametriza el comportamiento del sistema (endpoints, límites, feature flags); un cambio aquí afecta directamente la ejecución en producción | DevOps / Backend Dev |
| 5 | checkout_service.py | /src/ | Código fuente crítico del proceso de pago; errores aquí impactan directamente ventas e ingresos | Backend Dev |
| 6 | cart_service.py | /src/ | Código fuente del carrito de compras; su lógica determina el total a cobrar y el inventario reservado | Backend Dev |
| 7 | test_checkout.py | /tests/ | Valida el comportamiento del checkout; detecta regresiones cuando se modifica el EC #5 | QA / Dev |
| 8 | CHANGELOG.md | / (raíz) | Registra qué cambió, cuándo y por qué en cada versión; es la evidencia de trazabilidad del proyecto | Todo el equipo (vía PR) |

## Criterios usados (checklist de "artefacto controlado")

Cada EC de la tabla anterior cumple:
- Está versionado en el repositorio (no en máquinas locales).
- Tiene historial de cambios (commits).
- Tiene un responsable/propósito claro.
- Puede validarse (revisión, prueba o ejecución).
- Se relaciona directamente con requisitos o calidad del producto.

## Elementos que se descartaron como EC

Se evaluaron y **no** se consideran EC porque no afectan al producto ni son
auditables por sí mismos: notas personales de reuniones, borradores de
correos internos, y archivos temporales de IDE (`.vscode/`, `__pycache__/`).
<!-- revisado -->

