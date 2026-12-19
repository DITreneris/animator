"""UptimeZ S02 location library. Importing it changes no existing scene."""
from .core import W, H, FPS, VIEWS, draw, stage
from . import cafe, sale, entry, club, cell, car
__version__ = "1.0.0"
__all__ = ["W", "H", "FPS", "VIEWS", "draw", "stage"]
