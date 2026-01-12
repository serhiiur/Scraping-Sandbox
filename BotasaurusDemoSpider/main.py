from typing import TYPE_CHECKING, TypedDict

from botasaurus.request import request
from botasaurus.soupify import soupify

if TYPE_CHECKING:
  from botasaurus.request import Request


WEBSITE_URL = "https://www.omkar.cloud/"


class Data(TypedDict):
  """Data structure to represent scraped from the website data."""

  heading: str


@request
def main(request: "Request", data: None) -> Data:
  """Run the spider to extract the heading from the website."""
  resp = request.get(WEBSITE_URL)
  sp = soupify(resp)
  heading = sp.find("h1").get_text(strip=True)
  return Data(heading=heading)


if __name__ == "__main__":
  main()
