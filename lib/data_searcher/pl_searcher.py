import re
from postal.parser import parse_address

from .base import BaseDataSearcher


class PlDataSearcher(BaseDataSearcher):

    def extract_adresses(self, text):
        def _find_address_candidates(text: str) -> list:
            candidates = []
            for match in re.finditer(r"\d{2}-\d{3}\s+[A-ZŻŹĆĄĘŁÓŃ][\w\-]+", text):
                start = max(0, match.start() - 30)
                end = min(len(text), match.end() + 22)
                candidate = text[start:end].strip()

                m = re.search(r'(ul\.|al\.|pl\.|os\.)\s.*', candidate, flags=re.IGNORECASE)
                if m:
                    candidate = m.group(0)

                candidates.append(candidate)

            return candidates

        def _find_adresses(candidates: list) -> list:
            adresses = []
            ADRES_TYPE = ['road', 'house_number', 'postcode', 'city']

            for candidate in candidates:
                adres = {}
                for element, typ in parse_address(candidate):
                    if typ in ADRES_TYPE and typ not in adres:
                        adres[typ] = element

                adresses.append(adres)

            return adresses

        candidates = _find_address_candidates(text)
        adresses = _find_adresses(candidates)

        results = [
            (result_dict.get('road') or '') + ' ' + 
            (result_dict.get('house_number') or '') + ', ' +
            (result_dict.get('postcode') or '') + ' ' + 
            (result_dict.get('city') or '') 
            for result_dict in adresses
        ]   
        
        return results

    # def extract_company_names(self, text: str):

    #     # Ładujemy polski model spaCy
    #     nlp = spacy.load("pl_core_news_sm")
    #     doc = nlp(text)
    #     companies = [ent.text for ent in doc.ents if ent.label_ == "orgName"]
    #     return companies

    def extract_officers(self):
        return []

    def extract_phones(self, text: str) -> list:
        phone_pattern = re.compile(
            r'(?:\+?48\s?|\b48\s?)?'
            r'(?:\d[\s-]?){9}\b'
        )

        candidates = phone_pattern.findall(text)

        phones = []
        for c in candidates:
            digits = re.sub(r"\D", "", c)
            if 9 <= len(digits) <= 13:
                if c[0] == '+':
                    phones.append('+'+digits)
                else:
                    phones.append(digits)
        return phones

    def extract_vat_ids(self, text: str) -> list:
        # In Poland, VAT IDs (NIP) are 10 digits long and PL prefix, is optional
        NIP_REGEX = r"\b\d{10}\b"
        VAT_REGEX = r"\bDE[0-9]{9}\b"
        return re.findall(VAT_REGEX, text)
