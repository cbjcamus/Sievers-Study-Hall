import html
from collections.abc import Callable
from dataclasses import dataclass

import pandas as pd

from data.data_processing.exercises import Subcategory, df_exercises
from data.data_processing.paths import df_units
from data.data_processing.units import Unit

from .models import CardEntry

_LANG_COLUMNS = {
    "en": "english",
    "fr": "french",
}


def _escape_field(value: str) -> str:
    return html.escape(value, quote=False)


def _clean_text(value) -> str:
    if pd.isna(value):
        return ""
    return str(value).replace("\u200b", "").strip()


def _format_front_with_hint(main_text: str, hint: str = "") -> str:
    escaped = _escape_field(main_text)
    if not hint:
        return escaped
    return f'{escaped}<div class="front-hint">{_escape_field(hint)}</div>'


def _load_isolation_df(unit: Unit, level: str, *, deduplicate_answer: bool = True) -> pd.DataFrame:
    """Return isolation-subcategory rows for a unit and CEFR level."""
    exercises = df_exercises[
        (df_exercises["unit"] == unit)
        & (df_exercises["subcategory"] == Subcategory.isolation)
        & (df_exercises["level"] == level)
    ][["exercise", "level"]]

    if exercises.empty:
        return pd.DataFrame()

    merged = df_units[unit].merge(exercises, on="exercise", how="inner")
    merged = merged.copy()
    merged["_clean_answer"] = merged["answer"].map(_clean_text)
    merged = merged[merged["_clean_answer"] != ""]
    if deduplicate_answer:
        merged = merged.drop_duplicates(subset=["_clean_answer"], keep="first")
    return merged


def build_adverbien_cards(lang_code: str, level: str) -> list[CardEntry]:
    """Build EN/FR -> DE Anki cards for adverbien isolation exercises."""
    df = _load_isolation_df(Unit.adverbien, level)
    if df.empty:
        return []

    source_col = _LANG_COLUMNS[lang_code]
    category_label = "Adverb" if lang_code == "en" else "Adverbe"
    opposite_label = "Opposite:" if lang_code == "en" else "Contraire :"

    cards: list[CardEntry] = []
    for _, row in df.iterrows():
        front = _clean_text(row.get(source_col))
        back = row["_clean_answer"]
        if not front or not back:
            continue

        opposite = _clean_text(row.get("opposite"))
        extra = f"{opposite_label} {_escape_field(opposite)}" if opposite else ""

        cards.append(
            CardEntry(
                unit=str(Unit.adverbien),
                level=level,
                exercise=int(row["exercise"]),
                front=_escape_field(front),
                back=_escape_field(back),
                category_label=category_label,
                extra=extra,
                tags=[level, "adverbien", f"ex_{int(row['exercise']):02d}"],
            )
        )
    return cards


def build_verben_cards(lang_code: str, level: str) -> list[CardEntry]:
    """Build EN/FR -> DE Anki cards for verben isolation exercises."""
    df = _load_isolation_df(Unit.verben, level)
    if df.empty:
        return []

    source_col = _LANG_COLUMNS[lang_code]
    category_label = "Verb" if lang_code == "en" else "Verbe"

    cards: list[CardEntry] = []
    for _, row in df.iterrows():
        front = _clean_text(row.get(source_col))
        back = row["_clean_answer"]
        if not front or not back:
            continue

        cards.append(
            CardEntry(
                unit=str(Unit.verben),
                level=level,
                exercise=int(row["exercise"]),
                front=_escape_field(front),
                back=_escape_field(back),
                category_label=category_label,
                extra="",
                tags=[level, "verben", f"ex_{int(row['exercise']):02d}"],
            )
        )
    return cards


def build_adjektive_cards(lang_code: str, level: str) -> list[CardEntry]:
    """Build EN/FR -> DE Anki cards for adjektive isolation exercises."""
    df = _load_isolation_df(Unit.adjektive, level)
    if df.empty:
        return []

    source_col = _LANG_COLUMNS[lang_code]
    category_label = "Adjective" if lang_code == "en" else "Adjectif"
    antonym_label = "Antonym:" if lang_code == "en" else "Antonyme :"

    cards: list[CardEntry] = []
    for _, row in df.iterrows():
        front = _clean_text(row.get(source_col))
        back = row["_clean_answer"]
        if not front or not back:
            continue

        antonym = _clean_text(row.get("antonym"))
        extra = f"{antonym_label} {_escape_field(antonym)}" if antonym else ""

        cards.append(
            CardEntry(
                unit=str(Unit.adjektive),
                level=level,
                exercise=int(row["exercise"]),
                front=_escape_field(front),
                back=_escape_field(back),
                category_label=category_label,
                extra=extra,
                tags=[level, "adjektive", f"ex_{int(row['exercise']):02d}"],
            )
        )
    return cards


def build_nomen_cards(lang_code: str, level: str) -> list[CardEntry]:
    """Build EN/FR -> DE Anki cards for nomen (nouns with articles)."""
    df = df_units[Unit.nomen]
    df = df[df["level"] == level].copy()
    if df.empty:
        return []

    source_col = _LANG_COLUMNS[lang_code]
    category_label = "Noun" if lang_code == "en" else "Nom"

    df["_clean_german"] = df["german"].map(_clean_text)
    df = df[df["_clean_german"] != ""]
    df = df.drop_duplicates(subset=["_clean_german"], keep="first")

    cards: list[CardEntry] = []
    for _, row in df.iterrows():
        front = _clean_text(row.get(source_col))
        back = row["_clean_german"]
        if not front or not back:
            continue

        cards.append(
            CardEntry(
                unit=str(Unit.nomen),
                level=level,
                front=_escape_field(front),
                back=_escape_field(back),
                category_label=category_label,
                extra="",
                tags=[level, "nomen"],
            )
        )
    return cards


def build_konnektoren_cards(lang_code: str, level: str) -> list[CardEntry]:
    """Build EN/FR -> DE Anki cards for konnektoren isolation exercises (connector type on front)."""
    df = _load_isolation_df(Unit.konnektoren, level)
    if df.empty:
        return []

    source_col = _LANG_COLUMNS[lang_code]
    explanation_col = f"explanation_{source_col}"
    category_label = "Connector" if lang_code == "en" else "Connecteur"

    cards: list[CardEntry] = []
    for _, row in df.iterrows():
        front = _clean_text(row.get(source_col))
        back = row["_clean_answer"]
        if not front or not back:
            continue

        explanation = _clean_text(row.get(explanation_col))
        connector_type = explanation.split("●", 1)[1].strip() if "●" in explanation else ""

        cards.append(
            CardEntry(
                unit=str(Unit.konnektoren),
                level=level,
                exercise=int(row["exercise"]),
                front=_format_front_with_hint(front, connector_type),
                back=_escape_field(back),
                category_label=category_label,
                extra="",
                tags=[level, "konnektoren", f"ex_{int(row['exercise']):02d}"],
            )
        )
    return cards


def build_fragen_cards(lang_code: str, level: str) -> list[CardEntry]:
    """Build EN/FR -> DE Anki cards for fragen isolation exercises (gender/case declension on front)."""
    df = _load_isolation_df(Unit.fragen, level, deduplicate_answer=False)
    if df.empty:
        return []

    source_col = _LANG_COLUMNS[lang_code]
    case_col = f"case_{source_col}"
    gender_col = f"gender_{source_col}"
    category_label = "Question Word" if lang_code == "en" else "Mot interrogatif"

    seen: set[tuple[str, str]] = set()
    cards: list[CardEntry] = []
    for _, row in df.iterrows():
        raw_front = _clean_text(row.get(source_col))
        back = row["_clean_answer"]
        if not raw_front or not back:
            continue

        if "●" in raw_front:
            main_front, declension_hint = (part.strip() for part in raw_front.split("●", 1))
        else:
            main_front = raw_front
            hint_parts = [p for p in (_clean_text(row.get(gender_col)), _clean_text(row.get(case_col))) if p]
            declension_hint = " ".join(hint_parts)

        dedup_key = (back, raw_front)
        if dedup_key in seen:
            continue
        seen.add(dedup_key)

        cards.append(
            CardEntry(
                unit=str(Unit.fragen),
                level=level,
                exercise=int(row["exercise"]),
                front=_format_front_with_hint(main_front, declension_hint),
                back=_escape_field(back),
                category_label=category_label,
                extra="",
                guid_key=f"{back}|{raw_front}",
                tags=[level, "fragen", f"ex_{int(row['exercise']):02d}"],
            )
        )
    return cards


@dataclass(frozen=True)
class AnkiModuleSpec:
    unit: str
    subdeck_names: dict[str, str]
    builder: Callable[[str, str], list[CardEntry]]


MODULE_SPECS: tuple[AnkiModuleSpec, ...] = (
    AnkiModuleSpec(
        unit=str(Unit.nomen),
        subdeck_names={"en": "Nouns", "fr": "Noms"},
        builder=build_nomen_cards,
    ),
    AnkiModuleSpec(
        unit=str(Unit.adverbien),
        subdeck_names={"en": "Adverbs", "fr": "Adverbes"},
        builder=build_adverbien_cards,
    ),
    AnkiModuleSpec(
        unit=str(Unit.verben),
        subdeck_names={"en": "Verbs", "fr": "Verbes"},
        builder=build_verben_cards,
    ),
    AnkiModuleSpec(
        unit=str(Unit.adjektive),
        subdeck_names={"en": "Adjectives", "fr": "Adjectifs"},
        builder=build_adjektive_cards,
    ),
    AnkiModuleSpec(
        unit=str(Unit.konnektoren),
        subdeck_names={"en": "Connectors", "fr": "Connecteurs"},
        builder=build_konnektoren_cards,
    ),
    AnkiModuleSpec(
        unit=str(Unit.fragen),
        subdeck_names={"en": "Question Words", "fr": "Mots interrogatifs"},
        builder=build_fragen_cards,
    ),
)
