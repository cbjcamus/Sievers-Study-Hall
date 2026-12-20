import os
import tempfile
from pathlib import Path

import genanki

from webapp.i18n import LANG_CODES

from .builders import MODULE_SPECS
from .models import get_note_model, stable_id

ANKI_LEVELS = ("A1", "A2", "B1", "B2")

_DECK_SUMMARY: dict[str, list[dict]] = {}


def get_anki_dir(instance_path: str | Path) -> Path:
    return Path(instance_path) / "anki"


def get_anki_deck_filename(lang_code: str, level: str) -> str:
    return f"Sievers_Study_Hall_{level}_{lang_code.upper()}.apkg"


def get_anki_deck_path(instance_path: str | Path, lang_code: str, level: str) -> Path:
    return get_anki_dir(instance_path) / get_anki_deck_filename(lang_code, level)


def generate_level_deck(output_dir: Path, lang_code: str, level: str) -> dict:
    """Generate one .apkg package for a given language and CEFR level."""
    output_dir.mkdir(parents=True, exist_ok=True)
    model = get_note_model(lang_code)
    parent_name = f"Sievers Study Hall ({lang_code.upper()})::{level}"

    decks: list[genanki.Deck] = []
    module_counts: list[dict] = []
    total_cards = 0

    for spec in MODULE_SPECS:
        cards = spec.builder(lang_code, level)
        if not cards:
            continue

        subdeck_label = spec.subdeck_names[lang_code]
        deck_name = f"{parent_name}::{subdeck_label}"
        deck = genanki.Deck(
            stable_id(f"sievers-study-hall:deck:{lang_code}:{level}:{spec.unit}"),
            deck_name,
        )

        for card in cards:
            note = genanki.Note(
                model=model,
                fields=[
                    card.front,
                    card.back,
                    card.extra,
                    card.category_label,
                    card.level,
                ],
                tags=card.tags,
                guid=genanki.guid_for(
                    "sievers-study-hall",
                    lang_code,
                    card.unit,
                    card.level,
                    card.guid_key or card.back,
                ),
            )
            deck.add_note(note)

        decks.append(deck)
        module_counts.append({"unit": spec.unit, "label": subdeck_label, "count": len(cards)})
        total_cards += len(cards)

    target_path = output_dir / get_anki_deck_filename(lang_code, level)
    package = genanki.Package(decks)

    fd, tmp_name = tempfile.mkstemp(prefix=".anki_", suffix=".apkg", dir=str(output_dir))
    os.close(fd)
    try:
        package.write_to_file(tmp_name)
        os.replace(tmp_name, target_path)
    except Exception:
        if os.path.exists(tmp_name):
            os.remove(tmp_name)
        raise

    return {
        "level": level,
        "lang_code": lang_code,
        "filename": target_path.name,
        "total_cards": total_cards,
        "modules": module_counts,
    }


def generate_all_anki_decks(instance_path: str | Path) -> dict[str, list[dict]]:
    """Generate all EN and FR Anki decks (A1-B2) into instance/anki."""
    output_dir = get_anki_dir(instance_path)
    summary: dict[str, list[dict]] = {}

    for lang_code in LANG_CODES:
        summary[lang_code] = [
            generate_level_deck(output_dir, lang_code, level)
            for level in ANKI_LEVELS
        ]

    _DECK_SUMMARY.clear()
    _DECK_SUMMARY.update(summary)
    return summary


def get_anki_decks_summary(instance_path: str | Path, lang_code: str) -> list[dict]:
    """Return cached deck metadata for a language, regenerating if needed."""
    if lang_code not in _DECK_SUMMARY:
        generate_all_anki_decks(instance_path)
    return _DECK_SUMMARY.get(lang_code, [])
