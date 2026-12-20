from data.content.application.icons import STAR_GOLD
from data.data_processing.units import Unit

STARS = {
    Unit.praepositionen: f"{STAR_GOLD}",
    Unit.praepositionen_verben: f"{STAR_GOLD}",
    Unit.praepositionen_adjektive: "",
    Unit.praepositionen_nomen: "",
    Unit.pronominaladverbien: "",

    Unit.artikel: f"{STAR_GOLD}",
    Unit.pronomen: "",
    Unit.praepositionen_artikel: "",
    Unit.verben_artikel: "",

    Unit.konnektoren: f"{STAR_GOLD}",
    Unit.fragen: "",
    Unit.adverbien: f"{STAR_GOLD}",
    Unit.wortstellung: f"{STAR_GOLD}",

    Unit.genus_regeln: f"{STAR_GOLD}",
    Unit.genus: f"{STAR_GOLD}",
    Unit.plural: "",

    Unit.verben: f"{STAR_GOLD}",
    Unit.trennbare_verben: f"{STAR_GOLD}",
    Unit.nomen_verben_verbindungen: "",

    Unit.adjektive: "",
    Unit.komparativ_superlativ: "",
    Unit.adjektivdeklinationen: "",

    Unit.praesens: "",
    Unit.imperativ: "",
    Unit.partizip_II: f"{STAR_GOLD}",
    Unit.praeteritum: f"{STAR_GOLD}",
    Unit.perfekt: "",
    Unit.konjunktiv_II: "",
    Unit.konjunktiv_I: "",
    Unit.partizip_I: "",

    Unit.nomen_verben_wortstaemme: "",
    Unit.adjektive_verben_wortstaemme: "",
    Unit.adjektive_nomen_wortstaemme: "",

    Unit.zahlen: "",
    Unit.alpha: "",
}
