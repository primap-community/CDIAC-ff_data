"""
All functions to download data
"""

import tarfile
import zipfile
from pathlib import Path

import datalad.api

from .config import folder_downloaded, root_path, versions


def download_version(
    version: str,
) -> bool:
    """
    Download given version.

    The config is read from the versions dict defined in versions.py

    Parameters
    ----------
    version:
        The version to download. It has to be defined in versions.py

    Returns
    -------
        None

    """
    print(f"Downloading version {version}")
    version_info = versions[version]

    folder = root_path / folder_downloaded / version_info["folder"]

    if not folder.exists():
        folder.mkdir()

    # TODO: deal with case where data is already present. unlock and overwrite or
    # add doit command to manually remove data for a version (I think the second is
    # better)

    # download using datalad
    new_files = datalad.api.download_url(
        urls=version_info["files_download"],
        path=f"{folder}/",
        save=False,  # for testing purposes
    )
    new_files = [Path(file["path"]) for file in new_files]

    # unzip files if necessary
    if version_info["unzip"]:
        for file in new_files:
            print(file)
            print(root_path)
            if file.name.endswith(".zip"):
                try:
                    zipped_file = zipfile.ZipFile(file, "r")
                    zipped_file.extractall(str(file.parent))  # noqa: S202
                    print(
                        f"Extracted {len(zipped_file.namelist())} "
                        f"files: {zipped_file.namelist()}"
                    )
                    zipped_file.close()

                except zipfile.BadZipFile:
                    print(
                        f"Error while trying to extract {file.relative_to(root_path)}"
                    )
                    return False
                except NotImplementedError:
                    print("Zip format not supported, please unzip on the command line.")
                    return False
                except OSError as ex:
                    if ex.errno == 36:  # noqa: PLR2004
                        print(
                            f"A filename is too long in file: "
                            f"{file.relative_to(root_path)}. "
                            "Unzip manually if any other files needed."
                            f" Message: {ex}"
                        )
                        return False
                    else:
                        raise
            elif file.name.endswith(".tar.gz"):
                try:
                    tar_file = tarfile.open(file)
                    tar_file.extractall(str(file.parent), filter="data")
                    print(
                        f"Extracted {len(tar_file.getnames())} "
                        f"files: {tar_file.getnames()}"
                    )
                    tar_file.close()
                except Exception as ex:
                    print(
                        "Error while trying to extract "
                        f"{file.relative_to(root_path)}: {ex}"
                    )
                    return False

    return False  # True (False for testing purposes)
