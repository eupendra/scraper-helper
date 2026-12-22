import pytest

from scraper_helper.text import cleanup
from scraper_helper.text import get_clean_currency
from scraper_helper.text import get_dict
from scraper_helper.text import get_headers
from scraper_helper.text import headers


def test_cleanup():
    param = '''
        this\ris     a
            test
            '''
    expected = "this is a test"

    assert cleanup(param) == expected


def test_cleanup_error():
    param = None
    expected = None
    assert cleanup(param) == expected


def test_get_dict():
    param = '''
    accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8
    accept-encoding: gzip, deflate, br
    accept-language: en-US,en;q=0.9
    cache-control: no-cache
    cookie: CTK=1ere641j5osgn801; RF="TFTzyBUJoNr6YttPP3kyivpZ6-9J49o-Uk3iY6QNQqKE2fh7FyVgtbOFhsKDAt8twtbhyvY_Vos="
    pragma: no-cache
    sec-ch-ua: "Google Chrome";v="87", " Not;A Brand";v="99", "Chromium";v="87"
    sec-ch-ua-mobile: ?0
    sec-fetch-dest: document
    sec-fetch-mode: navigate
    sec-fetch-site: none
    sec-fetch-user: ?1
    upgrade-insecure-requests: 1
    user-agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
    '''

    expected = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'pragma': 'no-cache',
        'sec-ch-ua': '"Google Chrome";v="87", " Not;A Brand";v="99", "Chromium";v="87"',
        'sec-ch-ua-mobile': '?0',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'none',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
    }

    assert get_dict(param) == expected


def test_get_headers():
    param = '''
    accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8
    accept-encoding: gzip, deflate, br
    accept-language: en-US,en;q=0.9
    cache-control: no-cache
    cookie: CTK=1ere641j5osgn801; RF="TFTzyBUJoNr6YttPP3kyivpZ6-9J49o-Uk3iY6QNQqKE2fh7FyVgtbOFhsKDAt8twtbhyvY_Vos="
    pragma: no-cache
    sec-ch-ua: "Google Chrome";v="87", " Not;A Brand";v="99", "Chromium";v="87"
    sec-ch-ua-mobile: ?0
    sec-fetch-dest: document
    sec-fetch-mode: navigate
    sec-fetch-site: none
    sec-fetch-user: ?1
    upgrade-insecure-requests: 1
    user-agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
    '''

    expected = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'pragma': 'no-cache',
        'sec-ch-ua': '"Google Chrome";v="87", " Not;A Brand";v="99", "Chromium";v="87"',
        'sec-ch-ua-mobile': '?0',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'none',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)'
    }

    assert get_headers(param) == expected


def test_get_dict_strip_content_length_true():
    param = '''
    accept-encoding: gzip, deflate, br
    content-length:1025
    '''

    expected = {
        'accept-encoding': 'gzip, deflate, br',
    }

    assert get_dict(param) == expected


def test_get_dict_strip_content_strip_headers():
    param = '''
    accept-encoding: gzip, deflate, br
    sec-fetch-mode: 'navigate',
    sec-fetch-site: 'none',
    '''
    strip_headers = ['sec-fetch-mode', 'sec-fetch-site']
    expected = {
        'accept-encoding': 'gzip, deflate, br',
    }

    assert get_dict(param, strip_headers=strip_headers) == expected


def test_get_dict_ignore_colon():
    param = '''
    :authority: www.amazon.com
    :method: GET
    :path: /s?k=lens
    :scheme: https
    accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
    accept-encoding: gzip, deflate, br
    accept-language: en-US,en;q=0.9
    '''
    expected = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'en-US,en;q=0.9'
    }
    assert get_dict(param) == expected


def test_get_dict_ignore_no_value():
    param = '''
    accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
    accept-encoding: gzip, deflate, br
    accept-language:
    '''
    expected = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
        'accept-encoding': 'gzip, deflate, br',
    }
    assert get_dict(param) == expected


def test_get_dict_ignore_content_length():
    param = '''
    accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
    accept-encoding: gzip, deflate, br
    content-length: 1025
    '''
    expected = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
        'accept-encoding': 'gzip, deflate, br',
    }
    assert get_dict(param) == expected


def test_header_chrome():
    h = headers("chrome")
    assert 'Chrome/160.0.0.0' in h['user-agent']
    assert h['sec-ch-ua'].startswith('"Chromium";v="160"')
    assert h['referer'] == 'https://www.google.com/'


def test_header_firefox():
    h = headers("firefox")
    assert h['user-agent'].endswith('Firefox/162.0')
    assert h.keys() == headers("chrome").keys()


def test_header_others():
    assert headers("testing") == headers("chrome")


def test_headers_returns_new_dict():
    headers()['accept'] = 'changed'
    assert headers()['accept'] == '*/*'


def test_get_dict_value_with_separator():
    assert get_dict("referer: https://x.com/a: b") == {'referer': 'https://x.com/a: b'}


def test_get_dict_ignores_lines_without_separator():
    assert get_dict("https://x.com/a\n12:30:45\nfoo:bar\naccept: */*") == {'accept': '*/*'}


def test_get_dict_custom_sep_keeps_empty_value():
    assert get_dict("a=\nb=2", sep='=') == {'a': '', 'b': '2'}


def test_get_dict_keep_cookie():
    assert get_dict("cookie: a=1", strip_cookie=False) == {'cookie': 'a=1'}


def test_cleanup_whitespace():
    assert cleanup("a\tb\xa0c\r\n d") == "a b c d"
    assert cleanup("   ") == ""


@pytest.mark.parametrize("param, kwargs, expected", [
    ("$1,234.50", {}, "1234.50"),
    ("$1,234.50", {"keep_comma": True}, "1,234.50"),
    ("$1,234.50", {"keep_period": False}, "1234"),
    ("$1,234.50", {"keep_comma": True, "keep_period": False}, "1,234"),
    ("Price: 99.", {}, "99"),
    ("12.5 USD", {}, "12.5"),
    ("free", {}, None),
    (None, {}, None),
])
def test_get_clean_currency(param, kwargs, expected):
    assert get_clean_currency(param, **kwargs) == expected
