
import re
from postal.parser import parse_address

from .base import BaseDataSearcher


class DeDataSearcher(BaseDataSearcher):

    def extract_adresses(self, text):
        def _find_address_candidates(text: str) -> list:
            candidates = []
            for match in re.finditer(r"(?:DE-)?\d{5}\s+[A-ZÄÖÜß][\w\-\äöüÄÖÜß]+", text):
                start = max(0, match.start() - 40)
                end = min(len(text), match.end() + 40)
                candidate = text[start:end].strip()

                m = re.search(
                    r"(straße|str\.|weg|platz|allee|gasse|ring|ufer|chaussee)\s.*",
                    candidate,
                    flags=re.IGNORECASE
                )
                if m:
                    candidate = m.group(0)

                candidates.append(candidate)

            return candidates

        def _find_addresses(candidates: list) -> list:
            addresses = []
            ADRES_TYPE = ['road', 'house_number', 'postcode', 'city']

            for candidate in candidates:
                addr = {}
                for element, typ in parse_address(candidate):
                    if typ in ADRES_TYPE and typ not in addr:
                        addr[typ] = element
                addresses.append(addr)
            return addresses

        candidates = _find_address_candidates(text)
        addresses = _find_addresses(candidates)

        results = [
            (result_dict.get('road') or '') + ' ' +
            (result_dict.get('house_number') or '') + ', ' +
            (result_dict.get('postcode') or '') + ' ' +
            (result_dict.get('city') or '')
            for result_dict in addresses
        ]

        return results

    def extract_officers(self):
        return []

    def extract_phones(self, text: str) -> list:
        phone_pattern = re.compile(
        r'(?:\+49\s?|0049\s?|0)'
        r'(?:\d[\s-]?){6,12}\b'
        )

        candidates = phone_pattern.findall(text)

        phones = []
        for c in candidates:
            digits = re.sub(r"\D", "", c) 
            if 9 <= len(digits) <= 13:
                if c[0]=='+':
                    phones.append('+'+digits)
                else:
                    phones.append(digits)
        return phones
    
    def extract_vat_ids(self, text: str) -> list:
        VAT_REGEX = r"\bDE[0-9]{9}\b"
        return re.findall(VAT_REGEX, text)