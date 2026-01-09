## About

Web spider to crawl JSON from the target API using [HTTPX](https://www.python-httpx.org/) for asynchronous communication, [Pydantic](https://docs.pydantic.dev/2.12/) for data validation, and [Aiofiles](https://pypi.org/project/aiofiles/25.1.0/) for asynchronous file operations.


## Usage

Step 1. Install required packages:

```bash
pip install -r requirements.txt
```

Step 2. Run the spider:

```bash
python main.py
```

Crawled JSON data will be saved into a dynamically created JSON Lines file.


## References

- [HTTPX](https://www.python-httpx.org/)
- [Pydantic](https://beautiful-soup-4.readthedocs.io/en/latest/)
- [Aiofiles](https://pypi.org/project/aiofiles/25.1.0/)
