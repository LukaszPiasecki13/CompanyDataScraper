# CompanyDataScraper

(Project in development)

#### TODO:
    - company_name exctraction - easy to do
    - VAT_id for polish companies
    - officers - here I have idea to featch data from public API like KRS ect.
    - upgrate address extraction
    - upgrade parallelism


CompanyDataScraper is a Python tool for extracting company information (addresses, emails, phone numbers, VAT IDs, etc.) from websites listed in a CSV file. It supports Polish (`.pl`) and German (`.de`) domains and uses [libpostal](https://github.com/openvenues/libpostal) for address parsing.

## Features

- Scrapes company data from a list of domains.
- Extracts addresses, emails, phone numbers, VAT IDs, and more.
- Supports Polish and German websites.
- Uses BFS to traverse contact-related pages.
- Robust HTTP requests with retries.
- Parallel scraping for faster results.
- Outputs results to `results.csv`.

## Requirements

- Docker (recommended for environment setup)
- Python 3.10+
- See [requirements.txt](requirements.txt) for Python dependencies.

## Setup

### Using Dev Container (Recommended)

1. Open the project in [Visual Studio Code](https://code.visualstudio.com/).
2. Install the [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers).
3. Reopen in container. This will build the environment using [Dockerfile](.devcontainer/Dockerfile).

### Manual Setup

1. Install [libpostal](https://github.com/openvenues/libpostal) and its Python bindings.
2. Install Python dependencies:
    ```sh
    pip install -r requirements.txt
    ```

## Usage

1. Add domains to [domains_list.csv](domains_list.csv) (one per line, with header `domain`).
2. Run the scraper:
    ```sh
    python start.py
    ```
3. Results will be saved to `results.csv` in the project directory.

## Project Structure

- [`start.py`](start.py): Entry point, reads domains and runs the scraper, saves results to CSV.
- [`lib/scraper/scraper.py`](lib/scraper/scraper.py): Main scraping logic.
- [`lib/data_searcher/`](lib/data_searcher/): Data extraction logic for Polish and German domains.

