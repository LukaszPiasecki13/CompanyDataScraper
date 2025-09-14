
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter

from lib.data_searcher.pl_searcher import PlDataSearcher
from lib.data_searcher.de_searcher import DeDataSearcher

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/127.0.0.1 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "pl-PL,pl;q=0.9,en-US;q=0.8,en;q=0.7",
    "Connection": "keep-alive",
}

class DomainScraper:
    SEARCHER_FACTORY = {
        "pl": PlDataSearcher,
        "de": DeDataSearcher
    }

    def __init__(self, domain: str):
        self.domain = domain
        self.base_url = f'https://{self.domain}'

        self.tld = domain.split('.')[-1]
        if self.tld not in self.SEARCHER_FACTORY:
            raise ValueError(f"Unsupported domain {self.domain}")

        SearcherClass = self.SEARCHER_FACTORY[self.tld]
        self.searcher = SearcherClass(self.domain)

    def start_scraping(self) -> dict:
        # BFS-like approach
        self.searcher.queue.append(self.base_url)
        while self.searcher.queue:
            current_url = self.searcher.queue.popleft()
            if current_url not in self.searcher.visited:
                self.searcher.visited.add(current_url)
                soup = self.scrape(current_url)
                if not soup:
                    continue

                links = self.find_contact_links(soup)
                for link in links:
                    if link not in self.searcher.visited:
                        self.searcher.queue.append(link)
            else:
                continue

            self.searcher.data_search(soup)

        result = self.searcher.choose_most_common_data()
        return result

    def scrape(self, link: str) -> BeautifulSoup | None:

        session = requests.Session()
        retries = Retry(total=5, backoff_factor=1,
                        status_forcelist=[500, 502, 503, 504])
        session.mount("http://", HTTPAdapter(max_retries=retries))
        session.mount("https://", HTTPAdapter(max_retries=retries))

        try:
            response = session.get(link, headers=HEADERS, timeout=10)
        except requests.RequestException as e:
            print(f"Request failed for {link}: {e}")
            return None

        if response.status_code != 200:
            print(
                f"Failed to retrieve {link}: Status code {response.status_code}")
            return None

        else:
            soup = BeautifulSoup(response.text, 'html.parser')
            return soup

    def find_contact_links(self, soup) -> set:
        KEYWORDS = ["kontakt", "firma"]
        links = set()
        for a in soup.find_all("a", href=True):
            text = (a.get_text() or "").lower()
            href = a["href"].lower()
            if any(kw in text for kw in KEYWORDS) or any(kw in href for kw in KEYWORDS):
                links.add(urljoin(self.base_url, a["href"]))
        return links
    
    def find_links(self, soup) -> set:
        links = set()
        for a in soup.find_all("a", href=True):
            href = a["href"].lower()
            if href.startswith('mailto:'):
                continue
            if href.startswith('http') or href.startswith('www'):
                if self.domain not in href:
                    continue

            links.add(urljoin(self.base_url, a["href"]))
        return links
