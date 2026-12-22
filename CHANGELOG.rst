
Changelog
=========

0.1.0 (2026-12-22)
------------------

No public functions were removed or renamed, and their arguments are unchanged.

Fixed:

* ``get_dict``: values that contain ``": "`` are no longer cut off.
* ``html_decode``: now decodes every ``%XX`` sequence exactly once, including
  lower case and UTF-8 (``%e2%82%ac`` is ``€``). ``%2526`` gives ``%26``, not ``&``.
* ``extract_emails``: finds addresses in upper or mixed case, and returns ``[]`` for ``None``.
* ``get_zip``: a street number such as ``12345 Main St``, or five digits inside a
  phone number, is no longer taken for the ZIP code.
* ``split_address``: handles a street before the city and a country after the ZIP.
  When it can't split, it returns the input unchanged (it used to return a mangled copy).
* ``change_param``: keeps empty and repeated parameters and the ``#fragment``;
  ``upgrade_https`` now works with ``create_new``.
* ``get_query_str_val``: the ``#fragment`` is no longer part of the value.
* ``headers``: current Chrome (160) and Firefox (162) versions.
* Logging goes to the ``scraper_helper.*`` loggers instead of the root logger,
  and expected misses (no ZIP found) log at debug level, not warning.

Changed:

* Requires Python 3.10 or newer (tested on 3.10 to 3.14). Older Pythons keep
  getting 0.0.8 from pip.
* Scrapy can be installed with ``pip install scraper-helper[scrapy]``.
* Packaging moved to ``pyproject.toml``; CI moved to GitHub Actions only, and
  releases are published with PyPI Trusted Publishing.
* Docs: every function is documented with examples, and the Read the Docs theme is fixed.

0.0.8 (2021-04-19)
------------------

* Same code as 0.0.7, released to PyPI under a new version number.

0.0.7 (2021-04-19)
------------------

* added new function run_spider to run spider quickly

0.0.6 (2021-02-20)
------------------

* added new function headers which returns usual browser headers

0.0.5 (2021-01-21)
------------------

* bug fixes

0.0.4 (2021-01-21)
------------------

* Minor Enhancements and bug fixes

0.0.2 (2021-01-15)
------------------

* First release on PyPI.
