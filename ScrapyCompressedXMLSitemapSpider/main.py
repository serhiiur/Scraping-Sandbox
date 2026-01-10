from typing import TYPE_CHECKING, Iterator, TypedDict

from scrapy import Spider
from scrapy.crawler import CrawlerProcess
from scrapy.selector.unified import Selector
from scrapy.utils.gz import gunzip

if TYPE_CHECKING:
  from scrapy.http.response import Response


class MyItem(TypedDict):
  """Item to store a product URL."""

  product: str
  source: str


class MySpider(Spider):
  """Spider to extract product URLs from compressed sitemap URLs of the target website."""

  name = "my_spider"
  allowed_domains = ["alternate.de"]
  start_urls = [
    "https://www.alternate.de/sitemap_article1.xml.gz",
    "https://www.alternate.de/sitemap_article2.xml.gz",
  ]
  custom_settings = {"COOKIES_ENABLED": False, "ROBOTSTXT_OBEY": False}

  def parse(self, response: "Response") -> Iterator[MyItem]:
    """Extract product URLs from compressed content."""
    text = gunzip(response.body).decode("utf-8")
    selector = Selector(text=text)
    urls = selector.xpath("//url/loc/text()")
    for url in urls:
      yield MyItem(product=url.get(), source=response.url)


if __name__ == "__main__":
  process = CrawlerProcess()
  process.crawl(MySpider)
  process.start()
