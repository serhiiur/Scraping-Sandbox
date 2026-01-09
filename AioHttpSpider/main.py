import asyncio
import logging

from aiohttp import ClientSession

# Configure basic logging
logging.basicConfig(
  level=logging.INFO,
  format="%(asctime)s - %(levelname)s - %(message)s",
  datefmt="%Y-%m-%d %H:%M:%S",
)

# Number of pages to scrape
N_URLS = 50
WEBSITE_URL = "https://books.toscrape.com/catalogue"


async def parse_page(session: ClientSession, url: str) -> str:
  """Return HTML content of the page."""
  logging.info(f"Processing {url}")
  async with session.get(url) as resp:
    return await resp.text()


async def parse_pages(session: ClientSession, urls: list[str]) -> list[str]:
  """Return HTML content of all pages asynchronously."""
  tasks = [asyncio.create_task(parse_page(session, url)) for url in urls]
  return await asyncio.gather(*tasks)


async def main() -> None:
  """Asynchronously collect HTML content from multiple pages."""
  urls = [f"{WEBSITE_URL}/page-{i}.html" for i in range(1, N_URLS + 1)]
  async with ClientSession() as session:
    data = await parse_pages(session, urls)
  logging.info("Collected HTML of %d pages asynchronously", len(data))


if __name__ == "__main__":
  asyncio.run(main())
