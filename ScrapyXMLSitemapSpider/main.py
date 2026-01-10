from typing import TYPE_CHECKING, Iterator, TypedDict

from scrapy import Request
from scrapy.crawler import CrawlerProcess
from scrapy.spiders import XMLFeedSpider

if TYPE_CHECKING:
  from scrapy.http.response import Response
  from scrapy.http.response.xml import XmlResponse
  from scrapy.selector.unified import Selector


# Identifier to filter product URLs in the sitemap
PRODUCT_URLS_IDENTIFIER = "product-tr-try"


class MyItem(TypedDict):
  """Item to store a product URL."""

  product: str
  source: str


class MySpider(XMLFeedSpider):
  """Spider to extract product URLs from the sitemap of the target website."""

  name = "my_spider"
  allowed_domains = ["e-bebek.com"]
  start_urls = ["https://www.e-bebek.com/sitemap.xml"]
  custom_settings = {"ROBOTSTXT_OBEY": False, "COOKIE_ENABLED": False}
  namespaces = [("n", "http://www.sitemaps.org/schemas/sitemap/0.9")]
  iterator = "xml"
  itertag = "n:loc"

  def parse_node(self, response: "Response", node: "Selector") -> Iterator[Request]:
    """Parse each loc node in the sitemap and follow URLs containing products."""
    url = node.xpath("text()").get()
    if url and PRODUCT_URLS_IDENTIFIER in url:
      yield response.follow(url, callback=self.parse_products)

  def parse_products(self, response: "XmlResponse") -> Iterator[Item]:
    """Yield product URLs from the products XML page."""
    response.selector.remove_namespaces()
    urls = response.xpath("//url/loc/text()")
    for url in urls:
      yield MyItem(product=url.get(), source=response.url)


if __name__ == "__main__":
  process = CrawlerProcess()
  process.crawl(MySpider)
  process.start()
