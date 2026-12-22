def run_spider(spider):
    """Run a Scrapy spider with the project settings and print how long it took.

    Needs Scrapy: ``pip install scraper-helper[scrapy]``.

    Args:
        spider: The spider class to run.
    """
    import time

    from scrapy.crawler import CrawlerProcess
    from scrapy.utils.project import get_project_settings

    start_time = time.time()
    process = CrawlerProcess(get_project_settings())
    process.crawl(spider)
    process.start()
    print("\n\n{:.2f} Seconds".format(time.time() - start_time))
