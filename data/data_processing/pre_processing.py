import pandas as pd

from data.data_processing.exercises import is_exercise_input
from data.data_processing.units import Unit

_ALL_PERSONS = ["ich", "du", "er/sie/es", "wir", "ihr", "Sie"]
_IMPERATIV_PERSONS = ["du", "ihr", "Sie"]


def _unpivot_persons(data, persons):
    """Expand per-person conjugation columns into one row per (item, person)."""
    present_persons = [p for p in persons if p in data.columns]
    base_cols = [c for c in data.columns if c not in present_persons]
    if data.empty or not present_persons:
        out_cols = list(dict.fromkeys([*base_cols, "person", "answer", "Nr"]))
        return pd.DataFrame(columns=out_cols)

    new_rows = []
    for _, row in data.iterrows():
        base_row = row.drop(present_persons).to_dict()
        for person in present_persons:
            new_row = dict(base_row)
            new_row["person"] = person
            new_row["answer"] = row[person]
            new_rows.append(new_row)

    result = pd.DataFrame(new_rows)
    result["Nr"] = range(1, len(result) + 1)
    return result


def pre_processing(data, unit, exercise):
    """Apply unit-specific DataFrame reshaping (mostly unpivoting conjugation person columns into 'person'/'answer'/'Nr' rows for input exercises)."""
    if unit == Unit.praesens and is_exercise_input(unit, exercise):
        return pre_processing_praesens(data)

    if unit == Unit.praeteritum:
        return pre_processing_praeteritum(data, exercise)

    if unit == Unit.imperativ and is_exercise_input(unit, exercise):
        return pre_processing_imperativ(data)

    if unit == Unit.konjunktiv_II and is_exercise_input(unit, exercise):
        return pre_processing_konjunktiv_ii(data)

    if unit == Unit.konjunktiv_I and is_exercise_input(unit, exercise):
        return pre_processing_konjunktiv_i(data)

    return data


def pre_processing_praesens(data):
    return _unpivot_persons(data, _ALL_PERSONS)


def pre_processing_praeteritum(data, exercise):
    """Unpivot all 6 persons for exercise 1; for exercises > 1, test only 'er/sie/es' (mutating `data` in place)."""
    if exercise == 1:
        return _unpivot_persons(data, _ALL_PERSONS)

    if "er/sie/es" in data.columns:
        data["answer"] = data["er/sie/es"].copy()
    elif "answer" not in data.columns:
        data["answer"] = ""
    data["person"] = "er/sie/es"
    return data


def pre_processing_imperativ(data):
    return _unpivot_persons(data, _IMPERATIV_PERSONS)


def pre_processing_konjunktiv_ii(data):
    return _unpivot_persons(data, _ALL_PERSONS)


def pre_processing_konjunktiv_i(data):
    return _unpivot_persons(data, _ALL_PERSONS)
