
import re

from .base import BaseDataSearcher


class DeDataSearcher(BaseDataSearcher):

    def extract_adresses(self):
        return []

    # def extract_company_names(self, text: str):
    #     """
    #     Wyszukuje nazwy firm korzystając z rozpoznawania Named Entities (ORG) w spaCy.
    #     """

    #     nlp = spacy.load("pl_core_news_sm")
    #     doc = nlp(text)
    #     companies = [ent.text for ent in doc.ents if ent.label_ == "org"]
    #     return companies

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