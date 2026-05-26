"""
Information on all versions available

Download information, processing information and references
"""
# TODO: allow downloading of all available files via figshare api (or make a function
#  that fills a version configuration from just the figshare ID)

versions = {
    "1751-2022": {
        "date": "03-Mar-2026",
        "ver_str_long": "1751-2022 (2026)",
        "ver_str_short": "v2026",
        "folder": "1751-2022",
        "files_download": [
            "https://ndownloader.figshare.com/files/62343040",
            "https://ndownloader.figshare.com/files/62343043",
            "https://ndownloader.figshare.com/files/62343046",
            "https://ndownloader.figshare.com/files/62343049",
            "https://ndownloader.figshare.com/files/62343052",
            # "https://figshare.com/ndownloader/articles/31449082/versions/1"
        ],
        "unzip": False,
        "references": "doi:10.6084/m9.figshare.31449082",
        "title": "Global, Regional, and National Fossil-Fuel CO2 Emissions: "
        "1750-2022 CDIAC-FF",
        "institution": "Research Institute for Environment, Energy, and Economics, "
        "Appalachian State University",
        "filter_keep": {},
        "filter_remove": {},
        "contact": "mail@johannes-guetschow.de",
        "comment": (
            "Published by M. Erb and G. Marland; converted to PRIMAP2 format by "
            "Johannes Gütschow"
        ),
    },
    "1751-2017": {
        "date": "19-Nov-2020",
        "ver_str_long": "1751-2017 (2020)",
        "ver_str_short": "v2020",
        "folder": "1751-2017",
        "files_download": ["https://zenodo.org/api/records/4281271/files-archive"],
        "unzip": True,
        "references": "doi:10.5281/zenodo.4281271",
        "title": "Global, Regional, and National Fossil-Fuel CO2 Emissions: 1750-2017",
        "institution": "Research Institute for Environment, Energy, and Economics, "
        "Appalachian State University",
        "filter_keep": {},
        "filter_remove": {},
        "contact": "mail@johannes-guetschow.de",
        "comment": (
            "Published by D. Gilfillan, G. Marland, T. Boden, and R. Andres; converted "
            "to PRIMAP2 format by Johannes Gütschow"
        ),
    },
    "1751-2014": {
        "date": "19-Nov-2020",
        "ver_str_long": "1751-2014 (2020)",
        "ver_str_short": "v2017",
        "folder": "1751-2014",
        "files_download": ["https://zenodo.org/api/records/4281271/files-archive"],
        "unzip": True,
        "references": "doi:10.5281/zenodo.4281271",
        "title": "Global, Regional, and National Fossil-Fuel CO2 Emissions: 1750-2017",
        "institution": "Research Institute for Environment, Energy, and Economics, "
        "Appalachian State University",
        "filter_keep": {},
        "filter_remove": {},
        "contact": "mail@johannes-guetschow.de",
        "comment": (
            "Published by D. Gilfillan, G. Marland, T. Boden, and R. Andres; converted "
            "to PRIMAP2 format by Johannes Gütschow"
        ),
    },
}
