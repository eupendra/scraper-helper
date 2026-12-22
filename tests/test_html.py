from scraper_helper.html import html_decode


def test_html_decode():
    param = "http://coderecode.com/?p=hd%20a%20[%20]%20#%204%205"
    expected = "http://coderecode.com/?p=hd a [ ] # 4 5"

    assert html_decode(param) == expected


def test_html_decode_once():
    assert html_decode("%2526") == "%26"


def test_html_decode_utf8_and_lowercase():
    assert html_decode("%e2%82%ac %2a") == "€ *"


def test_html_decode_invalid_utf8_kept():
    assert html_decode("caf%E9") == "café"


def test_html_codes_table_unchanged():
    from scraper_helper.html import htmlCodes
    assert len(htmlCodes) == 33
    assert htmlCodes[0] == ('%20', ' ') and htmlCodes[-1] == ('%40', '@')
    assert ('%2A', '*') in htmlCodes and ('%27', "'") in htmlCodes
