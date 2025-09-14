import csv
from concurrent.futures import ThreadPoolExecutor, as_completed


from lib.scraper.scraper import DomainScraper


DOMAIN_LIST_PATH = 'domains_list.csv'
OUTPUT_PATH = 'results.csv'


def read_domain_csv(file_path: str) -> list:
    with open(file_path, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        domain_list = [row[0] for row in reader]

    return domain_list[1:]  # Skip header

def scrape_one(domain: str):
    scraper = DomainScraper(domain)
    return domain, scraper.start_scraping()

if __name__ == "__main__":
    domain_list = read_domain_csv(DOMAIN_LIST_PATH)

    with open(OUTPUT_PATH, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["domain", "result"])  

        with ThreadPoolExecutor(max_workers=4) as executor:   # Adjust number of workers as needed
            future_to_domain = {executor.submit(scrape_one, d): d for d in domain_list}
            for future in as_completed(future_to_domain):
                domain = future_to_domain[future]
                try:
                    domain, result = future.result()
                    writer.writerow([domain, result])   
                    csvfile.flush() 
                except Exception as e:
                    error_msg = f"ERROR: {e}"
                    writer.writerow([domain, error_msg])
                    csvfile.flush()