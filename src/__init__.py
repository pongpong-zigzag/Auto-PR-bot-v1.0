"""Auto PR Bot - Automated GitHub PR creation and merging tool."""

__version__ = "1.0.0"
__author__ = "Auto PR Bot Team"

from .bot import AutoPRBot
from .config import Config

__all__ = ["AutoPRBot", "Config"]

