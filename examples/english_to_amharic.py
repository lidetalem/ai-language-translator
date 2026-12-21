"""Translate a short greeting from English to Amharic."""
from dotenv import load_dotenv
from src.translator import LanguageTranslator

load_dotenv()
translator = LanguageTranslator()
print(translator.translate("Good morning. How are you?", "English", "Amharic", context="Friendly everyday conversation"))
