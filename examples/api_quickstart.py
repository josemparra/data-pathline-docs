"""Ejemplo rápido de consumo de la API REST v1 de Data Pathline."""

import os
import httpx

BASE_URL = "https://data.pathline.es"
API_KEY = os.environ.get("DATA_PATHLINE_API_KEY", "dp_live_tu_clave_aqui")
HEADERS = {"X-API-Key": API_KEY}


def main() -> None:
    with httpx.Client(base_url=BASE_URL, headers=HEADERS, timeout=15.0) as client:
        # 1. Resumen territorial
        geo = client.get("/api/v1/geo/resumen", params={"provincia": "Madrid"})
        geo.raise_for_status()
        print("Resumen Madrid:", geo.json())

        # 2. Búsqueda de sociedades con actos BORME recientes
        res = client.get(
            "/api/v1/empresas/buscar",
            params={"provincia": "Madrid", "solo_borme": True, "limit": 5},
        )
        res.raise_for_status()
        data = res.json()
        print("Resultados encontrados:", len(data.get("items", [])))


if __name__ == "__main__":
    main()
