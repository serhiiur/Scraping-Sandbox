import asyncio
import logging
from datetime import datetime
from pathlib import Path

import aiofiles
from httpx import AsyncClient, Response
from pydantic import BaseModel, HttpUrl

# Configure basic logging
logging.basicConfig(
  level=logging.INFO,
  format="%(asctime)s - %(levelname)s - %(message)s",
  datefmt="%Y-%m-%d %H:%M:%S",
)

# Number of pages to scrape
N_URLS = 50
WEBSITE_URL = "https://rickandmortyapi.com/api"
SCRIPT_PATH = Path(__file__).parent.absolute()
OUTPUT_FILE = SCRIPT_PATH / f"items-{datetime.now().strftime('%Y-%m-%d_%H:%M:%S')}.jl"


class Item(BaseModel):
  """Container to store info about single character."""

  id: int
  url: HttpUrl
  name: str
  status: str
  species: str
  image: HttpUrl
  created: datetime


async def log_response(response: Response) -> None:
  """Log info about received from the website response."""
  logging.info(
    f"Request {response.request.method} {response.url} - Status {response.status_code}"
  )


async def parse_url(client: AsyncClient, url: str) -> Item:
  """Fetch and return a validated character item."""
  resp = await client.get(url)
  return Item(**resp.json())


async def parse_urls(client: AsyncClient, urls: list[str]) -> list[Item]:
  """Fetch and return validated items of all characters."""
  tasks = [asyncio.create_task(parse_url(client, url)) for url in urls]
  return await asyncio.gather(*tasks)


async def save_items(items: list[Item], output_file: Path) -> None:
  """Save item characters into the file."""
  async with aiofiles.open(output_file, mode="w") as f:
    for item in items:
      await f.write(f"{item.model_dump_json()}\n")
  logging.info("Dump %d items into %s ", len(items), OUTPUT_FILE)


async def main() -> None:
  """Asynchronously collect character items from multiple pages and save them to a file."""
  urls = [f"character/{i}" for i in range(1, N_URLS + 1)]
  async with AsyncClient(
    base_url=WEBSITE_URL,
    event_hooks={"response": [log_response]},
  ) as client:
    data = await parse_urls(client, urls)
    logging.info("Fetched %d items", len(data))
  await save_items(data, OUTPUT_FILE)


if __name__ == "__main__":
  asyncio.run(main())
