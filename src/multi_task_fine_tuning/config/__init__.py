"""Typed configuration: defaults in code, profiles in TOML, overrides from the environment."""

from multi_task_fine_tuning.config.loader import load_settings
from multi_task_fine_tuning.config.settings import Settings

__all__ = ["Settings", "load_settings"]
