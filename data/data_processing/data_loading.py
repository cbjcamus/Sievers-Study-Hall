import pandas as pd

from data.data_processing.paths import df_units
from data.data_processing.pre_processing import pre_processing


def _fill_text_na(df: pd.DataFrame) -> pd.DataFrame:
    """Replace NaN values with empty strings in non-numeric columns only."""
    text_cols = [col for col in df.columns if not pd.api.types.is_numeric_dtype(df[col])]
    if text_cols:
        df = df.copy()
        df[text_cols] = df[text_cols].fillna("")
    return df


def load_data_unit(unit):
    """Return a text-NaN-filled copy of `df_units[unit]`, excluding inactive/draft rows (`exercise >= 1000`)."""
    data = _fill_text_na(df_units[unit].copy())
    if "exercise" in data.columns:
        data = data[data["exercise"] < 1000].copy()
    return data


def load_data_exercise(unit, exercise):
    """
    Loads and preprocesses exercise data for a given unit and exercise.

    Filters the unit's DataFrame for the given exercise number, applies unit-specific
    preprocessing, and ensures text columns have no NaN values.
    """
    unit_df = df_units.get(unit)
    if unit_df is None or "exercise" not in unit_df.columns:
        return pd.DataFrame(columns=["Nr"])

    try:
        ex_int = int(exercise)
    except (TypeError, ValueError):
        return unit_df.iloc[0:0].copy()

    data = unit_df[unit_df["exercise"] == ex_int].copy()
    data = pre_processing(data, unit, ex_int)
    return _fill_text_na(data)


def load_data_question(unit, exercise, question_id):
    """Return the single preprocessed question row as a `pd.Series` matching `Nr == int(question_id)`, or None if invalid/not found."""
    if question_id is None:
        return None

    try:
        question_id = int(question_id)
    except (ValueError, TypeError):
        return None

    df = load_data_exercise(unit, exercise)
    if df.empty or "Nr" not in df.columns:
        return None

    question_data = df[df["Nr"] == question_id]

    if question_data.empty:
        return None

    return question_data.iloc[0]


def load_question_text(unit, exercise, question_id):
    question_data = load_data_question(unit, exercise, question_id)

    if question_data is None:
        return None

    return question_data.get("question", "")