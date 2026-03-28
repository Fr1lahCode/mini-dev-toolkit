import json
import os

class I18n:
    """
    Simple internationalization loader.
    Loads translation strings from JSON files.
    """

    def __init__(self, lang="en"):
        base_path = os.path.dirname(os.path.dirname(__file__))
        locale_path = os.path.join(base_path, "locales", f"{lang}.json")

        with open(locale_path, "r", encoding="utf-8") as f:
            self.translations = json.load(f)

    def t(self, key: str) -> str:
        """
        Translate a key.
        """
        return self.translations.get(key, key)