"""
Configuration for cdiac_ff_data
"""

from .config import (
    agg_fuel_types,
    coords_cols_global,
    coords_cols_nation,
    coords_defaults_template,
    coords_terminologies,
    folder_downloaded,
    folder_extracted,
    root_path,
)
from .versions import versions

__all__ = [
    "agg_fuel_types",
    "coords_cols_global",
    "coords_cols_nation",
    "coords_defaults_template",
    "coords_terminologies",
    "folder_downloaded",
    "folder_extracted",
    "root_path",
    "versions",
]
