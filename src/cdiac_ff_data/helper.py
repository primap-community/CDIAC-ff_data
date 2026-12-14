"""
Helper functions for input data mapping
"""

import pycountry

custom_country_mapping_code = {}
custom_country_mapping_name = {
    "ANTARCTIC FISHERIES": "ATA",
    "Antarctic Fisheries": "ATA",
    "ANTIGUA & BARBUDA": "ATRG",
    "Bolivia (Plurinational State of)": "BOL",
    "BONAIRE, SAINT EUSTATIUS, AND SABA": "BES",
    "BOSNIA & HERZEGOVINA": "BIH",
    "BRUNEI (DARUSSALAM)": "BRN",
    "CAPE VERDE": "CPV",
    "CHINA (MAINLAND)": "CHN",
    "CONGO": "COG",
    "COTE D IVOIRE": "CIV",
    "CURACAO": "CUW",
    "CZECHOSLOVAKIA": "CZESVK",
    "Czechoslovakia [former]": "CZESVK",
    "DEMOCRATIC PEOPLE S REPUBLIC OF KOREA": "PRK",
    "DEMOCRATIC REPUBLIC OF THE CONGO (FORMERLY ZAIRE)": "COD",
    "Democratic Republic of the Congo": "COD",
    "DEMOCRATIC REPUBLIC OF VIETNAM": "NVNM",
    "Viet Nam, Democratic Republic of": "NVNM",
    "EAST & WEST PAKISTAN": "PAKEW",  # check if can be mapped to PAK
    "East and West Pakistan": "PAK",
    "FAEROE ISLANDS": "FRO",
    "Faeroe Islands": "FRO",
    "FEDERAL REPUBLIC OF GERMANY": "WESTDEU",
    "Germany, Federal Republic of": "WESTDEU",
    "FEDERATION OF MALAYA-SINGAPORE": "PMYSGP",
    "Federation of Malaya, Sabah, Sarawak and Singapore": "PMYSGP",  # check
    "FORMER DEMOCRATIC YEMEN": "SYEM",
    "Democratic Yemen [former]": "SYEM",
    "FORMER GERMAN DEMOCRATIC REPUBLIC": "EASTDEU",
    "German Democratic Republic [former]": "EASTDEU",
    "FORMER PANAMA CANAL ZONE": "PCZ",
    "Panama Canal Zone": "PCZ",
    "FORMER YEMEN": "NYEM",
    "Yemen Arab Republic [former]": "NYEM",
    "FRANCE (INCLUDING MONACO)": "FRAMCO",
    "France incl. Monaco": "FRAMCO",
    "FRENCH EQUATORIAL AFRICA": "FEQA",
    "French Equatorial Africa": "FEQA",
    "FRENCH INDO-CHINA": "FRICH",
    "French Indo-China": "FRICH",
    "FRENCH WEST AFRICA": "FWEA",
    "French West Africa": "FWEA",
    "GUINEA BISSAU": "GNB",
    "HONG KONG SPECIAL ADMINSTRATIVE REGION OF CHINA": "HKG",
    "China, Hong Kong Special Administrative Region": "HKG",
    "ITALY (INCLUDING SAN MARINO)": "ITASMR",
    "Italy and San Marino": "ITASMR",
    "Iran (Islamic Republic of)": "IRN",
    "JAPAN (EXCLUDING THE RUYUKU ISLANDS)": "JPNNRYU",
    "Okinawa": "RKY",  # according to numeric code it's Ruyuku Islands
    "KOSOVO": "UVK",
    "Kosovo": "UVK",
    "KUWAITI OIL FIRES": "KWTOIL",
    "Kuwaiti Oil Fires": "KWTOIL",
    "LAO PEOPLE S DEMOCRATIC REPUBLIC": "LAO",
    "LEEWARD ISLANDS": "LEEIS",
    "Leeward Islands": "LEEIS",
    "LIBYAN ARAB JAMAHIRIYAH": "LBY",
    "MACAU SPECIAL ADMINSTRATIVE REGION OF CHINA": "MAC",
    "China, Macao Special Administrative Region": "MAC",
    "MYANMAR (FORMERLY BURMA)": "MMR",
    "NETHERLAND ANTILLES": "ANT",
    "Netherlands Antilles": "ANT",
    "NETHERLAND ANTILLES AND ARUBA": "ANTABW",
    "Netherlands Antilles and Aruba": "ANTABW",
    "Netherlands, Kingdom of the": "NLD",
    "Norway including Svalbard and Jan Mayen Islands": "NOR",
    "OCCUPIED PALESTINIAN TERRITORY": "PSE",
    "PACIFIC ISLANDS (PALAU)": "PISP",
    "Pacific Islands (Trust Territory)": "PISP",
    "PENINSULAR MALAYSIA": "PMY",
    "Malaysia (Peninsular)": "PMY",
    "REPUBLIC OF KOREA": "KOR",
    "Republic of Korea": "KOR",
    "REPUBLIC OF SOUTH VIETNAM": "SVNM",
    "South Viet-Nam, Republic of": "SVNM",
    "REPUBLIC OF SUDAN": "SDN",
    "SUDAN": "SSD",
    "Sudan [up to 2011]": "SDNSSD",
    "REUNION": "REU",
    "Reunion": "REU",
    "RHODESIA-NYASALAND": "RHNY",
    "Rhodesia-Nyasaland": "RHNY",
    "RWANDA-URUNDI": "RWABDI",
    "Ruanda-Urundi": "RWABDI",
    "RYUKYU ISLANDS": "RYU",
    "SABAH": "SBH",
    "Malaysia, Sabah": "SBH",
    "SAINT MARTIN (DUTCH PORTION)": "SXM",
    "SAO TOME & PRINCIPE": "STP",
    "SARAWAK": "SAR",
    "Malaysia, Sarawak": "SAR",
    "ST. KITTS-NEVIS": "KNA",
    "ST. KITTS-NEVIS-ANGUILLA": "KNAAIA",
    "St. Kitts-Nevis-Anguilla": "KNAAIA",
    "ST. PIERRE & MIQUELON": "SPM",
    "ST. VINCENT & THE GRENADINES": "VCT",
    "SWAZILAND": "SWZ",
    "Switzerland-Liechtenstein": "CHELIE",
    "TANGANYIKA": "TGJK",
    "Tanganyika": "TGJK",
    "The former Yugoslav Republic of Macedonia": "MKD",
    "TIMOR-LESTE (FORMERLY EAST TIMOR)": "TLS",
    "TURKEY": "TUR",
    "UNITED KOREA": "PRKKOR",
    "United Korea": "PRKKOR",
    "USSR": "FUSSR",
    "Union of Soviet Socialist Republics [former]": "FUSSR",
    "Venezuela (Bolivarian Republic of)": "VEN",
    "WALLIS AND FUTUNA ISLANDS": "WLF",
    "Wallis and Futuna Islands": "WLF",
    "YUGOSLAVIA (FORMER SOCIALIST FEDERAL REPUBLIC)": "YUG",
    "Yugoslavia [former Socialist Federal Republic]": "YUG",
    "YUGOSLAVIA (MONTENEGRO & SERBIA)": "SRBMNE",
    "Serbia and Montenegro": "SRBMNE",
    # rest regions
    "Other Asia": "OASIACDIAC",
}


def get_country_code(
    country_name: str,
) -> str:
    """
    Obtain country code.

    If the input is a code it will be returned,
    if the input is not a three letter code a search will be performed

    Parameters
    ----------
    __________
    country_name: str
        Country code or name to get the three-letter code for.

    Returns
    -------
        country_code: str

    """
    # First check if it's in the list of custom codes
    if country_name in custom_country_mapping_code:
        country_code = country_name
    elif country_name in custom_country_mapping_name:
        country_code = custom_country_mapping_name[country_name]
    else:
        try:
            # check if it's a 3 letter code
            country = pycountry.countries.get(alpha_3=country_name)
            country_code = country.alpha_3
        except (KeyError, AttributeError):
            # first try lookup because search sometimes gives weird results
            try:
                country = pycountry.countries.lookup(country_name.replace("_", " "))
                country_code = country.alpha_3
            except LookupError:
                try:
                    country = pycountry.countries.search_fuzzy(
                        country_name.replace("_", " ")
                    )
                except LookupError:
                    message = (
                        f"Country name {country_name} can not be mapped to "
                        "any country code. Try using the ISO3 code directly."
                    )
                    raise ValueError(message)
                if len(country) > 1:
                    country_code = None
                    for current_country in country:
                        if current_country.name == country_name:
                            country_code = current_country.alpha_3
                    if country_code is None:
                        message = (
                            f"Country name {country_name} has {len(country)} "
                            "possible results for country codes."
                        )
                        raise ValueError(message)
                else:
                    country_code = country[0].alpha_3

    return country_code
