import pytest

from scraper_helper.url import change_param
from scraper_helper.url import get_query_str_val
from scraper_helper.url import get_root_address
from scraper_helper.url import strip_qs_params


def test_change_param():
    param = "http://coderecode.com/?p=test"
    expected = "http://coderecode.com/?p=changed"

    assert change_param(param, "p", "changed") == expected


def test_change_param_no_param():
    param = "http://coderecode.com"
    expected = "http://coderecode.com"

    assert change_param(url=param, param="test", new_value="new_value") == expected


def test_change_param_error():
    param = None
    with pytest.raises(ValueError):
        change_param(param, "p", "changed")


def test_change_param_upgrade_https():
    param = "http://coderecode.com/?p=test"
    expected = "https://coderecode.com/?p=changed"

    assert change_param(param, "p", "changed", upgrade_https=True) == expected


def test_change_param_create_new():
    param = "http://coderecode.com/"
    expected = "http://coderecode.com/?p=changed"

    assert change_param(param, "p", "changed", create_new=True) == expected


def test_get_query_str_val():
    param = "http://coderecode.com/?p=test"
    expected = "test"

    assert get_query_str_val(param, "p") == expected


def test_get_query_str_val_none():
    param = None
    with pytest.raises(ValueError):
        get_query_str_val(param, "p")


def test_strip_qs_params():
    param = "http://coderecode.com/something?p=test"
    expected = "http://coderecode.com/something"

    assert strip_qs_params(param) == expected


def test_strip_qs_params_none():
    param = None
    with pytest.raises(ValueError):
        strip_qs_params(param)


def test_get_root_address():
    param = "http://coderecode.com/?p=test"
    expected = "http://coderecode.com"

    assert get_root_address(param) == expected


def test_get_root_address_none():
    param = None
    with pytest.raises(ValueError):
        get_root_address(param)


def test_change_param_keeps_blank_and_fragment():
    url = "http://a.com/?x=&y=1#top"
    assert change_param(url, "y", "2") == "http://a.com/?x=&y=2#top"


def test_change_param_keeps_repeated_other_params():
    assert change_param("http://a.com/?id=1&id=2", "p", "3") == "http://a.com/?id=1&id=2&p=3"


def test_change_param_repeated_target_set_once():
    assert change_param("http://a.com/?p=1&q=x&p=2", "p", "3") == "http://a.com/?p=3&q=x"


def test_change_param_adds_missing_param_to_query():
    assert change_param("http://a.com/?q=x", "p", "3") == "http://a.com/?q=x&p=3"


def test_change_param_create_new_with_fragment_and_https():
    url = "http://a.com/page#top"
    assert change_param(url, "p", "1", create_new=True, upgrade_https=True) == "https://a.com/page?p=1#top"


def test_change_param_upgrade_https_only_scheme():
    url = "http://a.com/?next=http://b.com"
    assert change_param(url, "p", "1", upgrade_https=True).startswith("https://a.com/?next=http%3A%2F%2Fb.com")


def test_hash_route_query_still_works():
    url = "http://a.com/#/route?x=1"
    assert get_query_str_val(url, "x") == "1"
    assert change_param(url, "x", "9") == "http://a.com/#/route?x=9"


def test_change_param_upgrade_https_without_query():
    assert change_param("http://a.com/", "p", "1", upgrade_https=True) == "https://a.com/"


def test_get_query_str_val_ignores_fragment():
    assert get_query_str_val("http://a.com/?p=1#frag", "p") == "1"


def test_get_query_str_val_missing():
    assert get_query_str_val("http://a.com/", "p") is None
    assert get_query_str_val("http://a.com/?p=", "p") is None
