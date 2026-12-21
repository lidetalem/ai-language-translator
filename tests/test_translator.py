"""Tests for the language translator."""
from types import SimpleNamespace
import pytest
from src.translator import LanguageTranslator

class FakeClient:
    def __init__(self, answer="ሰላም! እንደምን አደርክ?"):
        self.answer = answer
        self.chat = SimpleNamespace(completions=self)
    def create(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=self.answer))])

def test_translate_returns_translation():
    client = FakeClient()
    result = LanguageTranslator(client=client).translate("Hello", "English", "Amharic")
    assert result == "ሰላም! እንደምን አደርክ?"
    assert "Target language: Amharic" in client.kwargs["messages"][1]["content"]

def test_empty_text_is_rejected():
    with pytest.raises(ValueError, match="Text cannot be empty"):
        LanguageTranslator(client=FakeClient()).translate(" ", "English", "Amharic")

def test_same_language_is_rejected():
    with pytest.raises(ValueError, match="must be different"):
        LanguageTranslator(client=FakeClient()).translate("Hello", "English", "english")
