# AI Language Translator

A lightweight Python translator that converts text from one language to another using the OpenAI API. It aims to preserve the meaning, tone, and formatting of the original text.

## Features
- Translate between named languages
- Optional context for technical, formal, or everyday text
- Input validation
- API key stored outside the source code
- Tests that run without live API calls

## Setup
```bash
git clone https://github.com/lidetalem/ai-language-translator.git
cd ai-language-translator
python -m venv .venv
```
Activate with `.venv\Scripts\Activate.ps1` on Windows PowerShell or `source .venv/bin/activate` on macOS/Linux. Install:
```bash
python -m pip install -r requirements.txt
```
Copy `.env.example` to `.env` (PowerShell: `Copy-Item .env.example .env`) and add your OpenAI API key.

## Example
```python
from dotenv import load_dotenv
from src.translator import LanguageTranslator

load_dotenv()
translator = LanguageTranslator()
translated = translator.translate(
    text="Good morning. How are you?",
    source_language="English",
    target_language="Amharic",
    context="Friendly everyday conversation",
)
print(translated)
```

## Tests
Run `python -m pytest`. The tests use a fake API client.

## Project structure
- `src/translator.py` — translation service
- `examples/english_to_amharic.py` — example translation
- `tests/test_translator.py` — unit tests

## Notes
Machine translation may miss idioms, dialect, cultural meaning, or specialist terminology. Have important translations reviewed by a fluent speaker. Live use requires an OpenAI API key and may incur charges.

## License
MIT. See [LICENSE](LICENSE).
