import logging
import re

from .text import cleanup

logger = logging.getLogger(__name__)

# The digit guards stop a match inside longer numbers such as phone numbers.
US_ZIP = re.compile(r'(?<!\d)\d{5}(?:-\d{4})?(?!\d)')
CA_ZIP = re.compile(r'[A-Za-z]\d[A-Za-z][ -]?\d[A-Za-z]\d')
EMAIL = re.compile(
    r"[a-z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*"
    r"@(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z0-9](?:[a-z0-9-]*[a-z0-9])?",
    re.IGNORECASE,
)


def get_zip(address, country='US'):
    """Extract the ZIP code from a US or Canadian address.

    In a US address the ZIP comes last, so the last match wins. A street number
    such as ``12345 Main St`` is therefore not taken for the ZIP.

    Args:
        address: Address string.
        country: ``'US'`` (default) or ``'CA'``.

    Returns:
        The ZIP code, or ``None`` if there is none.

    Raises:
        ValueError: If ``country`` is not US or CA.

    >>> get_zip('12345 Main St, San Diego, CA 92129')
    '92129'
    """
    if country.upper() == 'CA':
        return get_zip_canadian(address)
    if country.upper() != 'US':
        raise ValueError("Only US and CA are supported.")
    if not address:
        return None
    matches = US_ZIP.findall(address)
    if not matches:
        logger.debug('No ZIP found in %r', address)
        return None
    return matches[-1]


def get_zip_canadian(address):
    """Extract the postal code from a Canadian address.

    Args:
        address: Canadian address string.

    Returns:
        The postal code, or ``None`` if there is none.

    >>> get_zip_canadian('1776 Fourth Avenue, St. Catharines, Ontario L2R 6P9')
    'L2R 6P9'
    """
    if not address:
        return None
    result = CA_ZIP.search(address)
    if not result:
        logger.debug('No postal code found in %r', address)
        return None
    return result.group(0)


def _remove_last(text, part):
    i = text.rfind(part)
    return text[:i] + text[i + len(part):]


def split_address(address) -> tuple:
    """Split a US address into city, state and ZIP code.

    A street before the city, or a country after the ZIP, is ignored.

    Args:
        address: Address like ``San Diego, CA 92129`` or ``1 Market St, San Francisco, CA 94105-5829``.

    Returns:
        ``(city, state, zip_code)``. If the address can't be split, ``(address, None, None)``.

    >>> split_address('San Francisco, CA 94105-5829')
    ('San Francisco', 'CA', '94105-5829')
    """
    try:
        zip_code = get_zip(address)
        if not zip_code:
            return address, None, None
        parts = address.split(',')
        # State is in the part with the ZIP (or the part before it); city comes before the state.
        i = max(n for n, part in enumerate(parts) if zip_code in part)
        state = cleanup(_remove_last(parts[i], zip_code))
        if not state:
            i -= 1
            state = cleanup(parts[i])
        if i < 1:
            return address, None, None
        return cleanup(parts[i - 1]), state, zip_code
    except Exception as ex:  # by design: any bad input returns (address, None, None)
        logger.debug('Could not split address %r: %s', address, ex)
        return address, None, None


def split_address_canadian(address) -> tuple:
    """Split a Canadian address into street, city, province and postal code.

    Args:
        address: Address like ``1776 Fourth Avenue, St. Catharines, Ontario L2R 6P9``.

    Returns:
        ``(street, city, province, zip_code)``. If the address can't be split,
        ``(address, None, None, None)``.
    """
    try:
        zip_code = get_zip_canadian(address)
        if not zip_code:
            return address, None, None, None
        parts = _remove_last(address, zip_code).strip().split(',')
        return cleanup(parts[0]), cleanup(parts[1]), cleanup(parts[2]), zip_code
    except Exception as ex:  # by design: any bad input returns (address, None, None, None)
        logger.debug('Could not split address %r: %s', address, ex)
        return address, None, None, None


def split_names(full_name):
    """Split a full name into first name and last name.

    Anything after the first comma (titles such as CPA) is dropped.

    Args:
        full_name: Name like ``Zijian Zhang , CPA, MSA, MSF`` or ``W Mills``.

    Returns:
        ``(first_name, last_name)``; ``('', '')`` for an empty name.

    >>> split_names('Zijian Zhang , CPA, MSA, MSF')
    ('Zijian', 'Zhang')
    """
    name = cleanup(full_name)
    if not name:
        return "", ""
    first_name, _, last_name = name.split(',')[0].strip().partition(' ')
    return first_name, last_name.strip()


def extract_emails(s) -> list:
    """Return every email address in a string, in any letter case.

    Args:
        s: Any string. ``None`` gives an empty list.

    Returns:
        List of email addresses, as written in ``s``.

    >>> extract_emails('Mail dell@email.com or HP@Email.com')
    ['dell@email.com', 'HP@Email.com']
    """
    if not s:
        return []
    return EMAIL.findall(s)
