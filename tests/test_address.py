import pytest

from scraper_helper.address import extract_emails
from scraper_helper.address import get_zip
from scraper_helper.address import get_zip_canadian
from scraper_helper.address import split_address
from scraper_helper.address import split_address_canadian
from scraper_helper.address import split_names


def test_get_zip():
    assert get_zip("San Diego, CA 92129") == "92129"


def test_get_zip_no_zip():
    assert get_zip("San Diego, CA") is None


def test_get_zip_none_gets_none():
    assert get_zip(None) is None


def test_get_zip_canadian():
    address = "1776 Fourth Avenue, St. Catharines, Ontario L2R 6P9"
    assert get_zip_canadian(address) == "L2R 6P9"


def test_get_zip_canadian_none():
    address = None
    assert get_zip_canadian(address) is None


def test_get_zip_canadian_no_results():
    address = "xyz"
    assert get_zip_canadian(address) is None


def test_get_zip_with_country_ca():
    address = "1776 Fourth Avenue, St. Catharines, Ontario L2R 6P9"
    assert get_zip(address, country='CA') == "L2R 6P9"


def test_get_zip_error_country():
    address = "1776 Fourth Avenue, St. Catharines, Ontario L2R 6P9"
    country = "IN"
    with pytest.raises(ValueError):
        get_zip(address, country=country)


def test_split_address():
    address = "San Diego, CA 92129"
    assert split_address(address) == ("San Diego", "CA", "92129")


def test_split_address_number():
    address = 123
    assert split_address(address) == (123, None, None)


def test_split_address_invalid_type_dict():
    address = dict()
    assert split_address(address) == (dict(), None, None)


def test_split_address_invalid_type_exception():
    address = Exception
    assert split_address(address) == (Exception, None, None)


def test_split_address_canadian():
    address = "1776 Fourth Avenue, St. Catharines, Ontario L2R 6P9"
    assert split_address_canadian(address) == ("1776 Fourth Avenue", "St. Catharines", "Ontario", "L2R 6P9")


def test_split_address_canadian_cause_exception():
    address = Exception
    assert split_address_canadian(address) == (address, None, None, None)


def test_split_names_with_suffix():
    name = "Zijian Zhang , CPA, MSA, MSF"
    assert split_names(name) == ("Zijian", "Zhang")


def test_split_names_first_name_only():
    name = "Zijian"
    assert split_names(name) == ("Zijian", "")


def test_split_names_blank():
    name = None
    assert split_names(name) == ("", "")


def test_extract_emails():
    param = "this is a test with email@address.com"
    assert extract_emails(param) == ["email@address.com"]


def test_get_zip_ignores_street_number():
    assert get_zip("12345 Main St, San Diego, CA 92129") == "92129"


def test_get_zip_plus4():
    assert get_zip("San Francisco, CA 94105-5829") == "94105-5829"


def test_get_zip_without_space_or_with_suffix():
    assert get_zip("San Diego, CA92129") == "92129"
    assert get_zip("92129USA") == "92129"
    assert get_zip("zip_92129") == "92129"


def test_get_zip_not_inside_longer_number():
    assert get_zip("Call 1234567890") is None


@pytest.mark.parametrize("address, expected", [
    ("12345 Main St, San Diego, CA 92129", ("San Diego", "CA", "92129")),
    ("San Diego, CA 92129, USA", ("San Diego", "CA", "92129")),
    ("San Diego, CA, 92129", ("San Diego", "CA", "92129")),
    ("San Diego, CA92129", ("San Diego", "CA", "92129")),
    ("San Diego 92129, CA 92129", ("San Diego 92129", "CA", "92129")),
])
def test_split_address_variants(address, expected):
    assert split_address(address) == expected


@pytest.mark.parametrize("address", ["San Diego CA 92129", "92129, San Diego, CA", "92129USA"])
def test_split_address_unsplittable_returns_input(address):
    assert split_address(address) == (address, None, None)


def test_split_address_no_zip():
    assert split_address("San Diego, CA") == ("San Diego, CA", None, None)


def test_split_address_canadian_no_zip():
    assert split_address_canadian("xyz") == ("xyz", None, None, None)


def test_split_names_multiple_last_names():
    assert split_names("Mary  Ann Smith") == ("Mary", "Ann Smith")


def test_extract_emails_any_case():
    assert extract_emails("JOHN@Example.COM, a.b@c.io") == ["JOHN@Example.COM", "a.b@c.io"]


def test_extract_emails_none():
    assert extract_emails(None) == []


def test_no_root_logger(caplog):
    get_zip("no zip here")
    split_address("San Diego, CA")
    assert all(r.name.startswith("scraper_helper") for r in caplog.records)
