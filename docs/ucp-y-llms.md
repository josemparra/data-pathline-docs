# Descubrimiento para Agentes IA (UCP y `llms.txt`)

Data Pathline implementa estándares abiertos de descubrimiento para que agentes autónomos, LLMs y plataformas de comercio agéntico localicen automáticamente sus capacidades REST y MCP.

## 1. Google Universal Commerce Protocol (UCP)

- **URL:** `https://data.pathline.es/.well-known/ucp`
- **Versión UCP:** `2026-08-25`

El manifiesto declara:
- Transporte **REST** (`https://data.pathline.es/api/v1` con esquema `https://data.pathline.es/api/openapi.json`)
- Transporte **MCP** (`https://data.pathline.es/mcp`)
- Capacidad `dev.ucp.shopping.checkout`
- Handler de pago **`com.google.pay`** (`PAYMENT_GATEWAY` → `stripe`, `merchantId`: `BCR2DN6D7XN6NYAN`)
- Esquema de autenticación (`X-API-Key` obtenida en `https://data.pathline.es/mi-cuenta`)
- Planes vigentes (`freemium`, `starter`, `pro`, `enterprise`)

### Endpoints REST de Checkout UCP (`/api/v1/checkout-sessions`)

Los endpoints UCP de producción implementan la especificación oficial de Google UCP con validación de firmas HTTP **RFC 9421** (`Signature`, `Signature-Input`, `Content-Digest` contra JWKS de Google) y cálculo de IVA (21 % España / 0 % VIES intracomunitario) en tiempo real:

| Método & Ruta | Descripción |
| :--- | :--- |
| `POST /api/v1/checkout-sessions` | Crea una sesión de checkout UCP con totales, impuestos y `payment.handlers` (`com.google.pay`). |
| `GET /api/v1/checkout-sessions/{id}` | Consulta el estado de la sesión. |
| `PUT /api/v1/checkout-sessions/{id}` | Actualiza artículos/comprador y recalcula IVA en tiempo real. |
| `POST /api/v1/checkout-sessions/{id}/complete` | Procesa el token de Google Pay vía Stripe, activa créditos y emite factura `I2027-XXXX`. |
| `POST /api/v1/checkout-sessions/{id}/cancel` | Cancela una sesión pendiente. |

## 2. `llms.txt`

- **URL:** `https://data.pathline.es/llms.txt`

Proporciona un resumen estructurado en Markdown optimizado para modelos de lenguaje con:
- URLs canónicas de MCP, UCP, API Docs y OpenAPI.
- Listado de herramientas MCP disponibles.
- Resumen de autenticación y planes.
