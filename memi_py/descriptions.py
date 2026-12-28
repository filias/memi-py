"""What each category is, for its landing page, side panel and search snippet.

Read by MemiConfig(category_descriptions=...). Each says what the card shows
and what to answer, with a few of the names people search for; {count} is the
category's size, kept current by the engine. Under ~160 characters, so the
search snippet shows it whole.
"""

DESCRIPTIONS = {
    # -- Landscapes --
    "landscapes:lakes": "Name {count} Pyrenean lakes from a photo, from Lac de Gaube and Lac d'Oô to the Estany de Sant Maurici and Lac Bleu de Bigorre.",
    "landscapes:passes": "Name {count} mountain passes of the Pyrenees from a photo, from the Col du Tourmalet and Col d'Aubisque of the Tour de France to the Somport.",
    "landscapes:peaks": "Name {count} great Pyrenean peaks from a photo, from Aneto, the highest, to Monte Perdido, Vignemale, Pic du Midi d'Ossau and Canigou.",
    "landscapes:valleys": "Name {count} valleys of the Pyrenees from a photo, from the Ordesa and Aran valleys to the Ossau Valley and Benasque.",
    # -- Wildlife --
    "life:animals": "Name {count} animals of the high Pyrenees from photos, from the Pyrenean chamois and the marmot to the bearded vulture and the brown bear.",
    "life:butterflies": "Name {count} butterflies of the Pyrenees from photos, from the Apollo and the swallowtail to the Camberwell beauty and the Gavarnie blue.",
    "life:plants": "Name {count} mountain plants of the Pyrenees from photos, from the Pyrenean saxifrage and Pyrenean lily to edelweiss and the trumpet gentian.",
    # -- Parks --
    "parks:Aigüestortes": "Name {count} peaks, lakes and valleys of Aigüestortes i Estany de Sant Maurici National Park, from Els Encantats to the Vall de Boí.",
    "parks:Guara": "Name {count} villages and landmarks of the Sierra y Cañones de Guara Natural Park, from Alquézar and Rodellar to the Salto de Bierge.",
    "parks:Ordesa y Monte Perdido": "Name {count} landmarks of Ordesa y Monte Perdido National Park, from Monte Perdido and the Brèche de Roland to the Cola de Caballo and Torla.",
    "parks:Posets-Maladeta": "Name {count} peaks and landmarks of Posets-Maladeta Natural Park, from Aneto and its glacier to Posets, Maladeta and La Renclusa.",
    "parks:Pyrénées": "Name {count} landmarks of the Pyrenees National Park in France, from the Cirque de Gavarnie and Vignemale to Pont d'Espagne and Lac de Gaube.",
    "parks:the parks": "Name {count} national and natural parks of the Pyrenees, from Ordesa y Monte Perdido and Aigüestortes to the Pyrenees National Park in France.",
}
