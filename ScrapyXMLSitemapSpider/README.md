## About

Single-file [Scrapy](https://docs.scrapy.org/en/2.14/) spider to scrape product URLs by parsing XML pages from the [sitemap](https://www.e-bebek.com/sitemap.xml), optionally dumping the results into a file.


## Usage

Step 1. Install required packages:

```bash
pip install -r requirements.txt
```

Step 2. Run the spider:

```bash
scrapy runspider main.py -o output.jl
```

`-o` flag allows to dump the scraped data into a file of the specified format.


## References

- [Scrapy](https://docs.scrapy.org/en/2.14/)
- [Scrapy XMLFeedSpider](https://docs.scrapy.org/en/latest/topics/spiders.html#xmlfeedspider)
