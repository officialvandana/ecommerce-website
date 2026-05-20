from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from ecommerce.api.v1.router import api_router
from ecommerce.api.v1.routes import pages
from ecommerce.core.config import SITE, static_dir

app = FastAPI(title=SITE.full_name, version="0.1.0")

# Register page + API routes before static mount so `/` reliably serves the home page.
app.include_router(pages.router)
app.include_router(api_router, prefix="/api/v1")
app.mount("/static", StaticFiles(directory=str(static_dir())), name="static")


@app.get("/health")
def health():
    return {"status": "ok"}
