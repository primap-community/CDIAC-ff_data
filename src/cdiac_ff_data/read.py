"""
All functions to read the data into primap2 format
"""

from pathlib import Path

import numpy as np
import pandas as pd
import primap2 as pm2

from .config import (
    agg_fuel_types,
    coords_cols_global,
    coords_cols_nation,
    coords_defaults_template,
    coords_terminologies,
    folder_downloaded,
    folder_extracted,
    root_path,
    versions,
)
from .helper import get_country_code


def read_version(version: str) -> bool:
    """
    Read given data version and save results to pm2 native and interchange formats

    Parameters
    ----------
    version
        Version to read. Use the key from the config file

    Returns
    -------
        bool specifying if the version has been read

    """
    # get the version config
    version_info = versions[version]

    # build the global configuration
    coords_defaults_global = coords_defaults_template.copy()
    coords_defaults_global["scenario"] = version_info["ver_str_short"]
    coords_defaults_global["area"] = "EARTH"
    coords_defaults_global["unit"] = version_info["unit_global"]

    meta_data = {
        "references": version_info["references"],
        "rights": version_info["license"],
        "contact": version_info["contact"],
        "title": version_info["title"],
        "comment": version_info["comment"],
        "institution": version_info["institution"],
    }

    config_global = {
        "coords_cols": coords_cols_global,
        "coords_defaults": coords_defaults_global,
        "coords_terminologies": coords_terminologies,
        "coords_value_mapping": version_info["coords_value_mapping_global"],
        "filter_remove": version_info["filter_remove_global"],
        "meta_data": meta_data,
    }

    # read the global data
    file_global = (
        root_path
        / folder_downloaded
        / version_info["folder"]
        / version_info["file_global"]
    )
    data_global = read_global(file_global, config_global)

    # build the configuration for the national data file
    coords_defaults_nation = coords_defaults_template.copy()
    coords_defaults_nation["scenario"] = version_info["ver_str_short"]
    coords_defaults_nation["unit"] = version_info["unit_nation"]

    config_nation = {
        "coords_cols": coords_cols_nation,
        "coords_defaults": coords_defaults_nation,
        "coords_terminologies": coords_terminologies,
        "coords_value_mapping": version_info["coords_value_mapping_nation"],
        "filter_remove": version_info["filter_remove_nation"],
        "meta_data": meta_data,
    }

    # read the national data
    file_nation = (
        root_path
        / folder_downloaded
        / version_info["folder"]
        / version_info["file_nation"]
    )
    data_national = read_national(
        file_nation,
        config_nation,
        version_info["index_cols_nation"],
        version_info["drop_cols_nation"],
    )

    # combine
    data_all = data_global.pr.merge(data_national)

    data_all_if = data_all.pr.to_interchange_format()

    # save
    compression = dict(zlib=True, complevel=9)
    output_folder = root_path / folder_extracted / version_info["folder"]
    if not output_folder.exists():
        output_folder.mkdir()

    output_filename = f"CDIAC-ff_{version_info['ver_str_short']}_IPCC2006_PRIMAP"

    pm2.pm2io.write_interchange_format(output_folder / output_filename, data_all_if)

    encoding = {var: compression for var in data_all.data_vars}
    data_all.pr.to_netcdf(output_folder / (output_filename + ".nc"), encoding=encoding)

    return True


def read_global(
    file: Path,
    config: dict,
) -> pd.DataFrame | None:
    """
    Read the global data into primap2 format.

    The only processing is that the data for different fuel types for fossil fuel
    combustion is combined.

    Parameters
    ----------
    file:
        Path to the file
    config:
        configuration for primap2 conversion

    Returns
    -------
        Pandas DataFrame with the read data
    """
    if file.suffix == ".csv":
        # read csv
        data_pd = pd.read_csv(file, skiprows=4)

    elif file.suffix in [".xls", ".xlsx"]:
        # read xlsx
        data_pd = pd.read_excel(file, sheet_name="Sheet1", engine="openpyxl")

    else:
        message = "File type unknown"
        raise ValueError(message)

    # transpose the data to be digested by primap2 data reading functions
    data_pd = data_pd.transpose()
    data_pd.columns = data_pd.iloc[0]
    # idx_to_drop =  data_pd.iloc[0].index
    data_pd = data_pd.drop("Year", axis=0)
    # column names to str for conversion to dates
    data_pd.columns = [f"{col:.0f}" for col in data_pd.columns]

    # reset index because we need it to have a col name for conversion
    data_pd = data_pd.reset_index()
    data_pd = data_pd.rename(columns={"index": "category"})
    data_pd["type"] = data_pd["category"]

    # convert to PRIMAP2 interchange format
    data_if = pm2.pm2io.convert_wide_dataframe_if(
        data_pd,
        **config,
        time_format="%Y",
    )

    # convert to PRIMAP2 native format
    data_pm2 = pm2.pm2io.from_interchange_format(data_if, data_if.attrs)

    # aggregate fuel types
    data_pm2 = data_pm2.pr.add_aggregates_coordinates(agg_fuel_types)

    return data_pm2


def read_national(
    file: Path,
    config: dict,
    index_cols: list[str],
    drop_cols: list[str],
) -> pd.DataFrame | None:
    """
    Read the national data into primap2 format.

    The only processing is that the data for different fuel types for fossil fuel
    combustion is combined.

    Parameters
    ----------
    file:
        Path to the file
    config:
        configuration for primap2 conversion

    Returns
    -------
        Pandas DataFrame with the read data
    """
    if file.suffix == ".csv":
        # read csv
        data_pd = pd.read_csv(file, skiprows=4)

    elif file.suffix in [".xls", ".xlsx"]:
        # read xlsx
        data_pd = pd.read_excel(file, sheet_name="Sheet1", engine="openpyxl")

    else:
        message = "File type unknown"
        raise ValueError(message)

    # drop unnecessary cols
    data_pd = data_pd.drop(columns=drop_cols)

    # stack all the data columns but not the index columns
    data_pd = data_pd.melt(index_cols)
    data_pd = data_pd.rename(
        columns={"variable": "category", "value": "data", "Year": "time"}
    )

    # make a copy of the category column for fuel type mapping
    data_pd["type"] = data_pd["category"]

    # map country names to codes
    data_pd["Nation"] = data_pd["Nation"].str.strip()
    country_names = data_pd["Nation"].unique()
    country_codes = {}
    exceptions = {}
    for country in country_names:
        try:
            country_codes[country] = get_country_code(country)
        except Exception as ex:
            print(ex)
            exceptions[country] = ex
    data_pd["Nation"] = data_pd["Nation"].replace(country_codes)
    if exceptions:
        message = (
            "Exceptions occurred during mapping of country names to codes: "
            f"{exceptions}"
        )
        raise ValueError(message)

    # convert to PRIMAP2 interchange format
    data_if = pm2.pm2io.convert_long_dataframe_if(
        data_pd,
        **config,
        time_format="%Y",
        convert_str={". ": np.nan},
    )

    # convert to PRIMAP2 native format
    data_pm2 = pm2.pm2io.from_interchange_format(data_if, data_if.attrs)

    # aggregate fuel types
    data_pm2 = data_pm2.pr.add_aggregates_coordinates(agg_fuel_types)

    return data_pm2


def process_version(
    version: str,
) -> bool:
    """
    Process a given version of the CDIAC data.

    The processing is mainly on the countries and regions which we convert from the
    historical definitions used in the CDIAC dataset to the definition based on current
    territories use by the UNFCCC and PRIAMP-hist.

    The data has to be available in the `extracted_data` folder in primap2 format.

    Parameters
    ----------
    version
        The version to process

    Returns
    -------
        bool indicating if the data have been processed
    """

    # TODO
    # country downscaling and aggregation. Use matlab code as template  but think about
    # config before implementation. should be able to integrate with extendes csg
    # wrapper
