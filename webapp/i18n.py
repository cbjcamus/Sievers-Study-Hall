import json
from pathlib import Path

from flask import has_request_context, request, session

LANG_CODES = ("en", "fr")
DICT_KEYS = {"en": "english", "fr": "french"}

_TRANSLATIONS_DIR = Path(__file__).resolve().parent / "translations"


def _load_translations() -> dict[str, dict]:
    translations = {}
    for code in LANG_CODES:
        path = _TRANSLATIONS_DIR / f"{code}.json"
        if path.exists():
            translations[code] = json.loads(path.read_text(encoding="utf-8"))
        else:
            translations[code] = {}
    return translations


_TRANSLATIONS = _load_translations()


def _lookup_key(bundle: dict, dotted_key: str):
    node = bundle
    for part in dotted_key.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node if isinstance(node, str) else None


def get_language(req=None, sess=None):
    """Return the active language as a full content dict key ('english' or 'french'), unlike `get_lang_code()`."""
    lang_code = get_lang_code(req, sess)
    return DICT_KEYS.get(lang_code, "english")


def get_lang_code(req=None, sess=None):
    """Resolve the active ISO language code ('en' or 'fr') with precedence: `?lang=` > `session['lang']` > `Accept-Language` > 'en'."""
    try:
        # 1. Explicit URL parameter
        if req:
            url_lang = req.args.get("lang")
            if url_lang in LANG_CODES:
                return url_lang

        # 2. Existing session
        if sess and sess.get("lang") in LANG_CODES:
            return sess["lang"]

        # 3. Browser preference
        if req and req.accept_languages:
            match = req.accept_languages.best_match(LANG_CODES)
            if match:
                return match
    except (RuntimeError, AttributeError, KeyError, TypeError):
        return "en"

    return "en"


def dict_key_for(code: str) -> str:
    """Convert an ISO code ('en'/'fr') to its content dict key ('english'/'french'), defaulting to 'english'."""
    return DICT_KEYS.get(code, "english")


def lang_code_for(language: str) -> str:
    """Convert a full language name ('english'/'french') or ISO code to 'en'/'fr', defaulting to 'en'."""
    for code, name in DICT_KEYS.items():
        if name == language:
            return code
    return language if language in LANG_CODES else "en"


def t(key: str, lang_code: str | None = None, **kwargs) -> str:
    """Translate a dotted UI key for the active or given language, falling back to English."""
    if lang_code is None:
        if has_request_context():
            lang_code = get_lang_code(request, session)
        else:
            lang_code = "en"

    text = _lookup_key(_TRANSLATIONS.get(lang_code, {}), key)
    if text is None:
        text = _lookup_key(_TRANSLATIONS.get("en", {}), key)
    if text is None:
        return key
    return text.format(**kwargs) if kwargs else text
