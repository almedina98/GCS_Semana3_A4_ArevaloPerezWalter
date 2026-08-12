# CHANGELOG

## [v1.0] - Baseline
### Added
- Estructura inicial del repositorio (`/docs`, `/src`, `/tests`, `/config`).
- `CM_PLAN.md` con 8 Elementos de Configuración identificados y justificados.
- `SRS_v1.md` con requisitos funcionales y no funcionales (RF-01 a RF-05, RNF-01 a RNF-04).
- `Quality_Model.md` basado en ISO/IEC 25010 con 6 atributos y métricas verificables.
- `Lifecycle_Impact.md` con simulación de cambio (RNF-01) y su impacto por fase.
- Código base: `cart_service.py`, `checkout_service.py`.
- Pruebas automatizadas: `test_checkout.py`.
- Configuración de ejemplo: `config.example`.
## [CR-004] - Lote y fecha de caducidad

### Agregado
- Registro del campo lote para productos perecibles.
- Registro de la fecha de caducidad para productos perecibles.
- Validación obligatoria de lote y fecha de caducidad.
- Inclusión de estos datos en reportes y exportación de información.
- Pruebas automatizadas para validar el cambio solicitado.

### Archivos afectados
- `src/inventario.py`
- `pruebas/test_inventario.py`

### Solicitud de cambio
- ID: CR-004-SEM4-AREVALO-PEREZ
- Tipo: Funcional
- Prioridad: Alta
