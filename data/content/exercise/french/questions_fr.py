from data.data_processing.exercises import Subcategory
from data.data_processing.units import Unit

QUESTION_UNIT_FR = {
    Unit.praepositionen_artikel:
        "{question} \u25CF {preposition} \u25CF {person}"
        "<br><br><i>{french}</i>",

    Unit.verben_artikel:
        "{question} \u25CF {person}"
        "<br><br><i>{french}</i>",

    Unit.wortstellung:
        "<i>{french}</i>"
        "{indication_french}",

    Unit.komparativ_superlativ:
        "{german}"
        "<br><br><i>{french}</i>",

    Unit.adjektive_konjunktionen:
        "{question}"
        "<br><br><i>{french}</i>",

    Unit.partizip_II:
        "{german}"
        "<br><br><i>{french}</i>",

    Unit.perfekt:
        "{german_wiktionary}"
        "<br><br><i>{french}</i>",

    Unit.imperativ:
        "{german} \u25CF {person} \u25CF _____"
        "<br><br><i>{french}</i>",

    Unit.konjunktiv_I:
        "{german} \u25CF {person} _____"
        "<br><br><i>{french}</i>",

    Unit.partizip_I:
        "{german}"
        "<br><br><i>{french}</i>",

    Unit.adjektive_verben_wortstaemme:
        "{root_french} → {question}"
        "<br><br>{french} → _____",

    Unit.adjektive_nomen_wortstaemme:
        "{root_french} → {question}"
        "<br><br>{french} → _____",

    Unit.nomen_verben_wortstaemme:
        "{root_french} → {question}"
        "<br><br>{french} → _____",

    Unit.genus_regeln:
        "{question}"
        "<br><br><i>{french}</i>",

    Unit.genus:
        "{question}"
        "<br><br><i>{french}</i>",

    Unit.plural:
        "Singulier : {question}"
        "<br><br>Pluriel : die _____"
        "<br><br><i>{french}</i>",

    Unit.alpha:
        "{question}"
        "<br><br><i>{french} \u25CF {case_french}</i>",
}

QUESTION_SUBCATEGORY_FR = {
    Unit.praepositionen: {
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.isolation:
            "{french}",
        Subcategory.synonym:
            "{question}"
            "<br><br><i>\"{german}\"</i>",
        Subcategory.antonym:
            "{german}",
        Subcategory.short_writing:
            "{french}",
    },

    Unit.praepositionen_verben: {
        Subcategory.isolation:
            "{french} = {question}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{german}{case_french}"
            "<br><br><i>{french}</i>",
    },

    Unit.praepositionen_adjektive: {
        Subcategory.isolation:
            "{french} = {question}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
    },

    Unit.praepositionen_nomen: {
        Subcategory.isolation:
            "{french} = {question}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
    },

    Unit.pronominaladverbien: {
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{german}",
    },

    Unit.artikel: {
        Subcategory.isolation:
            "{german} \u25CF {gender_french}, {case_french}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{article} \u25CF {gender_french}, {case_french}",
    },

    Unit.pronomen: {
        Subcategory.isolation:
            "{french}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{german}"
            "<br><br><i>{french}</i>",
    },

    Unit.konnektoren: {
        Subcategory.isolation:
            "{french} \u25CF {case_french}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.synonym:
            "{question}"
            "<br><br><i>\"{german}\"</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{french} \u25CF {case_french}</i>",
    },

    Unit.fragen: {
        Subcategory.isolation:
            "{french}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{french}</i>",
    },

    Unit.adverbien: {
        Subcategory.isolation:
            "{french}",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.synonym:
            "{question}"
            "<br><br><i>\"{german}\"</i>",
        Subcategory.antonym:
            "{german}",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{french}</i>",
    },

    Unit.verben: {
        Subcategory.isolation:
            "{french}",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{french}</i>",
    },

    Unit.nomen_verben_verbindungen: {
        Subcategory.isolation:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.context:
            "{question}"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{german}"
            "<br><br><i>{french}</i>",
    },

    Unit.adjektive: {
        Subcategory.isolation:
            "{french}",
        Subcategory.synonym:
            "{german}",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{french}</i>",
    },

    Unit.adjektivdeklinationen: {
        Subcategory.isolation:
            "{question} \u25CF {case_french} \u25CF {adjective}",
        Subcategory.context:
            "{question} \u25CF {adjective}"
            "<br><br><i>{french}</i>",
    },

    Unit.praesens: {
        Subcategory.isolation:
            "{german_wiktionary} \u25CF {person} _____"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{french}</i>",
    },

    Unit.praeteritum: {
        Subcategory.isolation:
            "{german_wiktionary} \u25CF {person} _____"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{french}</i>",
    },

    Unit.konjunktiv_II: {
        Subcategory.isolation:
            "{german_wiktionary} \u25CF {person} _____"
            "<br><br><i>{french}</i>",
        Subcategory.short_writing:
            "{german_wiktionary}"
            "<br><br><i>{french}</i>",
    }
}

QUESTION_CATEGORY_FR = {

}

QUESTION_EXERCISE_FR = {
    Unit.konnektoren: {
        8: "{french}",
        32: "{french}",
        60: "{french}",
    },

    Unit.artikel: {
        1: "{german} \u25CF {gender_french} \u25CF {case_french}",
        2: "{question} \u25CF {gender_french} \u25CF {case_french}"
           "<br><br><i>{french}</i>",
        3: "{question} \u25CF {gender_french} \u25CF {case_french}"
           "<br><br><i>{french}</i>",
        4: "{question} \u25CF {gender_french} \u25CF {case_french}"
           "<br><br><i>{french}</i>",
        5: "{question} \u25CF {gender_french} \u25CF {case_french}"
           "<br><br><i>{french}</i>",
        6: "{question} \u25CF {gender_french} \u25CF {case_french}"
           "<br><br><i>{french}</i>",
        7: "{question} \u25CF {gender_french} \u25CF {case_french}"
           "<br><br><i>{french}</i>",
        8: "{question} \u25CF {gender_french} \u25CF {case_french}"
           "<br><br><i>{french}</i>",
        9: "{question} \u25CF {gender_french} \u25CF {case_french}"
           "<br><br><i>{french}</i>",
        10: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        11: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        13: "{german} \u25CF {gender_french} \u25CF {case_french}",
        14: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        15: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        16: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        17: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        18: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        19: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        20: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",
        21: "{question} \u25CF {gender_french} \u25CF {case_french}"
            "<br><br><i>{french}</i>",

        28: "{german} \u25CF {case_french}",
        31: "{german} \u25CF {case_french}",

        38: "{french}",
        40: "{german_wiktionary}"
            "<br><br><i>{french}</i>",

        48: "{question} \u25CF {article}"
            "<br><br><i>{french}</i>",
        49: "{question} (<i>{french}</i>)",

        53: "{german} \u25CF {gender_french}, {case_french}"
            "<br><br><i>{french}</i>",
        55: "{german} \u25CF {gender_french}, {case_french}"
            "<br><br><i>{french}</i>",

        58: "{question}"
            "<br><br><i>{french}</i>"
            "<br><br>Article : {article}",
        59: "{question}"
            "<br><br><i>{french}</i>"
            "<br><br>Article : {article}",
    },

    Unit.pronomen: {
        12: "{french} \u25CF {case_french}",

        19: "{gender_french} \u25CF {case_french}",

        35: "{french} \u25CF {case_french}, {gender_french}",
        37: "{french} \u25CF {case_french}, {gender_french}",
        39: "{french} \u25CF {case_french}, {gender_french}",
    },

    Unit.trennbare_verben: {
        1: "{root_french} → {root_german}"
           "<br><br>{french} → _____",
        2: "{french} \u25CF {prefix}",
        3: "{french}",

        4: "{root_french} → {root_german}"
           "<br><br>{french} → _____",
        5: "{french} \u25CF {prefix}",
        6: "{french}",

        7: "{root_french} → {root_german}"
           "<br><br>{french} → _____",
        8: "{root_french} → {root_german}"
           "<br><br>{french} → _____",
        9: "{root_french} → {root_german}"
           "<br><br>{french} → _____",
        10: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        11: "{french} \u25CF {prefix}",
        12: "{french} \u25CF {prefix}",
        14: "{french} \u25CF {prefix}",
        13: "{french} \u25CF {prefix}",
        15: "{french}",
        16: "{french}",
        17: "{french}",
        18: "{french}",

        19: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        20: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        21: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        22: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        23: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        24: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        25: "{french} \u25CF {prefix}",
        26: "{french} \u25CF {prefix}",
        27: "{french} \u25CF {prefix}",
        28: "{french} \u25CF {prefix}",
        29: "{french} \u25CF {prefix}",
        30: "{french} \u25CF {prefix}",
        31: "{french}",
        32: "{french}",
        33: "{french}",
        34: "{french}",
        35: "{french}",
        36: "{french}",

        37: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        38: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        39: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        40: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        41: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        42: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        43: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        44: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        45: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        46: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        47: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        48: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        49: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        50: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        51: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        52: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        53: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        54: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        55: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        56: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        57: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        58: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        59: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        60: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        61: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        62: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        63: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        64: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        65: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        66: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        67: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        68: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        69: "{root_french} → {root_german}"
            "<br><br>{french} → _____",
        70: "{french} \u25CF {prefix}",
        71: "{french} \u25CF {prefix}",
        72: "{french} \u25CF {prefix}",
        73: "{french} \u25CF {prefix}",
        74: "{french} \u25CF {prefix}",
        75: "{french} \u25CF {prefix}",
        76: "{french} \u25CF {prefix}",
        77: "{french} \u25CF {prefix}",
        78: "{french} \u25CF {prefix}",
        79: "{french} \u25CF {prefix}",
        80: "{french} \u25CF {prefix}",
        81: "{french} \u25CF {prefix}",
        82: "{french} \u25CF {prefix}",
        83: "{french} \u25CF {prefix}",
        84: "{french} \u25CF {prefix}",
        85: "{french} \u25CF {prefix}",
        86: "{french} \u25CF {prefix}",
        87: "{french}",
        88: "{french}",
        89: "{french}",
        90: "{french}",
        91: "{french}",
        92: "{french}",
        93: "{french}",
        94: "{french}",
        95: "{french}",
        96: "{french}",
        97: "{french}",
        98: "{french}",
        99: "{french}",
        100: "{french}",
        101: "{french}",
        102: "{french}",
        103: "{french}",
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
        13: "{french}",
        14: "{french}",
        15: "{french}",
        16: "{question}"
            "<br><br><i>{french}</i>",

        17: "{french}",
        18: "{question}"
            "<br><br><i>{french}</i>",
        19: "{french}",
        20: "{question}"
            "<br><br><i>{french}</i>",

        21: "{french}",
        22: "{question}"
            "<br><br><i>{french}</i>",

        23: "{question}",
        24: "{question}"
            "<br><br><i>{french}</i>",
    },
}
