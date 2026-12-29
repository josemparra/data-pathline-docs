# Servidor MCP (Model Context Protocol) — Data Pathline

Data Pathline expone un servidor oficial **Model Context Protocol (MCP)** sobre **Streamable HTTP (JSON-RPC 2.0)** para que asistentes y agentes autónomos (Claude Desktop, Cursor, Antigravity, n8n, etc.) consulten el censo B2B de sociedades mercantiles de España directamente.

---

## 1. Datos de conexión

| Parámetro | Valor |
| :--- | :--- |
| **Endpoint MCP** | `https://data.pathline.es/mcp` |
| **Métodos HTTP** | `GET` (metadatos del servidor) · `POST` (JSON-RPC 2.0) |
| **Versión del protocolo** | `2025-03-26` |
| **Autenticación** | `X-API-Key: dp_live_...` o `Authorization: Bearer dp_live_...` |
| **Manifiesto UCP** | `https://data.pathline.es/.well-known/ucp` |
| **Glama MCP Connector** | [![Data Pathline MCP connector](https://glama.ai/mcp/connectors/es.pathline.data/data-pathline/badges/score.svg)](https://glama.ai/mcp/connectors/es.pathline.data/data-pathline) |

> Las herramientas `buscar_empresas` (con *Data Masking*) y `resumen_territorial` pueden invocarse sin API Key bajo límite de tasa por IP. Para desbloquear fichas o consultar actos BORME e incidencias públicas es obligatorio enviar una API Key válida de plan Pro o Enterprise.

---

## 2. Herramientas MCP expuestas (`tools/list`)

### `buscar_empresas`
Busca sociedades mercantiles B2B de España en Data Pathline (censo BORME + presencia digital verificada).

**Parámetros (`inputSchema`):**
- `q` *(string)*: Texto de búsqueda (razón social o CIF).
- `provincia` *(string)*: Provincia (ej. `Madrid`, `Barcelona`).
- `municipio` *(string)*: Municipio.
- `codigo_postal` *(string)*: Código postal (5 dígitos).
- `cnae` *(string)*: Código CNAE.
- `solo_borme` *(boolean, por defecto `false`)*: Solo sociedades con actos BORME recientes.
- `solo_vigentes` *(boolean, por defecto `true`)*: Excluir sociedades extinguidas.
- `limit` *(integer, `1..50`, por defecto `10`)*: Número máximo de resultados.

---

### `resumen_territorial`
Obtiene estadísticas territoriales en tiempo real de sociedades mercantiles B2B, actos BORME e incidencias públicas oficiales en España o en una provincia.

**Parámetros (`inputSchema`):**
- `provincia` *(string, opcional)*: Filtrar por provincia.

---

### `obtener_actos_borme`
Obtiene el historial oficial de actos mercantiles del BORME para una sociedad. Requiere API Key y ficha previamente desbloqueada.

**Parámetros (`inputSchema`):**
- `empresa_id` *(integer, **requerido**)*: ID interno de la empresa en Data Pathline.

---

### `obtener_incidencias_publicas`
Obtiene el detalle oficial de incidencias públicas (AEAT Deudores, BORME Concursos, AEPD, CNMC, BdE, etc.) para una sociedad. Requiere API Key y ficha previamente desbloqueada.

**Parámetros (`inputSchema`):**
- `empresa_id` *(integer, **requerido**)*: ID interno de la empresa en Data Pathline.

---

### `desbloquear_empresa`
Desbloquea la ficha completa de una sociedad (teléfono, email corporativo, web y CIF) consumiendo 1 crédito de tu cuenta. Requiere API Key.

**Parámetros (`inputSchema`):**
- `empresa_id` *(integer, **requerido**)*: ID de la empresa a desbloquear.

---

### `listar_planes_y_ucp`
Devuelve los planes disponibles de Data Pathline (`freemium`, `starter`, `pro`, `enterprise`), límites de créditos/API y los enlaces de contratación y manifiesto UCP.

**Parámetros (`inputSchema`):** Ninguno (`{}`).

---

## 3. Configuración en clientes MCP

### Claude Desktop / Cursor / Antigravity

Añade el bloque siguiente a tu archivo de configuración MCP (`claude_desktop_config.json`, `.cursor/mcp.json`, etc.):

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

### Prueba directa con `curl` (JSON-RPC 2.0)

**1. Inspeccionar metadatos del servidor:**
```bash
curl -s https://data.pathline.es/mcp
```

**2. Inicializar sesión (`initialize`):**
```bash
curl -s -X POST https://data.pathline.es/mcp \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
      "protocolVersion": "2025-03-26",
      "capabilities": {},
      "clientInfo": { "name": "curl-client", "version": "1.0.0" }
    }
  }'
```

**3. Listar herramientas (`tools/list`):**
```bash
curl -s -X POST https://data.pathline.es/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

**4. Invocar una herramienta (`tools/call`):**
```bash
curl -s -X POST https://data.pathline.es/mcp \
  -H "Content-Type: application/json" \
  -H "X-API-Key: dp_live_tu_clave_aqui" \
  -d '{
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/call",
    "params": {
      "name": "buscar_empresas",
      "arguments": {
        "provincia": "Madrid",
        "solo_borme": true,
        "limit": 5
      }
    }
  }'
```
