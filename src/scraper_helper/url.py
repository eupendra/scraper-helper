from urllib.parse import parse_qsl
from urllib.parse import urlencode
from urllib.parse import urlparse


def change_param(url, param, new_value, create_new=False, upgrade_https=False):
    """Change the value of a query string parameter.

    If the URL has a query string, the parameter is set (and added if missing).
    If it has none, it is added only when ``create_new`` is True. Other parameters,
    including empty and repeated ones, and the ``#fragment`` are kept.

    Args:
        url: The input URL.
        param: Name of the query string parameter to change.
        new_value: New value for the parameter.
        create_new: Add the parameter to a URL that has no query string.
        upgrade_https: Change an ``http`` URL to ``https``.

    Returns:
        Updated URL.

    Raises:
        ValueError: If ``url`` is empty.

    >>> change_param('http://example.com/?p=1&q=#top', 'p', '2', upgrade_https=True)
    'https://example.com/?p=2&q=#top'
    """
    if not url:
        raise ValueError("URL cannot be null")
    if upgrade_https and url.startswith('http://'):
        url = 'https://' + url[len('http://'):]
    # ponytail: split on the first '?' like 0.0.x did, so hash routes such as '#/page?x=1' keep working
    base, has_query, rest = url.partition('?')
    if not has_query and not create_new:
        return url
    if has_query:
        query, hash_mark, fragment = rest.partition('#')
    else:
        base, hash_mark, fragment = base.partition('#')
        query = ''
    new_pairs, replaced = [], False
    for key, value in parse_qsl(query, keep_blank_values=True):
        if key == param:
            if replaced:
                continue  # repeated: one value replaces all, as before
            value, replaced = new_value, True
        new_pairs.append((key, value))
    if not replaced:
        new_pairs.append((param, new_value))
    return f"{base}?{urlencode(new_pairs)}{hash_mark}{fragment}"


def get_query_str_val(url: str, qs: str) -> str:
    """Return the value of a query string parameter.

    Args:
        url: The input URL.
        qs: Name of the parameter.

    Returns:
        The value (the last one, if repeated), or ``None`` if it is missing or empty.

    Raises:
        ValueError: If ``url`` is empty.

    >>> get_query_str_val('https://example.com/?p=1#top', 'p')
    '1'
    """
    if not url:
        raise ValueError("URL cannot be null")
    query = url.partition('?')[2].partition('#')[0]
    return dict(parse_qsl(query)).get(qs)


def strip_qs_params(url):
    """Remove the query string (and fragment) from a URL.

    Args:
        url: URL like ``https://coderecode.com/scrapy-crash-course?src=git``.

    Returns:
        URL without parameters, like ``https://coderecode.com/scrapy-crash-course``.

    Raises:
        ValueError: If ``url`` is empty.
    """
    if not url:
        raise ValueError("URL cannot be null")
    u = urlparse(url)
    return f"{u.scheme}://{u.netloc}{u.path}"


def get_root_address(url):
    """Return the scheme and host of a URL.

    Args:
        url: URL like ``https://coderecode.com/scrapy-crash-course?src=git``.

    Returns:
        Root URL, like ``https://coderecode.com``.

    Raises:
        ValueError: If ``url`` is empty.
    """
    if not url:
        raise ValueError("URL cannot be null")
    u = urlparse(url)
    return f"{u.scheme}://{u.netloc}"
