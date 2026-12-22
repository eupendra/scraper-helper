=====
Usage
=====

Import the functions you need from ``scraper_helper``. Every example on this
page is run as a test.

Headers
=======

Copy request headers from the browser's dev tools and turn them into a dictionary.
Cookies, ``content-length`` and HTTP/2 pseudo-headers are left out by default:

    >>> from scraper_helper import get_dict
    >>> get_dict('''
    ...     :authority: www.example.com
    ...     accept: */*
    ...     cookie: session=abc
    ...     referer: https://www.example.com/
    ... ''')
    {'accept': '*/*', 'referer': 'https://www.example.com/'}

Or start from typical headers of a current browser:

    >>> from scraper_helper import headers
    >>> 'Firefox' in headers('firefox')['user-agent']
    True

Text
====

    >>> from scraper_helper import cleanup, extract_emails, html_decode
    >>> cleanup('''  Hello
    ...     world  ''')
    'Hello world'
    >>> extract_emails('Mail dell@email.com or HP@Email.com')
    ['dell@email.com', 'HP@Email.com']
    >>> html_decode('hello%20world%21')
    'hello world!'

URLs
====

    >>> from scraper_helper import change_param, get_query_str_val, strip_qs_params, get_root_address
    >>> change_param('https://example.com/search?q=shoes&page=1', 'page', 2)
    'https://example.com/search?q=shoes&page=2'
    >>> change_param('https://example.com/search', 'page', 2, create_new=True)
    'https://example.com/search?page=2'
    >>> get_query_str_val('https://example.com/search?q=shoes', 'q')
    'shoes'
    >>> strip_qs_params('https://example.com/search?q=shoes')
    'https://example.com/search'
    >>> get_root_address('https://example.com/search?q=shoes')
    'https://example.com'

Addresses and names
===================

    >>> from scraper_helper import get_zip, split_address, split_address_canadian, split_names
    >>> get_zip('1 Market St, San Francisco, CA 94105-5829')
    '94105-5829'
    >>> split_address('San Diego, CA 92129')
    ('San Diego', 'CA', '92129')
    >>> split_address_canadian('1776 Fourth Avenue, St. Catharines, Ontario L2R 6P9')
    ('1776 Fourth Avenue', 'St. Catharines', 'Ontario', 'L2R 6P9')
    >>> split_names('Jane Doe, PhD')
    ('Jane', 'Doe')

Scrapy
======

``run_spider`` runs a spider with your project settings, which is handy while
developing. It needs Scrapy::

    pip install scraper-helper[scrapy]

.. code-block:: python

    import scrapy
    from scraper_helper import run_spider

    class QuotesSpider(scrapy.Spider):
        name = 'quotes'
        start_urls = ['https://quotes.toscrape.com/']

        def parse(self, response):
            yield {'title': response.css('title::text').get()}

    if __name__ == '__main__':
        run_spider(QuotesSpider)
