from data.data_processing.exercises import Subcategory
from data.data_processing.units import Unit

INSTRUCTION_UNIT_FR = {
    Unit.praepositionen_artikel:
        "Complétez la phrase suivante avec la préposition indiquée et l'article ou le pronom qui convient :",

    Unit.verben_artikel:
        "Complétez la phrase suivante avec l'article ou le pronom qui convient :",

    Unit.wortstellung:
        "Traduisez la phrase française suivante en tenant compte des indications éventuelles :",

    Unit.adjektive_konjunktionen:
        "Complétez la phrase suivante avec le mot qui convient :",

    Unit.partizip_II:
        "Donnez le participe passé (Partizip II) du verbe suivant :",

    Unit.perfekt:
        "Rédigez une ou deux phrases en allemand en utilisant le verbe suivant au passé composé (<i>Perfekt</i>) :",

    Unit.imperativ:
        "Conjuguez le verbe suivant à l'impératif :",

    Unit.konjunktiv_I:
        "Conjuguez au Konjunktiv I le verbe suivant :",

    Unit.partizip_I:
        "Donnez le participe présent (Partizip I) du verbe suivant :",

    Unit.genus_regeln:
        "Donnez l'article défini (der, die ou das) correspondant au nom indiqué :",

    Unit.genus:
        "Donnez l'article défini (der, die ou das) correspondant au nom indiqué :",

    Unit.plural:
        "Donnez le pluriel du nom suivant :",

    Unit.alpha:
        "Rédigez une phrase (ou deux) en utilisant la conjonction suivante :",
}

INSTRUCTION_SUBCATEGORY_FR = {
    Unit.praepositionen: {
        Subcategory.context: "Complétez la phrase ci-dessous avec la préposition qui convient :",
        Subcategory.isolation: "Traduisez la préposition ci-dessous :",
        Subcategory.synonym: "Trouvez un synonyme pour la préposition suivante :",
        Subcategory.antonym: "Trouvez un antonyme pour la préposition suivante :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en utilisant la préposition suivante dans le sens indiqué :"
    },

    Unit.praepositionen_verben: {
        Subcategory.isolation: "Donnez la préposition associée au verbe suivant :",
        Subcategory.context: "Complétez la phrase ci-dessous avec la préposition qui convient :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en utilisant la paire verbe-préposition suivante :"
    },

    Unit.praepositionen_adjektive: {
        Subcategory.isolation: "Donnez la préposition associée à l'adjectif suivant :",
        Subcategory.context: "Complétez la phrase ci-dessous avec la préposition qui convient :",
    },

    Unit.praepositionen_nomen: {
        Subcategory.isolation: "Donnez la préposition associée au nom suivant :",
        Subcategory.context: "Complétez la phrase ci-dessous avec la préposition qui convient :",
    },

    Unit.artikel: {
        Subcategory.isolation: "Écrivez l'article qui correspond au cas et au genre indiqués :",
        Subcategory.context: "Complétez la phrase suivante avec l'article qui convient :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en utilisant l'article suivant :"
    },

    Unit.konnektoren: {
        Subcategory.isolation: "Traduisez le connecteur suivant :",
        Subcategory.context: "Complétez la phrase suivante avec le connecteur qui convient :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en utilisant le connecteur suivant :",
        Subcategory.synonym: "Trouvez un synonyme pour le connecteur suivant :",
    },

    Unit.fragen: {
        Subcategory.isolation: "Traduisez le mot interrogatif suivant :",
        Subcategory.context: "Complétez la phrase suivante avec le mot interrogatif qui convient :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en utilisant le mot interrogatif suivant :",
    },

    Unit.adverbien: {
        Subcategory.isolation: "Traduisez l'adverbe suivant :",
        Subcategory.context: "Complétez la phrase suivante avec l'adverbe qui convient :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en utilisant l'adverbe suivant :",
        Subcategory.synonym: "Trouvez un synonyme pour l'adverbe suivant :",
        Subcategory.antonym: "Trouvez un antonyme pour l'adverbe suivant :",
    },

    Unit.verben: {
        Subcategory.isolation: "Traduisez le verbe suivant :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en utilisant le verbe suivant :"
    },

    Unit.adjektive: {
        Subcategory.isolation: "Traduisez l'adjectif suivant :",
        Subcategory.synonym: "Trouvez un synonyme pour l'adjectif suivant :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en utilisant l'adjectif suivant :"
    },

    Unit.praesens: {
        Subcategory.isolation: "Conjuguez le verbe suivant au présent :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en conjuguant le verbe suivant au présent de l'indicatif :"
    },

    Unit.praeteritum: {
        Subcategory.isolation: "Conjuguez le verbe suivant au prétérit (Präteritum) :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en conjuguant le verbe suivant au prétérit (<i>Präteritum</i>) :"
    },

    Unit.konjunktiv_II: {
        Subcategory.isolation: "Conjuguez au Konjunktiv II le verbe suivant :",
        Subcategory.short_writing: "Rédigez une ou deux phrases en allemand en conjuguant le verbe suivant au Konjunktiv II :",
    },
}

INSTRUCTION_CATEGORY_FR = {

}

INSTRUCTION_EXERCISE_FR = {
    Unit.praepositionen: {
        45: "Traduisez le groupe prépositionnel ci-dessous :",
        46: "Complétez la phrase ci-dessous avec le groupe prépositionnel qui convient :",
    },

    Unit.pronominaladverbien: {
        1: "Complétez la phrase suivante avec l'adverbe pronominal en <i>Da</i> qui convient :",
        2: "Complétez la phrase suivante avec l'adverbe pronominal en <i>Da</i> qui convient :",

        3: "Complétez la phrase suivante avec l'adverbe pronominal en <i>Da</i> qui convient :",
        4: "Complétez la phrase suivante avec l'adverbe pronominal en <i>Da</i> qui convient :",
        5: "Rédigez une ou deux phrases en allemand en utilisant l'adverbe pronominal suivant :",
        6: "Complétez la phrase suivante avec l'adverbe pronominal en <i>Wo</i> qui convient :",
        7: "Rédigez une ou deux phrases en allemand en utilisant l'adverbe pronominal suivant :",

        8: "Complétez la phrase suivante avec l'adverbe pronominal en <i>Wo</i> qui convient :",
        9: "Complétez la phrase suivante avec l'adverbe pronominal en <i>Wo</i> qui convient :",
    },

    Unit.konnektoren: {
        8: "Écrivez une ou deux phrases en allemand en utilisant la structure ou la conjonction suivante dans la fonction décrite :",
        32: "Écrivez une ou deux phrases en allemand en utilisant la structure ou la conjonction suivante dans la fonction décrite :",
        60: "Écrivez une ou deux phrases en allemand en utilisant la structure ou la conjonction suivante dans la fonction décrite :",
    },

    Unit.artikel: {
        38: "Traduisez l'article suivant :",
    },

    Unit.pronomen: {
        1: "Écrivez le pronom nominatif qui correspond à la personne donnée :",
        2: "Complétez la phrase suivante avec le pronom nominatif qui convient :",
        3: "Rédigez une ou deux phrases en allemand en utilisant le pronom suivant :",
        4: "Écrivez le pronom accusatif qui correspond à la personne donnée :",
        5: "Complétez la phrase suivante avec le pronom accusatif qui convient :",
        6: "Rédigez une ou deux phrases en allemand en utilisant le pronom suivant :",
        7: "Écrivez le pronom datif qui correspond à la personne donnée :",
        8: "Complétez la phrase suivante avec le pronom datif qui convient :",
        9: "Rédigez une ou deux phrases en allemand en utilisant le pronom suivant :",
        10: "Complétez la phrase suivante avec le pronom qui convient :",
        11: "Complétez la phrase suivante avec le pronom qui convient :",

        12: "Écrivez le pronom réfléchi qui correspond à la personne et au cas donnés :",
        13: "Complétez la phrase suivante avec le pronom réfléchi qui convient :",
        14: "Complétez la phrase suivante avec le pronom qui convient :",
        15: "Complétez la phrase suivante avec le pronom qui convient :",

        16: "Traduisez le pronom suivant :",
        17: "Complétez la phrase suivante avec le pronom qui convient :",
        18: "Rédigez une ou deux phrases en allemand en utilisant le pronom suivant :",
        19: "Trouvez le pronom relatif correspondant au cas et au genre indiqués :",
        20: "Complétez la phrase suivante avec le pronom relatif nominatif qui convient :",
        21: "Complétez la phrase suivante avec le pronom relatif accusatif qui convient :",
        22: "Complétez la phrase suivante avec le pronom relatif datif qui convient :",
        23: "Complétez la phrase suivante avec le pronom relatif génitif qui convient :",
        24: "Rédigez une ou deux phrases en allemand en utilisant le pronom suivant :",
        25: "Complétez la phrase suivante avec le pronom relatif qui convient :",
        26: "Complétez la phrase suivante avec le pronom relatif qui convient :",

        27: "Traduisez le pronom suivant :",
        28: "Complétez la phrase suivante avec le pronom qui convient :",
        29: "Rédigez une ou deux phrases en allemand en utilisant le pronom suivant :",
        30: "Traduisez le pronom suivant :",
        31: "Complétez la phrase suivante avec le pronom qui convient :",
        32: "Complétez la phrase suivante avec le pronom relatif qui convient :",
        33: "Complétez la phrase suivante avec le pronom relatif qui convient :",
        34: "Complétez la phrase suivante avec le pronom relatif qui convient – il peut y avoir plusieurs options :",

        35: "Traduisez le pronom suivant :",
        36: "Complétez la phrase suivante avec le pronom qui convient :",
        37: "Donnez la traduction du pronom possessif qui correspond au cas et au genre indiqués :",
        38: "Complétez la phrase suivante avec le pronom possessif qui convient :",
        39: "Donnez la traduction du pronom possessif qui correspond au cas et au genre indiqués :",
        40: "Complétez la phrase suivante avec le pronom possessif qui convient :",
        41: "Complétez la phrase suivante avec le pronom relatif qui convient :",
        42: "Complétez la phrase suivante avec le pronom qui convient :",
        43: "Traduisez le pronom suivant :",
        44: "Complétez la phrase suivante avec le pronom qui convient :",
        45: "Donnez la traduction du pronom en <i>die ...</i> :",
        46: "Complétez la phrase suivante avec le pronom en <i>die ...</i> qui convient :",
    },

    Unit.komparativ_superlativ: {
        1: "Écrivez le comparatif de l'adjectif suivant :",
        2: "Écrivez le comparatif de l'adjectif suivant :",
        3: "Écrivez le comparatif de l'adjectif suivant :",
        4: "Écrivez le superlatif de l'adjectif suivant :",
        5: "Écrivez le superlatif de l'adjectif suivant :",
        6: "Écrivez le superlatif de l'adjectif suivant :",

        7: "Écrivez le comparatif de l'adjectif suivant :",
        8: "Écrivez le comparatif de l'adjectif suivant :",
        9: "Écrivez le comparatif de l'adjectif suivant :",
        10: "Écrivez le superlatif de l'adjectif suivant :",
        11: "Écrivez le superlatif de l'adjectif suivant :",
        12: "Écrivez le superlatif de l'adjectif suivant :",
    },

    Unit.adjektivdeklinationen: {
        1: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        2: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        3: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        4: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        5: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        6: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        7: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        8: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        9: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        10: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        11: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        12: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        13: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        14: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",

        15: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        16: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        17: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        18: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        19: "Complétez le groupe nominal avec la forme comparative correcte de l'adjectif indiqué :",
        20: "Complétez la phrase avec la forme comparative correcte de l'adjectif indiqué :",
        21: "Complétez le groupe nominal avec la forme superlative correcte de l'adjectif indiqué :",
        22: "Complétez la phrase avec la forme superlative correcte de l'adjectif indiqué :",

        23: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        24: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        25: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        26: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        27: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        28: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",

        29: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        30: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
        31: "Complétez le groupe nominal avec la forme correcte de l'adjectif indiqué :",
        32: "Complétez la phrase avec la forme correcte de l'adjectif indiqué :",
    },

    Unit.trennbare_verben: {
        1: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        2: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        3: "Traduisez le verbe (in)séparable suivant :",

        4: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        5: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        6: "Traduisez le verbe (in)séparable suivant :",

        7: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        8: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        9: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        10: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        11: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        12: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        13: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        14: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        15: "Traduisez le verbe (in)séparable suivant :",
        16: "Traduisez le verbe (in)séparable suivant :",
        17: "Traduisez le verbe (in)séparable suivant :",
        18: "Traduisez le verbe (in)séparable suivant :",

        19: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        20: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        21: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        22: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        23: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        24: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        25: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        26: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        27: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        28: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        29: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        30: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        31: "Traduisez le verbe (in)séparable suivant :",
        32: "Traduisez le verbe (in)séparable suivant :",
        33: "Traduisez le verbe (in)séparable suivant :",
        34: "Traduisez le verbe (in)séparable suivant :",
        35: "Traduisez le verbe (in)séparable suivant :",
        36: "Traduisez le verbe (in)séparable suivant :",

        37: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        38: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        39: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        40: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        41: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        42: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        43: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        44: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        45: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        46: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        47: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        48: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        49: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        50: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        51: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        52: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        53: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        54: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        55: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        56: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        57: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        58: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        59: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        60: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        61: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        62: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        63: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        64: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        65: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        66: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        67: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        68: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        69: "Traduisez le verbe (in)séparable suivant à partir de la racine indiquée :",
        70: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        71: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        72: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        73: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        74: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        75: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        76: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        77: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        78: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        79: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        80: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        81: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        82: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        83: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        84: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        85: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        86: "Traduisez le verbe (in)séparable suivant à partir du préfixe indiqué :",
        87: "Traduisez le verbe (in)séparable suivant :",
        88: "Traduisez le verbe (in)séparable suivant :",
        89: "Traduisez le verbe (in)séparable suivant :",
        90: "Traduisez le verbe (in)séparable suivant :",
        91: "Traduisez le verbe (in)séparable suivant :",
        92: "Traduisez le verbe (in)séparable suivant :",
        93: "Traduisez le verbe (in)séparable suivant :",
        94: "Traduisez le verbe (in)séparable suivant :",
        95: "Traduisez le verbe (in)séparable suivant :",
        96: "Traduisez le verbe (in)séparable suivant :",
        97: "Traduisez le verbe (in)séparable suivant :",
        98: "Traduisez le verbe (in)séparable suivant :",
        99: "Traduisez le verbe (in)séparable suivant :",
        100: "Traduisez le verbe (in)séparable suivant :",
        101: "Traduisez le verbe (in)séparable suivant :",
        102: "Traduisez le verbe (in)séparable suivant :",
        103: "Traduisez le verbe (in)séparable suivant :",
    },

    Unit.nomen_verben_verbindungen: {
        1: "Trouvez le nom commun manquant dans la combinaison nom-verbe suivante :",
        2: "Trouvez le verbe manquant dans la combinaison nom-verbe suivante :",
        3: "Trouvez le nom commun manquant dans la phrase suivante :",
        4: "Trouvez le verbe manquant dans la phrase suivante :",
        5: "Rédigez une ou deux phrases en allemand en utilisant la combinaison nom-verbe suivante :",

        6: "Trouvez le nom commun manquant dans la combinaison nom-verbe suivante :",
        7: "Trouvez le verbe manquant dans la combinaison nom-verbe suivante :",
        8: "Trouvez le nom commun manquant dans la phrase suivante :",
        9: "Trouvez le verbe manquant dans la phrase suivante :",
        10: "Rédigez une ou deux phrases en allemand en utilisant la combinaison nom-verbe suivante :",
        11: "Trouvez le nom commun manquant dans la combinaison nom-verbe suivante :",
        12: "Trouvez le verbe manquant dans la combinaison nom-verbe suivante :",
        13: "Trouvez le nom commun manquant dans la phrase suivante :",
        14: "Trouvez le verbe manquant dans la phrase suivante :",
        15: "Rédigez une ou deux phrases en allemand en utilisant la combinaison nom-verbe suivante :",
        16: "Trouvez le nom commun manquant dans la combinaison nom-verbe suivante :",
        17: "Trouvez le verbe manquant dans la combinaison nom-verbe suivante :",
        18: "Trouvez le nom commun manquant dans la phrase suivante :",
        19: "Trouvez le verbe manquant dans la phrase suivante :",
        20: "Rédigez une ou deux phrases en allemand en utilisant la combinaison nom-verbe suivante :",

        21: "Trouvez le nom commun manquant dans la combinaison nom-verbe suivante :",
        22: "Trouvez le verbe manquant dans la combinaison nom-verbe suivante :",
        23: "Trouvez le nom commun manquant dans la phrase suivante :",
        24: "Trouvez le verbe manquant dans la phrase suivante :",
        25: "Rédigez une ou deux phrases en allemand en utilisant la combinaison nom-verbe suivante :",
        26: "Trouvez le nom commun manquant dans la combinaison nom-verbe suivante :",
        27: "Trouvez le verbe manquant dans la combinaison nom-verbe suivante :",
        28: "Trouvez le nom commun manquant dans la phrase suivante :",
        29: "Trouvez le verbe manquant dans la phrase suivante :",
        30: "Rédigez une ou deux phrases en allemand en utilisant la combinaison nom-verbe suivante :",
        31: "Trouvez le nom commun manquant dans la combinaison nom-verbe suivante :",
        32: "Trouvez le verbe manquant dans la combinaison nom-verbe suivante :",
        33: "Trouvez le nom commun manquant dans la phrase suivante :",
        34: "Trouvez le verbe manquant dans la phrase suivante :",
        35: "Rédigez une ou deux phrases en allemand en utilisant la combinaison nom-verbe suivante :",
        36: "Trouvez le nom commun manquant dans la combinaison nom-verbe suivante :",
        37: "Trouvez le verbe manquant dans la combinaison nom-verbe suivante :",
        38: "Trouvez le nom commun manquant dans la phrase suivante :",
        39: "Trouvez le verbe manquant dans la phrase suivante :",
        40: "Rédigez une ou deux phrases en allemand en utilisant la combinaison nom-verbe suivante :",
    },

    Unit.konjunktiv_II: {
        7: "Rédigez une ou deux phrases en allemand en conjuguant le verbe suivant au Konjunktiv II passé :",
        8: "Rédigez une ou deux phrases en allemand en conjuguant le verbe suivant au Konjunktiv II passé :",
        9: "Rédigez une ou deux phrases en allemand en conjuguant le verbe suivant au Konjunktiv II passé :",
    },

    Unit.adjektive_verben_wortstaemme: {
        1: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        2: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",
        3: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        4: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",

        5: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        6: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",
        7: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        8: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",
        9: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        10: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",

        11: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        12: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",
        13: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        14: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",
        15: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        16: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",
        17: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        18: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",
        19: "Trouvez l'adjectif manquant dans la paire adjectif-verbe suivante :",
        20: "Trouvez le verbe manquant dans la paire adjectif-verbe suivante :",
    },

    Unit.adjektive_nomen_wortstaemme: {
        1: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        2: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",
        3: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        4: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",

        5: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        6: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",
        7: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        8: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",

        9: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        10: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",
        11: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        12: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",
        13: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        14: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",
        15: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        16: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",
        17: "Trouvez l'adjectif manquant dans la paire adjectif-nom suivante :",
        18: "Trouvez le nom commun manquant dans la paire adjectif-nom suivante :",
    },

    Unit.nomen_verben_wortstaemme: {
        1: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        2: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",

        3: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        4: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        5: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        6: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        7: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        8: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",

        9: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        10: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        11: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        12: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        13: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        14: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        15: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        16: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        17: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        18: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        19: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        20: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        21: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        22: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        23: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        24: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        25: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        26: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        27: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        28: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",

        29: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        30: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        31: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        32: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        33: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        34: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        35: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        36: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        37: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        38: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        39: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        40: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        41: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        42: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        43: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        44: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        45: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        46: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        47: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        48: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        49: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        50: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        51: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        52: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        53: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        54: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        55: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        56: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        57: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        58: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",

        59: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        60: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        61: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        62: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        63: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        64: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        65: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        66: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        67: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        68: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        69: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        70: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        71: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        72: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        73: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        74: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        75: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        76: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        77: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        78: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        79: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        80: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        81: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        82: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        83: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        84: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        85: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        86: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        87: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        88: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        89: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        90: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
        91: "Trouvez le verbe manquant dans la paire nom-verbe suivante :",
        92: "Trouvez le nom commun manquant dans la paire nom-verbe suivante :",
    },

    Unit.zahlen: {
        1: "Écrivez le nombre suivant en toutes lettres :",
        2: "Écrivez le nombre suivant en toutes lettres :",
        3: "Écrivez le nombre suivant en toutes lettres :",
        4: "Écrivez le nombre suivant en toutes lettres :",
        5: "Écrivez le nombre suivant en toutes lettres :",
        6: "Écrivez le nombre suivant en toutes lettres :",
        7: "Écrivez le nombre suivant en toutes lettres :",
        8: "Écrivez le nombre suivant en toutes lettres :",
        9: "Écrivez la forme écrite de l'heure suivante :",
        10: "Écrivez l'heure suivante sous forme numérique :",

        11: "Écrivez le nombre suivant en toutes lettres :",
        12: "Écrivez le nombre suivant en toutes lettres :",
        13: "Traduisez le nombre ordinal suivant :",
        14: "Traduisez le nombre ordinal suivant :",
        15: "Traduisez le nombre ordinal suivant :",
        16: "Complétez la phrase suivante avec le nombre ordinal qui convient :",

        17: "Traduisez l'adverbe de séquence suivant :",
        18: "Complétez la phrase suivante avec l'adverbe de séquence qui convient :",
        19: "Traduisez l'adverbe de fréquence suivant :",
        20: "Complétez la phrase suivante avec l'adverbe de fréquence qui convient :",

        21: "Traduisez la fraction suivante :",
        22: "Complétez la phrase suivante avec la fraction qui convient :",

        23: "Donnez la forme génitive du nombre suivant :",
        24: "Complétez la phrase suivante avec la forme génitive du nombre qui convient :",
    },

}

'''
artikel: {
    1: "Écrivez l'article défini qui correspond au cas et au genre indiqués :",
    2: "Complétez la phrase suivante avec l'article défini Nominatif qui convient :",
    3: "Complétez la phrase suivante avec l'article défini Accusatif qui convient :",
    4: "Complétez la phrase suivante avec l'article défini Datif qui convient :",
    5: "Complétez la phrase suivante avec l'article défini Féminin qui convient :",
    6: "Complétez la phrase suivante avec l'article défini Masculin qui convient :",
    7: "Complétez la phrase suivante avec l'article défini Neutre qui convient :",
    8: "Complétez la phrase suivante avec l'article défini Pluriel qui convient :",
    9: "Complétez la phrase suivante avec l'article défini qui convient :",
    10: "Complétez la phrase suivante avec l'article défini qui convient :",
    11: "Complétez la phrase suivante avec l'article défini qui convient :",
    12: "Écrivez l'article indéfini qui correspond au cas et au genre indiqués :",
    13: "Complétez la phrase suivante avec l'article indéfini Nominatif qui convient :",
    14: "Complétez la phrase suivante avec l'article indéfini Accusatif qui convient :",
    15: "Complétez la phrase suivante avec l'article indéfini Datif qui convient :",
    16: "Complétez la phrase suivante avec l'article indéfini Féminin qui convient :",
    17: "Complétez la phrase suivante avec l'article indéfini Masculin qui convient :",
    18: "Complétez la phrase suivante avec l'article indéfini Neutre qui convient :",
    19: "Complétez la phrase suivante avec l'article indéfini qui convient :",
    20: "Complétez la phrase suivante avec l'article indéfini qui convient :",
    21: "Donnez la forme de <i>kein</i> correspondant au cas et au genre indiqués :",
    22: "Complétez la phrase suivante avec la forme de <i>kein</i> qui convient :",
    23: "Écrivez l'article possessif qui correspond au cas et au genre indiqués :",
    24: "Complétez la phrase suivante avec l'article possessif qui convient."
        "<br><br>Tous les articles possessifs sont basés sur des pronoms singuliers (<i>Ich</i>, <i>Du</i>, <i>Er</i>, <i>Sie</i>, <i>Es</i>).",
    25: "Écrivez l'article possessif qui correspond au cas et au genre indiqués.",
    26: "Complétez la phrase suivante avec l'article possessif qui convient."
        "<br><br>Tous les articles possessifs sont basés sur des pronoms pluriels (<i>Wir</i>, <i>Ihr</i>, <i>Sie</i>) ou formels.",

    27: "Donnez l'article démonstratif qui correspond au cas et au genre indiqués :",
    28: "Complétez la phrase suivante avec l'article démonstratif qui convient :",
    29: "Donnez la forme de <i>jeder</i> correspondant au cas et au genre indiqués :",
    30: "Complétez la phrase suivante avec la forme de <i>jeder</i> qui convient :",
    31: "Traduisez l'article suivant :",
    32: "Complétez la phrase suivante avec l'article qui convient :",

    33: "Donnez l'article qui correspond au cas et au genre indiqués :",
    34: "Complétez la phrase suivante avec l'article génitif qui convient :",
    35: "Donnez l'article qui correspond au cas et au genre indiqués :",
    36: "Complétez la phrase suivante avec l'article génitif qui convient :",
    37: "Écrivez l'article possessif qui correspond au cas et au genre indiqués :",
    38: "Complétez la phrase suivante avec l'article possessif qui convient :",

    39: "Traduisez l'article suivant en fonction du cas et du genre indiqués :",
    40: "Complétez la phrase suivante avec l'article qui convient :",

    41: "Traduisez l'article suivant en fonction du cas et du genre indiqués :",
    42: "Complétez la phrase suivante avec l'article qui convient :",
    43: "Complétez la phrase suivante avec l'article qui convient :",
    44: "Complétez la phrase suivante avec l'article qui convient :",

    45: "Traduisez l'article suivant en fonction du cas et du genre indiqués :",
    46: "Complétez la phrase suivante avec l'article qui convient :",
    47: "Traduisez l'article suivant en fonction du cas et du genre indiqués :",
    48: "Complétez la phrase suivante avec l'article qui convient :",
    49: "Traduisez l'article suivant en fonction du cas et du genre indiqués :",
    50: "Complétez la phrase suivante avec l'article qui convient :",
},
'''