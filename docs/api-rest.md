# API REST v1 y Webhooks — Data Pathline

- **Base URL:** `https://data.pathline.es`
- **Swagger Interactivo:** `https://data.pathline.es/api/docs`
- **OpenAPI JSON:** `https://data.pathline.es/api/openapi.json`

---

## 1. Autenticación

La API admite dos mecanismos de autenticación:

1. **API Key (recomendado para integraciones server-to-server y MCP):**
   - Cabecera `X-API-Key: dp_live_...`
   - Se genera y rota desde [Mi Cuenta](https://data.pathline.es/mi-cuenta) (planes **Pro** y **Enterprise**).
   - Admite *scopes* granulares (`read:empresas`, `export:csv`) y caducidad configurable.
2. **Token de sesión JWT:**
   - Cabecera `Authorization: Bearer <JWT>`

### Rate Limiting

Las peticiones están limitadas por IP, usuario y clave en Redis según el plan contratado (`15 req/min` en búsquedas anónimas por IP, `120 RPM` en Pro, `600 RPM` en Enterprise). Al superar el límite se devuelve `HTTP 429`.

---

## 2. Endpoints de Datos Empresariales

### `GET /api/v1/geo/resumen`

Devuelve estadísticas territoriales en tiempo real de sociedades mercantiles B2B, actos BORME e incidencias públicas en España o filtradas por provincia/municipio.

**Parámetros de consulta (query):**
- `provincia` *(opcional, string)*: Nombre de la provincia (ej. `Madrid`, `Barcelona`).
- `municipio` *(opcional, string)*: Nombre del municipio.

```bash
curl -s "https://data.pathline.es/api/v1/geo/resumen?provincia=Madrid"
```

---

### `GET /api/v1/empresas/buscar`

Búsqueda de sociedades mercantiles con paginación por cursor y *Data Masking* automático cuando la ficha no está desbloqueada.

**Parámetros de consulta (query):**
- `q` *(opcional, string)*: Razón social o CIF.
- `provincia` *(opcional, string)*: Provincia.
- `municipio` *(opcional, string)*: Municipio.
- `codigo_postal` *(opcional, string)*: Código postal (5 dígitos).
- `distrito` *(opcional, string)*: Distrito.
- `cnae` *(opcional, string)*: Código CNAE.
- `tipo_entidad` *(opcional, string)*: Filtro por tipo de entidad.
- `solo_vigentes` *(bool, por defecto `true`)*: Excluir sociedades extinguidas.
- `solo_borme` *(bool, por defecto `false`)*: Solo sociedades con actos BORME recientes.
- `cursor_id` *(int, por defecto `0`)*: Cursor de paginación.
- `limit` *(int, `1..50`, por defecto `20`)*: Resultados por página.
- `acumulado_visto` *(int, máx. `1000`)*: Control de profundidad de cursor.

> **Nota RGPD:** En búsqueda pública solo se exponen etiquetas societarias resumidas (nunca nombres de personas físicas ni el texto íntegro del BORME o detalle de incidencias).

```bash
curl -s "https://data.pathline.es/api/v1/empresas/buscar?q=fotovoltaica&provincia=Madrid&limit=10" \
  -H "X-API-Key: dp_live_tu_clave_aqui"
```

---

### `POST /api/v1/empresas/desbloquear`

Desbloquea hasta **200 IDs** de sociedades por llamada, devolviendo los datos completos verificados (teléfono, email corporativo, web, CIF, dirección y linaje). Consume **1 crédito** por cada ficha nueva desbloqueada (las ya desbloqueadas previamente por la cuenta no vuelven a consumir crédito).

**Cuerpo JSON:**
```json
{
  "empresa_ids": [1024, 2048]
}
```

---

### `GET /api/v1/empresas/{empresa_id}/actos-borme`

Devuelve el historial oficial de actos mercantiles publicados en el BORME (BOE), incluyendo número de acto, fecha, tipos de acto y texto íntegro oficial (máximo 100 actos recientes).

- **Requisito:** Usuario autenticado y ficha previamente desbloqueada.

---

### `GET /api/v1/empresas/{empresa_id}/incidencias`

Devuelve el detalle oficial de incidencias públicas (AEAT Deudores, BORME Concursos/Insolvencias, AEPD, CNMC, CNMV, BdE, DGSFP, SEPBLAC, BDNS, Consumo) con organismo, expediente, fecha, importe y enlace oficial.

- **Requisito:** Usuario autenticado y ficha previamente desbloqueada.

---

### `GET /api/v1/empresas/{empresa_id}/historico`

Consulta el histórico de cambios de estado y verificación de una ficha.

---

### `GET /api/v1/empresas/exportar.csv`

Exportación controlada en formato CSV con *Canary Token* anti-filtración.

**Parámetros de consulta (query):**
- `provincia` *(opcional, string)*
- `municipio` *(opcional, string)*
- `tipo_entidad` *(opcional, string)*
- `limit` *(int, `1..500`, por defecto `100`)*

**Requisitos:**
- Plan de pago (`Starter`, `Pro` o `Enterprise`).
- Si se usa `X-API-Key`, requiere el *scope* `export:csv`.
- Exportaciones de más de `100` registros requieren verificación KYC básica completada en [Mi Cuenta](https://data.pathline.es/mi-cuenta).

---

## 3. Gestión de API Keys, Webhooks y Alertas

| Método & Ruta | Descripción |
| :--- | :--- |
| `GET /api/v1/keys` | Lista las API Keys activas de la cuenta. |
| `POST /api/v1/keys` | Crea una nueva API Key con scopes y caducidad. |
| `POST /api/v1/keys/{key_id}/rotar` | Rota de forma segura una API Key existente. |
| `GET /api/v1/webhooks` | Lista los webhooks configurados. |
| `POST /api/v1/webhooks` | Registra un endpoint HTTPS para recibir eventos firmados. |
| `POST /api/v1/webhooks/{webhook_id}/test` | Envía un evento de prueba al webhook. |
| `GET /api/v1/alertas` | Lista las alertas configuradas. |
| `POST /api/v1/alertas` | Crea una alerta de seguimiento. |
| `DELETE /api/v1/alertas/{alerta_id}` | Elimina una alerta. |
| `POST /api/v1/opt-out` | Solicita la retirada pública de una ficha (Art. 21 RGPD). |

---

## 3.1. Checkout Nativo Google UCP (`/api/v1/checkout-sessions`)

Para plataformas agénticas compatibles con **Universal Commerce Protocol (UCP)**, la API expone los endpoints estándar de sesión de checkout protegidos mediante firma HTTP **RFC 9421** y pasarela **Google Pay (`com.google.pay` vía Stripe)**:

- `POST /api/v1/checkout-sessions`
- `GET /api/v1/checkout-sessions/{session_id}`
- `PUT /api/v1/checkout-sessions/{session_id}`
- `POST /api/v1/checkout-sessions/{session_id}/complete`
- `POST /api/v1/checkout-sessions/{session_id}/cancel`

Ver detalle completo en [ucp-y-llms.md](ucp-y-llms.md).

---

## 4. Verificación de Webhooks (HMAC-SHA256)

Por seguridad, los webhooks solo aceptan URLs `https://` públicas. Cada evento entregado incluye la cabecera:

```text
X-Signature: sha256=<hex_digest>
```

Calculada sobre el cuerpo JSON exacto (`raw_body`) utilizando tu `secret_hmac`:

```python
import hmac
import hashlib

def verificar_firma(secret: str, raw_body: bytes, x_signature: str) -> bool:
    expected = "sha256=" + hmac.new(
        secret.encode("utf-8"),
        raw_body,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, x_signature)
```
