import os

import pandas as pd

from data.data_processing.units import StrEnum

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EXERCISES_PATH = os.path.join(BASE_DIR, "datasets/other", "exercises.csv")
df_exercises = pd.read_csv(EXERCISES_PATH, keep_default_na=False)

levels = ["A1", "A2", "B1", "B2", "C1", "C2",]


class Category(StrEnum):
    input = 'input'
    word_order = 'word_order'
    writing = 'writing'


class Subcategory(StrEnum):
    isolation = 'isolation'
    context = 'context'
    synonym = 'synonym'
    antonym = 'antonym'
    word_order = 'word_order'
    short_writing = 'short_writing'


categories = list(Category)
subcategories = list(Subcategory)

_EXERCISES_BY_UNIT_LEVEL_SUBCATEGORY: dict[tuple[str, str, str], list[int]] = {
    (str(unit), str(level), str(subcat)): sorted(int(ex) for ex in group["exercise"])
    for (unit, level, subcat), group in df_exercises[
        df_exercises["subcategory"] != ""
    ].groupby(["unit", "level", "subcategory"])
}


def _coerce_exercise_int(exercise) -> int | None:
    try:
        return int(exercise)
    except (TypeError, ValueError):
        return None


def get_level_from_exercise(unit, exercise, df=df_exercises):
    ex_int = _coerce_exercise_int(exercise)
    if ex_int is None:
        return "N/A"
    result = df[(df['unit'] == unit) & (df['exercise'] == ex_int)]
    if not result.empty:
        return result.iloc[0]['level']
    return "N/A"


def get_exercises_by_level(level, df_level=df_exercises):
    """
    Returns a DataFrame filtered by level (empty DataFrame if no rows match).
    """
    return df_level[(df_level["level"] == level)]


def get_exercises_by_unit_and_level(unit, level, df_level=df_exercises):
    """
    Returns a dataframe filtered by unit and level.
    If no rows match, returns None.
    """

    df_filtered = df_level[
        (df_level["unit"] == unit) &
        (df_level["level"] == level)
    ]

    if df_filtered.empty:
        return None

    return df_filtered


def _matches_exercise(unit, exercise, column, value):
    ex_int = _coerce_exercise_int(exercise)
    if ex_int is None:
        return False
    df = df_exercises
    return not df[
        (df['unit'] == unit) &
        (df['exercise'] == ex_int) &
        (df[column] == value)
    ].empty


def is_exercise_input(unit, exercise):
    return _matches_exercise(unit, exercise, 'category', Category.input)


def is_exercise_synonym(unit, exercise):
    return _matches_exercise(unit, exercise, 'subcategory', Subcategory.synonym)


def is_exercise_word_order(unit, exercise):
    return _matches_exercise(unit, exercise, 'category', Category.word_order)


def is_exercise_writing(unit, exercise):
    return _matches_exercise(unit, exercise, 'category', Category.writing)


def is_exercise_isolation(unit, exercise):
    return _matches_exercise(unit, exercise, 'subcategory', Subcategory.isolation)


def is_exercise_short_writing(unit, exercise):
    return _matches_exercise(unit, exercise, 'subcategory', Subcategory.short_writing)


def get_exercises_by_unit_level_subcategory(unit, level, subcategory):
    """Return sorted exercise numbers for a given unit, CEFR level, and subcategory."""
    return list(_EXERCISES_BY_UNIT_LEVEL_SUBCATEGORY.get((unit, level, str(subcategory)), []))


def get_sibling_exercises_by_subcategory(unit, exercise, subcategory=None):
    """
    Return all exercises sharing the same (unit, level, subcategory) as (unit, exercise).
    If subcategory is provided, returns an empty list unless (unit, exercise) has that subcategory.
    """
    actual_subcategory = get_subcategory_from_exercise(unit, exercise)
    if not actual_subcategory or actual_subcategory == "N/A":
        return []
    if subcategory is not None and actual_subcategory != str(subcategory):
        return []
    level = get_level_from_exercise(unit, exercise)
    if level == "N/A":
        return []
    return get_exercises_by_unit_level_subcategory(unit, level, actual_subcategory)


def get_isolation_exercises_in_unit_and_level(unit, level):
    """Return sorted isolation exercise numbers for a given unit and CEFR level."""
    return get_exercises_by_unit_level_subcategory(unit, level, Subcategory.isolation)


def get_sibling_isolation_exercises(unit, exercise):
    """
    Return all isolation exercises sharing the same (unit, level) as (unit, exercise).
    Returns an empty list if (unit, exercise) is not an isolation exercise.
    """
    return get_sibling_exercises_by_subcategory(unit, exercise, Subcategory.isolation)


def does_unit_exercise_exist(unit, exercise, df=df_exercises):
    """
    Returns True if (unit, exercise) exists in df_exercises.
    """
    ex_int = _coerce_exercise_int(exercise)
    if ex_int is None:
        return False
    return bool(((df["unit"] == unit) & (df["exercise"] == ex_int)).any())


def get_category_from_exercise(unit, exercise, df=df_exercises):
    ex_int = _coerce_exercise_int(exercise)
    if ex_int is None:
        return "N/A"
    result = df[(df['unit'] == unit) & (df['exercise'] == ex_int)]
    if not result.empty:
        return result.iloc[0]['category']
    return "N/A"


def get_subcategory_from_exercise(unit, exercise, df=df_exercises):
    ex_int = _coerce_exercise_int(exercise)
    if ex_int is None:
        return "N/A"
    result = df[(df['unit'] == unit) & (df['exercise'] == ex_int)]
    if not result.empty:
        return result.iloc[0]['subcategory']
    return "N/A"