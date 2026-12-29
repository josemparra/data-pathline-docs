# Descubrimiento para Agentes IA (UCP y `llms.txt`)

Data Pathline implementa estándares abiertos de descubrimiento para que agentes autónomos, LLMs y plataformas de comercio agéntico localicen automáticamente sus capacidades REST y MCP.

## 1. Google Universal Commerce Protocol (UCP)

- **URL:** `https://data.pathline.es/.well-known/ucp`
- **Versión UCP:** `2026-08-25`

El manifiesto declara:
- Transporte **MCP** (`https://data.pathline.es/mcp`)
- Transporte **REST** (`https://data.pathline.es/api/v1` con esquema `https://data.pathline.es/api/openapi.json`)
- Capacidad `dev.ucp.shopping.checkout`
- Esquema de autenticación (`X-API-Key` obtenida en `https://data.pathline.es/mi-cuenta`)
- Planes vigentes (`freemium`, `starter`, `pro`, `enterprise`)

## 2. `llms.txt`

- **URL:** `https://data.pathline.es/llms.txt`

Proporciona un resumen estructurado en Markdown optimizado para modelos de lenguaje con:
- URLs canónicas de MCP, UCP, API Docs y OpenAPI.
- Listado de herramientas MCP disponibles.
- Resumen de autenticación y planes.
