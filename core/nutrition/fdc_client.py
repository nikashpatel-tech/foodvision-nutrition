import requests
from core.config import get_fdc_key

BASE = "https://api.nal.usda.gov/fdc/v1"

def search_foods(query: str, page_size: int = 5):
    key = get_fdc_key()
    r = requests.get(
        f"{BASE}/foods/search",
        params={"api_key": key, "query": query, "pageSize": page_size},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()

def food_details(fdc_id: int):
    key = get_fdc_key()
    r = requests.get(
        f"{BASE}/food/{fdc_id}",
        params={"api_key": key},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()