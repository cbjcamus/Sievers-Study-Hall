from dataclasses import dataclass, field
import hashlib

import genanki

CARD_CSS = """
.card {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif;
    font-size: 20px;
    text-align: center;
    color: #131b22;
    background-color: #ffffff;
    padding: 20px;
    line-height: 1.5;
}
.nightMode .card {
    color: #ffffff;
    background-color: #131b22;
}
.meta {
    font-size: 13px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #5b6b7a;
    margin-bottom: 14px;
}
.nightMode .meta {
    color: #9cb3c9;
}
.front {
    font-size: 22px;
    font-weight: 500;
}
.front-hint {
    margin-top: 8px;
    font-size: 15px;
    font-weight: 400;
    color: #5b6b7a;
}
.nightMode .front-hint {
    color: #9cb3c9;
}
hr#answer {
    border: none;
    border-top: 1px solid #d5dde5;
    margin: 22px auto;
    max-width: 260px;
}
.nightMode hr#answer {
    border-top-color: #2f4356;
}
.back {
    font-size: 26px;
    font-weight: 700;
}
.extra {
    margin-top: 14px;
    font-size: 16px;
    color: #465869;
}
.nightMode .extra {
    color: #b7c8d8;
}
.extra a {
    color: #1e6091;
}
.nightMode .extra a {
    color: #7cc4fa;
}
""".strip()

_FRONT_TEMPLATE = """
<div class="meta">{{Category}} · {{Level}}</div>
<div class="front">{{Front}}</div>
""".strip()

_BACK_TEMPLATE = """
{{FrontSide}}
<hr id="answer">
<div class="back">{{Back}}</div>
{{#Extra}}
<div class="extra">{{Extra}}</div>
{{/Extra}}
""".strip()


@dataclass
class CardEntry:
    unit: str
    level: str
    front: str
    back: str
    category_label: str
    exercise: int | None = None
    extra: str = ""
    guid_key: str = ""
    tags: list[str] = field(default_factory=list)


def stable_id(seed: str) -> int:
    """Return a deterministic positive 31-bit integer ID for Anki models and decks."""
    digest = hashlib.sha256(seed.encode("utf-8")).digest()
    return (int.from_bytes(digest[:4], "big") % (1 << 30)) + (1 << 30)


def get_note_model(lang_code: str) -> genanki.Model:
    """Create the one-way EN/FR -> DE note model for a given language code."""
    label = "EN -> DE" if lang_code == "en" else "FR -> DE"
    return genanki.Model(
        stable_id(f"sievers-study-hall:model:{lang_code}:v1"),
        f"Sievers Study Hall ({label})",
        fields=[
            {"name": "Front"},
            {"name": "Back"},
            {"name": "Extra"},
            {"name": "Category"},
            {"name": "Level"},
        ],
        templates=[
            {
                "name": label,
                "qfmt": _FRONT_TEMPLATE,
                "afmt": _BACK_TEMPLATE,
            }
        ],
        css=CARD_CSS,
    )
