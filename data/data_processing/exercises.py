import os

import pandas as pd

from data.data_processing.units import StrEnum

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EXERCISES_PATH = os.path.join(BASE_DIR, "datasets/other", "exercises.csv")
df_exercises = pd.read_csv(EXERCISES_PATH)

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


def get_level_from_exercise(unit, exercise, df=df_exercises):
    result = df[(df['unit'] == unit) & (df['exercise'] == exercise)]
    if not result.empty:
        return result.iloc[0]['level']
    return "N/A"


def get_exercises_by_level(level, df_level=df_exercises):
    """
    Returns a dataframe filtered by unit and level.
    If no rows match, returns None.
    """

    df_filtered = df_level[(df_level["level"] == level)]

    if df_filtered.empty:
        return None

    return df_filtered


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
    df = df_exercises
    return not df[
        (df['unit'] == unit) &
        (df['exercise'] == exercise) &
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


def does_unit_exercise_exist(unit, exercise, df=df_exercises):
    """
    Returns True if (unit, exercise) exists in df_exercises.
    """
    return (
        ((df["unit"] == unit) &
         (df["exercise"] == int(exercise)))
        .any()
    )


def get_category_from_exercise(unit, exercise, df=df_exercises):
    result = df[(df['unit'] == unit) & (df['exercise'] == exercise)]
    if not result.empty:
        return result.iloc[0]['category']
    return "N/A"


def get_subcategory_from_exercise(unit, exercise, df=df_exercises):
    result = df[(df['unit'] == unit) & (df['exercise'] == exercise)]
    if not result.empty:
        return result.iloc[0]['subcategory']
    return "N/A"