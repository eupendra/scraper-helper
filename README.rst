========
Overview
========

.. start-badges

|docs| |tests| |version| |supported-versions|

.. |docs| image:: https://readthedocs.org/projects/scraper-helper/badge/?style=flat
    :target: https://scraper-helper.readthedocs.io/
    :alt: Documentation Status

.. |tests| image:: https://github.com/eupendra/scraper-helper/actions/workflows/python-package.yml/badge.svg
    :target: https://github.com/eupendra/scraper-helper/actions/workflows/python-package.yml
    :alt: Tests

.. |version| image:: https://img.shields.io/pypi/v/scraper-helper.svg
    :alt: PyPI Package latest release
    :target: https://pypi.org/project/scraper-helper

.. |supported-versions| image:: https://img.shields.io/pypi/pyversions/scraper-helper.svg
    :alt: Supported versions
    :target: https://pypi.org/project/scraper-helper

.. end-badges

Helper functions for web scraping: turn copied browser headers into a dictionary,
clean up text, change URL query strings, and split US and Canadian addresses.

* Free software: GNU General Public License v3

Installation
============

::

    pip install scraper-helper

To use ``run_spider``, install it with Scrapy::

    pip install scraper-helper[scrapy]

You can also install the in-development version with::

    pip install https://github.com/eupendra/scraper-helper/archive/master.zip

Documentation
=============

https://scraper-helper.readthedocs.io/

Development
===========

To run the tests::

    pip install -e .[scrapy] pytest
    pytest

To run the tests on every supported Python version, plus lint and docs::

    tox
