import pytest
from helper import get_country_code


@pytest.mark.parametrize(
    ["code", "name"],
    [
        ("Netherlands Antilles", "ANT"),
        ("NETHERLAND ANTILLES AND ARUBA", "ANTABW"),
        ("Netherlands Antilles and Aruba", "ANTABW"),
        ("Netherlands, Kingdom of the", "NLD"),
        ("Germany", "DEU"),
        ("BRA", "BRA"),
        ("United States", "USA"),
    ],
)
def test_get_country_code(code, name):
    assert get_country_code(code) == name


def test_get_country_code_errors():

    message = (
        "Country name XYZ can not be mapped to "
        "any country code. Try using the ISO3 code directly."
    )
    with pytest.raises(ValueError, match=message):
        get_country_code("XYZ")

    test_country = "states"
    message = f"Country name {test_country} has 5 possible results for country codes."
    with pytest.raises(ValueError, match=message):
        get_country_code(test_country)
