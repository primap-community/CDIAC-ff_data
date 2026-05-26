import pytest

from cdiac_ff_data.config import versions


@pytest.fixture
def all_versions():
    return list(versions.keys())


def test_config(all_versions):
    """
    Test if a version configurations are valid

    Parameters
    ----------
    all_versions:
        fixture with list of all versions

    """

    # expected values
    fields_expected = {
        "date",
        "ver_str_long",
        "ver_str_short",
        "folder",
        "files_download",
        "unzip",
        "references",
        "title",
        "institution",
        "filter_keep",
        "filter_remove",
        "contact",
        "comment",
    }

    str_fields = [
        "date",
        "ver_str_long",
        "ver_str_short",
        "folder",
        "references",
        "title",
        "institution",
        "contact",
        "comment",
    ]
    bool_fields = ["unzip"]
    dict_fields = ["filter_keep", "filter_remove"]
    list_fields = ["files_download"]

    for version in versions:
        # check if all fields are present

        fields_present = set(versions[version].keys())
        assert fields_present == fields_expected

        # type checking
        for field in str_fields:
            assert isinstance(versions[version][field], str)

        for field in bool_fields:
            assert isinstance(versions[version][field], bool)

        for field in dict_fields:
            assert isinstance(versions[version][field], dict)

        for field in list_fields:
            assert isinstance(versions[version][field], list)
