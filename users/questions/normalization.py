import string
import unicodedata

from data.data_processing.data_loading import load_data_question
from data.data_processing.exercises import is_exercise_synonym
from data.data_processing.synonyms import (
    df_synonyms,
    get_list_of_synonyms,
    get_list_of_synonyms_for_feedback,
)


def get_correct_answer(unit, exercise, question_id, language):
    question_data = load_data_question(unit, exercise, question_id)

    if question_data is None:
        return ""

    return str(question_data.get("answer", ""))


def is_user_answer_correct(unit, exercise, question_id, user_answer, language):
    """
    Determines whether the user's answer is correct, with optional support for multiple correct answers
    and unit-specific normalization and synonym handling.

    If the user's answer exactly matches the question text and the unit is in 'synonym_units',
    it is automatically marked incorrect (to avoid echoing the prompt as an answer).

    The user's answer and correct answer(s) are normalized using a unit-specific function.
    If multiple correct answers are provided (separated by '/'), the function checks if
    the normalized user answer matches any of them.

    Args:
        unit (str): The unit name, used for normalization and synonym-specific logic.
        exercise (int): The exercise number.
        question_id (int): The question's id, or Nr.
        user_answer (str): The answer submitted by the user.
        language (str): The User's language

    Returns:
        bool: True if the answer is correct, False otherwise.
        :param language:
        :param question_id:
        :param unit:
        :param user_answer:
        :param exercise:
    """

    question_data = load_data_question(unit, exercise, question_id)
    if question_data is None:
        return False
    question_text = str(question_data.get("question", ""))

    if is_exercise_synonym(unit, exercise) and user_answer == question_text:
        return False

    correct_answer = get_correct_answer(unit, exercise, question_id, language)
    user_answer = normalize_answer(user_answer)

    if "/" in correct_answer:
        correct_answers = correct_answer.split("/")
        correct_answers = [normalize_answer(answer) for answer in correct_answers]
        return user_answer in correct_answers
    else:
        correct_answers = get_list_of_synonyms(lowercase_first_letter(correct_answer), unit)
        correct_answers = [normalize_answer(correct_answer_) for correct_answer_ in correct_answers]
        return user_answer in correct_answers


def normalize_answer(input_str):
    """
    Normalizes the input string for comparison by applying a series of standard transformations.

    The process includes:
    - Stripping whitespace and converting to lowercase.
    - Removing commas.
    - Converting German umlauts to their normalized forms.
    - Replacing synonyms with their main form based on the unit.
    - Replacing the German sharp 'ß' with 'ss'.

    Args:
        input_str (str): The raw input string to normalize.
        unit (str): The unit name used to select the appropriate synonym mapping.

    Returns:
        str: The fully normalized version of the input string.
    """

    normalized_str = input_str.strip().lower()
    normalized_str = remove_punctuation(normalized_str)
    normalized_str = replace_german_characters(normalized_str)
    return normalized_str


def remove_punctuation(input_str: str) -> str:
    """
    Removes all punctuation from the input string and normalizes spaces.
    """
    translator = str.maketrans("", "", string.punctuation)
    output_str = input_str.translate(translator)
    output_str = " ".join(output_str.split())
    return output_str


def remove_comma(input_str):
    """
    Removes all commas from the input string.

    Args:
        input_str (str): The string to clean.

    Returns:
        str: The string without any commas.
    """
    output_str = input_str.replace(",", "")
    output_str = " ".join(output_str.split())
    return output_str


def replace_sharp_s(input_str):
    """
    Replaces the German sharp 'ß' character with 'ss' in the input string.

    Args:
        input_str (str): The string in which to replace 'ß'.

    Returns:
        str: The string with all 'ß' characters replaced by 'ss'.
    """
    return input_str.replace("ß", "ss")


def normalize_umlaut(input_str):
    """
    Applies Unicode normalization (NFC) to the input string to standardize characters,
    including composed forms of umlauts (e.g., 'ä', 'ö', 'ü').

    This ensures consistent representation of accented characters for accurate comparison.

    Args:
        input_str (str): The string to normalize.

    Returns:
        str: The normalized string.
    """
    return unicodedata.normalize('NFC', input_str)


def replace_umlaut(input_str):
    """
    Replaces the German sharp 'ß' character with 'ss' in the input string.

    Args:
        input_str (str): The string in which to replace umlauts.

    Returns:
        str: The string with all ü, ä and ö characters replaced by ue, ae, and oe.
    """
    output_str = input_str.replace("ä", "ae")
    output_str = output_str.replace("ö", "oe")
    output_str = output_str.replace("ü", "ue")
    return output_str


def replace_german_characters(input_string):
    output_string = normalize_umlaut(input_string)
    output_string = replace_umlaut(output_string)
    output_string = replace_sharp_s(output_string)
    return output_string


def get_list_of_correct_answers(correct_answer, unit, exercise, question_id, with_synonym_question=False, bullet_points=False):
    """
    Returns a comma-separated list of all valid correct answers for a given input.

    If multiple correct answers are provided (separated by '/'), each is normalized
    and returned as a comma-separated string.

    If there's a single correct answer, it is cleaned by lowercasing the first letter,
    and any synonyms for it (based on the unit) are appended to the string.

    Args:
        correct_answer (str): The expected answer or list of acceptable answers separated by '/'.
        unit (str): The unit used to retrieve the appropriate synonym mappings.

    Returns:
        str: A comma-separated list of valid correct answers and synonyms.
    """
    if "/" in correct_answer:
        answers = correct_answer.split("/")

        if bullet_points:
            return ''.join(f"<br><br>{answer}" for answer in answers)

        return answers

    else:
        if bullet_points:
            return correct_answer

        synonyms = get_list_of_synonyms_for_feedback(
            lowercase_first_letter(correct_answer),
            unit,
            exercise,
            question_id,
            exercise_is_synonym=(
                False if with_synonym_question
                else is_exercise_synonym(unit, exercise)
            )
        )

        return [correct_answer] + synonyms


def get_first_correct_answer(correct_answer):

    if "/" in correct_answer:
        answers = correct_answer.split("/")
        #return remove_punctuation(answers[0])
        return answers[0]
    else:
        #return remove_punctuation(correct_answer)
        return correct_answer



def lowercase_first_letter(s):
    """
    Converts the first character of the string to lowercase, if the string is not empty.

    Args:
        s (str): The input string.

    Returns:
        str: The string with its first letter lowercased, or the original string if empty.
    """
    if not s:
        return s
    return s[0].lower() + s[1:]


def search_for_main_synonym(input_str, unit, df=df_synonyms):
    """
    Searches for the main synonym of a given input string based on a CSV mapping.

    Loads a CSV file containing synonym mappings, filters the entries for the specified unit,
    and creates a dictionary that maps lowercase input words to their main synonyms ("output").
    If the input string is found in the mapping, returns the corresponding synonym in lowercase.
    Otherwise, returns the original input string in lowercase.

    Args:
        input_str (str): The input string to look up.
        unit (str): The unit used to filter the relevant synonym entries.
        df (str): Path to the synonyms CSV file (default is SYNONYMS_PATH).

    Returns:
        str: The main synonym for the input string, or the original string if no match is found.
    """
    df = df[df['unit'] == unit].copy()
    df['input'] = df['input'].fillna("").astype(str).str.lower()
    df['output'] = df['output'].fillna("").astype(str)
    df['input'] = [replace_german_characters(entry) for entry in df['input']]
    df['input'] = [remove_punctuation(entry) for entry in df['input']]

    mapping = dict(zip(df["input"], df["output"]))

    main_synonym = str(mapping.get(input_str, input_str)).lower()
    main_synonym = replace_german_characters(main_synonym)
    return main_synonym
