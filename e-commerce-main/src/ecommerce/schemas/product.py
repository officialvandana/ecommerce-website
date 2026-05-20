from pydantic import BaseModel, field_validator


class Product(BaseModel):
    image_url: str
    name: str
    brand: str
    price: int | float
    strikedoffprice: int | float

    @field_validator("image_url", mode="before")
    @classmethod
    def strip_image_url(cls, v: object) -> str:
        if isinstance(v, str):
            return v.strip()
        return str(v)
