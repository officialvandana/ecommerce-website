from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from ecommerce.core.config import SITE, templates_dir
from ecommerce.services import catalog_service

router = APIRouter(tags=["pages"])
templates = Jinja2Templates(directory=str(templates_dir()))
templates.env.globals["site"] = SITE


@router.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={},
    )


@router.get("/index", include_in_schema=False)
@router.get("/index.html", include_in_schema=False)
def home_index_alias():
    return RedirectResponse(url="/", status_code=302)


@router.get("/men", response_class=HTMLResponse)
def men(
    request: Request,
    sort_price: str | None = None,
    sort_name: str | None = None,
    brand: str | None = None,
):
    products = catalog_service.list_products(
        gender="men",
        sort_price=sort_price,
        sort_name=sort_name,
        brand=brand,
    )
    brands = catalog_service.mens_brands()
    return templates.TemplateResponse(
        request=request,
        name="men.html",
        context={
            "products": products,
            "brands": brands,
            "sort_price": sort_price or "",
            "sort_name": sort_name or "",
            "brand_filter": brand or "",
        },
    )


@router.get("/women", response_class=HTMLResponse)
def women(
    request: Request,
    sort_price: str | None = None,
    sort_name: str | None = None,
    brand: str | None = None,
):
    products = catalog_service.list_products(
        gender="women",
        sort_price=sort_price,
        sort_name=sort_name,
        brand=brand,
    )
    brands = catalog_service.womens_brands()
    return templates.TemplateResponse(
        request=request,
        name="women.html",
        context={
            "products": products,
            "brands": brands,
            "sort_price": sort_price or "",
            "sort_name": sort_name or "",
            "brand_filter": brand or "",
        },
    )


@router.get("/cart", response_class=HTMLResponse)
def cart(request: Request):
    return templates.TemplateResponse(request=request, name="cart.html", context={})


@router.get("/login", response_class=HTMLResponse)
def login(request: Request):
    return templates.TemplateResponse(request=request, name="login.html", context={})


@router.get("/signup", response_class=HTMLResponse)
def signup(request: Request):
    return templates.TemplateResponse(request=request, name="signup.html", context={})


@router.get("/checkout", response_class=HTMLResponse)
def checkout(request: Request):
    return templates.TemplateResponse(request=request, name="checkout.html", context={})


@router.get("/otp", response_class=HTMLResponse)
def otp(request: Request):
    return templates.TemplateResponse(request=request, name="otp.html", context={})
