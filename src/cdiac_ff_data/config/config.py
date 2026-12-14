"""
Configuration values like folders
"""

from pathlib import Path

root_path = Path(__file__).parent.parent.parent.parent.absolute()
folder_downloaded = "downloaded_data"
folder_extracted = "extracted_data"

agg_fuel_types = {
    "type": {
        "total": ["solid", "liquid", "gaseous"],
    }
}

coords_terminologies = {"area": "ISO3", "category": "IPCC2006", "scenario": "PRIMAP"}

coords_defaults_template = {
    "source": "CDIAC-ff",
    "provenance": "measured",
    "entity": "CO2",
}

coords_cols_global = {
    "category": "category",
}

coords_cols_nation = {
    "category": "category",
    "area": "Nation",
}
