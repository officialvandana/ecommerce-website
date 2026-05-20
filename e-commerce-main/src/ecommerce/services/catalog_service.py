import json
from copy import deepcopy
from pathlib import Path

from ecommerce.core.config import data_dir
from ecommerce.schemas.product import Product


def _load_catalog(filename: str) -> list[Product]:
    path: Path = data_dir() / filename
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [Product.model_validate(item) for item in raw]


def get_mens_catalog() -> list[Product]:
    return _load_catalog("mens_catalog.json")


def get_womens_catalog() -> list[Product]:
    return _load_catalog("womens_catalog.json")


def list_products(
    *,
    gender: str,
    sort_price: str | None = None,
    sort_name: str | None = None,
    brand: str | None = None,
) -> list[Product]:
    if gender == "men":
        items = deepcopy(get_mens_catalog())
    elif gender == "women":
        items = deepcopy(get_womens_catalog())
    else:
        raise ValueError("gender must be 'men' or 'women'")

    if brand:
        b = brand.strip().upper()
        items = [p for p in items if p.brand.upper() == b]

    def _price(p: Product) -> float:
        return float(p.price)

    # Form submits all dropdowns at once; name sort must not overwrite price sort.
    sp = (sort_price or "").lower()
    sn = (sort_name or "").lower()

    if sp == "lth":
        items.sort(key=lambda p: (_price(p), p.name.lower()))
    elif sp == "htl":
        items.sort(key=lambda p: (-_price(p), p.name.lower()))
    elif sn == "asc":
        items.sort(key=lambda p: p.name.lower())
    elif sn in ("desc", "dec"):
        items.sort(key=lambda p: p.name.lower(), reverse=True)

    return items


def mens_brands() -> list[str]:
    brands = {p.brand for p in get_mens_catalog()}
    return sorted(brands, key=str.upper)


def womens_brands() -> list[str]:
    brands = {p.brand for p in get_womens_catalog()}
    return sorted(brands, key=str.upper)
