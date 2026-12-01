"""Locations used across the package."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# read-only: read in place, never write here. Override with CMARKETLAB_SHARED_DATA on other machines.
SHARED = Path(os.environ.get("CMARKETLAB_SHARED_DATA", r"<data-dir>"))
PERPS_1H = SHARED / "binance-perps-1h" / "binance_perps_1h.parquet"
CACHE = ROOT / "cache"                                # derived data (git-ignored); safe to delete
RESEARCH = ROOT / "research"


def cache_path(name: str) -> Path:
    CACHE.mkdir(exist_ok=True)
    return CACHE / name
