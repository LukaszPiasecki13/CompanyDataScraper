
from collections import Counter
import re
from collections import deque
from bs4 import BeautifulSoup

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


class BaseDataSearcher:

    visited = set()
    queue = deque()

    def __init__(self, domain: str):
        self.domain = domain

        self.addresses = []
        self.company_names = []
        self.emails = []
        self.officers = []
        self.phones = []
        self.vat_ids = []

    def data_search(self, soup: BeautifulSoup):
        try:

            text = soup.get_text(" ", strip=True)
            adresses = self.extract_adresses(text)
            company_names = self.extract_company_names(text)
            emails = self.extract_emails(text)
            officers = self.extract_officers()
            phones = self.extract_phones(text)
            vat_id = self.extract_vat_ids(text)

        except Exception as e:
            print(f"Error during data extraction: {e}")
            raise e

        self.addresses.extend(adresses)
        self.company_names.extend(company_names)
        self.emails.extend(emails)
        self.officers.extend(officers)
        self.phones.extend(phones)
        self.vat_ids.extend(vat_id)

        return

    def extract_adresses(self) -> list:
        return []

    def extract_company_names(self, text: str) -> list:
        return []

    def extract_emails(self, text: str) -> list:
        return re.findall(EMAIL_REGEX, text)

    def extract_officers(self) -> list:
        return []

    def extract_phones(self, text: str) -> list:
        return []

    def extract_vat_ids(self, text: str) -> list:
        return []

    def choose_most_common_data(self) -> dict:

        result = {
            "domain": self.domain,
            "address": self._find_most_common(self.addresses),
            "company_name": None,
            "email": self._find_most_common(self.emails),
            "officers": [],
            "phone": self._find_most_common(self.phones),
            "vat_id": self._find_most_common(self.vat_ids)
        }
        return result

    def _find_most_common(self, lst: list):
        if lst:
            return Counter(lst).most_common(1)[0][0]
        return None
