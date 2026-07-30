# Quality_Model.md — Modelo de Calidad (ISO/IEC 25010)

**Sistema:** E-commerce 🛒

Se adopta el modelo **ISO/IEC 25010**. De sus 8 características se trabajan
6 atributos, traducidos a métricas verificables (no solo nombradas).

| Atributo | Definición (1 línea) | Métrica verificable | EC que lo soporta |
|----------|------------------------|------------------------|---------------------|
| Eficiencia de desempeño | Uso adecuado de recursos y tiempo de respuesta | El 95% de las búsquedas de catálogo responde en ≤ 2s (RNF-01) | /src (cart/checkout), /tests |
| Seguridad | Protección contra acceso y uso no autorizado | 0 contraseñas almacenadas en texto plano; 100% de endpoints de pago requieren token válido | /config, /src |
| Mantenibilidad | Facilidad para modificar el sistema sin introducir errores | Cobertura de pruebas ≥ 60% en el módulo de checkout | /src, /tests |
| Fiabilidad | Capacidad de mantenerse operativo bajo condiciones especificadas | Disponibilidad ≥ 99% mensual del servicio de checkout | /src, /config |
| Usabilidad | Facilidad de uso para completar tareas | ≤ 3 clics para completar el checkout desde el carrito | /src (cart_service.py) |
| Compatibilidad | Capacidad de operar correctamente con otros sistemas/entornos | 100% de las transacciones procesadas correctamente por la pasarela de pago externa en pruebas de integración | /src, /tests |

## Métricas estrella (las más importantes para este caso)

1. **Rendimiento de búsqueda (RNF-01):** ≤ 2 segundos en el 95% de las
   búsquedas frecuentes del catálogo. Es crítica porque afecta directamente
   la conversión de ventas (un catálogo lento reduce las compras).
2. **Seguridad de credenciales:** 0 contraseñas en texto plano, verificado
   mediante revisión de `/config` y `/src` en cada línea base. Es crítica
   porque una fuga de credenciales compromete la confianza del cliente y
   tiene implicaciones legales.
   <!-- revisado -->
