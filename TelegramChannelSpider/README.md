## About

Basic Scrapy-based spider to scrape some general information about posts of a Telegram channel.


## Prerequisites

- This is a very basic spider to scrape data from Telegram. For more advanced scraping consider using [Telethon](https://pypi.org/project/Telethon/).


## Requirements

- Python 3.12
- [UV](https://docs.astral.sh/uv/)


## Usage

Step 1. Install project dependencies:
```bash
uv sync
```

Step 2. Run the spider, specifying the Telegram channel to scrape posts from. Optionally set the output file:

```bash
uv run scrapy runspider main.py -a channel='<telegram_channel>' -o <output_file>

# for example
uv run scrapy runspider main.py -a channel='telegram' -o telegram.posts.json
```


## References

- Official Documentation:
  - [Scrapy 2.20](https://docs.scrapy.org/en/2.20/)
