from data.data_processing.exercises import Subcategory
from data.data_processing.units import Unit

FEEDBACK_UNIT_FR = {
    Unit.praepositionen_artikel:
        "{german}"
        "<br><br><i>{french}</i>"
        "<br><br>{person}, {gender_french}{case_french} → {article}"
        "<br><br>{explanation_french}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.verben_artikel:
        "{german}"
        "<br><br><i>{french}</i>"
        "<br><br>{explanation_french}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.wortstellung:
        "{german}"
        "<br><br><i>{french}</i>"
        "{indication_french}"
        "<br><br>{explanation_french}"
        "<br><br>Réponse(s) correcte(s): {correct_answers_bullet_points}",

    Unit.komparativ_superlativ:
        "{explanation_french}"
        "<br><br><i>{french}</i>"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.adjektive_konjunktionen:
        "{german}"
        "<br><br><i>{french}</i>"
        "<br><br>{explanation_french}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.trennbare_verben:
        "{root_french} → {root_german_wiktionary}"
        "<br><br>{french} → {correct_answer_wiktionary}",

    Unit.partizip_II:
        "Partizip II {german_wiktionary} → {first_correct_answer}"
        "<br><br>{explanation_french}"
        "<br><br>{german_wiktionary} = {french}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.perfekt:
        "{user_answer}"
        "<br><br><i>{translation}</i>"
        "<br><br>{explanation_french}"
        "<br><br>{cefr_level}"
        "{commentary}",

    Unit.imperativ:
        "{german_wiktionary}, {person} → {first_correct_answer}"
        "<br><br>{german_wiktionary} = {french}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.konjunktiv_I:
        "{german_wiktionary} → {person} {first_correct_answer}"
        "<br><br>{german_wiktionary} = {french}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.partizip_I:
        "Partizip I {german_wiktionary} → {first_correct_answer}"
        "<br><br>{german_wiktionary} = {french}"
        "<br><br>{first_correct_answer} = {explanation_french}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.nomen_verben_wortstaemme:
        "{root_french} → {previous_question_wiktionary}"
        "<br><br>{french} → {first_correct_answer_wiktionary}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.adjektive_verben_wortstaemme:
        "{root_french} → {previous_question_wiktionary}"
        "<br><br>{french} → {first_correct_answer_wiktionary}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.adjektive_nomen_wortstaemme:
        "{root_french} → {previous_question_wiktionary}"
        "<br><br>{french} → {first_correct_answer_wiktionary}"
        "<br><br>Réponse(s) correcte(s) : {correct_answers}",

    Unit.genus_regeln:
        "{german}"
        "<br><br><i>{french}</i>"
        "<br><br>{explanation_french}",

    Unit.genus:
        "{german}"
        "<br><br><i>{french}</i>"
        "{explanation_french}",

    Unit.plural:
        "{previous_question} &#8594 die {correct_answer}"
        "<br><br><i>{french}</i>",

    Unit.alpha:
        "{user_answer}"
        "<br><br><i>{translation}</i>"
        "<br><br>{explanation_french}"
        "{commentary}",
}

FEEDBACK_CATEGORY_FR = {

}

FEEDBACK_SUBCATEGORY_FR = {
    Unit.praepositionen: {
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answer_praepositionen}",
        Subcategory.isolation:
            "{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answer_praepositionen}",
        Subcategory.synonym:
            "{french} = {correct_answers}",
        Subcategory.antonym:
            "{german} ↔ {first_correct_answer}"
            "<br><br>{french}"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.praepositionen_verben: {
        Subcategory.isolation:
            "{explanation_french}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.praepositionen_adjektive: {
        Subcategory.isolation:
            "{explanation_french}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
    },

    Unit.praepositionen_nomen: {
        Subcategory.isolation:
            "{explanation_french}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
    },

    Unit.pronominaladverbien: {
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}"
            "<br><br>{explanation_french}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.artikel: {
        Subcategory.isolation:
            "{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{gender_french}, {case_french} → {first_correct_answer}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.pronomen: {
        Subcategory.isolation:
            "{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.konnektoren: {
        Subcategory.isolation:
            "{french} \u25CF {case_french} → {first_correct_answer_wiktionary}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.synonym:
            "{french} = {correct_answers_wiktionary}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.fragen: {
        Subcategory.isolation:
            "{french} = {first_correct_answer_wiktionary}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.adverbien: {
        Subcategory.isolation:
            "{french} = {first_correct_answer_wiktionary}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.synonym:
            "{french} = {first_correct_answer_wiktionary}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.antonym:
            "{german} ↔ {first_correct_answer_wiktionary}"
            "<br><br>{french}"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.verben: {
        Subcategory.isolation:
            "{french} = {first_correct_answer_wiktionary}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers_wiktionary}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.nomen_verben_verbindungen: {
        Subcategory.isolation:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{explanation_french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.adjektive: {
        Subcategory.isolation:
            "{french} = {correct_answers}"
            "{explanation_french}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.adjektivdeklinationen: {
        Subcategory.isolation:
            "{german}"
            "<br><br>{article_french}, {gender_french}, {case_french} → {correct_answers}",
        Subcategory.context:
            "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{article_french}, {gender_french}, {case_french} → {correct_answers}",
    },

    Unit.praesens: {
        Subcategory.isolation:
            "{german_wiktionary} → {person} {first_correct_answer}"
            "<br><br>{german_wiktionary} = {french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.praeteritum: {
        Subcategory.isolation:
            "{german_wiktionary} → {person} {first_correct_answer}"
            "<br><br>{explanation_french}"
            "<br><br>{german_wiktionary} = {french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },

    Unit.konjunktiv_II: {
        Subcategory.isolation:
            "{german_wiktionary} → {person} {first_correct_answer}"
            "<br><br>{german_wiktionary} = {french}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        Subcategory.short_writing:
            "{user_answer}"
            "<br><br><i>{translation}</i>"
            "<br><br>{explanation_french}"
            "<br><br>{cefr_level}"
            "{commentary}",
    },
}

FEEDBACK_EXERCISE_FR = {
    Unit.zahlen: {
        1: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        2: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        3: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        4: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        5: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        6: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        7: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        8: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        9: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        10: "{previous_question} → {first_correct_answer}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",

        11: "{previous_question} → {first_correct_answer}"
           "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        12: "{previous_question} → {first_correct_answer}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        13: "{french} = {first_correct_answer}",
        14: "{french} = {first_correct_answer}",
        15: "{french} = {first_correct_answer}",
        16: "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>{case_french} → {first_correct_answer}"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",

        17: "{french} = {first_correct_answer}",
        18: "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
        19: "{french} = {first_correct_answer}",
        20: "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",

        21: "{french} = {first_correct_answer}",
        22: "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",

        23: "Génitif de {previous_question} : {first_correct_answer}",
        24: "{german}"
            "<br><br><i>{french}</i>"
            "<br><br>Réponse(s) correcte(s) : {correct_answers}",
    },
}
