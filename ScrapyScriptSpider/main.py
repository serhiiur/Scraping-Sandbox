from typing import TYPE_CHECKING, Iterator

from itemloaders.processors import MapCompose, TakeFirst
from scrapy import Spider
from scrapy.crawler import CrawlerProcess
from scrapy.item import Field, Item
from scrapy.loader import ItemLoader

if TYPE_CHECKING:
  from scrapy.http.response import Response


def format_quantity(quantity: str) -> int:
  """Format quantity string into a valid integer."""
  return int(quantity.strip("()"))


class CarBrandItem(Item):
  """Item to store information about car brands."""

  brand: Field = Field(output_processor=TakeFirst())
  quantity: Field = Field(
    input_processor=MapCompose(format_quantity),
    output_processor=TakeFirst(),
  )


class CarsSpider(Spider):
  """Spider to collect information about car brands from auto.ria.com"""

  name = "cars_spider"
  allowed_domains = "auto.ria.com"
  start_urls = ["https://auto.ria.com/uk/newauto/catalog/"]
  custom_settings = {
    "COOKIES_ENABLED": False,
    "DOWNLOAD_DELAY": 2,
    "ROBOTSTXT_OBEY": False,
    "USER-AGENT": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:146.0) Gecko/20100101 Firefox/146.0",
  }

  def parse(self, response: "Response") -> Iterator[CarBrandItem]:
    """Yield information about all car brands available on the website."""
    # inspect_response(response, self)
    brands = response.css("a.item-brands > span.top-brand")
    if not brands:
      self.logger.critical("Missing information about car brands")
      return
    for brand in brands:
      item = ItemLoader(item=CarBrandItem(), selector=brand)
      item.add_css("brand", "span.name::text")
      item.add_css("quantity", "span.count::text")
      yield item.load_item()


if __name__ == "__main__":
  process = CrawlerProcess()
  process.crawl(CarsSpider)
  process.start()
