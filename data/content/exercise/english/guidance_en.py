from data.content.application.icons import ICON_BULB, ICON_CHECK, ICON_CROSS, ICON_WARN
from data.data_processing.exercises import Subcategory
from data.data_processing.units import Unit

GUIDANCE_UNIT_EN = {
    Unit.praepositionen_artikel:
        "For each question, an incomplete German sentence, its English translation, "
        "a preposition and an article or a pronoun will be provided."
        "<br><br>Complete the German sentence with the preposition and the article or pronoun that fits."

        f"<br><br>➡️ If you need help with the gender of the noun, click on the {ICON_BULB} button."

        "<h2>Example</h2>"
        "Ein Zettel klebt _____ Schrank. \u25CF an \u25CF der/die/das"
        "<br><br><i>A note is stuck to the closet.</i>"
        f"<br><br> &nbsp; {ICON_CHECK} am"
        f"<br><br> &nbsp; {ICON_CHECK} an dem"
        f"<br><br> &nbsp; {ICON_CROSS} dem"
        f"<br><br> &nbsp; {ICON_CROSS} an"
    ,

    Unit.verben_artikel:
        "For each question, an incomplete German sentence, its English translation, "
        "and an article or a pronoun will be provided."
        "<br><br>Complete the German sentence with the article or pronoun that fits."

        f"<br><br>➡️ If you need help with the gender of the noun, click on the {ICON_BULB} button."

        "<h2>Examples</h2>"
        "Ich danke _____ für deine Hilfe. \u25CF du"
        "<br><br><i>I thank you for your help.</i>"
        f"<br><br> &nbsp; {ICON_CHECK} dir"
        f"<br><br> &nbsp; {ICON_CROSS} du"
        f"<br><br> &nbsp; {ICON_CROSS} dich"

        "<br><br>Ich trinke _____ Kaffee. \u25CF ein"
        "<br><br><i>I drink a coffee.</i>"
        f"<br><br> &nbsp; {ICON_CHECK} einen"
        f"<br><br> &nbsp; {ICON_CROSS} ein"
        f"<br><br> &nbsp; {ICON_CROSS} eine"
        f"<br><br> &nbsp; {ICON_CROSS} den"
    ,

    Unit.wortstellung:
        "For each question, an English sentence and a series of German words will be provided."
        "<br><br>Construct a grammatically correct German sentence that translates the English sentence"
        " and follows any additional instructions."

        f"<br><br> {ICON_WARN} Every word has to be used."
        f"<br><br> {ICON_WARN} There may be more than one correct answer."
        f"<br><br> {ICON_WARN} The first word or group of the German sentence may be indicated."
        f"<br><br> {ICON_WARN} In declarative main clauses, if no first-position instruction is given,"
        f" begin with the subject."

        f"<br><br>➡️ You can find a guide to German Word Order "
        f"<a href=\"https://sieversstudyhall.substack.com/p/guide-to-german-word-order-draft\" target=\"_blank\">here</a>."

        "<h2>Examples</h2>"
        "<i>I take my gloves</i>"
        "<br><br>nehme Handschuhe ich meine"
        f"<br><br> &nbsp; {ICON_CHECK} ich nehme meine Handschuhe"

        "<br><br><br><i>In the evening I watch a film.</i>"
        "<br><br>In first position: temporal phrase"
        "<br><br>sehe am Film ich Abend einen"
        f"<br><br> &nbsp; {ICON_CHECK} Am Abend sehe ich einen Film."
        f"<br><br> &nbsp; {ICON_CROSS} Ich sehe am Abend einen Film. (doesn't follow the first-position instruction)"

        "<br><br><br><i>He must work today.</i>"
        "<br><br>arbeiten er heute muss"
        f"<br><br> &nbsp; {ICON_CHECK} Er muss heute arbeiten."
        f"<br><br> &nbsp; {ICON_CROSS} Heute muss er arbeiten. (if no first-position instruction is given, "
        f"the first word must be the subject)"
    ,

    Unit.genus_regeln:
        "For each question, a German noun and its English translation will be provided."
        "<br><br>Find the definite article (<i>Der</i>, <i>Die</i> or <i>Das</i>) that fits the noun."

        "<br><br>➡️ A guide explaining the gender of nouns is available "
        "<a href=\"https://sieversstudyhall.substack.com/p/genders-of-german-noun-from-a1-to\" target=\"_blank\">here</a>."

        f"<br><br> {ICON_WARN} There is only one correct answer per question."

        "<h2>Example</h2>"
        "_____ Abend"
        "<br><br><i>The evening</i>"
        f"<br><br> &nbsp; {ICON_CHECK} Der"
        f"<br><br> &nbsp; {ICON_CHECK} der"
        f"<br><br> &nbsp; {ICON_CROSS} Die"
    ,

    Unit.genus:
        "For each question, a German noun and its English translation will be provided."
        "<br><br>Find the definite article (<i>Der</i>, <i>Die</i> or <i>Das</i>) that fits the noun."

        "<br><br>➡️ A guide explaining the gender of nouns is available "
        "<a href=\"https://sieversstudyhall.substack.com/p/genders-of-german-noun-from-a1-to\" target=\"_blank\">here</a>."

        f"<br><br> {ICON_WARN} There is only one correct answer per question."

        "<h2>Example</h2>"
        "_____ Abend"
        "<br><br><i>The evening</i>"
        f"<br><br> &nbsp; {ICON_CHECK} Der"
        f"<br><br> &nbsp; {ICON_CHECK} der"
        f"<br><br> &nbsp; {ICON_CROSS} Die"
    ,

    Unit.plural:
        "For each question, a German noun and its English translation will be provided."
        "<br><br>Find the plural form of this noun."

        f"<br><br> {ICON_WARN} There is only one correct answer per question."

        "<h2>Example</h2>"
        "Singular: die Stunde (<i>the hour</i>)"
        "<br><br>Plural: die _____"
        f"<br><br> &nbsp; {ICON_CHECK} Stunden"
        f"<br><br> &nbsp; {ICON_CHECK} stunden"
        f"<br><br> &nbsp; {ICON_CROSS} Stunde"
    ,

    Unit.adjektive_konjunktionen:
        "For each question, a German sentence and its English translation will be provided."
        "<br><br>A word is missing from the German sentence. Find the one that fits."

        "<h2>Example</h2>"
        "Peter ist größer _____ sein Bruder."
        "<br><br><i>Peter is taller than his brother.</i>"
        f"<br><br> &nbsp; {ICON_CHECK} als"
    ,

    Unit.partizip_II:
        "For each question, a German verb will be provided."
        "<br><br>Write the past participle (Partizip II) of the given verb."

        f"<br><br> {ICON_WARN} Do not include an auxiliary verb (<i>Hilfsverb</i>), or your answer will be marked"
        f" incorrect."
        f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."

        "<h2>Examples</h2>"
        "erinnern"
        f"<br><br> &nbsp; {ICON_CHECK} erinnert"
        f"<br><br> &nbsp; {ICON_CHECK} sich erinnert"
        f"<br><br> &nbsp; {ICON_CROSS} hat erinnert"

        "<br><br>sich freuen"
        f"<br><br> &nbsp; {ICON_CHECK} sich gefreut"
        f"<br><br> &nbsp; {ICON_CROSS} gefreute"
        f"<br><br> &nbsp; {ICON_CROSS} hat sich gefreut"
    ,

    Unit.perfekt:
        "For each question, a German verb will be provided."
        "<br><br>Write a German sentence using that verb in the perfect tense."

        f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
        f"<br><br> {ICON_WARN} The German sentence must be coherent."
        f"<br><br> {ICON_WARN} The auxiliary verb and the past participle must be correct."
        f"<br><br> {ICON_WARN} Secondary errors, such as incorrect noun genders or declension errors, are acceptable as long as"
        f" the sentence is understandable and coherent."
        f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
        f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
        f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth,"
        f" precise address, or ID number."

        "<h2>Example</h2>"
        f"sehen"
        f"<br><br><i>to see, to realise</i>"
        f"<br><br> &nbsp; {ICON_CHECK} Gestern habe ich dich auf der Party nicht gesehen."
        f"<br><br> &nbsp; {ICON_CROSS} Gestern ich habe dich auf der Party nicht gesehen. (Word order incorrect)"
        f"<br><br> &nbsp; {ICON_CHECK} Gestern habe ich dir auf der Party nicht gesehen. (Case error acceptable)"
        f"<br><br> &nbsp; {ICON_CROSS} Gestern bin ich dich auf der Party nicht gesehen. (Incorrect auxiliary verb)"
        f"<br><br> &nbsp; {ICON_CROSS} Gestern habe ich dich auf der Party nicht geseht. (Incorrect past participle)"
        f"<br><br> &nbsp; {ICON_CROSS} Ich habe die Musik nicht gesehen. (Incoherent sentence)"
    ,

    Unit.imperativ:
        "For each question, a German verb and a personal pronoun will be provided."
        "<br>Conjugate the verb in the imperative for that pronoun."

        f"<br><br> {ICON_WARN} Write the personal pronoun only for the formal Sie imperative."
        f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."
        f"<br><br> {ICON_WARN} There may be more than one correct answer."
        f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

        "<h2>Examples</h2>"
        "haben \u25CF Du"
        f"<br><br> &nbsp; {ICON_CHECK} habe"
        f"<br><br> &nbsp; {ICON_CHECK} hab"
        f"<br><br> &nbsp; {ICON_CROSS} habe, hab"

        "<br><br>sich freuen \u25CF Du"
        f"<br><br> &nbsp; {ICON_CHECK} freu dich"
        f"<br><br> &nbsp; {ICON_CHECK} freue dich"
        f"<br><br> &nbsp; {ICON_CROSS} Du freu dich"

        "<br><br>sich freuen \u25CF Sie"
        f"<br><br> &nbsp; {ICON_CHECK} freuen Sie sich"
        f"<br><br> &nbsp; {ICON_CROSS} freuen Sie"
        f"<br><br> &nbsp; {ICON_CROSS} freuen sich"
    ,

    Unit.konjunktiv_I:
        "For each question, a German verb and a personal pronoun will be provided."
        "<br>Conjugate the verb in the Konjunktiv I for that pronoun."

        f"<br><br> {ICON_WARN} Do not write the personal pronoun, or your answer will be flagged as incorrect."

        "<h2>Example</h2>"
        "sein \u25CF Du"
        f"<br><br> &nbsp; {ICON_CHECK} seiest"
        f"<br><br> &nbsp; {ICON_CROSS} Du seiest"
    ,

    Unit.partizip_I:
        "For each question, a German verb will be provided."
        "<br>Write the present participle (Partizip I) of the given verb."

        f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."

        "<h2>Example</h2>"
        "sich freuen"
        f"<br><br> &nbsp; {ICON_CHECK} sich freuend"
        f"<br><br> &nbsp; {ICON_CROSS} freuend"
    ,
}

guidance_praepositionen_isolation = (
    "For each question, the English translation of a German preposition will be provided."
    "<br><br>Find the preposition that fits the English translation."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."
    
    "<h2>Example</h2>"
    "due to, because of"
    f"<br><br> &nbsp; {ICON_CHECK} wegen"
    f"<br><br> &nbsp; {ICON_CHECK} aufgrund"
    f"<br><br> &nbsp; {ICON_CROSS} wegen, aufgrund"
)

guidance_praepositionen_sentences = (
    "For each question, an incomplete German sentence and its English translation will be provided."
    "<br><br>Complete the German sentence with the preposition that fits."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} The correct answer may be no preposition. In that case, leave the input box empty."
    f"<br><br> {ICON_WARN} The correct answer may include an article. In that case, both the form of the prepositional"
    f" contraction (am, ans, vom, zur etc.) and the extended form (an dem etc.) are accepted."
    
    f"<br><br>➡️ You can find a guide to German prepositions "
    f"<a href=\"https://sieversstudyhall.substack.com/p/basic-german-prepositions-uses-up\" target=\"_blank\">here</a>."
    
    "<h2>Examples</h2>"
    "Ich habe _____ Montag Deutschunterricht."
    "<br><br><i>I have German class on Monday.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} am"
    f"<br><br> &nbsp; {ICON_CHECK} an dem"
    f"<br><br> &nbsp; {ICON_CROSS} an"

    "<br><br>Ich trinke eine Tasse _____ Kaffee."
    "<br><br><i>I drink a cup of coffee.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} "
    f"<br><br> &nbsp; {ICON_CROSS} von"
)

guidance_praepositionen_synonyms = (
    "For each question, a German preposition will be provided."
    "<br><br>Find a synonym of that preposition."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one synonym, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "wegen"
    f"<br><br> &nbsp; {ICON_CHECK} aufgrund"
    f"<br><br> &nbsp; {ICON_CHECK} auf Grund"
    f"<br><br> &nbsp; {ICON_CROSS} aufgrund, auf Grund"
)

guidance_praepositionen_antonym = (
    "For each question, a German preposition will be provided."
    "<br>Write its antonym in German."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "trotz"
    f"<br><br> &nbsp; {ICON_CHECK} wegen"
    f"<br><br> &nbsp; {ICON_CHECK} aufgrund"
    f"<br><br> &nbsp; {ICON_CROSS} wegen, aufgrund"
)

guidance_praepositionen_prompt = (
    "For each question, a German preposition and one of its functions will be provided."
    "<br><br>Write a German sentence using that preposition in that particular function."

    f"<br><br>➡️ If you do not understand the preposition's function, check out the following "
    f"<a href=\"https://sieversstudyhall.substack.com/p/basic-german-prepositions-uses-up\" target=\"_blank\">guide</a>."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors such as verb conjugation or spelling errors are acceptable as long as the"
    f" sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"to indicate a specific time → um + Acc."
    f"<br><br> &nbsp; {ICON_CHECK} Um 4 Uhr musst du gehen."
    f"<br><br> &nbsp; {ICON_CROSS} Um 4 Uhr du musst gehen. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Um 4 Uhr musst ich gehen. (Conjugation error acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Der Hund rennt um den Block. (Correct sentence but not using the function of "
    f"<i>um</i> provided.)"
)

guidance_praepositionen_verben_isolation = (
    "For each question, an incomplete German verb-preposition pair and its English translation will be provided."
    "<br><br>Complete the verb-preposition pair with the preposition that fits."

    f"<br><br> {ICON_WARN} There is only one correct answer per question."
    
    "<h2>Example</h2>"
    "to think of = denken _____"
    f"<br><br> &nbsp; {ICON_CHECK} an"
)

guidance_praepositionen_verben_sentences = (
    "For each question, an incomplete German sentence and its English translation will be provided."
    "<br><br>Complete the German sentence with the preposition that fits."

    f"<br><br> {ICON_WARN} There is only one correct answer per question."
    
    "<h2>Example</h2>"
    "Ich denke _____ meine Mutter."
    "<br><br><i>I think about my mother.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} an"
)

guidance_praepositionen_verben_prompt = (
    "For each question, a German verb-preposition pair will be provided."
    "<br><br>Write a German sentence using that verb-preposition pair."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors such as spelling or declension mistakes are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"arbeiten bei"
    f"<br><br><i>to work at (a company or institution)</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Seit zwei Monaten arbeite ich bei einer Bank."
    f"<br><br> &nbsp; {ICON_CROSS} Seit zwei Monaten ich arbeite bei einer Bank. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Seit zwei Monat arbeite ich bei einer Bank. (Spelling mistake acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Seit zwei Monaten arbeite ich in einer Bank. (Incorrect preposition)"
)

guidance_praepositionen_adjektive_isolation = (
    "For each question, an incomplete German adjective-preposition pair and its English translation will be provided."
    "<br><br>Complete the adjective-preposition pair with the preposition that fits." 

    f"<br><br> {ICON_WARN} There is only one correct answer per question."
    
    "<h2>Example</h2>"
    "curious about = neugierig _____"
    f"<br><br> &nbsp; {ICON_CHECK} auf"
)

guidance_praepositionen_adjektive_sentences = (
    "For each question, an incomplete German sentence and its English translation will be provided."
    "<br><br>Complete the German sentence with the preposition that fits."

    f"<br><br> {ICON_WARN} There is only one correct answer per question."

    "<h2>Example</h2>"
    "Ich bin neugierig _____ die Ergebnisse der Untersuchung."
    "<br><br><i>I am curious about the results of the investigation.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} auf"
)

guidance_praepositionen_nomen_isolation = (
    "For each question, an incomplete German noun-preposition pair and its English translation will be provided."
    "<br><br>Complete the noun-preposition pair with the preposition that fits."

    f"<br><br> {ICON_WARN} There is only one correct answer per question."

    "<h2>Example</h2>"
    "the pride in = der Stolz _____"
    f"<br><br> &nbsp; {ICON_CHECK} auf"
)

guidance_praepositionen_nomen_sentences = (
    "For each question, an incomplete German sentence and its English translation will be provided."
    "<br><br>Complete the German sentence with the preposition that fits."

    f"<br><br> {ICON_WARN} There is only one correct answer per question."

    "<h2>Example</h2>"
    "Er zeigte Stolz _____ sein Team nach dem Sieg."
    "<br><br><i>He showed pride in his team after the victory.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} auf"
)

guidance_pronominaladverbien_dawort_context = (
    "For each question, an incomplete German sentence and its English translation will be provided."
    "<br><br>Complete the German sentence with the <i>da</i>-word that fits."

    f"<br><br> {ICON_WARN} There is only one correct answer per question."

    "<h2>Example</h2>"
    "Ich habe lange gearbeitet und wurde _____ gelobt."
    f"<br><br>I worked for a long time and was praised for it."
    f"<br><br> &nbsp; {ICON_CHECK} dafür"
)

guidance_pronominaladverbien_wowort_context = (
    "For each question, an incomplete German sentence and its English translation will be provided."
    "<br><br>Complete the German sentence with the <i>wo</i>-word that fits."

    f"<br><br> {ICON_WARN} There is only one correct answer per question."

    "<h2>Example</h2>"
    "_____ denkst du?"
    "<br><br><i>What are you thinking about?</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Woran"
)

guidance_pronominaladverbien_dawort_prompt = (
    "For each question, a German pronominal adverb in <i>da-</i> will be provided."
    "<br><br>Write one or two German sentences using that pronominal adverb."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors such as spelling or declension mistakes are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"darauf"
    f"<br><br> &nbsp; {ICON_CHECK} Ich muss an diesem Projekt arbeiten, aber ich kann mich nicht darauf konzentrieren."
    f"<br><br> &nbsp; {ICON_CROSS} Ich muss an diesem Projekt arbeiten, aber ich kann mich nicht konzentrieren darauf."
    f" (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Ich muss an dieser Projekt arbeiten, aber ich kann mich nicht darauf konzentrieren."
    f" (Gender mistake acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich muss an diesem Projekt arbeiten, aber ich kann mich nicht darauf interessieren."
    f" (Incorrect da-word)"
)

guidance_pronominaladverbien_wowort_prompt = (
    "For each question, a German pronominal adverb in <i>wo-</i> will be provided."
    "<br><br>Write one or two German sentences using that pronominal adverb."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors such as spelling or declension mistakes are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"Worüber"
    f"<br><br> &nbsp; {ICON_CHECK} Worüber spricht der Minister im Interview?"
    f"<br><br> &nbsp; {ICON_CROSS} Worüber der Minister spricht im Interview? (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Worüber spricht das Minister im Interview? (Gender mistake acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Worüber wartest du? (Incorrect Wo-word)"
)

guidance_artikel_isolation = (
    "For each question, a German article, a gender, and a case will be provided."
    "<br><br>Write the article that corresponds to the gender and case."

    "<h2>Example</h2>"
    "der/die/das \u25CF Feminine, Nominative"
    f"<br><br> &nbsp; {ICON_CHECK} die"
)

guidance_artikel_sentences = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>An article is missing from the German sentence. Find the one that fits, taking into account the case"
    " and gender."

    f"<br><br>➡️ If you need help with the gender of the noun, click on the {ICON_BULB} button."

    "<h2>Example</h2>"
    "_____ Woche hat sieben Tage."
    "<br><br><i>The week has seven days.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Die"
)

guidance_artikel_prompt = (
    "For each question, a German article will be provided."
    "<br><br>Write one or two German sentences using that article."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} The German article must be correctly declined."
    f"<br><br> {ICON_WARN} Secondary errors such as noun spelling or conjugation mistakes are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"der/die/das \u25CF Nominative, Masculine"
    f"<br><br> &nbsp; {ICON_CHECK} Der Mann steht seit zwei Stunden dort."
    f"<br><br> &nbsp; {ICON_CROSS} Seit zwei Stunden der Mann steht dort. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Der Mann stehst seit zwei Stunden dort. (Conjugation mistake acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich sehe der Mann dort. (Incorrect case used)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich sehe den Mann dort. (Wrong case used)"
)

guidance_artikel_translation = (
    "For each question, the English translation of a German article will be provided."
    "<br><br>Find the German article that corresponds to that translation."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "a lot, much"
    f"<br><br> &nbsp; {ICON_CHECK} viel"
    f"<br><br> &nbsp; {ICON_CROSS} viele"
)

guidance_pronomen_isolation = (
    "For each question, a grammatical person will be provided."
    " Write the corresponding German pronoun in the required case."

    "<h2>Example</h2>"
    "1st Person Singular \u25CF Nominative"
    f"<br><br> &nbsp; {ICON_CHECK} Ich"
)

guidance_pronomen_sentences = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>A pronoun is missing from the German sentence. Find the one that fits, taking into account the grammatical"
    " case (and the gender if applicable)."

    f"<br><br>➡️ If you need help with the gender of a noun, click on the {ICON_BULB} button."

    "<h2>Example</h2>"
    "Heute bin _____ sehr müde."
    "<br><br><i>Today I am very tired.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} ich"
)

guidance_pronomen_prompt = (
    "For each question, a German pronoun will be provided."
    "<br><br>Write one or two German sentences using that pronoun."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} The German pronoun must be correctly declined."
    f"<br><br> {ICON_WARN} Secondary errors such as noun spelling or conjugation mistakes are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"Mich"
    f"<br><br><i>1st Person Singular \u25CF Accusative</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Du kannst mich morgen anrufen."
    f"<br><br> &nbsp; {ICON_CROSS} Morgen Du kannst mich anrufen. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Du kann mich morgen anrufen. (Conjugation mistake acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Du kann mich morgen helfen. (Incorrect case used)"
)

guidance_prompt_translation = (
    "For each question, the English translation of a German pronoun will be provided."
    "<br><br>Find the German pronoun that corresponds to that translation."

    f"<br><br> {ICON_WARN} The question may include a case."
    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Examples</h2>"
    "something"
    f"<br><br> &nbsp; {ICON_CHECK} etwas"
    f"<br><br> &nbsp; {ICON_CROSS} nichts"

    "<br><br>no one, nobody ● Nominative"
    f"<br><br> &nbsp; {ICON_CHECK} niemand"
    f"<br><br> &nbsp; {ICON_CROSS} niemanden"
)

guidance_pronomen_relative_isolation = (
    "For each question, a case and a gender will be provided."
    "<br><br>Write the relative pronoun that corresponds to the case and gender."

    "<h2>Example</h2>"
    "Feminine \u25CF Nominative"
    f"<br><br> &nbsp; {ICON_CHECK} die"
)

guidance_pronomen_relative_sentences = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>A relative pronoun is missing from the German sentence."
    " Find the one that fits, taking into account the grammatical case and the gender."

    f"<br><br>➡️ If you need help with the gender of a noun, click on the {ICON_BULB} button."

    "<h2>Example</h2>"
    "Der Mann, _____ hier steht, ist mein Lehrer."
    "<br><br><i>The man standing here is my teacher.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} der"
)

guidance_pronomen_relative_prompt = (
    "For each question, a German relative pronoun will be provided."
    "<br><br>Write one or two German sentences using that relative pronoun."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} The German relative pronoun must be correctly declined."
    f"<br><br> {ICON_WARN} Secondary errors such as noun spelling or conjugation mistakes are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"der \u25CF Nominative, Masculine"
    f"<br><br> &nbsp; {ICON_CHECK} Der Mann, der hier steht, ist nicht lustig."
    f"<br><br> &nbsp; {ICON_CROSS} Der Mann, der steht hier, ist nicht lustig. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Der Man, der hier steht, ist nicht lustig. (Spelling mistake acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Der Mann, der ich sehe, ist nicht lustig. (Incorrect case used)"
    f"<br><br> &nbsp; {ICON_CROSS} Der Mann, den ich sehe, ist nicht lustig. (Wrong case used)"
    f"<br><br> &nbsp; {ICON_CROSS} Der Mann dort ist nicht lustig. (<i>der</i> isn't used as a relative pronoun)"
)

guidance_konnektoren_isolation = (
    "For each question, the English translation of a German connector and its grammatical category"
    " (coordinating conjunction, subordinating conjunction, adverb, correlative conjunction) will be provided."
    "<br><br>Find the German connector that corresponds to that translation and grammatical category."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Take the connector's grammatical category into account. If your answer is a correct"
    f" literal translation, but the grammatical category is incorrect, your answer will be flagged as incorrect"
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} With a coordinating conjunction, the word order is the same as for the main clause."
    f"<br><br> {ICON_WARN} With a subordinating conjunction, the verb goes to the end of the clause."
    f"<br><br> {ICON_WARN} When a connecting adverb begins a main clause, the finite verb comes second."
    f"<br><br> {ICON_WARN} A correlative conjunction has two parts not directly next to each other."
    f"<br><br> {ICON_WARN} An infinitive construction can be introduced by expressions such as um … zu."

    "<h2>Examples</h2>"
    "because, for \u25CF Coordinating conjunction"
    f"<br><br> &nbsp; {ICON_CHECK} denn"
    f"<br><br> &nbsp; {ICON_CROSS} weil (It's a subordinating conjunction, not a coordinating conjunction)"
    f"<br><br>"
    
    "therefore, for this reason, because of that \u25CF Adverb"
    f"<br><br> &nbsp; {ICON_CHECK} deshalb"
    f"<br><br> &nbsp; {ICON_CHECK} deswegen"
    f"<br><br> &nbsp; {ICON_CROSS} deshalb, deswegen"
    f"<br><br> &nbsp; {ICON_CROSS} weshalb (It's a subordinating conjunction, not an adverb)"
    f"<br><br>"
    
    "both ... and \u25CF Correlative conjunction"
    f"<br><br> &nbsp; {ICON_CHECK} sowohl als auch"
    f"<br><br> &nbsp; {ICON_CHECK} sowohl ... als auch"
    f"<br><br> &nbsp; {ICON_CROSS} sowie (It's a coordinating conjunction, not a correlative conjunction)"
)

guidance_konnektoren_sentences = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>A connector is missing from the German sentence. Find the one that fits."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "Es regnet stark, _____ nehme ich meinen Regenschirm."
    "<br><br><i>It is raining heavily, therefore I take my umbrella.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} deshalb"
    f"<br><br> &nbsp; {ICON_CHECK} deswegen"
    f"<br><br> &nbsp; {ICON_CROSS} deshalb, deswegen"
    f"<br><br> &nbsp; {ICON_CROSS} weshalb"
)

guidance_konnektoren_synonyms = (
    "For each question, a German connector and an example sentence will be provided."
    "<br><br>Find a synonym of the connector that fits the same context."

    f"<br><br> {ICON_WARN} Do not write more than one synonym, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "darum \u25CF Adverb"
    f"<br><br> &nbsp; {ICON_CHECK} deshalb"
    f"<br><br> &nbsp; {ICON_CHECK} deswegen"
    f"<br><br> &nbsp; {ICON_CROSS} deshalb, deswegen"
    f"<br><br> &nbsp; {ICON_CROSS} darum"
    f"<br><br> &nbsp; {ICON_CROSS} weshalb"
)

guidance_konnektoren_prompt = (
    "For each question, a German connector, its English translation, and its grammatical category"
    " (coordinating conjunction, subordinating conjunction, adverb, correlative conjunction) will be provided."
    "<br><br>Write a German sentence using that connector."
    
    f"<br><br> {ICON_WARN} Take the connector's grammatical category into account."
    f" The clause that contains the connector must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors, such as case or spelling errors, are acceptable as long as the sentence"
    f" is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."
    
    "<h2>Example</h2>"
    f"deshalb"
    f"<br><br><i>therefore, for this reason, because of that \u25CF Adverb</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Ich habe Durst, deshalb trinke ich ein Glas Wasser."
    f"<br><br> &nbsp; {ICON_CROSS} Ich habe Durst, deshalb ich trinke ein Glas Wasser. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Ich habe Durst, deshalb trinke ich eine Glas Wasser. (Acceptable mistake)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich trinke ein Glas Wasser, deshalb habe ich Durst. (Incoherent sentence)"
)

guidance_konnektoren_construction_prompt = (
    "For each question, a German construction or conjunction and its English explanation will be provided."
    "<br><br>Write a German sentence using that construction or conjunction."

    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors, such as case or spelling errors, are acceptable as long as the sentence"
    f" is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"to express an equal comparison – \"<i>as ... as</i>\" → so ... wie"
    f"<br><br> &nbsp; {ICON_CHECK} Mein Bruder ist so groß wie ich."
    f"<br><br> &nbsp; {ICON_CROSS} Mein Bruder ist so groß als ich. (Incorrect conjunction)"
    f"<br><br> &nbsp; {ICON_CHECK} Mein Bruder ist so groß wie mich. (Acceptable mistake)"
    f"<br><br> &nbsp; {ICON_CROSS} Mein Bruder ist so größer wie ich. (Incorrect adjective)"
)

guidance_fragen_isolation = (
    "For each question, the English translation of a German question word will be provided."
    "<br><br>Find the German question word that corresponds to that translation."
    
    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "Why"
    f"<br><br> &nbsp; {ICON_CHECK} Warum"
    f"<br><br> &nbsp; {ICON_CHECK} Weshalb"
    f"<br><br> &nbsp; {ICON_CROSS} Warum, Weshalb"
)

guidance_fragen_sentences = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>A question word is missing from the German sentence. Find the one that fits."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    f"<br><br>➡️ If you need help with the gender of the noun, click on the {ICON_BULB} button."

    "<h2>Example</h2>"
    "_____ lernst du Deutsch?"
    "<br><br><i>Why are you learning German?</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Warum"
    f"<br><br> &nbsp; {ICON_CHECK} Weshalb"
    f"<br><br> &nbsp; {ICON_CROSS} Warum, Weshalb"
)

guidance_fragen_prompt = (
    "For each question, a German question word and its English translation will be provided."
    "<br><br>Write a German sentence using that question word."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors, such as case or spelling errors, are acceptable as long as the sentence"
    f" is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Examples</h2>"
    f"Wo"
    f"<br><br><i>Where</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Wo ist der Stuhl?"
    f"<br><br> &nbsp; {ICON_CROSS} Wo der Stuhl ist? (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Wo ist das Stuhl? (Acceptable mistake)"
    f"<br><br> &nbsp; {ICON_CROSS} Wer ist der Stuhl? (Incoherent sentence)"
)

guidance_adverbien_isolation = (
    "For each question, the English translation of a German adverb will be provided."
    "<br><br>Find the German adverb that corresponds to that translation."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "almost"
    f"<br><br> &nbsp; {ICON_CHECK} fast"
    f"<br><br> &nbsp; {ICON_CHECK} nahezu"
    f"<br><br> &nbsp; {ICON_CROSS} fast, nahezu"
)

guidance_adverbien_sentences = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>An adverb is missing from the German sentence. Find the one that fits."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "Ich bin _____ fertig."
    "<br><br><i>I am almost done.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} fast"
    f"<br><br> &nbsp; {ICON_CHECK} nahezu"
    f"<br><br> &nbsp; {ICON_CROSS} fast, nahezu"
)

guidance_adverbien_synonyms = (
    "For each question, a German adverb will be provided."
    "<br><br>Find a synonym of that adverb."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one synonym, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "mindestens"
    f"<br><br> &nbsp; {ICON_CHECK} wenigstens"
    f"<br><br> &nbsp; {ICON_CHECK} zumindest"
    f"<br><br> &nbsp; {ICON_CROSS} wenigstens, zumindest"
)

guidance_adverbien_antonym = (
    "For each question, a German adverb will be provided."
    "<br>Write its antonym in German."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "immer"
    f"<br><br> &nbsp; {ICON_CHECK} nie"
    f"<br><br> &nbsp; {ICON_CHECK} nimmer"
    f"<br><br> &nbsp; {ICON_CROSS} nie, nimmer"
)

guidance_adverbien_prompt = (
    "For each question, a German adverb and its English translation will be provided."
    "<br><br>Write a German sentence using that adverb."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors, such as case or spelling errors, are acceptable as long as the sentence"
    f" is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Examples</h2>"
    f"heute"
    f"<br><br><i>today</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Heute esse ich ein Sandwich."
    f"<br><br> &nbsp; {ICON_CROSS} Heute ich esse ein Sandwich. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Heute esse ich eine Sandwich. (Acceptable mistake)"
    f"<br><br> &nbsp; {ICON_CROSS} Heute esse ich Wasser. (Incoherent sentence)"
)

guidance_verben_translation = (
    "For each question, the English translation of a German verb will be provided."
    "<br>Find the German verb that corresponds to the entire translation."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."

    "<h2>Example</h2>"
    "to make glad, to be glad (refl.), to look forward (refl.)"
    f"<br><br> &nbsp; {ICON_CHECK} sich freuen"
    f"<br><br> &nbsp; {ICON_CROSS} freuen"
)

guidance_verben_prompt = (
    "For each question, a German verb and its English translation will be provided."
    "<br><br>Write a German sentence using that verb."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors, such as case or spelling errors, are acceptable as long as the sentence"
    f" is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Examples</h2>"
    f"essen"
    f"<br><br><i>to eat</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Ich esse heute ein Sandwich."
    f"<br><br> &nbsp; {ICON_CROSS} Heute ich esse ein Sandwich. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Heute esse ich eine Sandwich. (Acceptable mistake)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich esse ein Auto. (Incoherent sentence)"
)

guidance_trennbare_verben_root = (
    "For each question, the English translation of a German (in)separable verb as well as its root will be provided."
    "<br><br>Find the German verb that corresponds to the translation and root."

    f"<br><br> {ICON_WARN} There is only one correct answer per question. Synonyms are not available for this exercise."
    " Read the entire translation carefully."
    f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."

    "<h2>Example</h2>"
    "to pull, to drag, to move → ziehen"
    "<br><br>to get dressed, to put on, to dress someone, to attract, to pull → _____"
    f"<br><br> &nbsp; {ICON_CHECK} anziehen"
)

guidance_trennbare_verben_prefix = (
    "For each question, the English translation of a German (in)separable verb as well as its prefix will be provided."
    "<br><br>Find the German verb that corresponds to the translation and prefix."

    f"<br><br> {ICON_WARN} There is only one correct answer per question. Synonyms are not available for this exercise."
    " Read the entire translation carefully."
    f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."

    "<h2>Example</h2>"
    "to get dressed, to put on, to dress someone, to attract, to pull \u25CF an"
    f"<br><br> &nbsp; {ICON_CHECK} anziehen"
)

guidance_trennbare_verben_no_help = (
    "For each question, the English translation of a German (in)separable verb will be provided."
    "<br><br>Find the German verb that corresponds to the entire translation."

    f"<br><br> {ICON_WARN} There is only one correct answer per question. Synonyms are not available for this exercise."
    " Read the entire translation carefully."
    f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."

    "<h2>Example</h2>"
    "to get dressed, to put on, to dress someone, to attract, to pull"
    f"<br><br> &nbsp; {ICON_CHECK} anziehen"
)

guidance_nomen_verben_verbindungen_nomen_isolation = (
    "For each question, an incomplete German noun-verb combination and its English translation will be provided."
    "<br><br>Find the German noun that completes the combination."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} The answer may require an article and/or a preposition."

    f"<br><br>➡️ If you need help with the gender of the noun, click on the {ICON_BULB} button."

    "<h2>Examples</h2>"
    "_____ haben"
    "<br><br><i>to have an opinion</i>"
    f"<br><br> &nbsp; {ICON_CHECK} eine Meinung"
    f"<br><br> &nbsp; {ICON_CHECK} eine Ansicht"
    f"<br><br> &nbsp; {ICON_CROSS} eine Meinung, eine Ansicht"
    f"<br><br> &nbsp; {ICON_CROSS} Meinung"
    f"<br><br> &nbsp; {ICON_CROSS} ein Meinung"

    "<br><br>_____ nehmen"
    "<br><br><i>to accept, to take the risk</i>"
    f"<br><br> &nbsp; {ICON_CHECK} in Kauf"
    f"<br><br> &nbsp; {ICON_CROSS} Kauf"
)

guidance_nomen_verben_verbindungen_verben_isolation = (
    "For each question, an incomplete German noun-verb combination and its English translation will be provided."
    "<br><br>Find the German verb that completes the combination."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "eine Meinung _____"
    "<br><br><i>to have an opinion, to think</i>"
    f"<br><br> &nbsp; {ICON_CHECK} haben"
    f"<br><br> &nbsp; {ICON_CHECK} vertreten"
    f"<br><br> &nbsp; {ICON_CROSS} haben, vertreten"
)

guidance_nomen_verben_verbindungen_nomen_sentences = (
    "For each question, an incomplete German sentence and its English translation will be provided."
    "<br><br>Find the German noun that completes the sentence."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} The answer may require a preposition."

    "<h2>Examples</h2>"
    "Ich habe eine andere _____ als du."
    "<br><br><i>I have a different opinion than you.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Meinung"
    f"<br><br> &nbsp; {ICON_CHECK} Ansicht"
    f"<br><br> &nbsp; {ICON_CROSS} Meinung, Ansicht"

    "<br><br>Ich will dieses Projekt unbedingt _____ bringen, bevor ich in den Urlaub fahre."
    "<br><br><i>I absolutely want to finish this project before I go on vacation.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} zu Ende"
    f"<br><br> &nbsp; {ICON_CHECK} zum Abschluss"
    f"<br><br> &nbsp; {ICON_CROSS} Ende"
    f"<br><br> &nbsp; {ICON_CROSS} Abschluss"
    f"<br><br> &nbsp; {ICON_CROSS} zu Ende, zum Abschluss"
)

guidance_nomen_verben_verbindungen_verben_sentences = (
    "For each question, an incomplete German sentence and its English translation will be provided."
    "<br><br>Find the German verb that completes the sentence."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} The verb must be conjugated in the correct tense and grammatical person."

    "<h2>Example</h2>"
    "Sie _____ den Vorschlag, gemeinsam zu reisen."
    "<br><br><i>She made the suggestion to travel together.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} machte"
    f"<br><br> &nbsp; {ICON_CHECK} unterbreitete"
    f"<br><br> &nbsp; {ICON_CROSS} machte, unterbreitete"
    f"<br><br> &nbsp; {ICON_CROSS} macht"
    f"<br><br> &nbsp; {ICON_CROSS} machen"
)

guidance_nomen_verben_verbindungen_prompt = (
    "For each question, a German noun-verb combination and its English translation will be provided."
    "<br><br>Write a German sentence using that noun-verb combination."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors, such as case or spelling errors, are acceptable as long as the sentence"
    f" is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Examples</h2>"
    f"eine Frage stellen"
    f"<br><br><i>to ask a question</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Gestern habe ich dir eine Frage gestellt."
    f"<br><br> &nbsp; {ICON_CROSS} Gestern ich habe dir eine Frage gestellt. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CROSS} Gestern habe ich dich eine Frage gestellen. (Verb incorrectly conjugated)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich habe eine Frage auf den Tisch gestellt. (Incoherent sentence)"
)

guidance_adjektive_isolation = (
    "For each question, the English translation of a German adjective will be provided."
    "<br><br>Find the German adjective that corresponds to the translation."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "cheap"
    f"<br><br> &nbsp; {ICON_CHECK} billig"
    f"<br><br> &nbsp; {ICON_CHECK} günstig"
    f"<br><br> &nbsp; {ICON_CROSS} billig, günstig"
)

guidance_adjektive_prompt = (
    "For each question, a German adjective and its English translation will be provided."
    "<br><br>Write a German sentence using that adjective."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} If the adjective is before a noun, the declension must be correct."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} Secondary errors, such as conjugation or spelling errors, are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth, precise address,"
    f" or ID number."

    "<h2>Example</h2>"
    f"neu"
    f"<br><br><i>new</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Seit gestern probiere ich eine neue Software."
    f"<br><br> &nbsp; {ICON_CROSS} Seit gestern ich probiere eine neue Software. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Seit gestern probiere ich eine neue Softwäre. (Acceptable mistake)"
    f"<br><br> &nbsp; {ICON_CROSS} Seit gestern probiere ich eine neu Software. (Declension incorrect)"
)

guidance_adjektive_synonym = (
    "For each question, a German adjective will be provided."
    "<br><br>Find a synonym of that adjective."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one synonym, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "schlecht"
    f"<br><br> &nbsp; {ICON_CHECK} böse"
    f"<br><br> &nbsp; {ICON_CHECK} schlimm"
    f"<br><br> &nbsp; {ICON_CROSS} böse, schlimm"
)

guidance_adjektive_antonym = (
    "For each question, a German adjective will be provided."
    "<br>Write its antonym in German."

    f"<br><br> {ICON_WARN} Synonyms are available for this exercise. There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "teuer"
    f"<br><br> &nbsp; {ICON_CHECK} billig"
    f"<br><br> &nbsp; {ICON_CHECK} günstig"
    f"<br><br> &nbsp; {ICON_CROSS} billig, günstig"
)

guidance_adjektive_comparative = (
    "For each question, a German adjective will be provided."
    "<br>Write its comparative form."

    "<h2>Example</h2>"
    "alt"
    "<br><br><i>old</i>"
    f"<br><br> &nbsp; {ICON_CHECK} älter"
)

guidance_adjektive_superlative = (
    "For each question, a German adjective will be provided."
    "<br>Write its superlative form."

    f"<br><br> {ICON_WARN} Write the superlative form including \"am\"."

    "<h2>Example</h2>"
    "alt"
    "<br><br><i>old</i>"
    f"<br><br> &nbsp; {ICON_CHECK} am ältesten"
    f"<br><br> &nbsp; {ICON_CROSS} älteste"
)

guidance_adjektivdeklinationen_isolation = (
    "For each question, a German noun phrase, a grammatical case and an adjective in its base form will be provided."
    "<br><br>Complete the phrase with the declined adjective, taking into account the article,"
    " the gender of the noun and the grammatical case."

    "<h2>Example</h2>"
    "ein _____ Vater \u25CF Nominativ \u25CF nett"
    f"<br><br> &nbsp; {ICON_CHECK} netter"
)

guidance_adjektivdeklinationen_sentences = (
    "For each question, an incomplete German sentence and an adjective will be provided."
    "<br><br>Complete the sentence with the adjective properly declined, taking into account the article,"
    " the gender of the noun and the grammatical case."

    "<h2>Example</h2>"
    "Die _____ Kinder stellen viele Fragen. \u25CF klug"
    f"<br><br> &nbsp; {ICON_CHECK} klugen"
)

guidance_adjektivdeklinationen_comparative_isolation = (
    "For each question, a German phrase including a case and an adjective will be provided."
    "<br><br>Complete the phrase with the declined <b>comparative</b> adjective, taking into account the article,"
    " the gender of the noun and the grammatical case."

    "<h2>Example</h2>"
    "ein _____ Vater \u25CF Nominativ \u25CF nett"
    f"<br><br> &nbsp; {ICON_CHECK} netterer"
)

guidance_adjektivdeklinationen_comparative_sentences = (
    "For each question, an incomplete German sentence and an adjective will be provided."
    "<br><br>Complete the sentence with the <b>comparative</b> adjective properly declined,"
    " taking into account the article, the gender of the noun and the grammatical case."

    "<h2>Example</h2>"
    "Der _____ Hund läuft im Garten. \u25CF groß"
    f"<br><br> &nbsp; {ICON_CHECK} größere"
)

guidance_adjektivdeklinationen_superlative_isolation = (
    "For each question, a German phrase including a case and an adjective will be provided."
    "<br><br>Complete the phrase with the declined <b>superlative</b> adjective, taking into account the article,"
    " the gender of the noun and the grammatical case."

    "<h2>Example</h2>"
    "der _____ Vater \u25CF Nominativ \u25CF nett"
    f"<br><br> &nbsp; {ICON_CHECK} netteste"
)

guidance_adjektivdeklinationen_superlative_sentences = (
    "For each question, an incomplete German sentence and an adjective will be provided."
    "<br><br>Complete the sentence with the <b>superlative</b> adjective properly declined,"
    " taking into account the article, the gender of the noun and the grammatical case."

    "<h2>Example</h2>"
    "Die _____ Blume steht auf dem Tisch. \u25CF schön"
    f"<br><br> &nbsp; {ICON_CHECK} schönste"
)

guidance_praesens_isolation = (
    "For each question, a German verb and a personal pronoun will be provided."
    "<br><br>Conjugate the verb in the present tense for that pronoun."
    
    f"<br><br> {ICON_WARN} Do not write the subject pronoun, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."
    
    "<h2>Examples</h2>"
    "haben \u25CF Ich _____"
    f"<br><br> &nbsp; {ICON_CHECK} habe"
    f"<br><br> &nbsp; {ICON_CROSS} Ich habe"
    f"<br><br> &nbsp; {ICON_CROSS} ich habe"
    
    "<br><br>sich freuen \u25CF Ich _____"
    f"<br><br> &nbsp; {ICON_CHECK} freue mich"
    f"<br><br> &nbsp; {ICON_CROSS} Ich freue mich"
    f"<br><br> &nbsp; {ICON_CROSS} freue"
)

guidance_praesens_prompt = (
    "For each question, a German verb and its English translation will be provided."
    "<br><br>Write one or two German sentences using that verb in the present tense."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} The conjugation must be correct."
    f"<br><br> {ICON_WARN} Secondary errors, such as incorrect noun genders or declension errors, are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth,"
    f" precise address, or ID number."

    "<h2>Example</h2>"
    f"sehen"
    f"<br><br><i>to see, to realise</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Oben sehe ich einen Vogel."
    f"<br><br> &nbsp; {ICON_CROSS} Oben ich sehe einen Vogel. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Oben sehe ich einen Fogel. (Spelling error acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Sieht du den Vogel? (Incorrect conjugation)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich sehe den Lärm. (Incoherent sentence)"
)

guidance_praeteritum_isolation = (
    "For each question, a German verb will be provided."
    "<br>Conjugate the verb in the preterit tense (Präteritum) using the indicated person."
    
    f"<br><br> {ICON_WARN} Do not write the personal pronoun, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."
    
    "<h2>Examples</h2>"
    "erinnern ● er/sie/es"
    f"<br><br> &nbsp; {ICON_CHECK} erinnerte"
    f"<br><br> &nbsp; {ICON_CHECK} erinnerte sich"
    f"<br><br> &nbsp; {ICON_CROSS} er erinnerte"
    
    "<br><br>sich freuen ● er/sie/es"
    f"<br><br> &nbsp; {ICON_CHECK} freute sich"
    f"<br><br> &nbsp; {ICON_CROSS} freute"
    f"<br><br> &nbsp; {ICON_CROSS} er freute sich"
)

guidance_praeteritum_prompt = (
    "For each question, a German verb and its English translation will be provided."
    "<br><br>Write one or two German sentences using that verb in the simple past (<i>Präteritum</i>) tense."
    
    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} The simple past form must be correct."
    f"<br><br> {ICON_WARN} Secondary errors, such as incorrect noun genders or declension errors, are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth,"
    f" precise address, or ID number."
    
    "<h2>Example</h2>"
    f"sehen"
    f"<br><br><i>to see, to realise</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Gestern sah ich dich auf der Party nicht."
    f"<br><br> &nbsp; {ICON_CROSS} Gestern ich sah dich auf der Party nicht. (Word order incorrect)"
    f"<br><br> &nbsp; {ICON_CHECK} Gestern sah ich dir auf der Party nicht. (Case error acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Gestern sehte ich dich auf der Party nicht. (Incorrect simple past)"
    f"<br><br> &nbsp; {ICON_CROSS} Gestern sah ich nicht die Musik. (Incoherent sentence)"
)

guidance_konjunktiv_II_isolation = (
    "For each question, a German verb and a personal pronoun will be provided."
    "<br>Conjugate the verb in the Konjunktiv II for that pronoun."
    
    f"<br><br> {ICON_WARN} Do not write the personal pronoun, or your answer will be flagged as incorrect."
    
    "<h2>Examples</h2>"
    "sein \u25CF Du"
    f"<br><br> &nbsp; {ICON_CHECK} wärest"
    f"<br><br> &nbsp; {ICON_CROSS} Du wärest"
    
    "<br><br>geben \u25CF du"
    f"<br><br> &nbsp; {ICON_CHECK} gäbest"
    f"<br><br> &nbsp; {ICON_CHECK} gäbst"
    f"<br><br> &nbsp; {ICON_CHECK} würdest geben"
    f"<br><br> &nbsp; {ICON_CROSS} gäbest, würdest geben"
)

guidance_konjunktiv_II_isolation_no_werden = (
    "For each question, a German verb and a personal pronoun will be provided."
    "<br>Conjugate the verb in the Konjunktiv II for that pronoun."

    f"<br><br> {ICON_WARN} Do not write the personal pronoun, or your answer will be flagged as incorrect."
    f"<br><br> {ICON_WARN} Write the Konjunktiv II form without using the auxiliary verb <i>werden</i>."

    "<h2>Examples</h2>"
    "sein \u25CF Du"
    f"<br><br> &nbsp; {ICON_CHECK} wärest"
    f"<br><br> &nbsp; {ICON_CROSS} Du wärest"

    "<br><br>geben \u25CF du"
    f"<br><br> &nbsp; {ICON_CHECK} gäbest"
    f"<br><br> &nbsp; {ICON_CHECK} gäbst"
    f"<br><br> &nbsp; {ICON_CROSS} würdest geben"
)

guidance_konjunktiv_II_prompt = (
    "For each question, a German verb and its English translation will be provided."
    "<br><br>Write one or two German sentences using that verb in the Konjunktiv II."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} The Konjunktiv II form must be correct."
    f"<br><br> {ICON_WARN} Secondary errors, such as incorrect noun genders or declension errors, are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth,"
    f" precise address, or ID number."

    "<h2>Example</h2>"
    f"geben"
    f"<br><br><i>to give</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Ich gäbe dir Geld, wenn ich welches übrig hätte."
    f"<br><br> &nbsp; {ICON_CHECK} Ich würde dir Geld geben, wenn ich welches übrig hätte."
    f"<br><br> &nbsp; {ICON_CHECK} Ich gäbe dir Geld, wenn ich welche übrig hätte. (Case error acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich gübe dir Geld, wenn ich welches übrig hätte. (Incorrect Konjunktiv II)"
)

guidance_konjunktiv_II_perfekt_prompt = (
    "For each question, a German verb and its English translation will be provided."
    "<br><br>Write one or two German sentences using that verb in the past Konjunktiv II."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} The pas Konjunktiv II form must be correct."
    f"<br><br> {ICON_WARN} The auxiliary verb and the past participle must be correct."
    f"<br><br> {ICON_WARN} Secondary errors, such as incorrect noun genders or declension errors, are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth,"
    f" precise address, or ID number."

    "<h2>Example</h2>"
    f"geben"
    f"<br><br><i>to give</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Ich hätte dir Geld gegeben, wenn ich welches übrig gehabt hätte."
    f"<br><br> &nbsp; {ICON_CHECK} Ich hätte dir Geld gegeben, wenn ich welche übrig gehabt hätte. (Case error acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich würde dir Geld geben, wenn ich welches übrig gehabt hätte. (Incorrect tense)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich wäre dir Geld gegeben, wenn ich welches übrig gehabt hätte. (Incorrect auxiliary verb)"
)

guidance_konjunktiv_II_prompt_without_werden = (
    "For each question, a German verb and its English translation will be provided."
    "<br><br>Write one or two German sentences using that verb in the Konjunktiv II."

    f"<br><br> {ICON_WARN} The German sentence must have the correct word order."
    f"<br><br> {ICON_WARN} The German sentence must be coherent."
    f"<br><br> {ICON_WARN} The Konjunktiv II form must be correct."
    f"<br><br> {ICON_WARN} Write the Konjunktiv II form without using the auxiliary verb <i>werden</i>."
    f"<br><br> {ICON_WARN} Secondary errors, such as incorrect noun genders or declension errors, are acceptable as long as"
    f" the sentence is understandable and coherent."
    f"<br><br> {ICON_WARN} Grading, corrections, and feedback are generated by a Large Language Model."
    f" LLMs can make mistakes, invent facts, or give unverified advice. Please verify important information."
    f"<br><br> {ICON_WARN} Do not provide any personal information such as last name, date of birth,"
    f" precise address, or ID number."

    "<h2>Example</h2>"
    f"geben"
    f"<br><br><i>to give</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Ich gäbe dir Geld, wenn ich welches übrig hätte."
    f"<br><br> &nbsp; {ICON_CROSS} Ich würde dir Geld geben, wenn ich welches übrig hätte. (Form with werden)"
    f"<br><br> &nbsp; {ICON_CHECK} Ich gäbe dir Geld, wenn ich welche übrig hätte. (Case error acceptable)"
    f"<br><br> &nbsp; {ICON_CROSS} Ich gübe dir Geld, wenn ich welches übrig hätte. (Incorrect Konjunktiv II)"
)

guidance_nomen_verben_wortstaemme_verben = (
    "For each question, an incomplete German noun-verb pair and its English translation will be provided."
    "<br><br>Find the German verb that completes the pair."

    f"<br><br> {ICON_WARN} There is only one correct answer per question. Synonyms are not available for this exercise."
    " Read the entire translation carefully."
    f"<br><br> {ICON_WARN} The answer may require a reflexive pronoun if the verb is always reflexive."

    "<h2>Example</h2>"
    "the language, the speech → die Sprache"
    "<br><br>to speak → _____"
    f"<br><br> &nbsp; {ICON_CHECK} sprechen"
)

guidance_nomen_verben_wortstaemme_nomen = (
    "For each question, an incomplete German noun-verb pair and its English translation will be provided."
    "<br><br>Find the German noun that completes the pair."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    f"<br><br>➡️ If you need help with the gender of the noun, click on the {ICON_BULB} button."

    "<h2>Example</h2>"
    "to speak → sprechen"
    "<br><br>the language, the speech → _____"
    f"<br><br> &nbsp; {ICON_CHECK} die Sprache"
)

guidance_adjektive_verben_wortstaemme_verben = (
    "For each question, an incomplete German adjective-verb pair and its English translation will be provided."
    "<br><br>Find the German verb that completes the pair."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "possible, likely → möglich"
    "<br><br>to like → _____"
    f"<br><br> &nbsp; {ICON_CHECK} mögen"
)

guidance_adjektive_verben_wortstaemme_adjektive = (
    "For each question, an incomplete German adjective-verb pair and its English translation will be provided."
    "<br><br>Find the German adjective that completes the pair."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "to like → mögen"
    "<br><br>possible, likely → _____"
    f"<br><br> &nbsp; {ICON_CHECK} möglich"
)

guidance_adjektive_nomen_wortstaemme_nomen = (
    "For each question, an incomplete German noun-adjective pair and its English translation will be provided."
    "<br><br>Find the German noun that completes the pair."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    f"<br><br>➡️ If you need help with the gender of the noun, click on the {ICON_BULB} button."

    "<h2>Example</h2>"
    "right, correct → richtig"
    "<br><br>the direction → _____"
    f"<br><br> &nbsp; {ICON_CHECK} die Richtung"
)

guidance_adjektive_nomen_wortstaemme_adjektive = (
    "For each question, an incomplete German noun-adjective pair and its English translation will be provided."
    "<br><br>Find the German adjective that completes the pair."

    f"<br><br> {ICON_WARN} There may be more than one correct answer."
    f"<br><br> {ICON_WARN} Do not write more than one answer, or your answer will be flagged as incorrect."

    "<h2>Example</h2>"
    "the direction → die Richtung"
    "<br><br>right, correct → _____"
    f"<br><br> &nbsp; {ICON_CHECK} richtig"
)

guidance_zahlen_number = (
    "For each question, a number will be provided."
    "<br><br>Write the German spelled form of that number."
    
    "<h2>Examples</h2>"
    "2"
    f"<br><br> &nbsp; {ICON_CHECK} zwei"
    
    "<br><br>1,23"
    f"<br><br> &nbsp; {ICON_CHECK} eins Komma zwei drei"
    f"<br><br> &nbsp; {ICON_CROSS} eins Punkt zwei drei"
)

guidance_zahlen_time_spelled = (
    "For each question, a time of day will be provided."
    "<br><br>Write the German spelled form of that time."

    "<h2>Examples</h2>"
    "8:00"
    f"<br><br> &nbsp; {ICON_CHECK} acht Uhr"
    f"<br><br> &nbsp; {ICON_CHECK} acht Uhr null"

    "<br><br>17:50"
    f"<br><br> &nbsp; {ICON_CHECK} siebzehn Uhr fünfzig"
    f"<br><br> &nbsp; {ICON_CHECK} zehn vor sechs"
)

guidance_zahlen_time_digital = (
    "For each question, a time of day will be provided."
    "<br><br>Write the digital version of that time."

    "<h2>Example</h2>"
    "Viertel vor neun"
    f"<br><br> &nbsp; {ICON_CHECK} 8:45"
    f"<br><br> &nbsp; {ICON_CHECK} 08:45"
)

guidance_zahlen_ordinal_isolation = (
    "For each question, an English ordinal number will be provided."
    "<br><br>Translate this ordinal number into German."
    
    f"<br><br> {ICON_WARN} The ordinal number should be declined in the <i>-e</i> form."

    "<h2>Example</h2>"
    "first"
    f"<br><br> &nbsp; {ICON_CHECK} erste"
    f"<br><br> &nbsp; {ICON_CROSS} ersten"
)

guidance_zahlen_ordinal_sentence = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>An ordinal is missing from the German sentence. Find the one that fits."
    
    f"<br><br> {ICON_WARN} The ordinal number should be declined based on the context."

    "<h2>Example</h2>"
    "Sie wohnt im _____ Stock."
    "<br><br><i>She lives on the second floor.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} zweiten"
    f"<br><br> &nbsp; {ICON_CROSS} zweite"
)

guidance_zahlen_adverb_isolation = (
    "For each question, an English adverb will be provided."
    "<br><br>Translate this adverb into German."

    "<h2>Example</h2>"
    "thirdly"
    f"<br><br> &nbsp; {ICON_CHECK} drittens"
)

guidance_zahlen_adverb_sentence = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>An adverb is missing from the German sentence. Find the one that fits."

    "<h2>Example</h2>"
    "_____ fehlt uns im Moment das nötige Budget."
    "<br><br><i>Thirdly, we currently lack the necessary budget.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Drittens"
)

guidance_zahlen_fraction_isolation = (
    "For each question, an English fraction will be provided."
    "<br><br>Translate this fraction into German."

    "<h2>Example</h2>"
    "a third"
    f"<br><br> &nbsp; {ICON_CHECK} ein Drittel"
)

guidance_zahlen_fraction_sentence = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>A fraction is missing from the German sentence. Find the one that fits."

    "<h2>Example</h2>"
    "_____ der Teilnehmenden hat den Kurs vorzeitig beendet."
    "<br><br><i>Half of the participants dropped out of the course early.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} Die Hälfte"
)

guidance_zahlen_genitive_isolation = (
    "For each question, a number will be provided."
    "<br><br>Provide the genitive form of this number."

    "<h2>Example</h2>"
    "3"
    f"<br><br> &nbsp; {ICON_CHECK} dreier"
)

guidance_zahlen_genitive_sentence = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>The German sentence has the genitive form of a number missing. Find the one that fits."

    "<h2>Examples</h2>"
    "Der Ausschuss einigte sich nach intensiver Debatte auf einen Kompromiss _____ Parteien."
    "<br><br><i>After intense debate, the committee agreed on a compromise involving seven parties.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} siebener"
    f"<br><br> &nbsp; {ICON_CHECK} von sieben"

    "<br><br>Die Lösung ergibt sich aus der Kombination _____ voneinander abhängiger Faktoren."
    "<br><br><i>The solution emerges from the combination of four interdependent factors.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} vierer"
    f"<br><br> &nbsp; {ICON_CROSS} von vier (adjective declension doesn't correspond)"
)

guidance_zahlen_multiplier_isolation = (
    "For each question, an English multiplier will be provided."
    "<br><br>Translate this multiplier into German."

    "<h2>Example</h2>"
    "fourfold"
    f"<br><br> &nbsp; {ICON_CHECK} vierfach"
)

guidance_zahlen_multiplier_sentence = (
    "For each question, a German sentence and its English translation will be provided."
    "<br><br>A multiplier is missing from the German sentence. Find the one that fits."

    f"<br><br> {ICON_WARN} The multiplier should be declined based on the context."

    "<h2>Example</h2>"
    "Das Risiko ist _____: finanziell und reputationsbezogen."
    "<br><br><i>The risk is twofold: financial and reputational.</i>"
    f"<br><br> &nbsp; {ICON_CHECK} zweifach"
)

GUIDANCE_SUBCATEGORY_EN = {
    Unit.praepositionen: {
        Subcategory.isolation: guidance_praepositionen_isolation,
        Subcategory.context: guidance_praepositionen_sentences,
        Subcategory.synonym: guidance_praepositionen_synonyms,
        Subcategory.antonym: guidance_praepositionen_antonym,
        Subcategory.short_writing: guidance_praepositionen_prompt,
    },

    Unit.praepositionen_verben: {
        Subcategory.isolation: guidance_praepositionen_verben_isolation,
        Subcategory.context: guidance_praepositionen_verben_sentences,
        Subcategory.short_writing: guidance_praepositionen_verben_prompt,
    },

    Unit.praepositionen_adjektive: {
        Subcategory.isolation: guidance_praepositionen_adjektive_isolation,
        Subcategory.context: guidance_praepositionen_adjektive_sentences,
    },

    Unit.praepositionen_nomen: {
        Subcategory.isolation: guidance_praepositionen_nomen_isolation,
        Subcategory.context: guidance_praepositionen_nomen_sentences,
    },

    Unit.artikel: {
        Subcategory.isolation: guidance_artikel_isolation,
        Subcategory.context: guidance_artikel_sentences,
        Subcategory.short_writing: guidance_artikel_prompt,
    },

    Unit.pronomen: {
        Subcategory.isolation: guidance_pronomen_isolation,
        Subcategory.context: guidance_pronomen_sentences,
        Subcategory.short_writing: guidance_pronomen_prompt,
    },

    Unit.konnektoren: {
        Subcategory.isolation: guidance_konnektoren_isolation,
        Subcategory.context: guidance_konnektoren_sentences,
        Subcategory.synonym: guidance_konnektoren_synonyms,
        Subcategory.short_writing: guidance_konnektoren_prompt,
    },

    Unit.fragen: {
        Subcategory.isolation: guidance_fragen_isolation,
        Subcategory.context: guidance_fragen_sentences,
        Subcategory.short_writing: guidance_fragen_prompt,
    },

    Unit.adverbien: {
        Subcategory.isolation: guidance_adverbien_isolation,
        Subcategory.context: guidance_adverbien_sentences,
        Subcategory.synonym: guidance_adverbien_synonyms,
        Subcategory.antonym: guidance_adverbien_antonym,
        Subcategory.short_writing: guidance_adverbien_prompt,
    },

    Unit.verben: {
        Subcategory.isolation: guidance_verben_translation,
        Subcategory.short_writing: guidance_verben_prompt,
    },

    Unit.adjektive: {
        Subcategory.isolation: guidance_adjektive_isolation,
        Subcategory.synonym: guidance_adjektive_synonym,
        Subcategory.short_writing: guidance_adjektive_prompt,
    },

    Unit.adjektivdeklinationen: {
        Subcategory.isolation: guidance_adjektivdeklinationen_isolation,
        Subcategory.context: guidance_adjektivdeklinationen_sentences,
    },

    Unit.praesens: {
        Subcategory.isolation: guidance_praesens_isolation,
        Subcategory.short_writing: guidance_praesens_prompt,
    },

    Unit.praeteritum: {
        Subcategory.isolation: guidance_praeteritum_isolation,
        Subcategory.short_writing: guidance_praeteritum_prompt,
    },
}

GUIDANCE_EXERCISE_EN = {
    Unit.pronominaladverbien: {
        1: guidance_pronominaladverbien_dawort_context,
        2: guidance_pronominaladverbien_dawort_context,

        3: guidance_pronominaladverbien_dawort_context,
        4: guidance_pronominaladverbien_dawort_context,
        5: guidance_pronominaladverbien_dawort_prompt,
        6: guidance_pronominaladverbien_wowort_context,
        7: guidance_pronominaladverbien_wowort_prompt,

        8: guidance_pronominaladverbien_wowort_context,
        9: guidance_pronominaladverbien_wowort_context,
    },

    Unit.konnektoren: {
        8: guidance_konnektoren_construction_prompt,
        32: guidance_konnektoren_construction_prompt,
        60: guidance_konnektoren_construction_prompt,
    },

    Unit.artikel: {
        38: guidance_artikel_translation,
    },

    Unit.pronomen: {
        16: guidance_prompt_translation,
        19: guidance_pronomen_relative_isolation,
        20: guidance_pronomen_relative_sentences,
        21: guidance_pronomen_relative_sentences,
        22: guidance_pronomen_relative_sentences,
        23: guidance_pronomen_relative_sentences,
        24: guidance_pronomen_relative_prompt,
        25: guidance_pronomen_relative_sentences,
        26: guidance_pronomen_relative_sentences,

        27: guidance_prompt_translation,
        30: guidance_prompt_translation,

        32: guidance_pronomen_relative_sentences,
        33: guidance_pronomen_relative_sentences,
        34: guidance_pronomen_relative_sentences,

        35: guidance_prompt_translation,
        37: guidance_prompt_translation,
        39: guidance_prompt_translation,

        41: guidance_pronomen_relative_sentences,
        43: guidance_prompt_translation,
        45: guidance_prompt_translation,
    },

    Unit.komparativ_superlativ: {
        1: guidance_adjektive_comparative,
        2: guidance_adjektive_comparative,
        3: guidance_adjektive_comparative,
        4: guidance_adjektive_superlative,
        5: guidance_adjektive_superlative,
        6: guidance_adjektive_superlative,

        7: guidance_adjektive_comparative,
        8: guidance_adjektive_comparative,
        9: guidance_adjektive_comparative,
        10: guidance_adjektive_superlative,
        11: guidance_adjektive_superlative,
        12: guidance_adjektive_superlative,
    },

    Unit.adjektivdeklinationen: {
        19: guidance_adjektivdeklinationen_comparative_isolation,
        20: guidance_adjektivdeklinationen_comparative_sentences,
        21: guidance_adjektivdeklinationen_superlative_isolation,
        22: guidance_adjektivdeklinationen_superlative_sentences,
    },

    Unit.trennbare_verben: {
        1: guidance_trennbare_verben_root,
        2: guidance_trennbare_verben_prefix,
        3: guidance_trennbare_verben_no_help,

        4: guidance_trennbare_verben_root,
        5: guidance_trennbare_verben_prefix,
        6: guidance_trennbare_verben_no_help,

        7: guidance_trennbare_verben_root,
        8: guidance_trennbare_verben_root,
        9: guidance_trennbare_verben_root,
        10: guidance_trennbare_verben_root,
        11: guidance_trennbare_verben_prefix,
        12: guidance_trennbare_verben_prefix,
        13: guidance_trennbare_verben_prefix,
        14: guidance_trennbare_verben_prefix,
        15: guidance_trennbare_verben_no_help,
        16: guidance_trennbare_verben_no_help,
        17: guidance_trennbare_verben_no_help,
        18: guidance_trennbare_verben_no_help,

        19: guidance_trennbare_verben_root,
        20: guidance_trennbare_verben_root,
        21: guidance_trennbare_verben_root,
        22: guidance_trennbare_verben_root,
        23: guidance_trennbare_verben_root,
        24: guidance_trennbare_verben_root,
        25: guidance_trennbare_verben_prefix,
        26: guidance_trennbare_verben_prefix,
        27: guidance_trennbare_verben_prefix,
        28: guidance_trennbare_verben_prefix,
        29: guidance_trennbare_verben_prefix,
        30: guidance_trennbare_verben_prefix,
        31: guidance_trennbare_verben_no_help,
        32: guidance_trennbare_verben_no_help,
        33: guidance_trennbare_verben_no_help,
        34: guidance_trennbare_verben_no_help,
        35: guidance_trennbare_verben_no_help,
        36: guidance_trennbare_verben_no_help,

        37: guidance_trennbare_verben_root,
        38: guidance_trennbare_verben_root,
        39: guidance_trennbare_verben_root,
        40: guidance_trennbare_verben_root,
        41: guidance_trennbare_verben_root,
        42: guidance_trennbare_verben_root,
        43: guidance_trennbare_verben_root,
        44: guidance_trennbare_verben_root,
        45: guidance_trennbare_verben_root,
        46: guidance_trennbare_verben_root,
        47: guidance_trennbare_verben_root,
        48: guidance_trennbare_verben_root,
        49: guidance_trennbare_verben_root,
        50: guidance_trennbare_verben_root,
        51: guidance_trennbare_verben_root,
        52: guidance_trennbare_verben_root,
        53: guidance_trennbare_verben_root,
        54: guidance_trennbare_verben_root,
        55: guidance_trennbare_verben_root,
        56: guidance_trennbare_verben_root,
        57: guidance_trennbare_verben_root,
        58: guidance_trennbare_verben_root,
        59: guidance_trennbare_verben_root,
        60: guidance_trennbare_verben_root,
        61: guidance_trennbare_verben_root,
        62: guidance_trennbare_verben_root,
        63: guidance_trennbare_verben_root,
        64: guidance_trennbare_verben_root,
        65: guidance_trennbare_verben_root,
        66: guidance_trennbare_verben_root,
        67: guidance_trennbare_verben_root,
        68: guidance_trennbare_verben_root,
        69: guidance_trennbare_verben_root,
        70: guidance_trennbare_verben_prefix,
        71: guidance_trennbare_verben_prefix,
        72: guidance_trennbare_verben_prefix,
        73: guidance_trennbare_verben_prefix,
        74: guidance_trennbare_verben_prefix,
        75: guidance_trennbare_verben_prefix,
        76: guidance_trennbare_verben_prefix,
        77: guidance_trennbare_verben_prefix,
        78: guidance_trennbare_verben_prefix,
        79: guidance_trennbare_verben_prefix,
        80: guidance_trennbare_verben_prefix,
        81: guidance_trennbare_verben_prefix,
        82: guidance_trennbare_verben_prefix,
        83: guidance_trennbare_verben_prefix,
        84: guidance_trennbare_verben_prefix,
        85: guidance_trennbare_verben_prefix,
        86: guidance_trennbare_verben_prefix,
        87: guidance_trennbare_verben_no_help,
        88: guidance_trennbare_verben_no_help,
        89: guidance_trennbare_verben_no_help,
        90: guidance_trennbare_verben_no_help,
        91: guidance_trennbare_verben_no_help,
        92: guidance_trennbare_verben_no_help,
        93: guidance_trennbare_verben_no_help,
        94: guidance_trennbare_verben_no_help,
        95: guidance_trennbare_verben_no_help,
        96: guidance_trennbare_verben_no_help,
        97: guidance_trennbare_verben_no_help,
        98: guidance_trennbare_verben_no_help,
        99: guidance_trennbare_verben_no_help,
        100: guidance_trennbare_verben_no_help,
        101: guidance_trennbare_verben_no_help,
        102: guidance_trennbare_verben_no_help,
        103: guidance_trennbare_verben_no_help,
    },

    Unit.nomen_verben_verbindungen: {
        1: guidance_nomen_verben_verbindungen_nomen_isolation,
        2: guidance_nomen_verben_verbindungen_verben_isolation,
        3: guidance_nomen_verben_verbindungen_nomen_sentences,
        4: guidance_nomen_verben_verbindungen_verben_sentences,
        5: guidance_nomen_verben_verbindungen_prompt,

        6: guidance_nomen_verben_verbindungen_nomen_isolation,
        7: guidance_nomen_verben_verbindungen_verben_isolation,
        8: guidance_nomen_verben_verbindungen_nomen_sentences,
        9: guidance_nomen_verben_verbindungen_verben_sentences,
        10: guidance_nomen_verben_verbindungen_prompt,
        11: guidance_nomen_verben_verbindungen_nomen_isolation,
        12: guidance_nomen_verben_verbindungen_verben_isolation,
        13: guidance_nomen_verben_verbindungen_nomen_sentences,
        14: guidance_nomen_verben_verbindungen_verben_sentences,
        15: guidance_nomen_verben_verbindungen_prompt,
        16: guidance_nomen_verben_verbindungen_nomen_isolation,
        17: guidance_nomen_verben_verbindungen_verben_isolation,
        18: guidance_nomen_verben_verbindungen_nomen_sentences,
        19: guidance_nomen_verben_verbindungen_verben_sentences,
        20: guidance_nomen_verben_verbindungen_prompt,

        21: guidance_nomen_verben_verbindungen_nomen_isolation,
        22: guidance_nomen_verben_verbindungen_verben_isolation,
        23: guidance_nomen_verben_verbindungen_nomen_sentences,
        24: guidance_nomen_verben_verbindungen_verben_sentences,
        25: guidance_nomen_verben_verbindungen_prompt,
        26: guidance_nomen_verben_verbindungen_nomen_isolation,
        27: guidance_nomen_verben_verbindungen_verben_isolation,
        28: guidance_nomen_verben_verbindungen_nomen_sentences,
        29: guidance_nomen_verben_verbindungen_verben_sentences,
        30: guidance_nomen_verben_verbindungen_prompt,
        31: guidance_nomen_verben_verbindungen_nomen_isolation,
        32: guidance_nomen_verben_verbindungen_verben_isolation,
        33: guidance_nomen_verben_verbindungen_nomen_sentences,
        34: guidance_nomen_verben_verbindungen_verben_sentences,
        35: guidance_nomen_verben_verbindungen_prompt,
        36: guidance_nomen_verben_verbindungen_nomen_isolation,
        37: guidance_nomen_verben_verbindungen_verben_isolation,
        38: guidance_nomen_verben_verbindungen_nomen_sentences,
        39: guidance_nomen_verben_verbindungen_verben_sentences,
        40: guidance_nomen_verben_verbindungen_prompt,
    },

    Unit.konjunktiv_II: {
        1: guidance_konjunktiv_II_isolation,
        2: guidance_konjunktiv_II_prompt,

        3: guidance_konjunktiv_II_isolation,
        4: guidance_konjunktiv_II_isolation,
        5: guidance_konjunktiv_II_prompt,
        6: guidance_konjunktiv_II_prompt,

        7: guidance_konjunktiv_II_perfekt_prompt,
        8: guidance_konjunktiv_II_perfekt_prompt,
        9: guidance_konjunktiv_II_perfekt_prompt,
        10: guidance_konjunktiv_II_isolation_no_werden,
        11: guidance_konjunktiv_II_isolation_no_werden,
        12: guidance_konjunktiv_II_prompt_without_werden,
        13: guidance_konjunktiv_II_prompt_without_werden,
    },

    Unit.nomen_verben_wortstaemme: {
        1: guidance_nomen_verben_wortstaemme_verben,
        2: guidance_nomen_verben_wortstaemme_nomen,

        3: guidance_nomen_verben_wortstaemme_verben,
        4: guidance_nomen_verben_wortstaemme_nomen,
        5: guidance_nomen_verben_wortstaemme_verben,
        6: guidance_nomen_verben_wortstaemme_nomen,
        7: guidance_nomen_verben_wortstaemme_verben,
        8: guidance_nomen_verben_wortstaemme_nomen,

        9: guidance_nomen_verben_wortstaemme_verben,
        10: guidance_nomen_verben_wortstaemme_nomen,
        11: guidance_nomen_verben_wortstaemme_verben,
        12: guidance_nomen_verben_wortstaemme_nomen,
        13: guidance_nomen_verben_wortstaemme_verben,
        14: guidance_nomen_verben_wortstaemme_nomen,
        15: guidance_nomen_verben_wortstaemme_verben,
        16: guidance_nomen_verben_wortstaemme_nomen,
        17: guidance_nomen_verben_wortstaemme_verben,
        18: guidance_nomen_verben_wortstaemme_nomen,
        19: guidance_nomen_verben_wortstaemme_verben,
        20: guidance_nomen_verben_wortstaemme_nomen,
        21: guidance_nomen_verben_wortstaemme_verben,
        22: guidance_nomen_verben_wortstaemme_nomen,
        23: guidance_nomen_verben_wortstaemme_verben,
        24: guidance_nomen_verben_wortstaemme_nomen,
        25: guidance_nomen_verben_wortstaemme_verben,
        26: guidance_nomen_verben_wortstaemme_nomen,
        27: guidance_nomen_verben_wortstaemme_verben,
        28: guidance_nomen_verben_wortstaemme_nomen,

        29: guidance_nomen_verben_wortstaemme_verben,
        30: guidance_nomen_verben_wortstaemme_nomen,
        31: guidance_nomen_verben_wortstaemme_verben,
        32: guidance_nomen_verben_wortstaemme_nomen,
        33: guidance_nomen_verben_wortstaemme_verben,
        34: guidance_nomen_verben_wortstaemme_nomen,
        35: guidance_nomen_verben_wortstaemme_verben,
        36: guidance_nomen_verben_wortstaemme_nomen,
        37: guidance_nomen_verben_wortstaemme_verben,
        38: guidance_nomen_verben_wortstaemme_nomen,
        39: guidance_nomen_verben_wortstaemme_verben,
        40: guidance_nomen_verben_wortstaemme_nomen,
        41: guidance_nomen_verben_wortstaemme_verben,
        42: guidance_nomen_verben_wortstaemme_nomen,
        43: guidance_nomen_verben_wortstaemme_verben,
        44: guidance_nomen_verben_wortstaemme_nomen,
        45: guidance_nomen_verben_wortstaemme_verben,
        46: guidance_nomen_verben_wortstaemme_nomen,
        47: guidance_nomen_verben_wortstaemme_verben,
        48: guidance_nomen_verben_wortstaemme_nomen,
        49: guidance_nomen_verben_wortstaemme_verben,
        50: guidance_nomen_verben_wortstaemme_nomen,
        51: guidance_nomen_verben_wortstaemme_verben,
        52: guidance_nomen_verben_wortstaemme_nomen,
        53: guidance_nomen_verben_wortstaemme_verben,
        54: guidance_nomen_verben_wortstaemme_nomen,
        55: guidance_nomen_verben_wortstaemme_verben,
        56: guidance_nomen_verben_wortstaemme_nomen,
        57: guidance_nomen_verben_wortstaemme_verben,
        58: guidance_nomen_verben_wortstaemme_nomen,

        59: guidance_nomen_verben_wortstaemme_verben,
        60: guidance_nomen_verben_wortstaemme_nomen,
        61: guidance_nomen_verben_wortstaemme_verben,
        62: guidance_nomen_verben_wortstaemme_nomen,
        63: guidance_nomen_verben_wortstaemme_verben,
        64: guidance_nomen_verben_wortstaemme_nomen,
        65: guidance_nomen_verben_wortstaemme_verben,
        66: guidance_nomen_verben_wortstaemme_nomen,
        67: guidance_nomen_verben_wortstaemme_verben,
        68: guidance_nomen_verben_wortstaemme_nomen,
        69: guidance_nomen_verben_wortstaemme_verben,
        70: guidance_nomen_verben_wortstaemme_nomen,
        71: guidance_nomen_verben_wortstaemme_verben,
        72: guidance_nomen_verben_wortstaemme_nomen,
        73: guidance_nomen_verben_wortstaemme_verben,
        74: guidance_nomen_verben_wortstaemme_nomen,
        75: guidance_nomen_verben_wortstaemme_verben,
        76: guidance_nomen_verben_wortstaemme_nomen,
        77: guidance_nomen_verben_wortstaemme_verben,
        78: guidance_nomen_verben_wortstaemme_nomen,
        79: guidance_nomen_verben_wortstaemme_verben,
        80: guidance_nomen_verben_wortstaemme_nomen,
        81: guidance_nomen_verben_wortstaemme_verben,
        82: guidance_nomen_verben_wortstaemme_nomen,
        83: guidance_nomen_verben_wortstaemme_verben,
        84: guidance_nomen_verben_wortstaemme_nomen,
        85: guidance_nomen_verben_wortstaemme_verben,
        86: guidance_nomen_verben_wortstaemme_nomen,
        87: guidance_nomen_verben_wortstaemme_verben,
        88: guidance_nomen_verben_wortstaemme_nomen,
        89: guidance_nomen_verben_wortstaemme_verben,
        90: guidance_nomen_verben_wortstaemme_nomen,
        91: guidance_nomen_verben_wortstaemme_verben,
        92: guidance_nomen_verben_wortstaemme_nomen,
    },

    Unit.adjektive_verben_wortstaemme: {
        1: guidance_adjektive_verben_wortstaemme_adjektive,
        2: guidance_adjektive_verben_wortstaemme_verben,
        3: guidance_adjektive_verben_wortstaemme_adjektive,
        4: guidance_adjektive_verben_wortstaemme_verben,

        5: guidance_adjektive_verben_wortstaemme_adjektive,
        6: guidance_adjektive_verben_wortstaemme_verben,
        7: guidance_adjektive_verben_wortstaemme_adjektive,
        8: guidance_adjektive_verben_wortstaemme_verben,
        9: guidance_adjektive_verben_wortstaemme_adjektive,
        10: guidance_adjektive_verben_wortstaemme_verben,

        11: guidance_adjektive_verben_wortstaemme_adjektive,
        12: guidance_adjektive_verben_wortstaemme_verben,
        13: guidance_adjektive_verben_wortstaemme_adjektive,
        14: guidance_adjektive_verben_wortstaemme_verben,
        15: guidance_adjektive_verben_wortstaemme_adjektive,
        16: guidance_adjektive_verben_wortstaemme_verben,
        17: guidance_adjektive_verben_wortstaemme_adjektive,
        18: guidance_adjektive_verben_wortstaemme_verben,
        19: guidance_adjektive_verben_wortstaemme_adjektive,
        20: guidance_adjektive_verben_wortstaemme_verben,
    },

    Unit.adjektive_nomen_wortstaemme: {
        1: guidance_adjektive_nomen_wortstaemme_adjektive,
        2: guidance_adjektive_nomen_wortstaemme_nomen,
        3: guidance_adjektive_nomen_wortstaemme_adjektive,
        4: guidance_adjektive_nomen_wortstaemme_nomen,

        5: guidance_adjektive_nomen_wortstaemme_adjektive,
        6: guidance_adjektive_nomen_wortstaemme_nomen,
        7: guidance_adjektive_nomen_wortstaemme_adjektive,
        8: guidance_adjektive_nomen_wortstaemme_nomen,

        9: guidance_adjektive_nomen_wortstaemme_adjektive,
        10: guidance_adjektive_nomen_wortstaemme_nomen,
        11: guidance_adjektive_nomen_wortstaemme_adjektive,
        12: guidance_adjektive_nomen_wortstaemme_nomen,
        13: guidance_adjektive_nomen_wortstaemme_adjektive,
        14: guidance_adjektive_nomen_wortstaemme_nomen,
        15: guidance_adjektive_nomen_wortstaemme_adjektive,
        16: guidance_adjektive_nomen_wortstaemme_nomen,
        17: guidance_adjektive_nomen_wortstaemme_adjektive,
        18: guidance_adjektive_nomen_wortstaemme_nomen,
    },

    Unit.zahlen: {
        1: guidance_zahlen_number,
        2: guidance_zahlen_number,
        3: guidance_zahlen_number,
        4: guidance_zahlen_number,
        5: guidance_zahlen_number,
        6: guidance_zahlen_number,
        7: guidance_zahlen_number,
        8: guidance_zahlen_number,
        9: guidance_zahlen_time_spelled,
        10: guidance_zahlen_time_digital,

        11: guidance_zahlen_number,
        12: guidance_zahlen_number,
        13: guidance_zahlen_ordinal_isolation,
        14: guidance_zahlen_ordinal_isolation,
        15: guidance_zahlen_ordinal_isolation,
        16: guidance_zahlen_ordinal_sentence,

        17: guidance_zahlen_adverb_isolation,
        18: guidance_zahlen_adverb_sentence,
        19: guidance_zahlen_adverb_isolation,
        20: guidance_zahlen_adverb_sentence,
        21: guidance_zahlen_fraction_isolation,
        22: guidance_zahlen_fraction_sentence,

        23: guidance_zahlen_genitive_isolation,
        24: guidance_zahlen_genitive_sentence,
    },

    Unit.alpha: {
        1: guidance_konnektoren_prompt,
        2: guidance_fragen_prompt,
        3: guidance_adverbien_prompt,
        4: guidance_adverbien_prompt,

        5: guidance_konnektoren_prompt,
        6: guidance_fragen_prompt,
        7: guidance_adverbien_prompt,
        8: guidance_adverbien_prompt,
        9: guidance_adverbien_prompt,
    }
}

GUIDANCE_CATEGORY_EN = {

}