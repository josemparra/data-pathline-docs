# Data Pathline — Documentación Oficial API REST v1 y Servidor MCP

Documentación pública para integraciones **API REST v1**, **Webhooks HMAC-SHA256**, **Model Context Protocol (MCP)** y **Universal Commerce Protocol (UCP)** de **[Data Pathline](https://data.pathline.es)**, la plataforma B2B de inteligencia societaria y censo mercantil oficial (BORME) de España enriquecido con presencia digital verificada.

---

## Enlaces principales

| Recurso | URL |
| :--- | :--- |
| **Portal web** | https://data.pathline.es |
| **Panel y API Keys** | https://data.pathline.es/mi-cuenta |
| **Documentación web (ES / EN)** | https://data.pathline.es/api-docs.html · https://data.pathline.es/en/api-docs.html |
| **Swagger UI (OpenAPI)** | https://data.pathline.es/api/docs |
| **Especificación OpenAPI JSON** | https://data.pathline.es/api/openapi.json |
| **Endpoint MCP (Streamable HTTP)** | https://data.pathline.es/mcp |
| **Glama MCP Connector** | [![Data Pathline MCP connector](https://glama.ai/mcp/connectors/es.pathline.data/data-pathline/badges/score.svg)](https://glama.ai/mcp/connectors/es.pathline.data/data-pathline) |
| **Manifiesto Google UCP** | https://data.pathline.es/.well-known/ucp |
| **Índice para LLMs (`llms.txt`)** | https://data.pathline.es/llms.txt |

---

## Contenido de este repositorio

- **[Guía de la API REST v1 y Webhooks](docs/api-rest.md)** — Autenticación, límites de cuota, endpoints de búsqueda, desbloqueo, actos BORME, incidencias públicas, exportación CSV, gestión de claves y verificación HMAC-SHA256.
- **[Guía del Servidor MCP](docs/mcp-server.md)** — Conexión mediante Streamable HTTP (JSON-RPC 2.0), catálogo de herramientas (`buscar_empresas`, `resumen_territorial`, `obtener_actos_borme`, `obtener_incidencias_publicas`, `desbloquear_empresa`, `listar_planes_y_ucp`) y configuración para Claude Desktop, Cursor, Antigravity y n8n.
- **[Descubrimiento UCP y `llms.txt`](docs/ucp-y-llms.md)** — Estándares de descubrimiento automático para agentes IA.
- **[Ejemplos de código](examples/)** — Snippets listos para usar en Python y JSON.

---

## Inicio rápido

### 1. API REST (cURL)

La búsqueda básica (`GET /api/v1/empresas/buscar`) y el resumen territorial (`GET /api/v1/geo/resumen`) admiten consultas públicas con *Data Masking*. Para obtener datos sin enmascarar, desbloquear fichas, consultar actos BORME o incidencias públicas, envía tu clave `dp_live_...` en la cabecera `X-API-Key`:

```bash
curl -s "https://data.pathline.es/api/v1/empresas/buscar?provincia=Madrid&solo_borme=true&limit=10" \
  -H "X-API-Key: dp_live_tu_clave_aqui"
```

### 2. Servidor MCP (Claude Desktop / Cursor / Clientes MCP)

```json
{
  "mcpServers": {
    "data-pathline": {
      "url": "https://data.pathline.es/mcp",
      "headers": {
        "X-API-Key": "dp_live_tu_clave_aqui"
      }
    }
  }
}
```

> También se acepta la cabecera estándar `Authorization: Bearer dp_live_tu_clave_aqui`.

---

## Planes y cuotas

| Plan | Créditos / mes | Acceso API / RPM | Enlace |
| :--- | :---: | :---: | :--- |
| **Freemium** | 25 | Uso web / MCP público | https://data.pathline.es/#planes |
| **Starter** | 1.000 | Uso web + exportación CSV (máx. 100 sin KYC) | https://data.pathline.es/#planes |
| **Pro** | 5.000 | 120 RPM (API Key `dp_live_...`) | https://data.pathline.es/#planes |
| **Enterprise** | 30.000 | 600 RPM (API Key `dp_live_...`) | https://data.pathline.es/#planes |

---

## Soporte y cumplimiento RGPD

- Contacto técnico y comercial: `gestion@pathline.es`
- Aviso legal, términos y RGPD: https://data.pathline.es/legal.html
- Retirada pública de ficha (Art. 21 RGPD): `POST /api/v1/opt-out`
