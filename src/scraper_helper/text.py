import re

CHROME_VERSION = '160'
FIREFOX_VERSION = '162.0'


def get_clean_currency(param, keep_comma=False, keep_period=True):
    """Return the first number in a currency string, without the symbol.

    Args:
        param: String such as ``'$1,234.50'``.
        keep_comma: Keep thousands separators. Defaults to False.
        keep_period: Keep the decimal part. If False, only the whole number is returned.

    Returns:
        The number as a string, or ``None`` if there are no digits.

    >>> get_clean_currency('$1,234.50')
    '1234.50'
    """
    result = re.search(r'\d[\d,]*(?:\.\d+)?', param or '')
    if not result:
        return None
    number = result.group(0).rstrip(',')
    if not keep_period:
        number = number.partition('.')[0]
    if not keep_comma:
        number = number.replace(',', '')
    return number


def cleanup(s):
    """Collapse all whitespace (newlines, tabs, non-breaking spaces) to single spaces and trim.

    Args:
        s: Any string.

    Returns:
        Cleaned string, or ``None`` for an empty input.

    >>> cleanup('  this\\r\\nis\\t a \\xa0 test ')
    'this is a test'
    """
    if not s:
        return None
    return ' '.join(s.split())


def get_headers(s: str, sep: str = ': ', strip_cookie: bool = True, strip_cl: bool = True,
                strip_headers=()) -> dict:
    """Same as :func:`get_dict`, which should be used instead."""
    return get_dict(s, sep, strip_cookie, strip_cl, strip_headers)


def get_dict(s, sep=': ', strip_cookie=True, strip_cl=True, strip_headers=()) -> dict:
    """Convert headers copied from browser dev tools into a dictionary.

    Each line is one ``key: value`` pair. The value is everything after the first
    separator, so values that contain ``': '`` stay whole. Lines without the
    separator and HTTP/2 pseudo-headers such as ``:authority`` are skipped.

    Args:
        s: Headers, one per line, usually in triple quotes.
        sep: Separator between key and value. Defaults to ``': '``.
        strip_cookie: Leave out the ``cookie`` header. Defaults to True.
        strip_cl: Leave out ``content-length``. Defaults to True.
        strip_headers: Other keys to leave out.

    Returns:
        Dictionary of headers.

    >>> get_dict('''
    ...     accept: */*
    ...     referer: https://example.com/a: b
    ... ''')
    {'accept': '*/*', 'referer': 'https://example.com/a: b'}
    """
    d = {}
    for kv in s.split('\n'):
        kv = kv.strip()
        if kv.startswith(':'):
            continue
        k, found, v = kv.partition(sep)
        if not found:
            continue
        k, v = k.strip(), v.strip()
        if strip_cookie and k.lower() == 'cookie':
            continue
        if strip_cl and k.lower() == 'content-length':
            continue
        if k in strip_headers:
            continue
        d[k] = v
    return d


def headers(browser="chrome"):
    """Return typical request headers of a current desktop browser.

    Args:
        browser: ``'chrome'`` (default) or ``'firefox'``. Anything else gives Chrome.

    Returns:
        A new dictionary of headers on each call.
    """
    header_dictionary = {
        'accept': '*/*',
        'accept-encoding': 'gzip, deflate, br',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'no-cache',
        'pragma': 'no-cache',
        'referer': 'https://www.google.com/',
        'sec-ch-ua': f'"Chromium";v="{CHROME_VERSION}", "Google Chrome";v="{CHROME_VERSION}", "Not.A/Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': f'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                      f'Chrome/{CHROME_VERSION}.0.0.0 Safari/537.36',
    }
    if browser.lower() == "firefox":
        # ponytail: real Firefox sends no sec-ch-ua headers; kept so the keys stay the same as in 0.0.x
        header_dictionary['user-agent'] = (f'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:{FIREFOX_VERSION}) '
                                           f'Gecko/20100101 Firefox/{FIREFOX_VERSION}')
    return header_dictionary
