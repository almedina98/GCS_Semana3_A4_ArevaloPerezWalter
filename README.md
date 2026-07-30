# GCS_Semana3_A4_ArevaloPerezWalter

Repositorio de la actividad **"Práctica aplicada: EC + Calidad + Ciclo de desarrollo"** —
Gestión de la Configuración de Software (Semana 3, Actividad 4).

**Autor:** Walter Alexander Arevalo Perez
**Correo:** walterap79@uniandes.edu.ec

## Caso elegido: Sistema de E-commerce 🛒

Se trabaja sobre una tienda en línea sencilla cuyo proceso principal es:
**registro de usuario → catálogo/carrito → checkout y pago → generación de reportes de ventas.**
Este flujo permite definir Elementos de Configuración (EC) claros, atributos de
calidad medibles y un análisis de impacto de cambios por fase del ciclo de vida.

## Estructura del repositorio

```
/docs
  /SRS         -> Especificación de requisitos (SRS_v1.md)
  /Quality     -> Modelo de calidad y métricas (Quality_Model.md)
  /Lifecycle   -> Análisis de impacto de cambios (Lifecycle_Impact.md)
/src           -> Código fuente (stub del sistema)
/tests         -> Pruebas automatizadas
/config        -> Archivos de configuración
CM_PLAN.md     -> Plan de Gestión de la Configuración (lista de EC)
CHANGELOG.md   -> Historial de cambios relevantes
README.md      -> Este archivo
```

## Línea base

La versión aprobada de esta entrega está etiquetada como **`v1.0`**, que incluye
los EC definidos, el modelo de calidad y el análisis de impacto en el ciclo de
desarrollo.

```
git tag -a v1.0 -m "Baseline v1.0: EC + Quality Model + Lifecycle Impact"
git push origin v1.0
```

## Cómo publicar este repositorio

Este proyecto fue preparado localmente (estructura + commits + tag). Para
publicarlo en GitHub/GitLab:

```bash
cd GCS_Semana3_A4_ArevaloPerezWalter
git remote add origin <URL_DE_TU_REPOSITORIO_VACIO>
git branch -M main
git push -u origin main
git push origin v1.0
```
