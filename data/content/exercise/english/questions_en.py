from data.data_processing.exercises import Subcategory
from data.data_processing.units import Unit

QUESTION_UNIT_EN = {
    Unit.praepositionen_artikel:
        "{question} \u25CF {preposition} \u25CF {person}"
        "<br><br><i>{english}</i>",

    Unit.verben_artikel:
        "{question} \u25CF {person}"
        "<br><br><i>{english}</i>",

    Unit.wortstellung:
        "<i>{english}</i>"
        "{indication_english}",

    Unit.komparativ_superlativ:
        "{german}"
        "<br><br><i>{english}</i>",

    Unit.adjektive_konjunktionen:
        "{question}"
        "<br><br><i>{english}</i>",

    Unit.nomen_verben_verbindungen:
        "{question}"
        "<br><br><i>{english}</i>",

    Unit.partizip_II:
        "{german_wiktionary}"
        "<br><br><i>{english}</i>",

    Unit.perfekt:
        "{german_wiktionary}"
        "<br><br><i>{english}</i>",

    Unit.imperativ:
        "{german_wiktionary} \u25CF {person} \u25CF _____"
        "<br><br><i>{english}</i>",

    Unit.konjunktiv_I:
        "{german_wiktionary} \u25CF {person} _____"
        "<br><br><i>{english}</i>",

    Unit.partizip_I:
        "{german}"
        "<br><br><i>{english}</i>",

    Unit.adjektive_verben_wortstaemme:
        "{root_english} → {question}"
        "<br><br>{english} → _____",

    Unit.adjektive_nomen_wortstaemme:
        "{root_english} → {question}"
        "<br><br>{english} → _____",

    Unit.nomen_verben_wortstaemme:
        "{root_english} → {question}"
        "<br><br>{english} → _____",

    Unit.genus_regeln:
        "{question}"
        "<br><br><i>{english}</i>",

    Unit.genus:
        "{question}"
        "<br><br><i>{english}</i>",

    Unit.plural:
        "Singular: {question}"
        "<br><br>Plural: die _____"
        "<br><br><i>{english}</i>",

    Unit.alpha:
        "{german}"
        "<br><br><i>{english} \u25CF {case_english}</i>",
}

QUESTION_SUBCATEGORY_EN = {
    Unit.praepositionen: {
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.isolation:
            "{english}",
        Subcategory.synonym:
            "{question}"
            "<br><br><i>\"{german}\"</i>",
        Subcategory.antonym:
            "{german}",
        Subcategory.short_writing:
            "{english}",
    },

    Unit.praepositionen_verben: {
        Subcategory.isolation:
            "{english} = {question}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{german}{case_english}"
            "<br><br><i>{english}</i>",
    },

    Unit.praepositionen_adjektive: {
        Subcategory.isolation:
            "{english} = {question}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
    },

    Unit.praepositionen_nomen: {
        Subcategory.isolation:
            "{english} = {question}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
    },

    Unit.pronominaladverbien: {
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{german}",
    },

    Unit.artikel: {
        Subcategory.isolation:
            "{german} \u25CF {gender_english}, {case_english}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{article} \u25CF {gender_english}, {case_english}",
    },

    Unit.pronomen: {
        Subcategory.isolation:
            "{english}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{german}"
            "<br><br><i>{english}</i>",
    },

    Unit.konnektoren: {
        Subcategory.isolation:
            "{english} \u25CF {case_english}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.synonym:
            "{question}"
            "<br><br><i>\"{german}\"</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{english} \u25CF {case_english}</i>",
    },

    Unit.fragen: {
        Subcategory.isolation:
            "{english}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{english}</i>",
    },

    Unit.adverbien: {
        Subcategory.isolation:
            "{english}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.synonym:
            "{question}"
            "<br><br><i>\"{german}\"</i>",
        Subcategory.antonym:
            "{german}",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{english}</i>",
    },

    Unit.verben: {
        Subcategory.isolation:
            "{english}",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{english}</i>",
    },

    Unit.nomen_verben_verbindungen: {
        Subcategory.isolation:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.context:
            "{question}"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{german}"
            "<br><br><i>{english}</i>",
    },

    Unit.adjektive: {
        Subcategory.isolation:
            "{english}",
        Subcategory.synonym:
            "{german}",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{english}</i>",
    },

    Unit.adjektivdeklinationen: {
        Subcategory.isolation:
            "{question} \u25CF {case_english} \u25CF {adjective}",
        Subcategory.context:
            "{question} \u25CF {adjective}"
            "<br><br><i>{english}</i>",
    },

    Unit.praesens: {
        Subcategory.isolation:
            "{german_wiktionary} \u25CF {person} _____"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{english}</i>",
    },

    Unit.praeteritum: {
        Subcategory.isolation:
            "{german_wiktionary} \u25CF {person} _____"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{english}</i>",
    },

    Unit.konjunktiv_II: {
        Subcategory.isolation:
            "{german_wiktionary} \u25CF {person} _____"
            "<br><br><i>{english}</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{english}</i>",
    },
}

QUESTION_CATEGORY_EN = {

}

QUESTION_EXERCISE_EN = {
    Unit.konnektoren: {
        8: "{english}",
        32: "{english}",
        60: "{english}",
    },

    Unit.artikel: {
        1: "{german} \u25CF {gender_english} \u25CF {case_english}",
        2: "{question} \u25CF {gender_english} \u25CF {case_english}"
           "<br><br><i>{english}</i>",
        3: "{question} \u25CF {gender_english} \u25CF {case_english}"
           "<br><br><i>{english}</i>",
        4: "{question} \u25CF {gender_english} \u25CF {case_english}"
           "<br><br><i>{english}</i>",
        5: "{question} \u25CF {gender_english} \u25CF {case_english}"
           "<br><br><i>{english}</i>",
        6: "{question} \u25CF {gender_english} \u25CF {case_english}"
           "<br><br><i>{english}</i>",
        7: "{question} \u25CF {gender_english} \u25CF {case_english}"
           "<br><br><i>{english}</i>",
        8: "{question} \u25CF {gender_english} \u25CF {case_english}"
           "<br><br><i>{english}</i>",
        9: "{question} \u25CF {gender_english} \u25CF {case_english}"
           "<br><br><i>{english}</i>",
        10: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        11: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        13: "{german} \u25CF {gender_english} \u25CF {case_english}",
        14: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        15: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        16: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        17: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        18: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        19: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        20: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",
        21: "{question} \u25CF {gender_english} \u25CF {case_english}"
            "<br><br><i>{english}</i>",

        28: "{german} \u25CF {case_english}",
        31: "{german} \u25CF {case_english}",

        38: "{english}",
        40: "{german_wiktionary}"
            "<br><br><i>{english}</i>",

        48: "{question} \u25CF {article}" 
            "<br><br><i>{english}</i>",
        49: "{question} (<i>{english}</i>)",

        53: "{german} \u25CF {gender_english}, {case_english}"
            "<br><br><i>{english}</i>",
        55: "{german} \u25CF {gender_english}, {case_english}"
            "<br><br><i>{english}</i>",

        58: "{question}"
            "<br><br><i>{english}</i>"
            "<br><br>Article: {article}",
        59: "{question}"
            "<br><br><i>{english}</i>"
            "<br><br>Article: {article}",
    },

    Unit.pronomen: {
        12: "{english} \u25CF {case_english}",

        19: "{gender_english} \u25CF {case_english}",

        35: "{english} \u25CF {case_english}, {gender_english}",
        37: "{english} \u25CF {case_english}, {gender_english}",
        39: "{english} \u25CF {case_english}, {gender_english}",
    },

    Unit.trennbare_verben: {
        1: "{root_english} → {root_german}"
           "<br><br>{english} → _____",
        2: "{english} \u25CF {prefix}",
        3: "{english}",

        4: "{root_english} → {root_german}"
           "<br><br>{english} → _____",
        5: "{english} \u25CF {prefix}",
        6: "{english}",

        7: "{root_english} → {root_german}"
           "<br><br>{english} → _____",
        8: "{root_english} → {root_german}"
           "<br><br>{english} → _____",
        9: "{root_english} → {root_german}"
           "<br><br>{english} → _____",
        10: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        11: "{english} \u25CF {prefix}",
        12: "{english} \u25CF {prefix}",
        13: "{english} \u25CF {prefix}",
        14: "{english} \u25CF {prefix}",
        15: "{english}",
        16: "{english}",
        17: "{english}",
        18: "{english}",

        19: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        20: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        21: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        22: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        23: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        24: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        25: "{english} \u25CF {prefix}",
        26: "{english} \u25CF {prefix}",
        27: "{english} \u25CF {prefix}",
        28: "{english} \u25CF {prefix}",
        29: "{english} \u25CF {prefix}",
        30: "{english} \u25CF {prefix}",
        31: "{english}",
        32: "{english}",
        33: "{english}",
        34: "{english}",
        35: "{english}",
        36: "{english}",

        37: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        38: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        39: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        40: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        41: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        42: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        43: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        44: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        45: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        46: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        47: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        48: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        49: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        50: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        51: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        52: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        53: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        54: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        55: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        56: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        57: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        58: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        59: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        60: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        61: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        62: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        63: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        64: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        65: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        66: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        67: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        68: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        69: "{root_english} → {root_german}"
            "<br><br>{english} → _____",
        70: "{english} \u25CF {prefix}",
        71: "{english} \u25CF {prefix}",
        72: "{english} \u25CF {prefix}",
        73: "{english} \u25CF {prefix}",
        74: "{english} \u25CF {prefix}",
        75: "{english} \u25CF {prefix}",
        76: "{english} \u25CF {prefix}",
        77: "{english} \u25CF {prefix}",
        78: "{english} \u25CF {prefix}",
        79: "{english} \u25CF {prefix}",
        80: "{english} \u25CF {prefix}",
        81: "{english} \u25CF {prefix}",
        82: "{english} \u25CF {prefix}",
        83: "{english} \u25CF {prefix}",
        84: "{english} \u25CF {prefix}",
        85: "{english} \u25CF {prefix}",
        86: "{english} \u25CF {prefix}",
        87: "{english}",
        88: "{english}",
        89: "{english}",
        90: "{english}",
        91: "{english}",
        92: "{english}",
        93: "{english}",
        94: "{english}",
        95: "{english}",
        96: "{english}",
        97: "{english}",
        98: "{english}",
        99: "{english}",
        100: "{english}",
        101: "{english}",
        102: "{english}",
        103: "{english}",
    },

    Unit.zahlen: {
        1: "{question}",
        2: "{question}",
        3: "{question}",
        4: "{question}",
        5: "{question}",
        6: "{question}",
        7: "{question}",
        8: "{question}",
        9: "{question}",
        10: "{question}",

        11: "{question}",
        12: "{question}",
        13: "{english}",
        14: "{english}",
        15: "{english}",
        16: "{question}"
            "<br><br><i>{english}</i>",

        17: "{english}",
        18: "{question}"
            "<br><br><i>{english}</i>",
        19: "{english}",
        20: "{question}"
            "<br><br><i>{english}</i>",

        21: "{english}",
        22: "{question}"
            "<br><br><i>{english}</i>",

        23: "{question}",
        24: "{question}"
            "<br><br><i>{english}</i>",
    },

    Unit.alpha: {
        1: "{german}"
           "<br><br><i>{english} \u25CF {case_english}</i>",
        2: "{german}"
           "<br><br><i>{english}</i>",
        3: "{german}"
           "<br><br><i>{english}</i>",
        4: "{german}"
           "<br><br><i>{english}</i>",

        5: "{german}"
           "<br><br><i>{english} \u25CF {case_english}</i>",
        6: "{german}"
           "<br><br><i>{english}</i>",
        7: "{german}"
           "<br><br><i>{english}</i>",
        8: "{german}"
           "<br><br><i>{english}</i>",
        9: "{german}"
           "<br><br><i>{english}</i>",
    },

}
