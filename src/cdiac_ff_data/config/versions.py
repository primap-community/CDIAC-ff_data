"""
Information on all versions available

Download information, processing information and references
"""
# TODO: allow downloading of all available files via figshare api (or make a function
#  that fills a version configuration from just the figshare ID)

versions = {
    "1750-2022": {
        "date": "03-Mar-2026",
        "ver_str_long": "1750-2022 (2026)",
        "ver_str_short": "v2026",
        "folder": "1750-2022",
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
        "contact": "mail@johannes-guetschow.de",
        "comment": (
            "Published by M. Erb and G. Marland; converted to PRIMAP2 format by "
            "Johannes Gütschow"
        ),
        "license": "cc-by-4.0",
        "file_global": "global.1750_2022.xlsx",
        "file_nation": "nation.1750_2022.xlsx",
        "filter_keep": {},
        "unit_global": "Mt C / yr",
        "filter_remove_global": {
            "f_cat": {"category": ["Emissions per capita (metric tons of carbon)"]},
        },
        "coords_value_mapping_global": {
            "category": {
                "Emissions from fossil fuels and cement production (million metric "
                "tons of C)": "M.0.ELBK",
                "Emissions from solid fuel consumption": "M.1.ABK",
                "Emissions from liquid fuel consumption": "M.1.ABK",
                "Emissions from gas fuel consumption": "M.1.ABK",
                "Emissions from cement production": "2.A.1",
                "Emissions from gas flaring": "M.1.B.2.fla",
                "Emissions from bunker fuels (also included in other categories)": "M.BK",  # noqa: E501
                "Emissions from aviation bunker fuels (subset of bunker emissions)": "M.BK.A",  # noqa: E501
            },
            "type": {
                "Emissions from fossil fuels and cement production (million metric "
                "tons of C)": "total",
                "Emissions from solid fuel consumption": "solid",
                "Emissions from liquid fuel consumption": "liquid",
                "Emissions from gas fuel consumption": "gaseous",
                "Emissions from cement production": "total",
                "Emissions from gas flaring": "total",
                "Emissions from bunker fuels (also included in other categories)": "total",  # noqa: E501
                "Emissions from aviation bunker fuels (subset of bunker emissions)": "total",  # noqa: E501
            },
        },
        "index_cols_nation": ["Nation", "Year"],
        "drop_cols_nation": ["Nation ID"],  # many codes missing in pycountry, so not
        # better than mapping by name
        "unit_nation": "kt C / yr",
        "filter_remove_nation": {
            "f_cat": {"category": ["Emissions per capita (metric tons of carbon)"]},
        },
        "coords_value_mapping_nation": {
            "category": {
                "Emissions from fossil fuels and cement production (thousand metric tons of C)": "M.0.EL",  # noqa: E501
                "Emissions from solid fuel consumption": "1.A",
                "Emissions from liquid fuel consumption": "1.A",
                "Emissions from gas fuel consumption": "1.A",
                "Emissions from cement production": "2.A.1",
                "Emissions from gas flaring": "M.1.B.2.fla",
                "Emissions from bunker fuels (not included in the totals)": "M.BK",
                "Emissions from aviation bunker fuels (subset of bunker emissions)": "M.BK.A",  # noqa: E501
            },
            "type": {
                "Emissions from fossil fuels and cement production (thousand metric tons of C)": "total",  # noqa: E501
                "Emissions from solid fuel consumption": "solid",
                "Emissions from liquid fuel consumption": "liquid",
                "Emissions from gas fuel consumption": "gaseous",
                "Emissions from cement production": "total",
                "Emissions from gas flaring": "total",
                "Emissions from bunker fuels (not included in the totals)": "total",
                "Emissions from aviation bunker fuels (subset of bunker emissions)": "total",  # noqa: E501
            },
        },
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
        "contact": "mail@johannes-guetschow.de",
        "comment": (
            "Published by D. Gilfillan, G. Marland, T. Boden, and R. Andres; converted "
            "to PRIMAP2 format by Johannes Gütschow"
        ),
        "license": "cc-by-4.0",
        "file_global": "global.1751_2017.csv",
        "file_nation": "nation.1751_2017.csv",
        "filter_keep": {},
        "unit_global": "Mt C / yr",
        "filter_remove_global": {
            "f_cat": {
                "category": [
                    "Per capita carbon emissions (metric tons of carbon; "
                    "after 1949 only)"
                ]
            },
        },
        "coords_value_mapping_global": {
            "category": {
                "Total carbon emissions from fossil fuel consumption and cement "
                "production (million metric tons of C)": "M.0.EL",
                "Carbon emissions from solid fuel consumption": "1.A",
                "Carbon emissions from liquid fuel consumption": "1.A",
                "Carbon emissions from gas fuel consumption": "1.A",
                "Carbon emissions from cement production": "2.A.1",
                "Carbon emissions from gas flaring": "M.1.B.2.fla",
            },
            "type": {
                "Total carbon emissions from fossil fuel consumption and cement "
                "production (million metric tons of C)": "total",
                "Carbon emissions from solid fuel consumption": "solid",
                "Carbon emissions from liquid fuel consumption": "liquid",
                "Carbon emissions from gas fuel consumption": "gaseous",
                "Carbon emissions from cement production": "total",
                "Carbon emissions from gas flaring": "total",
            },
        },
        "index_cols_nation": ["Nation", "Year"],
        "drop_cols_nation": [],
        "unit_nation": "kt C / yr",
        "filter_remove_nation": {
            "f_cat": {"category": ["Per capita CO2 emissions (metric tons of carbon)"]},
        },
        "coords_value_mapping_nation": {
            "category": {
                "Total CO2 emissions from fossil-fuels and cement production "
                "(thousand metric tons of C)": "M.0.EL",
                "Emissions from solid fuel consumption": "1.A",
                "Emissions from liquid fuel consumption": "1.A",
                "Emissions from gas fuel consumption": "1.A",
                "Emissions from cement production": "2.A.1",
                "Emissions from gas flaring": "M.1.B.2.fla",
                "Emissions from bunker fuels (not included in the totals)": "M.BK",
            },
            "type": {
                "Total CO2 emissions from fossil-fuels and cement production "
                "(thousand metric tons of C)": "total",
                "Emissions from solid fuel consumption": "solid",
                "Emissions from liquid fuel consumption": "liquid",
                "Emissions from gas fuel consumption": "gaseous",
                "Emissions from cement production": "total",
                "Emissions from gas flaring": "total",
                "Emissions from bunker fuels (not included in the totals)": "total",
            },
        },
    },
    "1751-2014": {
        # TODO more complicated to read as comment in csv below header.
        "date": "19-Nov-2020",
        "ver_str_long": "1751-2014 (2020)",
        "ver_str_short": "v2017",
        "folder": "1751-2014",
        # "files_download": ["https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/packages/"
        #                    "application%2Fbagit-1.0/ess-dive-fe31b560a38a294-"
        #                    "20230407T160603613315"],
        "files_download": [
            "https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/object/"
            "ess-dive-c534ae0d6913048-20180621T214704382"
        ],
        "unzip": True,
        "references": "doi:10.3334/CDIAC/00001_V2017",
        "title": "Global, Regional, and National Fossil-Fuel CO2 Emissions "
        "(1751 - 2014) (V. 2017)",
        "institution": "Research Institute for Environment, Energy, and Economics, "
        "Appalachian State University",
        "contact": "mail@johannes-guetschow.de",
        "comment": (
            "Published by T.A. Boden, G. Marland, and R. Andres; converted "
            "to PRIMAP2 format by Johannes Gütschow"
        ),
        "license": "",
        "file_global": "CSV-FILES/global.1751_2014.csv",
        "file_nation": "CSV-FILES/nation.1751_2014.csv",
        "filter_keep": {},
        "unit_global": "Mt C / yr",
        "filter_remove_global": {
            "f_cat": {
                "category": [
                    "Per capita carbon emissions (metric tons of carbon; "
                    "after 1949 only)"
                ]
            },
        },
        "coords_value_mapping_global": {
            "category": {
                "Total carbon emissions from fossil fuel consumption and cement "
                "production (million metric tons of C)": "M.0.EL",
                "Carbon emissions from solid fuel consumption": "1.A",
                "Carbon emissions from liquid fuel consumption": "1.A",
                "Carbon emissions from gas fuel consumption": "1.A",
                "Carbon emissions from cement production": "2.A.1",
                "Carbon emissions from gas flaring": "M.1.B.2.fla",
            },
            "type": {
                "Total carbon emissions from fossil fuel consumption and cement "
                "production (million metric tons of C)": "total",
                "Carbon emissions from solid fuel consumption": "solid",
                "Carbon emissions from liquid fuel consumption": "liquid",
                "Carbon emissions from gas fuel consumption": "gaseous",
                "Carbon emissions from cement production": "total",
                "Carbon emissions from gas flaring": "total",
            },
        },
        "index_cols_nation": ["Nation", "Year"],
        "drop_cols_nation": [],
        "unit_nation": "kt C / yr",
        "filter_remove_nation": {
            "f_cat": {"category": ["Per capita CO2 emissions (metric tons of carbon)"]},
        },
        "coords_value_mapping_nation": {
            "category": {
                "Total CO2 emissions from fossil-fuels and cement production "
                "(thousand metric tons of C)": "M.0.EL",
                "Emissions from solid fuel consumption": "1.A",
                "Emissions from liquid fuel consumption": "1.A",
                "Emissions from gas fuel consumption": "1.A",
                "Emissions from cement production": "2.A.1",
                "Emissions from gas flaring": "M.1.B.2.fla",
                "Emissions from bunker fuels (not included in the totals)": "M.BK",
            },
            "type": {
                "Total CO2 emissions from fossil-fuels and cement production "
                "(thousand metric tons of C)": "total",
                "Emissions from solid fuel consumption": "solid",
                "Emissions from liquid fuel consumption": "liquid",
                "Emissions from gas fuel consumption": "gaseous",
                "Emissions from cement production": "total",
                "Emissions from gas flaring": "total",
                "Emissions from bunker fuels (not included in the totals)": "total",
            },
        },
    },
}
