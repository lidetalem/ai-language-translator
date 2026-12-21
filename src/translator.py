"""Translate text between languages with an LLM."""
import os
from typing import Any
from openai import OpenAI


class LanguageTranslator:
    """Translate text while aiming to preserve meaning and tone."""
    def __init__(self, api_key: str | None = None, model: str | None = None, client: Any | None = None):
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        if client is not None:
            self.client = client
        else:
            key = api_key or os.getenv("OPENAI_API_KEY")
            if not key:
                raise ValueError("OPENAI_API_KEY is missing. Add it to .env or pass api_key.")
            self.client = OpenAI(api_key=key)

    def translate(self, text: str, source_language: str, target_language: str, context: str = "") -> str:
        """Translate text from source_language into target_language."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text cannot be empty.")
        if not isinstance(source_language, str) or not source_language.strip():
            raise ValueError("Source language cannot be empty.")
        if not isinstance(target_language, str) or not target_language.strip():
            raise ValueError("Target language cannot be empty.")
        if source_language.strip().casefold() == target_language.strip().casefold():
            raise ValueError("Source and target languages must be different.")
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a careful translator. Translate only the supplied text. Preserve meaning, tone, formatting, and names where appropriate. Do not add explanations unless requested in the context."},
                {"role": "user", "content": f"Source language: {source_language.strip()}\nTarget language: {target_language.strip()}\nContext: {context.strip() or 'Not specified'}\n\nTEXT TO TRANSLATE:\n{text.strip()}"},
            ],
        )
        result = response.choices[0].message.content
        if not isinstance(result, str) or not result.strip():
            raise RuntimeError("The model returned an empty translation.")
        return result.strip()
