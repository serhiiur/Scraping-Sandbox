import asyncio
import logging
from typing import TypedDict

from bs4 import BeautifulSoup, element
from httpx import AsyncClient, Response

# Configure basic logging
logging.basicConfig(
  level=logging.INFO,
  format="%(asctime)s - %(levelname)s - %(message)s",
  datefmt="%Y-%m-%d %H:%M:%S",
)

# Number of category URLs to process from the sitemap
N_CATEGORIES = 20
WEBSITE_URL = "https://www.winfieldsoutdoors.co.uk/media/sitemapuk.xml"


class Item(TypedDict):
  """Container to store info about single category."""

  category: str
  description: str


async def log_response(response: Response) -> None:
  """Log info about received from the website response."""
  logging.info(
    f"Request {response.request.method} {response.url} - Status {response.status_code}"
  )


async def parse_category(client: AsyncClient, url: str) -> Item:
  """Parse info about specific category."""
  resp = await client.get(url)
  sp = BeautifulSoup(resp.text, "html.parser")
  category = sp.find("h1", id="page-title-heading").find_next().get_text(strip=True)
  description = sp.find("div", id="categoryDescription").get_text(strip=True)
  return Item(category=category, description=description)


async def parse_categories(client: AsyncClient, urls: list[str]) -> list[Item]:
  """Schedule tasks to parse info about all categories."""
  tasks = [asyncio.create_task(parse_category(client, url)) for url in urls]
  return await asyncio.gather(*tasks)


async def parse_xml_page(client: AsyncClient, url: str, limit: int) -> list[str]:
  """Extract category URLs from XML-page."""
  resp = await client.get(url)
  sp = BeautifulSoup(resp.text, "xml")
  elements: list[element.Tag] = sp.find_all("loc", limit=limit)
  return [el.text for el in elements]


async def main() -> None:
  """Asynchronously crawl website sitemap and extract categories info."""
  async with AsyncClient(event_hooks={"response": [log_response]}) as client:
    urls = await parse_xml_page(client, WEBSITE_URL, N_CATEGORIES)
    categories = await parse_categories(client, urls)
  logging.info("Extracted info about %d categories", len(categories))
  logging.info("Info first category: %s", categories[0]["description"])


if __name__ == "__main__":
  asyncio.run(main())
