from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


@dataclass(frozen=True)
class SiteBranding:
    """Edit line1 / line2 for your shop (e.g. Delhi + Bazaar, or Park Street + Mart)."""

    line1: str
    line2: str
    footer_tagline: str

    @property
    def full_name(self) -> str:
        return f"{self.line1} {self.line2}"


# Change these to your real area or city name
SITE = SiteBranding(
    line1="Your City",
    line2="Bazaar",
    footer_tagline="Fashion for every day · Secure checkout demo",
)


@lru_cache
def project_root() -> Path:
    return Path(__file__).resolve().parents[3]


def templates_dir() -> Path:
    return project_root() / "templates"


def static_dir() -> Path:
    return project_root() / "static"


def data_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "data"
