import os

import pandas as pd

from data.data_processing.units import Unit

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


DATA_PATH = {
    Unit.praepositionen: os.path.join(BASE_DIR, "datasets/praepositionen", "praepositionen.csv"),
    Unit.praepositionen_verben: os.path.join(BASE_DIR, "datasets/praepositionen", "praepositionen_verben.csv"),
    Unit.praepositionen_adjektive: os.path.join(BASE_DIR, "datasets/praepositionen", "praepositionen_adjektive.csv"),
    Unit.praepositionen_nomen: os.path.join(BASE_DIR, "datasets/praepositionen", "praepositionen_nomen.csv"),
    Unit.pronominaladverbien: os.path.join(BASE_DIR, "datasets/praepositionen", "pronominaladverbien.csv"),

    Unit.artikel: os.path.join(BASE_DIR, "datasets/artikel_pronomen_kasus", "artikel.csv"),
    Unit.pronomen: os.path.join(BASE_DIR, "datasets/artikel_pronomen_kasus", "pronomen.csv"),
    Unit.praepositionen_artikel: os.path.join(BASE_DIR, "datasets/artikel_pronomen_kasus", "praepositionen_artikel.csv"),
    Unit.verben_artikel: os.path.join(BASE_DIR, "datasets/artikel_pronomen_kasus", "verben_artikel.csv"),

    Unit.konnektoren: os.path.join(BASE_DIR, "datasets/satzbildung", "konnektoren.csv"),
    Unit.fragen: os.path.join(BASE_DIR, "datasets/satzbildung", "fragen.csv"),
    Unit.adverbien: os.path.join(BASE_DIR, "datasets/satzbildung", "adverbien.csv"),
    Unit.wortstellung: os.path.join(BASE_DIR, "datasets/satzbildung", "wortstellung.csv"),

    Unit.genus_regeln: os.path.join(BASE_DIR, "datasets/genus", "genus_regeln.csv"),
    Unit.genus: os.path.join(BASE_DIR, "datasets/genus", "genus.csv"),
    Unit.plural: os.path.join(BASE_DIR, "datasets/genus", "plural.csv"),
    Unit.nomen: os.path.join(BASE_DIR, "datasets/genus", "nomen.csv"),

    Unit.verben: os.path.join(BASE_DIR, "datasets/verben", "verben.csv"),
    Unit.trennbare_verben: os.path.join(BASE_DIR, "datasets/verben", "trennbare_verben.csv"),
    Unit.nomen_verben_verbindungen: os.path.join(BASE_DIR, "datasets/verben", "nomen_verben_verbindungen.csv"),

    Unit.adjektive: os.path.join(BASE_DIR, "datasets/adjektive", "adjektive.csv"),
    Unit.komparativ_superlativ: os.path.join(BASE_DIR, "datasets/adjektive", "komparativ_superlativ.csv"),
    Unit.adjektivdeklinationen: os.path.join(BASE_DIR, "datasets/adjektive", "adjektivdeklinationen.csv"),

    Unit.praesens: os.path.join(BASE_DIR, "datasets/konjugation", "praesens.csv"),
    Unit.imperativ: os.path.join(BASE_DIR, "datasets/konjugation", "imperativ.csv"),
    Unit.partizip_II: os.path.join(BASE_DIR, "datasets/konjugation", "partizip_II.csv"),
    Unit.praeteritum: os.path.join(BASE_DIR, "datasets/konjugation", "praeteritum.csv"),
    Unit.perfekt: os.path.join(BASE_DIR, "datasets/konjugation", "perfekt.csv"),
    Unit.konjunktiv_II: os.path.join(BASE_DIR, "datasets/konjugation", "konjunktiv_II.csv"),
    Unit.konjunktiv_I: os.path.join(BASE_DIR, "datasets/konjugation", "konjunktiv_I.csv"),
    Unit.partizip_I: os.path.join(BASE_DIR, "datasets/konjugation", "partizip_I.csv"),

    Unit.nomen_verben_wortstaemme: os.path.join(BASE_DIR, "datasets/wortstaemme", "nomen_verben_wortstaemme.csv"),
    Unit.adjektive_verben_wortstaemme: os.path.join(BASE_DIR, "datasets/wortstaemme", "adjektive_verben_wortstaemme.csv"),
    Unit.adjektive_nomen_wortstaemme: os.path.join(BASE_DIR, "datasets/wortstaemme", "adjektive_nomen_wortstaemme.csv"),

    Unit.zahlen: os.path.join(BASE_DIR, "datasets/sonstige", "zahlen.csv"),
    Unit.alpha: os.path.join(BASE_DIR, "datasets/sonstige", "alpha.csv"),
}

def _assign_question_nr(df: pd.DataFrame):
    """Assign 1-based question numbers independently per exercise (falling back to 1..N when no exercise column exists)."""
    if "exercise" in df.columns:
        return df.groupby("exercise", sort=False).cumcount() + 1
    return range(1, len(df) + 1)


df_units = {
    unit: pd.read_csv(DATA_PATH[unit], keep_default_na=False).assign(
        Nr=_assign_question_nr
    )
    for unit in Unit
}