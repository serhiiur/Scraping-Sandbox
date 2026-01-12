## About

Basic web spider taken and slightly modified from the [Botasaurus](https://github.com/omkarcloud/botasaurus?tab=readme-ov-file#step-3-write-the-scraping-code) library. It simply fetches the heading from the [target](https://botasaurus.org/) website and dumps the result into a JSON file.


## Usage

Step 1. Install required packages:

```bash
pip install -r requirements.txt
```

Step 2. Run the spider:

```bash
python main.py
```

The result will be dumped into <ins>output/main.json</ins> file.

If any error occurs, it will be automatically logged into
the corresponding file within <ins>error_logs</ins> directory.


## References
- [Botasaurus Github](https://github.com/omkarcloud/botasaurus)
- [Botasaurus Documentation](https://www.omkar.cloud/botasaurus/docs/getting-started)
