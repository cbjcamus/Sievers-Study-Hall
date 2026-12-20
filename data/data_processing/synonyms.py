import os

import pandas as pd

from data.data_processing.data_loading import load_data_question

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SYNONYMS_PATH = os.path.join(BASE_DIR, "datasets/other", "synonyms.csv")
df_synonyms = pd.read_csv(SYNONYMS_PATH, keep_default_na=False)


def get_list_of_synonyms_for_feedback(correct_answer, unit, exercise, question_id, exercise_is_synonym=False, df=df_synonyms):
    """
    Retrieves a comma-separated list of synonyms corresponding to a given main answer.

    Loads a CSV file containing synonym mappings, filters rows where the 'unit' matches
    and the 'output' (main synonym) equals the given answer. Then joins all matching
    'input' entries (the synonyms) into a single comma-separated string.

    Args:
        correct_answer (str): The main synonym to find associated variants for.
        unit (str): The unit used to filter the relevant entries.
        df (str): Path to the synonyms CSV file (default is SYNONYMS_PATH).

    Returns:
        str: A comma-separated string of synonyms for the given answer.
    """

    if exercise_is_synonym:
        question_data = load_data_question(unit, exercise, question_id)
        synonym_from_question = question_data.get("question") if question_data is not None else None
        filtered = df[
            (df['unit'] == unit) &
            (df['output'] == correct_answer) &
            (df['input'] != synonym_from_question)
            ]
    else:
        filtered = df[
            (df['unit'] == unit) &
            (df['output'] == correct_answer)
            ]

    return filtered['input'].tolist()


def get_list_of_synonyms(correct_answer, unit, df=df_synonyms):
    """
    Retrieves a comma-separated list of synonyms corresponding to a given main answer.

    Loads a CSV file containing synonym mappings, filters rows where the 'unit' matches
    and the 'output' (main synonym) equals the given answer. Then joins all matching
    'input' entries (the synonyms) into a single comma-separated string.

    Args:
        correct_answer (str): The main synonym to find associated variants for.
        unit (str): The unit used to filter the relevant entries.
        df (str): Path to the synonyms CSV file (default is SYNONYMS_PATH).

    Returns:
        str: A comma-separated string of synonyms for the given answer.
    """
    filtered = df[(df['unit'] == unit) & (df['output'] == correct_answer)]
    correct_answers = [correct_answer] + filtered['input'].to_list()
    return correct_answers
