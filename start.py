import csv
from lib.scraper.scraper import DomainScraper


DOMAIN_LIST_PATH = 'domains_list.csv'


def read_domain_csv(file_path: str) -> list:
    with open(file_path, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        domain_list = [row[0] for row in reader]

    return domain_list[1:]  # Skip header


if __name__ == "__main__":
    domain_list = read_domain_csv(DOMAIN_LIST_PATH)
    for domain in domain_list:
        if domain.endswith('.pl'):  # delete
            domain_scraper = DomainScraper(domain)
            result = domain_scraper.start_scraping()
            print(result)
