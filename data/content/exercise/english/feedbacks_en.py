from data.data_processing.exercises import Subcategory
from data.data_processing.units import Unit

FEEDBACK_UNIT_EN = {
    Unit.praepositionen_artikel:
        "{german}"
        "<br><br><i>{english}</i>"
        "<br><br>{person}, {gender_english}{case_english} → {article}"
        "<br><br>{explanation_english}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.verben_artikel:
        "{german}"
        "<br><br><i>{english}</i>"
        "<br><br>{explanation_english}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.wortstellung:
        "{german}"
        "<br><br><i>{english}</i>"
        "{indication_english}"
        "<br><br>{explanation_english}"
        "<br><br>Correct answer(s): {correct_answers_bullet_points}",

    Unit.komparativ_superlativ:
        "{explanation_english}"
        "<br><br><i>{english}</i>"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.adjektive_konjunktionen:
        "{german}"
        "<br><br><i>{english}</i>"
        "<br><br>{explanation_english}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.trennbare_verben:
        "{root_english} → {root_german_wiktionary}"
        "<br><br>{english} → {correct_answer_wiktionary}",

    Unit.praesens:
        "{german_wiktionary} → {person} {first_correct_answer}"
        "<br><br>{german_wiktionary} = {english}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.partizip_II:
        "Partizip II {german_wiktionary} → {first_correct_answer}"
        "<br><br>{explanation_english}"
        "<br><br>{german_wiktionary} = {english}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.perfekt:
        "{user_answer}"
        "<br><br><i>{translation}</i>"
        "<br><br>{explanation_english}"
        "<br><br>{cefr_level}"
        "{commentary}",

    Unit.imperativ:
        "{german_wiktionary}, {person} → {first_correct_answer}"
        "<br><br>{german_wiktionary} = {english}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.konjunktiv_I:
        "{german_wiktionary} → {person} {first_correct_answer}"
        "<br><br>{german_wiktionary} = {english}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.partizip_I:
        "Partizip I {german_wiktionary} → {first_correct_answer}"
        "<br><br>{german_wiktionary} = {english}"
        "<br><br>{first_correct_answer} = {explanation_english}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.nomen_verben_wortstaemme:
        "{root_english} → {previous_question_wiktionary}"
        "<br><br>{english} → {first_correct_answer_wiktionary}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.adjektive_verben_wortstaemme:
        "{root_english} → {previous_question_wiktionary}"
        "<br><br>{english} → {first_correct_answer_wiktionary}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.adjektive_nomen_wortstaemme:
        "{root_english} → {previous_question_wiktionary}"
        "<br><br>{english} → {first_correct_answer_wiktionary}"
        "<br><br>Correct answer(s): {correct_answers}",

    Unit.genus_regeln:
        "{german}"
        "<br><br><i>{english}</i>"
        "<br><br>{explanation_english}",

    Unit.genus:
        "{german}"
        "<br><br><i>{english}</i>"
        "{explanation_english}",

    Unit.plural:
        "{previous_question} → die {correct_answer}"
        "<br><br><i>{english}</i>",

    Unit.alpha:
        "{user_answer}"
        "<br><br><i>{translation}</i>"
        "<br><br>{explanation_english}"
        "{commentary}",
}

FEEDBACK_CATEGORY_EN = {

}

FEEDBACK_SUBCATEGORY_EN = {
    Unit.praepositionen: {
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answer_praepositionen}",
        Subcategory.isolation:
            "{explanation_english}"
            "<br><br>Correct answer(s): {correct_answer_praepositionen}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
        Subcategory.synonym:
            "{english} = {list_of_synonyms}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.antonym:
            "{german} ↔ {first_correct_answer}"
            "<br><br>{english}"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
    },

    Unit.praepositionen_verben: {
        Subcategory.isolation:
            "{explanation_english}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.praepositionen_adjektive: {
        Subcategory.isolation:
            "{explanation_english}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
    },

    Unit.praepositionen_nomen: {
        Subcategory.isolation:
            "{explanation_english}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
    },

    Unit.pronominaladverbien: {
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>Correct answer(s): {correct_answers}"
            "<br><br>{explanation_english}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.artikel: {
        Subcategory.isolation:
            "{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.pronomen: {
        Subcategory.isolation:
            "{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.konnektoren: {
        Subcategory.isolation:
            "{english} \u25CF {case_english} → {first_correct_answer_wiktionary}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
        Subcategory.synonym:
            "{english} = {list_of_synonyms_wiktionary}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
    },

    Unit.fragen: {
        Subcategory.isolation:
            "{english} = {first_correct_answer_wiktionary}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.adverbien: {
        Subcategory.isolation:
            "{english} = {first_correct_answer_wiktionary}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
        Subcategory.synonym:
            "{english} = {list_of_synonyms_wiktionary}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
        Subcategory.antonym:
            "{german} ↔ {first_correct_answer_wiktionary}"
            "<br><br>{english}"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
    },

    Unit.verben: {
        Subcategory.isolation:
            "{english} = {first_correct_answer_wiktionary}"
            "<br><br>Correct answer(s): {correct_answers_wiktionary}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.nomen_verben_verbindungen: {
        Subcategory.isolation:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{explanation_english}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.adjektive: {
        Subcategory.isolation:
            "{english} = {correct_answers}"
            "{explanation_english}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.adjektivdeklinationen: {
        Subcategory.isolation:
            "{german}"
            "<br><br>{article_english}, {gender_english}, {case_english} → {correct_answers}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{article_english}, {gender_english}, {case_english} → {correct_answers}",
    },

    Unit.praesens: {
        Subcategory.isolation:
            "{german_wiktionary} → {person} {first_correct_answer}"
            "<br><br>{german_wiktionary} = {english}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.praeteritum: {
        Subcategory.isolation:
            "{german_wiktionary} → {person} {first_correct_answer}"
            "<br><br>{explanation_english}"
            "<br><br>{german_wiktionary} = {english}"
            "<br><br>Correct answer: {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.konjunktiv_II: {
        Subcategory.isolation:
            "{german_wiktionary} → {person} {first_correct_answer}"
            "<br><br>{german_wiktionary} = {english}"
            "<br><br>Correct answer(s): {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_english}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

}

FEEDBACK_EXERCISE_EN = {
    Unit.zahlen :{
        1: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        2: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        3: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        4: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        5: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        6: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        7: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        8: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        9: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        10: "{previous_question} → {first_correct_answer}"
            "<br><br>Correct answer(s): {correct_answers}",

        11: "{previous_question} → {first_correct_answer}"
           "<br><br>Correct answer(s): {correct_answers}",
        12: "{previous_question} → {first_correct_answer}"
            "<br><br>Correct answer(s): {correct_answers}",
        13: "{english} = {first_correct_answer}",
        14: "{english} = {first_correct_answer}",
        15: "{english} = {first_correct_answer}",
        16: "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>{case_english} → {first_correct_answer}"
            "<br><br>Correct answer(s): {correct_answers}",

        17: "{english} = {first_correct_answer}",
        18: "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>Correct answer(s): {correct_answers}",
        19: "{english} = {first_correct_answer}",
        20: "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>Correct answer(s): {correct_answers}",

        21: "{english} = {first_correct_answer}",
        22: "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>Correct answer(s): {correct_answers}",

        23: "Genitive of {previous_question}: {first_correct_answer}",
        24: "{german}"
            "<br><br><i>{english}</i>"
            "<br><br>Correct answer(s): {correct_answers}",
    },
}
