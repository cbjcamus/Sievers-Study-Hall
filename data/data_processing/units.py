try:
    from enum import StrEnum
except ImportError:
    from enum import Enum

    class StrEnum(str, Enum):
        def __str__(self) -> str:
            return str(self.value)

        def __format__(self, format_spec: str) -> str:
            return format(str(self.value), format_spec)


class Unit(StrEnum):
    praepositionen = 'praepositionen'
    praepositionen_verben = 'praepositionen_verben'
    praepositionen_adjektive = 'praepositionen_adjektive'
    praepositionen_nomen = 'praepositionen_nomen'
    pronominaladverbien = 'pronominaladverbien'
    artikel = 'artikel'
    pronomen = 'pronomen'
    praepositionen_artikel = 'praepositionen_artikel'
    verben_artikel = 'verben_artikel'
    konnektoren = 'konnektoren'
    fragen = 'fragen'
    adverbien = 'adverbien'
    wortstellung = 'wortstellung'
    genus_regeln = 'genus_regeln'
    genus = 'genus'
    plural = 'plural'
    adjektive = 'adjektive'
    komparativ_superlativ = 'komparativ_superlativ'
    adjektivdeklinationen = 'adjektivdeklinationen'
    adjektive_konjunktionen = 'adjektive_konjunktionen'
    verben = 'verben'
    trennbare_verben = 'trennbare_verben'
    nomen_verben_verbindungen = 'nomen_verben_verbindungen'
    praesens = 'praesens'
    partizip_II = 'partizip_II'
    praeteritum = 'praeteritum'
    perfekt = 'perfekt'
    imperativ = 'imperativ'
    konjunktiv_II = 'konjunktiv_II'
    konjunktiv_I = 'konjunktiv_I'
    partizip_I = 'partizip_I'
    nomen_verben_wortstaemme = 'nomen_verben_wortstaemme'
    adjektive_verben_wortstaemme = 'adjektive_verben_wortstaemme'
    adjektive_nomen_wortstaemme = 'adjektive_nomen_wortstaemme'
    zahlen = 'zahlen'
    nomen = 'nomen'
    alpha = 'alpha'

units = [u for u in Unit if u != Unit.nomen]
real_units = [u for u in Unit if u not in {Unit.alpha, Unit.nomen}]


