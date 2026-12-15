from data.data_processing.exercises import Subcategory
from data.data_processing.units import Unit

INSTRUCTION_UNIT_EN = {
    Unit.praepositionen_artikel:
        "Complete the following sentence with the preposition indicated and the article or pronoun that fits:",

    Unit.verben_artikel:
        "Complete the following sentence with the article or pronoun that fits:",

    Unit.wortstellung:
        "Build the sentence that translates the following English sentence, taking into account any indications provided:",

    Unit.adjektive_konjunktionen:
        "Complete the following sentence with the word that fits:",

    Unit.partizip_II:
        "Write the past participle (Partizip II) of the following verb:",

    Unit.perfekt:
        "Write one or two German sentences using the following verb in the perfect:",

    Unit.imperativ:
        "Conjugate the following verb in the imperative:",

    Unit.konjunktiv_I:
        "Conjugate the following verb in the Konjunktiv I:",

    Unit.partizip_I:
        "Write the Partizip I of the following verb:",

    Unit.genus_regeln:
        "Write the definite article (<i>der</i>, <i>die</i> or <i>das</i>) that fits the noun provided:",

    Unit.genus:
        "Write the definite article (<i>der</i>, <i>die</i> or <i>das</i>) that fits the noun provided:",

    Unit.plural:
        "Write the plural form of the German noun displayed below:",

    Unit.alpha:
        "Write one or two sentences using the following connector:",
}

INSTRUCTION_SUBCATEGORY_EN = {
    Unit.praepositionen: {
        Subcategory.context: "Complete the following sentence with the preposition that fits:",
        Subcategory.isolation: "Translate the following preposition:",
        Subcategory.synonym: "Find a synonym for the following preposition:",
        Subcategory.antonym: "Write an antonym for the following preposition:",
        Subcategory.short_writing: "Write one or two German sentences using the following preposition in the function described:"
    },

    Unit.praepositionen_verben: {
        Subcategory.isolation: "Write the preposition that matches the following verb:",
        Subcategory.context: "Complete the following sentence with the preposition that fits:",
        Subcategory.short_writing: "Write a German sentence using the following verb-preposition pair:"
    },

    Unit.praepositionen_adjektive: {
        Subcategory.isolation: "Write the preposition that matches the following adjective:",
        Subcategory.context: "Complete the following sentence with the preposition that fits:",
    },

    Unit.praepositionen_nomen: {
        Subcategory.isolation: "Write the preposition that matches the following noun:",
        Subcategory.context: "Complete the following sentence with the preposition that fits:",
    },

    Unit.artikel: {
        Subcategory.isolation: "Write the article that fits the case and gender provided:",
        Subcategory.context: "Complete the following sentence with the article that fits:",
        Subcategory.short_writing: "Write one or two German sentences using the following article:"
    },

    Unit.konnektoren: {
        Subcategory.isolation: "Translate the following connector:",
        Subcategory.context: "Complete the following sentence with the connector that fits:",
        Subcategory.synonym: "Find a synonym for the following connector:",
        Subcategory.short_writing: "Write one or two German sentences using the following connector:"
    },

    Unit.fragen: {
        Subcategory.isolation: "Translate the following question word:",
        Subcategory.context: "Complete the following sentence with the question word that fits:",
        Subcategory.short_writing: "Write one or two German sentences using the following question word:"
    },

    Unit.adverbien: {
        Subcategory.isolation: "Translate the following adverb:",
        Subcategory.context: "Complete the following sentence with the adverb that fits:",
        Subcategory.synonym: "Find a synonym for the following adverb:",
        Subcategory.antonym: "Write an antonym of the following adverb:",
        Subcategory.short_writing: "Write one or two German sentences using the following adverb:"
    },

    Unit.verben: {
        Subcategory.isolation: "Translate the following verb:",
        Subcategory.short_writing: "Write one or two German sentences using the following verb:",
    },

    Unit.adjektive: {
        Subcategory.isolation: "Translate the following adjective:",
        Subcategory.synonym: "Find a synonym for the following adjective:",
        Subcategory.short_writing: "Write one or two German sentences using the following adjective:",
    },

    Unit.praesens: {
        Subcategory.isolation: "Conjugate the following verb in the present tense:",
        Subcategory.short_writing: "Write one or two German sentences using the following verb in the present tense:"
    },

    Unit.praeteritum: {
        Subcategory.isolation: "Conjugate the following verb in the Präteritum:",
        Subcategory.short_writing: "Write one or two German sentences using the following verb in the simple past (<i>Präteritum</i>) tense:",
    },

    Unit.konjunktiv_II: {
        Subcategory.isolation: "Conjugate the following verb in the Konjunktiv II:",
        Subcategory.short_writing: "Write one or two German sentences using the following verb in the Konjunktiv II:"
    },
}

INSTRUCTION_CATEGORY_EN = {

}

INSTRUCTION_EXERCISE_EN = {
    Unit.praepositionen: {
        45: "Translate the following prepositional phrase:",
        46: "Complete the following sentence with the prepositional phrase that fits:",
    },

    Unit.pronominaladverbien: {
        1: "Complete the following sentence with the pronominal adverb in <i>Da</i> that fits:",
        2: "Complete the following sentence with the pronominal adverb in <i>Da</i> that fits:",

        3: "Complete the following sentence with the pronominal adverb in <i>Da</i> that fits:",
        4: "Complete the following sentence with the pronominal adverb in <i>Da</i> that fits:",
        5: "Write one or two German sentences using the following word in <i>Da</i>:",
        6: "Complete the following sentence with the pronominal adverb in <i>Wo</i> that fits:",
        7: "Write one or two German sentences using the following word in <i>Wo</i>:",

        8: "Complete the following sentence with the pronominal adverb in <i>Wo</i> that fits:",
        9: "Complete the following sentence with the pronominal adverb in <i>Wo</i> that fits:",
    },

    Unit.konnektoren: {
        8: "Write one or two German sentences using the following construction or conjunction in the function described:",
        32: "Write one or two German sentences using the following construction or conjunction in the function described:",
        60: "Write one or two German sentences using the following construction or conjunction in the function described:",
    },

    Unit.artikel: {
        38: "Translate the following article:",
    },

    Unit.pronomen: {
        1: "Write the nominative pronoun that fits the person given:",
        2: "Complete the following sentence with the nominative pronoun that fits:",
        3: "Write one or two German sentences using the following pronoun:",
        4: "Write the accusative pronoun that fits the person given:",
        5: "Complete the following sentence with the accusative pronoun that fits:",
        6: "Write one or two German sentences using the following pronoun:",
        7: "Write the dative pronoun that fits the person given:",
        8: "Complete the following sentence with the dative pronoun that fits:",
        9: "Write one or two German sentences using the following pronoun:",
        10: "Complete the following sentence with the pronoun that fits:",
        11: "Complete the following sentence with the pronoun that fits:",

        12: "Write the reflexive pronoun that fits the person and case given:",
        13: "Complete the following sentence with the reflexive pronoun that fits:",
        14: "Complete the following sentence with the pronoun that fits:",
        15: "Complete the following sentence with the pronoun that fits:",

        16: "Translate the following pronoun:",
        17: "Complete the following sentence with the pronoun that fits:",
        18: "Write one or two German sentences using the following pronoun:",
        19: "Find the relative pronoun that fits the case and gender provided:",
        20: "Complete the following sentence with the nominative relative pronoun that fits:",
        21: "Complete the following sentence with the accusative relative pronoun that fits:",
        22: "Complete the following sentence with the dative relative pronoun that fits:",
        23: "Complete the following sentence with the genitive relative pronoun that fits:",
        24: "Write one or two German sentences using the following pronoun:",
        25: "Complete the following sentence with the relative pronoun that fits:",
        26: "Complete the following sentence with the relative pronoun that fits:",

        27: "Translate the following pronoun:",
        28: "Complete the following sentence with the pronoun that fits:",
        29: "Write one or two German sentences using the following pronoun:",
        30: "Translate the following pronoun:",
        31: "Complete the following sentence with the pronoun that fits:",
        32: "Complete the following sentence with the relative pronoun that fits:",
        33: "Complete the following sentence with the relative pronoun that fits:",
        34: "Complete the following sentence with the relative pronoun that fits – there may be more than one option:",

        35: "Translate the following pronoun:",
        36: "Complete the following sentence with the pronoun that fits:",
        37: "Provide the translation of the possessive pronoun that fits the case and gender provided:",
        38: "Complete the following sentence with the possessive pronoun that fits:",
        39: "Provide the translation of the possessive pronoun that fits the case and gender provided:",
        40: "Complete the following sentence with the possessive pronoun that fits:",
        41: "Complete the following sentence with the relative pronoun that fits:",
        42: "Complete the following sentence with the pronoun that fits:",
        43: "Translate the following pronoun:",
        44: "Complete the following sentence with the pronoun that fits:",
        45: "Translate the following pronoun in <i>die ...</i>:",
        46: "Complete the following sentence with the pronoun in <i>die ...</i> that fits:",
    },

    Unit.komparativ_superlativ: {
        1: "Write the comparative of the following adjective:",
        2: "Write the comparative of the following adjective:",
        3: "Write the comparative of the following adjective:",
        4: "Write the superlative of the following adjective:",
        5: "Write the superlative of the following adjective:",
        6: "Write the superlative of the following adjective:",

        7: "Write the comparative of the following adjective:",
        8: "Write the comparative of the following adjective:",
        9: "Write the comparative of the following adjective:",
        10: "Write the superlative of the following adjective:",
        11: "Write the superlative of the following adjective:",
        12: "Write the superlative of the following adjective:",
    },

    Unit.adjektivdeklinationen: {
        1: "Complete the phrase with the correct form of the specified adjective:",
        2: "Complete the sentence with the correct form of the specified adjective:",
        3: "Complete the phrase with the correct form of the specified adjective:",
        4: "Complete the sentence with the correct form of the specified adjective:",
        5: "Complete the phrase with the correct form of the specified adjective:",
        6: "Complete the sentence with the correct form of the specified adjective:",
        7: "Complete the phrase with the correct form of the specified adjective:",
        8: "Complete the sentence with the correct form of the specified adjective:",
        9: "Complete the phrase with the correct form of the specified adjective:",
        10: "Complete the sentence with the correct form of the specified adjective:",
        11: "Complete the phrase with the correct form of the specified adjective:",
        12: "Complete the sentence with the correct form of the specified adjective:",
        13: "Complete the sentence with the correct form of the specified adjective:",
        14: "Complete the sentence with the correct form of the specified adjective:",

        15: "Complete the phrase with the correct form of the specified adjective:",
        16: "Complete the sentence with the correct form of the specified adjective:",
        17: "Complete the phrase with the correct form of the specified adjective:",
        18: "Complete the sentence with the correct form of the specified adjective:",
        19: "Complete the phrase with the correct comparative form of the specified adjective:",
        20: "Complete the sentence with the correct comparative form of the specified adjective:",
        21: "Complete the phrase with the correct superlative form of the specified adjective:",
        22: "Complete the sentence with the correct superlative form of the specified adjective:",

        23: "Complete the phrase with the correct form of the specified adjective:",
        24: "Complete the sentence with the correct form of the specified adjective:",
        25: "Complete the phrase with the correct form of the specified adjective:",
        26: "Complete the sentence with the correct form of the specified adjective:",
        27: "Complete the phrase with the correct form of the specified adjective:",
        28: "Complete the sentence with the correct form of the specified adjective:",

        29: "Complete the phrase with the correct form of the specified adjective:",
        30: "Complete the sentence with the correct form of the specified adjective:",
        31: "Complete the phrase with the correct form of the specified adjective:",
        32: "Complete the sentence with the correct form of the specified adjective:",
    },

    Unit.trennbare_verben: {
        1: "Translate the following (in)separable verb based on the specified base verb:",
        2: "Translate the following (in)separable verb based on the specified prefix:",
        3: "Translate the following (in)separable verb:",

        4: "Translate the following (in)separable verb based on the specified base verb:",
        5: "Translate the following (in)separable verb based on the specified prefix:",
        6: "Translate the following (in)separable verb:",

        7: "Translate the following (in)separable verb based on the specified base verb:",
        8: "Translate the following (in)separable verb based on the specified base verb:",
        9: "Translate the following (in)separable verb based on the specified base verb:",
        10: "Translate the following (in)separable verb based on the specified base verb:",
        11: "Translate the following (in)separable verb based on the specified prefix:",
        12: "Translate the following (in)separable verb based on the specified prefix:",
        13: "Translate the following (in)separable verb based on the specified prefix:",
        14: "Translate the following (in)separable verb based on the specified prefix:",
        15: "Translate the following (in)separable verb:",
        16: "Translate the following (in)separable verb:",
        17: "Translate the following (in)separable verb:",
        18: "Translate the following (in)separable verb:",

        19: "Translate the following (in)separable verb based on the specified base verb:",
        20: "Translate the following (in)separable verb based on the specified base verb:",
        21: "Translate the following (in)separable verb based on the specified base verb:",
        22: "Translate the following (in)separable verb based on the specified base verb:",
        23: "Translate the following (in)separable verb based on the specified base verb:",
        24: "Translate the following (in)separable verb based on the specified base verb:",
        25: "Translate the following (in)separable verb based on the specified prefix:",
        26: "Translate the following (in)separable verb based on the specified prefix:",
        27: "Translate the following (in)separable verb based on the specified prefix:",
        28: "Translate the following (in)separable verb based on the specified prefix:",
        29: "Translate the following (in)separable verb based on the specified prefix:",
        30: "Translate the following (in)separable verb based on the specified prefix:",
        31: "Translate the following (in)separable verb:",
        32: "Translate the following (in)separable verb:",
        33: "Translate the following (in)separable verb:",
        34: "Translate the following (in)separable verb:",
        35: "Translate the following (in)separable verb:",
        36: "Translate the following (in)separable verb:",

        37: "Translate the following (in)separable verb based on the specified base verb:",
        38: "Translate the following (in)separable verb based on the specified base verb:",
        39: "Translate the following (in)separable verb based on the specified base verb:",
        40: "Translate the following (in)separable verb based on the specified base verb:",
        41: "Translate the following (in)separable verb based on the specified base verb:",
        42: "Translate the following (in)separable verb based on the specified base verb:",
        43: "Translate the following (in)separable verb based on the specified base verb:",
        44: "Translate the following (in)separable verb based on the specified base verb:",
        45: "Translate the following (in)separable verb based on the specified base verb:",
        46: "Translate the following (in)separable verb based on the specified base verb:",
        47: "Translate the following (in)separable verb based on the specified base verb:",
        48: "Translate the following (in)separable verb based on the specified base verb:",
        49: "Translate the following (in)separable verb based on the specified base verb:",
        50: "Translate the following (in)separable verb based on the specified base verb:",
        51: "Translate the following (in)separable verb based on the specified base verb:",
        52: "Translate the following (in)separable verb based on the specified base verb:",
        53: "Translate the following (in)separable verb based on the specified base verb:",
        54: "Translate the following (in)separable verb based on the specified base verb:",
        55: "Translate the following (in)separable verb based on the specified base verb:",
        56: "Translate the following (in)separable verb based on the specified base verb:",
        57: "Translate the following (in)separable verb based on the specified base verb:",
        58: "Translate the following (in)separable verb based on the specified base verb:",
        59: "Translate the following (in)separable verb based on the specified base verb:",
        60: "Translate the following (in)separable verb based on the specified base verb:",
        61: "Translate the following (in)separable verb based on the specified base verb:",
        62: "Translate the following (in)separable verb based on the specified base verb:",
        63: "Translate the following (in)separable verb based on the specified base verb:",
        64: "Translate the following (in)separable verb based on the specified base verb:",
        65: "Translate the following (in)separable verb based on the specified base verb:",
        66: "Translate the following (in)separable verb based on the specified base verb:",
        67: "Translate the following (in)separable verb based on the specified base verb:",
        68: "Translate the following (in)separable verb based on the specified base verb:",
        69: "Translate the following (in)separable verb based on the specified base verb:",
        70: "Translate the following (in)separable verb based on the specified prefix:",
        71: "Translate the following (in)separable verb based on the specified prefix:",
        72: "Translate the following (in)separable verb based on the specified prefix:",
        73: "Translate the following (in)separable verb based on the specified prefix:",
        74: "Translate the following (in)separable verb based on the specified prefix:",
        75: "Translate the following (in)separable verb based on the specified prefix:",
        76: "Translate the following (in)separable verb based on the specified prefix:",
        77: "Translate the following (in)separable verb based on the specified prefix:",
        78: "Translate the following (in)separable verb based on the specified prefix:",
        79: "Translate the following (in)separable verb based on the specified prefix:",
        80: "Translate the following (in)separable verb based on the specified prefix:",
        81: "Translate the following (in)separable verb based on the specified prefix:",
        82: "Translate the following (in)separable verb based on the specified prefix:",
        83: "Translate the following (in)separable verb based on the specified prefix:",
        84: "Translate the following (in)separable verb based on the specified prefix:",
        85: "Translate the following (in)separable verb based on the specified prefix:",
        86: "Translate the following (in)separable verb based on the specified prefix:",
        87: "Translate the following (in)separable verb:",
        88: "Translate the following (in)separable verb:",
        89: "Translate the following (in)separable verb:",
        90: "Translate the following (in)separable verb:",
        91: "Translate the following (in)separable verb:",
        92: "Translate the following (in)separable verb:",
        93: "Translate the following (in)separable verb:",
        94: "Translate the following (in)separable verb:",
        95: "Translate the following (in)separable verb:",
        96: "Translate the following (in)separable verb:",
        97: "Translate the following (in)separable verb:",
        98: "Translate the following (in)separable verb:",
        99: "Translate the following (in)separable verb:",
        100: "Translate the following (in)separable verb:",
        101: "Translate the following (in)separable verb:",
        102: "Translate the following (in)separable verb:",
        103: "Translate the following (in)separable verb:",
    },

    Unit.nomen_verben_verbindungen: {
        1: "Find the missing noun in the noun-verb combination:",
        2: "Find the missing verb in the noun-verb combination:",
        3: "Find the missing noun in the following sentence:",
        4: "Find the missing verb in the following sentence:",
        5: "Write one or two German sentences using the following question noun-verb combination:",

        6: "Find the missing noun in the noun-verb combination:",
        7: "Find the missing verb in the noun-verb combination:",
        8: "Find the missing noun in the following sentence:",
        9: "Find the missing verb in the following sentence:",
        10: "Write one or two German sentences using the following question noun-verb combination:",
        11: "Find the missing noun in the noun-verb combination:",
        12: "Find the missing verb in the noun-verb combination:",
        13: "Find the missing noun in the following sentence:",
        14: "Find the missing verb in the following sentence:",
        15: "Write one or two German sentences using the following question noun-verb combination:",
        16: "Find the missing noun in the noun-verb combination:",
        17: "Find the missing verb in the noun-verb combination:",
        18: "Find the missing noun in the following sentence:",
        19: "Find the missing verb in the following sentence:",
        20: "Write one or two German sentences using the following question noun-verb combination:",

        21: "Find the missing noun in the noun-verb combination:",
        22: "Find the missing verb in the noun-verb combination:",
        23: "Find the missing noun in the following sentence:",
        24: "Find the missing verb in the following sentence:",
        25: "Write one or two German sentences using the following question noun-verb combination:",
        26: "Find the missing noun in the noun-verb combination:",
        27: "Find the missing verb in the noun-verb combination:",
        28: "Find the missing noun in the following sentence:",
        29: "Find the missing verb in the following sentence:",
        30: "Write one or two German sentences using the following question noun-verb combination:",
        31: "Find the missing noun in the noun-verb combination:",
        32: "Find the missing verb in the noun-verb combination:",
        33: "Find the missing noun in the following sentence:",
        34: "Find the missing verb in the following sentence:",
        35: "Write one or two German sentences using the following question noun-verb combination:",
        36: "Find the missing noun in the noun-verb combination:",
        37: "Find the missing verb in the noun-verb combination:",
        38: "Find the missing noun in the following sentence:",
        39: "Find the missing verb in the following sentence:",
        40: "Write one or two German sentences using the following question noun-verb combination:",
    },

    Unit.konjunktiv_II: {
        7: "Write one or two German sentences using the following verb in the past Konjunktiv II:",
        8: "Write one or two German sentences using the following verb in the past Konjunktiv II:",
        9: "Write one or two German sentences using the following verb in the past Konjunktiv II:",
    },

    Unit.adjektive_verben_wortstaemme: {
        1: "Find the missing adjective in the following adjective-verb pair:",
        2: "Find the missing verb in the following adjective-verb pair:",
        3: "Find the missing adjective in the following adjective-verb pair:",
        4: "Find the missing verb in the following adjective-verb pair:",

        5: "Find the missing adjective in the following adjective-verb pair:",
        6: "Find the missing verb in the following adjective-verb pair:",
        7: "Find the missing adjective in the following adjective-verb pair:",
        8: "Find the missing verb in the following adjective-verb pair:",
        9: "Find the missing adjective in the following adjective-verb pair:",
        10: "Find the missing verb in the following adjective-verb pair:",

        11: "Find the missing adjective in the following adjective-verb pair:",
        12: "Find the missing verb in the following adjective-verb pair:",
        13: "Find the missing adjective in the following adjective-verb pair:",
        14: "Find the missing verb in the following adjective-verb pair:",
        15: "Find the missing adjective in the following adjective-verb pair:",
        16: "Find the missing verb in the following adjective-verb pair:",
        17: "Find the missing adjective in the following adjective-verb pair:",
        18: "Find the missing verb in the following adjective-verb pair:",
        19: "Find the missing adjective in the following adjective-verb pair:",
        20: "Find the missing verb in the following adjective-verb pair:",
    },

    Unit.adjektive_nomen_wortstaemme: {
        1: "Find the missing adjective in the following adjective-noun pair:",
        2: "Find the missing noun in the following adjective-noun pair:",
        3: "Find the missing adjective in the following adjective-noun pair:",
        4: "Find the missing noun in the following adjective-noun pair:",

        5: "Find the missing adjective in the following adjective-noun pair:",
        6: "Find the missing noun in the following adjective-noun pair:",
        7: "Find the missing adjective in the following adjective-noun pair:",
        8: "Find the missing noun in the following adjective-noun pair:",

        9: "Find the missing adjective in the following adjective-noun pair:",
        10: "Find the missing noun in the following adjective-noun pair:",
        11: "Find the missing adjective in the following adjective-noun pair:",
        12: "Find the missing noun in the following adjective-noun pair:",
        13: "Find the missing adjective in the following adjective-noun pair:",
        14: "Find the missing noun in the following adjective-noun pair:",
        15: "Find the missing adjective in the following adjective-noun pair:",
        16: "Find the missing noun in the following adjective-noun pair:",
        17: "Find the missing adjective in the following adjective-noun pair:",
        18: "Find the missing noun in the following adjective-noun pair:",
    },

    Unit.nomen_verben_wortstaemme: {
        1: "Find the missing verb in the following noun-verb pair:",
        2: "Find the missing noun in the following noun-verb pair:",

        3: "Find the missing verb in the following noun-verb pair:",
        4: "Find the missing noun in the following noun-verb pair:",
        5: "Find the missing verb in the following noun-verb pair:",
        6: "Find the missing noun in the following noun-verb pair:",
        7: "Find the missing verb in the following noun-verb pair:",
        8: "Find the missing noun in the following noun-verb pair:",

        9: "Find the missing verb in the following noun-verb pair:",
        10: "Find the missing noun in the following noun-verb pair:",
        11: "Find the missing verb in the following noun-verb pair:",
        12: "Find the missing noun in the following noun-verb pair:",
        13: "Find the missing verb in the following noun-verb pair:",
        14: "Find the missing noun in the following noun-verb pair:",
        15: "Find the missing verb in the following noun-verb pair:",
        16: "Find the missing noun in the following noun-verb pair:",
        17: "Find the missing verb in the following noun-verb pair:",
        18: "Find the missing noun in the following noun-verb pair:",
        19: "Find the missing verb in the following noun-verb pair:",
        20: "Find the missing noun in the following noun-verb pair:",
        21: "Find the missing verb in the following noun-verb pair:",
        22: "Find the missing noun in the following noun-verb pair:",
        23: "Find the missing verb in the following noun-verb pair:",
        24: "Find the missing noun in the following noun-verb pair:",
        25: "Find the missing verb in the following noun-verb pair:",
        26: "Find the missing noun in the following noun-verb pair:",
        27: "Find the missing verb in the following noun-verb pair:",
        28: "Find the missing noun in the following noun-verb pair:",

        29: "Find the missing verb in the following noun-verb pair:",
        30: "Find the missing noun in the following noun-verb pair:",
        31: "Find the missing verb in the following noun-verb pair:",
        32: "Find the missing noun in the following noun-verb pair:",
        33: "Find the missing verb in the following noun-verb pair:",
        34: "Find the missing noun in the following noun-verb pair:",
        35: "Find the missing verb in the following noun-verb pair:",
        36: "Find the missing noun in the following noun-verb pair:",
        37: "Find the missing verb in the following noun-verb pair:",
        38: "Find the missing noun in the following noun-verb pair:",
        39: "Find the missing verb in the following noun-verb pair:",
        40: "Find the missing noun in the following noun-verb pair:",
        41: "Find the missing verb in the following noun-verb pair:",
        42: "Find the missing noun in the following noun-verb pair:",
        43: "Find the missing verb in the following noun-verb pair:",
        44: "Find the missing noun in the following noun-verb pair:",
        45: "Find the missing verb in the following noun-verb pair:",
        46: "Find the missing noun in the following noun-verb pair:",
        47: "Find the missing verb in the following noun-verb pair:",
        48: "Find the missing noun in the following noun-verb pair:",
        49: "Find the missing verb in the following noun-verb pair:",
        50: "Find the missing noun in the following noun-verb pair:",
        51: "Find the missing verb in the following noun-verb pair:",
        52: "Find the missing noun in the following noun-verb pair:",
        53: "Find the missing verb in the following noun-verb pair:",
        54: "Find the missing noun in the following noun-verb pair:",
        55: "Find the missing verb in the following noun-verb pair:",
        56: "Find the missing noun in the following noun-verb pair:",
        57: "Find the missing verb in the following noun-verb pair:",
        58: "Find the missing noun in the following noun-verb pair:",

        59: "Find the missing verb in the following noun-verb pair:",
        60: "Find the missing noun in the following noun-verb pair:",
        61: "Find the missing verb in the following noun-verb pair:",
        62: "Find the missing noun in the following noun-verb pair:",
        63: "Find the missing verb in the following noun-verb pair:",
        64: "Find the missing noun in the following noun-verb pair:",
        65: "Find the missing verb in the following noun-verb pair:",
        66: "Find the missing noun in the following noun-verb pair:",
        67: "Find the missing verb in the following noun-verb pair:",
        68: "Find the missing noun in the following noun-verb pair:",
        69: "Find the missing verb in the following noun-verb pair:",
        70: "Find the missing noun in the following noun-verb pair:",
        71: "Find the missing verb in the following noun-verb pair:",
        72: "Find the missing noun in the following noun-verb pair:",
        73: "Find the missing verb in the following noun-verb pair:",
        74: "Find the missing noun in the following noun-verb pair:",
        75: "Find the missing verb in the following noun-verb pair:",
        76: "Find the missing noun in the following noun-verb pair:",
        77: "Find the missing verb in the following noun-verb pair:",
        78: "Find the missing noun in the following noun-verb pair:",
        79: "Find the missing verb in the following noun-verb pair:",
        80: "Find the missing noun in the following noun-verb pair:",
        81: "Find the missing verb in the following noun-verb pair:",
        82: "Find the missing noun in the following noun-verb pair:",
        83: "Find the missing verb in the following noun-verb pair:",
        84: "Find the missing noun in the following noun-verb pair:",
        85: "Find the missing verb in the following noun-verb pair:",
        86: "Find the missing noun in the following noun-verb pair:",
        87: "Find the missing verb in the following noun-verb pair:",
        88: "Find the missing noun in the following noun-verb pair:",
        89: "Find the missing verb in the following noun-verb pair:",
        90: "Find the missing noun in the following noun-verb pair:",
        91: "Find the missing verb in the following noun-verb pair:",
        92: "Find the missing noun in the following noun-verb pair:",
    },

    Unit.zahlen: {
        1: "Write the following number in words:",
        2: "Write the following number in words:",
        3: "Write the following number in words:",
        4: "Write the following number in words:",
        5: "Write the following number in words:",
        6: "Write the following number in words:",
        7: "Write the following number in words:",
        8: "Write the following number in words:",
        9: "Write the following time in words:",
        10: "Write the following time in digital format:",

        11: "Write the following number in words:",
        12: "Write the following number in words:",
        13: "Translate the following ordinal number:",
        14: "Translate the following ordinal number:",
        15: "Translate the following ordinal number:",
        16: "Complete the following sentence with the ordinal number that fits:",

        17: "Translate the following sequential adverb:",
        18: "Complete the following sentence with the sequential adverb that fits:",
        19: "Translate the following adverb of frequency:",
        20: "Complete the following sentence with the adverb of frequency that fits:",

        21: "Translate the following fraction:",
        22: "Complete the following sentence with the fraction that fits:",

        23: "Write the genitive form of the following number in words:",
        24: "Complete the following sentence with the genitive form of the number that fits:",
    },

    Unit.alpha: {
        1: "Write a sentence (or a couple of sentences) that uses the following connector:",
        2: "Write a sentence (or a couple of sentences) that uses the following question word:",
        3: "Write a sentence (or a couple of sentences) that uses the following adverb:",
        4: "Write a sentence (or a couple of sentences) that uses the following adverb:",

        5: "Write a sentence (or a couple of sentences) that uses the following connector:",
        6: "Write a sentence (or a couple of sentences) that uses the following question word:",
        7: "Write a sentence (or a couple of sentences) that uses the following adverb:",
        8: "Write a sentence (or a couple of sentences) that uses the following adverb:",
        9: "Write a sentence (or a couple of sentences) that uses the following adverb:",
    },
}
