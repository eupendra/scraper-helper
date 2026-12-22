import pytest

from scraper_helper import run_spider


def test_run_spider(capsys):
    scrapy = pytest.importorskip("scrapy")

    class EmptySpider(scrapy.Spider):
        name = "empty"
        start_urls = []

    run_spider(EmptySpider)
    assert "Seconds" in capsys.readouterr().out
