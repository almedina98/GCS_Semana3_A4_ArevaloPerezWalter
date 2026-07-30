# SRS_v1.md — Especificación de Requisitos de Software

**Sistema:** E-commerce 🛒
**Versión:** 1.0

## 1. Alcance

El sistema permite a un usuario registrarse, navegar un catálogo de
productos, agregarlos a un carrito, pagar mediante checkout, y permite al
administrador generar reportes de ventas.

## 2. Requisitos funcionales (resumen)

| ID | Requisito |
|----|-----------|
| RF-01 | El usuario debe poder registrarse e iniciar sesión |
| RF-02 | El usuario debe poder buscar y filtrar productos del catálogo |
| RF-03 | El usuario debe poder agregar/quitar productos del carrito |
| RF-04 | El sistema debe procesar el pago y confirmar la orden |
| RF-05 | El administrador debe poder generar un reporte de ventas por período |

## 3. Requisitos no funcionales (RNF)

| ID | Requisito | Criterio de aceptación |
|----|-----------|--------------------------|
| RNF-01 | Rendimiento | El 95% de las búsquedas de catálogo debe responder en ≤ 2 segundos |
| RNF-02 | Seguridad | Las contraseñas deben almacenarse cifradas (hash + salt), nunca en texto plano |
| RNF-03 | Disponibilidad | El servicio de checkout debe tener disponibilidad ≥ 99% mensual |
| RNF-04 | Mantenibilidad | El módulo de checkout debe tener cobertura de pruebas ≥ 60% |

## 4. Trazabilidad

Cada requisito de este documento se referencia desde `/tests` (casos de
prueba) y desde `Lifecycle_Impact.md` cuando se evalúa el impacto de un
cambio. Todo commit que modifique un EC relacionado con un requisito debe
citar el ID del requisito (ej. `feat: valida RNF-01 en búsqueda de catálogo`).
<!-- revisado -->
