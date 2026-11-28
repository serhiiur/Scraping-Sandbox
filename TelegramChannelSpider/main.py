from collections.abc import AsyncIterator, Iterator
from typing import Any

import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.exceptions import CloseSpider
from scrapy.http.response.html import HtmlResponse


class PostItem(scrapy.Item):
    """Represents a post in a Telegram channel."""

    channel = scrapy.Field()
    post = scrapy.Field()
    date = scrapy.Field()
    views = scrapy.Field()
    text = scrapy.Field()


class TelegramChannelSpider(scrapy.Spider):
    """Spider to scrape posts from a public Telegram channel."""

    name = "telegram_channel"
    allowed_domains = ["t.me"]
    custom_settings = {
        "DOWNLOAD_DELAY": 2,
        # set your custom settings here, e.g., user-agent, concurrent requests, etc.
    }

    def __init__(self, channel: str | None = None, *args: Any, **kwargs: Any) -> None:
        """Set the Telegram channel to scrape posts from."""
        super().__init__(*args, **kwargs)
        self.channel = channel

    async def start(self) -> AsyncIterator[scrapy.Request]:
        """Perform the request to the specified Telegram channel and
        redirect the response to the 'parse' method."""
        if self.channel is None:
            raise CloseSpider("Telegram channel not provided.")
        channel_url = f"https://t.me/s/{self.channel}"
        yield scrapy.Request(channel_url)

    def parse(self, response: HtmlResponse) -> Iterator[PostItem | scrapy.Request]:
        """Parse the response from the Telegram channel and yield information about each post."""
        posts = response.css("div.tgme_widget_message")
        for post in posts:
            item = PostItem()
            item["channel"] = self.channel
            item["date"] = post.css("time::attr(datetime)").get()
            item["views"] = post.css("span.tgme_widget_message_views::text").get()
            item["post"] = post.css("a.tgme_widget_message_date::attr(href)").get()
            item["text"] = post.css("div.tgme_widget_message_text::text").get()
            yield item

        if prev_page := response.css("link[rel='prev']::attr(href)").get():
            prev_page_url = response.urljoin(prev_page)
            yield scrapy.Request(prev_page_url)


if __name__ == "__main__":
    process = CrawlerProcess()
    process.crawl(TelegramChannelSpider)
    process.start()
