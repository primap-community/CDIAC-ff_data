"""
Define doit tasks
"""

from doit import get_var

from cdiac_ff_data import download_version

read_config = {
    "version": get_var("version", None),
}


def task_download_version():
    """
    Download a given version

    """

    def download():
        download_version(read_config["version"])
        # datalad.api.run(
        #     cmd="python3 src/unfccc_ghg_data/unfccc_downloader/"
        #         f"fetch_submissions_bur.py {only_new_str}",
        #     dataset=root_path,
        #     message="Fetch BUR submissions",
        #     outputs="downloaded_data/UNFCCC/submissions-bur.csv",
        #     dry_run=None,
        #     explicit=True,
        # )

    return {
        "actions": [download],
        "verbosity": 2,
    }
