from data.data_processing.units import Unit

INTRODUCTION_FR = {
    Unit.praepositionen:
        "Prépositions allemandes dans divers contextes. Vous trouverez un guide et un curriculum sur les prépositions allemandes"
        " <a href=\"https://sieversstudyhall.substack.com/p/guide-des-prepositions-allemandes\" target=\"_blank\">ici</a>."
    ,
    Unit.praepositionen_verben:
        "Paires verbe–préposition, en isolation et en contexte."
        "<br><br>Les adverbes pronominaux en <i>Da</i> et <i>Wo</i> se trouvent "
        "<a href=\"/pronominaladverbien\" target=\"_blank\">ici</a>."
    ,
    Unit.praepositionen_adjektive:
        "Paires adjectif–préposition, en isolation et en contexte."
    ,
    Unit.praepositionen_nomen:
        "Paires nom–préposition, en isolation et en contexte."
    ,
    Unit.pronominaladverbien:
        "Adverbes pronominaux en <i>da-</i> et en <i>wo-</i>."
    ,

    Unit.artikel:
        "Articles allemands à tous les cas grammaticaux."
        "<br><br>Inclut : articles définis, indéfinis, négatifs, possessifs, démonstratifs et bien plus encore."
        "<br><br>Les cas grammaticaux régis par les prépositions et les verbes peuvent être pratiqués dans les modules "
        "<a href=\"/praepositionen_artikel\" target=\"_blank\">Präpositionen – Artikel</a> et "
        "<a href=\"/verben_artikel\" target=\"_blank\">Verben – Artikel</a>."
    ,
    Unit.pronomen:
        "Pronoms dans tous les cas grammaticaux."
        "<br><br>En fait non, pas de pronoms génitifs. Il y a des pronoms au génitif en latin,"
        " pourquoi pas en allemand ?"
        "<br><br>Inclut les pronoms réfléchis, relatifs, résolus, réceptifs, récents, récurrents et réconfortants."
    ,
    Unit.praepositionen_artikel:
        "Questions venant des autres exercices sur les prépositions pour s'exercer sur les cas grammaticaux régis"
        " par les prépositions allemandes."
        "<br><br>Rappel: "
        "<br>&bull; Prépositions suivies de l'accusatif : bis, durch, für, gegen, ohne, um"
        "<br>&bull; Prépositions suivies du datif : aus, bei, mit, nach, seit, von, zu"
        "<br>&bull; Prépositions suivies de l'accusatif ou du datif : an, auf, hinter, in, neben, unter, über, vor, zwischen"
        "<br>&bull; Prépositions suivies du génitif : anstatt, außerhalb, innerhalb, laut, trotz, während, wegen"
    ,
    Unit.verben_artikel:
        "Cas grammaticaux régis par les verbes."
    ,

    Unit.konnektoren:
        "Les connecteurs incluent les conjonctions de coordination, les conjonctions de subordination,"
        " les conjonctions corrélatives et les adverbes qui relient des phrases entre elles."
        "<br><br>Les pronoms relatifs sont pratiqués dans "
        "<a href=\"/pronomen\" target=\"_blank\">Pronomen</a>."
        "<br><br>⚠️ Les définitions suivantes sont utilisées :"
        "<br> &nbsp; &bull; Conjonction de coordination :"
        "<br> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; Conjonction de coordination - Sujet - Verbe - COD"
        "<br> &nbsp; &bull; Conjonction de subordination :"
        "<br> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; Conjonction de subordination - Sujet - COD - Verbe"
        "<br> &nbsp; &bull; Adverbe :"
        "<br> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; Adverbe - Verbe - Sujet - COD"
        "<br> &nbsp; &bull; Conjonctions corrélatives :"
        "<br> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; Ensemble de deux termes ou plus comme <i>entweder ... oder</i> ou <i>sowohl ... als auch</i>"
        "<br> &nbsp; &bull; Construction infinitive :"
        "<br> &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; Constructions infinitives introduites par des expressions telles que <i>um ... zu</i> ou <i>anstatt ... zu</i>"
    ,
    Unit.fragen:
        "Mots interrogatifs tels que <i>Wer</i>, <i>Wann</i>, <i>Wo</i>, <i>Wie</i>, <i>Warum</i>, <i>Was</i>."
        "<br><br>Les adverbes pronominaux tels que worauf, womit et worüber sont abordés dans le module "
        "<a href=\"/pronominaladverbien\" target=\"_blank\">Pronominaladverbien</a>."
    ,
    Unit.adverbien:
        "Adverbes temporels, locaux, et modaux à tous les niveaux. "
        "<br><br>Comprend des adverbes qui n'apparaissent pas dans les modules "
        "<a href=\"/konnektoren\" target=\"_blank\">Konnektoren</a> et "
        "<a href=\"/fragen\" target=\"_blank\">Fragen</a>."
    ,
    Unit.wortstellung:
        "Ordre des mots dans les phrases allemandes."
    ,

    Unit.verben:
        "Exercices de traduction du français vers l'allemand, accompagnés d'exercices de rédaction."
    ,
    Unit.trennbare_verben:
        "Verbes séparables et inséparables à traduire avec la racine ou le préfixe comme aide."
        "<br><br>La caractéristique la plus exotique de la langue allemande. La Piña Colada du Rhin. La Caipirinha de l'Elbe."
    ,
    Unit.nomen_verben_verbindungen:
        "Combinaisons nom-verbe et autres expressions."
    ,

    Unit.genus_regeln:
        "Pratiquez le genre des noms communs à l'aide de règles empiriques."
        "<br><br>Un guide énumérant ces heuristiques est disponible "
        "<a href=\"https://sieversstudyhall.substack.com/p/genders-of-german-noun-from-a1-to\" target=\"_blank\">ici</a>"
        " (en anglais)."
        "<br><br>Une fois ces exercices terminés, vous pouvez continuer à vous entraîner avec d'autres noms "
        "<a href=\"/genus\" target=\"_blank\">ici</a>."
    ,
    Unit.genus:
        "Doux désirs dérivent, dansant dès l’aube claire,"
        "<br>Des doutes disparaissent, le destin se déclare,"
        "<br>Des voix décidées dessinent leurs pas,"
        "<br>Der, Die, Das."
        "<br><br>Je recommande de s'exercer avec le module"
        " <a href=\"/genus_regeln\" target=\"_blank\">Genus – Regeln</a> avant de s'attaquer à ces exercices."
    ,
    Unit.plural:
        "Forme plurielle des noms communs allemands les plus utilisés."
    ,

    Unit.adjektive:
        "Traductions d'adjectifs en isolation."
    ,
    Unit.komparativ_superlativ:
        "Comparatifs et superlatifs d'adjectifs."
    ,
    Unit.adjektivdeklinationen:
        "Déclensions d'adjectifs dans tous les cas grammaticaux, avec tous les genres et types d'articles."
    ,
    Unit.adjektive_konjunktionen:
        "Conjonctions et constructions pour adjectifs tels que <i>wie</i>, <i>als</i> et <i>so</i>."
    ,

    Unit.praesens:
        "Conjugaison des verbes allemands au présent de l'indicatif à toutes les personnes grammaticales."
    ,
    Unit.partizip_II:
        "Participe passé utilisé pour le Perfekt, le Plusquamperfekt, le Futur II et la voix passive."
    ,
    Unit.praeteritum:
        "Prétérit.<br><br>La conjugaison est demandée à toutes les personnes grammaticales pour les verbes les plus importants."
        " Pour les autres verbes, seule la troisième personne du singulier est demandée."
    ,
    Unit.perfekt:
        "Rédaction de phrases en allemand au passé composé."
    ,
    Unit.imperativ:
        "Impératif pour les trois formes du, ihr et Sie."
        "<br><br>Si vous devez criez sur les cyclistes, sur l'imprimante qui ne fonctionne pas et sur le meuble contre"
        " lequel vous venez de vous cogner l'orteil, faites-le correctement."
    ,
    Unit.konjunktiv_II:
        "Le Konjunktiv II est utilisé notamment pour exprimer des situations hypothétiques, des souhaits,"
        " des suggestions et des demandes polies."
        "<br><br>Le mode préféré de la politesse."
    ,
    Unit.konjunktiv_I:
        "Le Konjunktiv I est utilisé pour exprimer un discours indirect ou rapporté."
        "<br><br>Le mode préféré des journalistes."
    ,
    Unit.partizip_I:
        "Le participe présent est utilisé pour exprimer des actions en cours."
        "<br><br>Mais pourquoi utiliser le participe présent alors que vous pourriez utiliser une proposition relative ?"
        "<br><br>Et lorsqu'il est employé devant un nom, il faut le décliner comme un adjectif. Quelle galère."
    ,

    Unit.nomen_verben_wortstaemme:
        "Paires nom-verbe avec la même racine étymologique."
    ,
    Unit.adjektive_verben_wortstaemme:
        "Paires adjectif-verbe avec la même racine étymologique."
    ,
    Unit.adjektive_nomen_wortstaemme:
        "Paires adjectif-nom avec la même racine étymologique."
    ,

    Unit.zahlen:
        "Les nombres sous toutes leurs formes, y compris les nombres cardinaux, ordinaux, séquentiels, adverbiaux,"
        " fractionnaires et multiplicatifs."
    ,
    Unit.alpha:
        "Environnement de test."
    ,

}
