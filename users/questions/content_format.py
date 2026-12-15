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
    get_category_from_exercise,
    get_subcategory_from_exercise,
    is_exercise_word_order,
)
from data.data_processing.units import Unit
from users.questions.normalization import (
    get_correct_answer,
    get_first_correct_answer,
    get_list_of_correct_answers,
)
from webapp.i18n import lang_code_for, t


def get_template(unit, exercise, language, template):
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
    if question_id is None:
        return None

    question_data = load_data_question(unit, exercise, question_id)

    question_text = str(question_data["question"])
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

    question_template = get_template(unit, exercise, language, QUESTION)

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
    if isinstance(input_string, list):
        return ", ".join(
            format_unique_link(item, language)
            for item in input_string
        )
    else:
        return format_unique_link(input_string, language)


def format_unique_link(input_string, language):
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
    if question_id is None:
        return None

    question_data = load_data_question(unit, exercise, question_id)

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
    question_text = question_data["question"]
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

    feedback_template = get_template(unit, exercise, language, FEEDBACK)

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
    question_data = load_data_question(unit, exercise, question_id)
    if question_data is None:
        return ""
    gender_english = question_data.get("gender_english", "")
    gender_french = question_data.get("gender_french", "")

    gender = gender_english if language == 'english' else gender_french
    return gender


def format_hint(unit, exercise, language, question_id):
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


def format_correction(unit, exercise, language, result, incorrect_answer, question_text):
    if result != "incorrect":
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

    else:
        return ""

'''
    elif unit in [praepositionen_verben, praepositionen_adjektive, praepositionen_nomen]:
        if question_text == "":
            return ""

        data = load_data_unit(unit)
        combination = get_combination_from_question_text(unit, question_text, incorrect_answer)

        match_explanation = data.loc[data["combination"] == combination, f"explanation_{language}"]
        if match_explanation.empty:
            return ""

        else:
            match_explanation = match_explanation.iloc[0]
            return f"<br><br><i>{match_explanation}</i>"
'''

def get_combination_from_question_text(unit, question_text, incorrect_answer):
    if not question_text:
        return None

    data = load_data_unit(unit)

    matches = data.loc[data["question"] == question_text, "combination"]

    if matches.empty:
        return ""

    correct_combination = matches.iloc[0]

    correct_question_text = data.loc[data["combination"] == correct_combination, f"question"].iloc[0]
    combination = correct_question_text.replace("_____", incorrect_answer)

    return combination


def format_options_word_order(unit, exercise, question_id):
    if not is_exercise_word_order(unit, exercise):
        return None

    question_data = load_data_question(unit, exercise, question_id)

    question_text = question_data["german"]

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

    if question_text:
        first_word = question_text.split()[0]

        if first_word not in list_do_not_lowercase:
            question_text = question_text[0].lower() + question_text[1:]

    # Split into list of words
    options = question_text.split()

    # Shuffle in place
    random.shuffle(options)

    return options


def format_prompt(unit, exercise, language, question_id, user_answer):
    if question_id is None:
        return None

    question_data = load_data_question(unit, exercise, question_id)

    question_text = str(question_data["question"])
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

    prompt_template = get_template(unit, exercise, language, PROMPT)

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