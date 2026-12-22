from urllib.parse import unquote

# Kept for backward compatibility: html_decode no longer uses this table.
htmlCodes = tuple((f'%{ord(c):02X}', c) for c in ' !"#$%&\'()*+,-./0123456789:;<=>?@')


def html_decode(s: str) -> str:
    """Decode a percent-encoded (URL-encoded) string.

    Each ``%XX`` is decoded once, in upper or lower case, including multi-byte
    UTF-8 sequences. Bytes that are not valid UTF-8 are read as Latin-1, so no
    character is lost.

    Args:
        s: Encoded string.

    Returns:
        Decoded string.

    >>> html_decode('caf%C3%A9%20%2526')
    'café %26'
    """
    try:
        return unquote(s, errors='strict')
    except UnicodeDecodeError:
        return unquote(s, encoding='latin-1')
