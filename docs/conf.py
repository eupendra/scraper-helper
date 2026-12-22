import datetime
from importlib.metadata import version as _version

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.doctest',
    'sphinx.ext.extlinks',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
]
master_doc = 'index'
project = 'Scraper Helper'
author = 'Upendra Singhai'
copyright = f'2021-{datetime.date.today().year}, {author}'
version = release = _version('scraper-helper')

extlinks = {
    'issue': ('https://github.com/eupendra/scraper-helper/issues/%s', '#%s'),
    'pr': ('https://github.com/eupendra/scraper-helper/pull/%s', 'PR #%s'),
}
html_theme = 'sphinx_rtd_theme'
html_last_updated_fmt = '%b %d, %Y'
html_short_title = f'{project}-{version}'

napoleon_use_ivar = True
napoleon_use_rtype = False
