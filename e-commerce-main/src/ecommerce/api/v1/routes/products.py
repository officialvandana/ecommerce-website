from fastapi import APIRouter, HTTPException, Query

from ecommerce.schemas.product import Product
from ecommerce.services import catalog_service

router = APIRouter()


@router.get("/men", response_model=list[Product])
def list_men_products(
    sort_price: str | None = Query(
        default=None,
        description="lth | htl",
        pattern="^(lth|htl)$",
    ),
    sort_name: str | None = Query(
        default=None,
        description="asc | desc | dec",
        pattern="^(asc|desc|dec)$",
    ),
    brand: str | None = None,
) -> list[Product]:
    return catalog_service.list_products(
        gender="men",
        sort_price=sort_price,
        sort_name=sort_name,
        brand=brand,
    )


@router.get("/women", response_model=list[Product])
def list_women_products(
    sort_price: str | None = Query(
        default=None,
        pattern="^(lth|htl)$",
    ),
    sort_name: str | None = Query(
        default=None,
        pattern="^(asc|desc|dec)$",
    ),
    brand: str | None = None,
) -> list[Product]:
    return catalog_service.list_products(
        gender="women",
        sort_price=sort_price,
        sort_name=sort_name,
        brand=brand,
    )


@router.get("/brands/{gender}")
def list_brands(gender: str) -> dict[str, list[str]]:
    if gender == "men":
        return {"brands": catalog_service.mens_brands()}
    if gender == "women":
        return {"brands": catalog_service.womens_brands()}
    raise HTTPException(status_code=400, detail="gender must be men or women")
