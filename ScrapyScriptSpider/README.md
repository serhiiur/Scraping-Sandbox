## About

Single-file [Scrapy](https://docs.scrapy.org/en/2.14/) spider to scrape data from the [website](https://auto.ria.com/uk/newauto/catalog/), optionally dumping the results into a JSON file.


## Usage

Step 1. Install required packages:

```bash
pip install -r requirements.txt
```

Step 2. Run the spider:

```bash
scrapy runspider main.py -o output.json
```

`-o` flag allows to dump the scraped data into a JSON file.


## References

- [Scrapy](https://docs.scrapy.org/en/2.14/)
