import random
import string

from data.content.exercise.templates import (
    DESCRIPTION,
    FEEDBACK,
    GUIDANCE,
    HINT,
    INSTRUCTION,
    PROMPT,
    QUESTION,
)
from data.data_processing.data_loading import load_data_question, load_data_unit
from data.data_processing.exercises import (
    Subcategory,
    df_exercises,
    get_category_from_exercise,
    get_subcategory_from_exercise,
    is_exercise_word_order,
    is_exercise_writing,
)
from data.data_processing.units import Unit
from users.questions.normalization import (
    get_correct_answer,
    get_first_correct_answer,
    get_list_of_correct_answers,
    normalize_answer,
)
from webapp.i18n import lang_code_for, t


def get_template(unit, exercise, language, template):
    """Look up a template string with precedence: exercise > subcategory > category > unit > None.

    `language` must be a full dict key ('english' or 'french'), not an ISO code.
    """
    subcategory = get_subcategory_from_exercise(unit, exercise)
    category = get_category_from_exercise(unit, exercise)

    if unit in template[language]['exercise'] and exercise in template[language]['exercise'][unit]:
        template = template[language]['exercise'][unit][exercise]

    elif unit in template[language]['subcategory'] and subcategory in template[language]['subcategory'][unit]:
        template = template[language]['subcategory'][unit][subcategory]

    elif unit in template[language]['category'] and category in template[language]['category'][unit]:
        template = template[language]['category'][unit][category]

    elif unit in template[language]['unit']:
        template = template[language]['unit'][unit]

    else:
        template = None
    return template


def format_description(unit, exercise, language):
    description = get_template(unit, exercise, language, DESCRIPTION)
    return description


def format_guidance(unit, exercise, language):
    guidance = get_template(unit, exercise, language, GUIDANCE)
    return guidance


def format_instruction(unit, exercise, language):
    instruction = get_template(unit, exercise, language, INSTRUCTION)
    return instruction


def format_question(unit, exercise, language, question_id):
    """Render the question HTML from the unit/exercise QUESTION template and CSV row fields, or None if missing.

    Replaces spaces after '●', '→', '=', '+' with '&nbsp;' to prevent awkward line wraps.
    """
    if question_id is None:
        return None

    question_data = load_data_question(unit, exercise, question_id)
    if question_data is None:
        return None

    question_template = get_template(unit, exercise, language, QUESTION)
    if question_template is None:
        return None

    question_text = str(question_data.get("question", ""))
    german = str(question_data.get("german", ""))
    german_wiktionary = format_wiktionary_link(german, language)

    english = str(question_data.get("english", ""))
    french = str(question_data.get("french", ""))
    gender_english = question_data.get("gender_english", "")
    gender_french = question_data.get("gender_french", "")
    case_english = question_data.get("case_english", "")
    case_french = question_data.get("case_french", "")
    article_english = question_data.get("article_english", "")
    article_french = question_data.get("article_french", "")
    person = question_data.get("person", "")
    prefix = question_data.get("prefix", "")
    article = question_data.get("article", "")
    adjective = question_data.get("adjective", "")
    preposition = question_data.get("preposition", "")
    explanation_english = question_data.get("explanation_english", "")
    explanation_french = question_data.get("explanation_french", "")
    indication_english = question_data.get("indication_english", "")
    indication_french = question_data.get("indication_french", "")
    root_german = question_data.get("root_german", "")
    root_english = question_data.get("root_english", "")
    root_french = question_data.get("root_french", "")

    formatted_question = question_template.format(
        question=question_text,
        german=german,
        german_wiktionary=german_wiktionary,
        english=english,
        french=french,
        gender_english=gender_english,
        gender_french=gender_french,
        case_english=case_english,
        case_french=case_french,
        article_english=article_english,
        article_french=article_french,
        person=person,
        prefix=prefix,
        article=article,
        adjective=adjective,
        preposition=preposition,
        explanation_english=explanation_english,
        explanation_french=explanation_french,
        indication_english=indication_english,
        indication_french=indication_french,
        root_german=root_german,
        root_english=root_english,
        root_french=root_french,
    )

    formatted_question = formatted_question.replace("\u25CF ", "\u25CF&nbsp;")
    formatted_question = formatted_question.replace("→ ", "→&nbsp;")
    formatted_question = formatted_question.replace("= ", "=&nbsp;")
    formatted_question = formatted_question.replace("+ ", "+&nbsp;")
    formatted_question = formatted_question.replace("\u25CF ", "\u25CF&nbsp;")

    return formatted_question


praepositionen_dictionary = {
    'ab': 'ab',
    'als': 'als',
    'an': 'an',
    'an dem': 'an',
    'am': 'an',
    'an das': 'an',
    'ans': 'an',
    'auf': 'auf',
    'aufm': 'auf',
    'auf dem': 'auf',
    'auf das': 'auf',
    'aufs': 'auf',
    'aus': 'aus',
    'ausm': 'aus',
    'aus dem': 'aus',
    'außer': 'außer',
    'bei': 'bei',
    'bei dem': 'bei',
    'beim': 'bei',
    'bis': 'bis',
    'durch': 'durch',
    'durchs': 'durch',
    'durch das': 'durch',
    'für': 'für',
    'fürs': 'für',
    'für das': 'für',
    'gegen': 'gegen',
    'gegenüber': 'gegenüber',
    'hinter': 'hinter',
    'hinters': 'hinter',
    'hinter das': 'hinter',
    'hinterm': 'hinter',
    'hinter dem': 'hinter',
    'in': 'in',
    'in dem': 'in',
    'im': 'in',
    'in das': 'in',
    'ins': 'in',
    'mit': 'mit',
    'nach': 'nach',
    'neben': 'neben',
    'ohne': 'ohne',
    'pro': 'pro',
    'seit': 'seit',
    'um': 'um',
    'ums': 'um',
    'um das': 'um',
    'über': 'über',
    'übers': 'über',
    'über das': 'über',
    'überm': 'über',
    'über dem': 'über',
    'unter': 'unter',
    'unters': 'unter',
    'unter das': 'unter',
    'unterm': 'unter',
    'unter dem': 'unter',
    'von': 'von',
    'von dem': 'von',
    'vom': 'von',
    'vor': 'vor',
    'vors': 'vor',
    'vor das': 'vor',
    'wie': 'wie',
    'zu': 'zu',
    'zu dem' : 'zu',
    'zum': 'zu',
    'zu der': 'zu',
    'zur': 'zu',
    'zwischen': 'zwischen',
}


def format_praepositionen_link(input_string, language):
    """Wrap a known German preposition (or contraction like 'am'/'zum') in a Substack guide <a> link, else return it lowercased."""
    input_string = input_string.lower()

    if not input_string:
        return ""

    if input_string in list(praepositionen_dictionary.keys()):
        if language == 'english':
            return (f'<a href="https://sieversstudyhall.substack.com/p/basic-german-prepositions-uses-up#§'
                    f'{praepositionen_dictionary[input_string]}" target="_blank">{input_string}</a>')
        else:
            return (f'<a href="https://sieversstudyhall.substack.com/p/guide-des-prepositions-allemandes#§'
                    f'{praepositionen_dictionary[input_string]}" target="_blank">{input_string}</a>')

    else:
        #return format_wiktionary_link(input_string, language)
        return input_string

def format_wiktionary_link(input_string, language):
    """Return a Wiktionary HTML <a> link (or comma-joined links if given a list) for German term(s)."""
    if isinstance(input_string, list):
        return ", ".join(
            format_unique_link(item, language)
            for item in input_string
        )
    else:
        return format_unique_link(input_string, language)


def format_unique_link(input_string, language):
    """Link a single German word to en/fr Wiktionary, stripping reflexive/article prefixes ('sich ', 'der/die/das ', etc.) from the URL; skips linking if punctuation remains."""
    input_link = input_string.replace("sich ", "")
    input_link = input_link.replace("am ", "")
    input_link = input_link.replace("aufs ", "")
    input_link = input_link.replace("auf das ", "")

    for article in ("die ", "das ", "der "):
        if input_link.startswith(article):
            input_link = input_link.removeprefix(article)
            break

    # input_link = remove_punctuation(input_link)

    if contains_punctuation(input_link):
        return input_link

    if language == 'english':
        return f'<a href="https://en.wiktionary.org/wiki/{input_link}#German" target="_blank">{input_string}</a>'
    else:
        return f'<a href="https://fr.wiktionary.org/wiki/{input_link}#Allemand" target="_blank">{input_string}</a>'


def format_feedback(unit, exercise, language, question_id,
                    user_answer=None, translation=None, cefr_level=None, commentary=None):
    """Render feedback HTML from the FEEDBACK template, CSV fields, answer variants/links, and optional LLM writing fields.

    Returns None if question_id, question row, or template is missing; treats 'none'/None for cefr_level and commentary as empty.
    """
    if question_id is None:
        return None

    question_data = load_data_question(unit, exercise, question_id)
    if question_data is None:
        return None

    feedback_template = get_template(unit, exercise, language, FEEDBACK)
    if feedback_template is None:
        return None

    correct_answer = get_correct_answer(unit, exercise, question_id, language)
    correct_answer_wiktionary = format_wiktionary_link(correct_answer, language)
    correct_answer_praepositionen = format_praepositionen_link(correct_answer, language)
    correct_answers_list = get_list_of_correct_answers(correct_answer, unit, exercise, question_id)
    correct_answers = ", ".join(item for item in correct_answers_list)
    correct_answers_wiktionary = ", ".join(format_unique_link(item, language) for item in correct_answers_list)
    first_correct_answer = get_first_correct_answer(correct_answer)
    first_correct_answer_wiktionary = format_wiktionary_link(first_correct_answer, language)
    list_of_synonyms = get_list_of_correct_answers(correct_answer, unit, exercise, question_id, with_synonym_question=True)
    list_of_synonyms_wiktionary = format_wiktionary_link(list_of_synonyms, language)
    correct_answers_bullet_points = get_list_of_correct_answers(correct_answer, unit, exercise, question_id, bullet_points=True)
    question_text = str(question_data.get("question", ""))
    previous_question_wiktionary = format_wiktionary_link(question_text, language)
    german = question_data.get("german", "")
    german_wiktionary = format_wiktionary_link(german, language)

    english = question_data.get("english", "")
    french = question_data.get("french", "")
    gender_english = question_data.get("gender_english", "")
    gender_french = question_data.get("gender_french", "")
    case_english = question_data.get("case_english", "")
    case_french = question_data.get("case_french", "")
    article_english = question_data.get("article_english", "")
    article_french = question_data.get("article_french", "")
    person = question_data.get("person", "")
    prefix = question_data.get("prefix", "")
    article = question_data.get("article", "")
    adjective = question_data.get("adjective", "")
    preposition = question_data.get("preposition", "")
    explanation_english = question_data.get("explanation_english", "")
    explanation_french = question_data.get("explanation_french", "")
    indication_english = question_data.get("indication_english", "")
    indication_french = question_data.get("indication_french", "")
    root_german = question_data.get("root_german", "")
    root_german_wiktionary = format_wiktionary_link(root_german, language)
    root_english = question_data.get("root_english", "")
    root_french = question_data.get("root_french", "")

    cefr_level = "" if (cefr_level == "none" or cefr_level is None) else t("feedback.cefr_level", lang_code=lang_code_for(language)) + cefr_level
    commentary = "" if (commentary == "none" or commentary is None) else "<br><br>" + commentary

    feedback_message = feedback_template.format(
        previous_question=question_text,
        previous_question_wiktionary=previous_question_wiktionary,
        correct_answer=correct_answer,
        correct_answer_wiktionary=correct_answer_wiktionary,
        correct_answer_praepositionen=correct_answer_praepositionen,
        correct_answers=correct_answers,
        correct_answers_wiktionary=correct_answers_wiktionary,
        list_of_synonyms=list_of_synonyms,
        list_of_synonyms_wiktionary=list_of_synonyms_wiktionary,
        first_correct_answer=first_correct_answer,
        first_correct_answer_wiktionary=first_correct_answer_wiktionary,
        correct_answers_bullet_points=correct_answers_bullet_points,
        user_answer=user_answer,
        translation=translation,
        cefr_level=cefr_level,
        commentary=commentary,
        german=german,
        german_wiktionary=german_wiktionary,
        english=english,
        french=french,
        gender_english=gender_english,
        gender_french=gender_french,
        case_english=case_english,
        case_french=case_french,
        article_english=article_english,
        article_french=article_french,
        person=person,
        prefix=prefix,
        article=article,
        adjective=adjective,
        preposition=preposition,
        explanation_english=explanation_english,
        explanation_french=explanation_french,
        indication_english=indication_english,
        indication_french=indication_french,
        root_german=root_german,
        root_german_wiktionary=root_german_wiktionary,
        root_english=root_english,
        root_french=root_french,
    )

    feedback_message = feedback_message.replace("→ ", "→&nbsp;")
    feedback_message = feedback_message.replace("= ", "=&nbsp;")
    feedback_message = feedback_message.replace("+ ", "+&nbsp;")
    feedback_message = feedback_message.replace("\u25CF ", "\u25CF&nbsp;")

    return feedback_message


def format_gender(unit, exercise, language, question_id):
    """Return the localized gender hint ('gender_english' or 'gender_french') for a question, or ''."""
    question_data = load_data_question(unit, exercise, question_id)
    if question_data is None:
        return ""
    gender_english = question_data.get("gender_english", "")
    gender_french = question_data.get("gender_french", "")

    gender = gender_english if language == 'english' else gender_french
    return gender


def format_hint(unit, exercise, language, question_id):
    """Render hint HTML from the HINT template, falling back to `format_gender()` if no HINT template is defined."""
    if question_id is None:
        return ""

    hint_template = get_template(unit, exercise, language, HINT)
    if hint_template is None:
        return format_gender(unit, exercise, language, question_id)

    question_data = load_data_question(unit, exercise, question_id)
    if question_data is None:
        return ""

    german = str(question_data.get("german", ""))
    root_german = question_data.get("root_german", "")

    formatted_hint = hint_template.format(
        question=str(question_data.get("question", "")),
        german=german,
        german_wiktionary=format_wiktionary_link(german, language),
        english=str(question_data.get("english", "")),
        french=str(question_data.get("french", "")),
        gender_english=question_data.get("gender_english", ""),
        gender_french=question_data.get("gender_french", ""),
        case_english=question_data.get("case_english", ""),
        case_french=question_data.get("case_french", ""),
        article_english=question_data.get("article_english", ""),
        article_french=question_data.get("article_french", ""),
        person=question_data.get("person", ""),
        prefix=question_data.get("prefix", ""),
        article=question_data.get("article", ""),
        adjective=question_data.get("adjective", ""),
        preposition=question_data.get("preposition", ""),
        explanation_english=question_data.get("explanation_english", ""),
        explanation_french=question_data.get("explanation_french", ""),
        indication_english=question_data.get("indication_english", ""),
        indication_french=question_data.get("indication_french", ""),
        root_german=root_german,
        root_german_wiktionary=format_wiktionary_link(root_german, language),
        root_english=question_data.get("root_english", ""),
        root_french=question_data.get("root_french", ""),
    )

    formatted_hint = formatted_hint.replace("→ ", "→&nbsp;")
    formatted_hint = formatted_hint.replace("= ", "=&nbsp;")
    formatted_hint = formatted_hint.replace("+ ", "+&nbsp;")
    formatted_hint = formatted_hint.replace("\u25CF ", "\u25CF&nbsp;")

    return formatted_hint


_PREPOSITION_PAIR_UNITS = (
    Unit.praepositionen_verben,
    Unit.praepositionen_adjektive,
    Unit.praepositionen_nomen,
)

_NORMALIZED_PRAEPOSITIONEN = {
    normalize_answer(key): value for key, value in praepositionen_dictionary.items()
}

_ISOLATION_EXERCISES_BY_UNIT: dict[str, set[int]] = {
    str(unit): {int(ex) for ex in group["exercise"]}
    for unit, group in df_exercises[
        df_exercises["subcategory"] == Subcategory.isolation
    ].groupby("unit")
}


def format_correction(unit, exercise, language, result, incorrect_answer, question_text, question_id=None):
    """Return extra '<br><br>...' HTML explaining what the user's wrong answer actually means, or '' if not applicable.

    Only runs when `result == 'incorrect'`. Dispatches by unit: konnektoren/fragen lookup explanations,
    vocab/wortstaemme/trennbare_verben show translations (+ root), and preposition-pair units (non-writing)
    check whether the user's wrong preposition forms another valid combination in the unit CSV.
    """
    if result != "incorrect" or not incorrect_answer:
        return ""

    if unit == Unit.konnektoren:
        data = load_data_unit(unit)
        match_question = data.loc[data['konnektor'] == incorrect_answer, f"explanation_{language}"]

        if not match_question.empty:
            return f"<br><br>{match_question.iloc[0]}"
        else:
            return ""

    if unit == Unit.fragen:
        data = load_data_unit(unit)
        match_question = data.loc[data['fragen'] == incorrect_answer, f"explanation_{language}"]

        if not match_question.empty:
            return f"<br><br>{match_question.iloc[0]}"
        else:
            return ""

    if unit in [Unit.adverbien, Unit.verben, Unit.adjektive,
                  Unit.adjektive_nomen_wortstaemme, Unit.adjektive_verben_wortstaemme, Unit.nomen_verben_wortstaemme]:

        data = load_data_unit(unit)
        match_question = data.loc[data['answer'] == incorrect_answer, language]

        if not match_question.empty:
            question = match_question.iloc[0]
            incorrect_answer = format_wiktionary_link(incorrect_answer, language)
            return f"<br><br>{incorrect_answer} = {question}"
        else:
            return ""

    if unit == Unit.trennbare_verben:

        data = load_data_unit(unit)
        match_question = data.loc[data['answer'] == incorrect_answer, language]
        match_root_german = data.loc[data['answer'] == incorrect_answer, "root_german"]
        match_root_english = data.loc[data['answer'] == incorrect_answer, f"root_{language}"]

        if not match_question.empty:
            question = match_question.iloc[0]
            root_german = format_wiktionary_link(match_root_german.iloc[0], language)
            root_english = match_root_english.iloc[0]
            incorrect_answer = format_wiktionary_link(incorrect_answer, language)
            return f"<br><br>{incorrect_answer} = {question}<br><br>{root_german} = {root_english}"
        else:
            return ""

    if unit in _PREPOSITION_PAIR_UNITS:
        if is_exercise_writing(unit, exercise):
            return ""

        if not question_text and question_id is None:
            return ""

        data = load_data_unit(unit)
        explanation_col = f"explanation_{language}"
        if data.empty or "combination" not in data.columns or explanation_col not in data.columns:
            return ""

        combination = get_combination_from_question_text(
            unit,
            question_text,
            incorrect_answer,
            exercise=exercise,
            question_id=question_id,
        )
        if not combination:
            return ""

        normalized_target = normalize_answer(combination)
        match_explanation = data.loc[
            data["combination"].astype(str).map(normalize_answer) == normalized_target,
            explanation_col,
        ]
        if match_explanation.empty:
            return ""

        explanation_text = str(match_explanation.iloc[0]).strip()
        if not explanation_text:
            return ""

        return f"<br><br><i>{explanation_text}</i>"

    return ""


def get_combination_from_question_text(
    unit, question_text, incorrect_answer, exercise=None, question_id=None
):
    """Construct the hypothetical verb/adj/noun + preposition combination formed by substituting `incorrect_answer` into the question's '_____' blank.

    Prefers isolation rows for the same `combination` to obtain the canonical '_____' template.
    Returns '' if the combination matches the correct one or cannot be resolved.
    """
    if not incorrect_answer or not isinstance(incorrect_answer, str):
        return ""

    cleaned_answer = incorrect_answer.strip()
    if not cleaned_answer:
        return ""

    normalized_answer = normalize_answer(cleaned_answer)
    base_prep = _NORMALIZED_PRAEPOSITIONEN.get(normalized_answer, cleaned_answer.lower())

    data = load_data_unit(unit)
    if data.empty or "question" not in data.columns or "combination" not in data.columns:
        return ""

    correct_combination = ""
    if exercise is not None and question_id is not None:
        question_data = load_data_question(unit, exercise, question_id)
        if question_data is not None:
            correct_combination = str(question_data.get("combination", "")).strip()

    if not correct_combination and question_text:
        matches = data.loc[data["question"].astype(str) == str(question_text), "combination"]
        if not matches.empty:
            correct_combination = str(matches.iloc[0]).strip()

    if not correct_combination:
        return ""

    comb_rows = data.loc[
        (data["combination"].astype(str).str.strip() == correct_combination)
        & data["question"].astype(str).str.contains("_____", regex=False)
    ]
    if comb_rows.empty:
        return ""

    isolation_exs = _ISOLATION_EXERCISES_BY_UNIT.get(str(unit), set())
    if "exercise" in comb_rows.columns and isolation_exs:
        iso_rows = comb_rows.loc[comb_rows["exercise"].isin(isolation_exs)]
        if not iso_rows.empty:
            comb_rows = iso_rows

    correct_question_text = str(comb_rows["question"].iloc[0])
    candidate_combination = correct_question_text.replace("_____", base_prep).strip()

    if normalize_answer(candidate_combination) == normalize_answer(correct_combination):
        return ""

    return candidate_combination


def format_options_word_order(unit, exercise, question_id):
    """Return a shuffled list of word tokens from the `german` sentence for word-order exercises, or None otherwise.

    Strips punctuation except hyphens and lowercases the first word unless it is in the hardcoded proper-noun allowlist.
    """
    if not is_exercise_word_order(unit, exercise):
        return None

    question_data = load_data_question(unit, exercise, question_id)
    if question_data is None:
        return None

    question_text = str(question_data.get("german", ""))

    # Remove punctuation
    question_text = question_text.translate(
        str.maketrans('', '', string.punctuation.replace('-', ''))
    )
    # Lowercase first letter of first word
    list_do_not_lowercase = [
        'Paris',
        'Deutschland',
        'Frankreich',
        'München',
        'Rom',
        'Wien',
        'Berlin',
        'Italien',
        'Spanien',
        'Österreich',
        'Japan',
        'Indien',
        'Paul',
        'Peter',
    ]

    words = question_text.split()
    if words:
        first_word = words[0]
        if first_word not in list_do_not_lowercase:
            words[0] = first_word[0].lower() + first_word[1:]

    # Shuffle in place
    random.shuffle(words)

    return words


def format_prompt(unit, exercise, language, question_id, user_answer):
    """Render the LLM grading prompt from the PROMPT template and question CSV fields, or None if unavailable."""
    if question_id is None:
        return None

    question_data = load_data_question(unit, exercise, question_id)
    if question_data is None:
        return None

    prompt_template = get_template(unit, exercise, language, PROMPT)
    if prompt_template is None:
        return None

    question_text = str(question_data.get("question", ""))
    german = str(question_data.get("german", ""))
    english = str(question_data.get("english", ""))
    french = str(question_data.get("french", ""))
    gender_english = question_data.get("gender_english", "")
    gender_french = question_data.get("gender_french", "")
    case_english = question_data.get("case_english", "")
    case_french = question_data.get("case_french", "")
    article_english = question_data.get("article_english", "")
    article_french = question_data.get("article_french", "")
    person = question_data.get("person", "")
    prefix = question_data.get("prefix", "")
    article = question_data.get("article", "")
    adjective = question_data.get("adjective", "")
    preposition = question_data.get("preposition", "")
    explanation_english = question_data.get("explanation_english", "")
    explanation_french = question_data.get("explanation_french", "")
    indication_english = question_data.get("indication_english", "")
    indication_french = question_data.get("indication_french", "")
    root_german = question_data.get("root_german", "")
    root_english = question_data.get("root_english", "")
    root_french = question_data.get("root_french", "")

    formatted_prompt = prompt_template.format(
        question=question_text,
        user_answer=user_answer,
        german=german,
        english=english,
        french=french,
        gender_english=gender_english,
        gender_french=gender_french,
        case_english=case_english,
        case_french=case_french,
        article_english=article_english,
        article_french=article_french,
        article=article,
        person=person,
        prefix=prefix,
        adjective=adjective,
        preposition=preposition,
        explanation_english=explanation_english,
        explanation_french=explanation_french,
        indication_english=indication_english,
        indication_french=indication_french,
        root_german=root_german,
        root_english=root_english,
        root_french=root_french,
    )

    formatted_prompt = formatted_prompt.replace("\u25CF ", "\u25CF&nbsp;")

    return formatted_prompt


def contains_punctuation(text):
    return any(char in string.punctuation for char in text)