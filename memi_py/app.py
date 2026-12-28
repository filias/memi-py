"""memi pyrenees — practise your memory of the Pyrenees."""

import os

from memi_engine import MemiConfig, create_app

import memi_py.providers  # noqa: F401  (import registers the providers)
from memi_py.descriptions import DESCRIPTIONS

# The home card: "pick a category" with a map above it, as in the other
# editions. static/map-pyrenees.png: the range's high ground, traced from
# Wikimedia Commons' "Pyrenees topographic map-en.svg" by Eric Gaba (Sting),
# derivative by RedWolf, CC BY-SA 3.0, in one colour. Credited on the about
# page, as the licence asks.
HOME_CARD_HTML = """
<style>
    #status.home { width: 100%; text-align: center; }
    #status .home-map, #done-art .home-map { display: block; max-width: 80%; max-height: calc(min(500px, 90vw) * 0.6); margin: 0 auto 1.5rem; }
</style>
<script>
(function () {
    var status = document.getElementById('status');
    if (status && status.textContent.trim() === 'pick a category') {
        status.classList.add('home');
        status.insertAdjacentHTML('afterbegin', '<img class="home-map" src="/static/map-pyrenees.png" alt="The Pyrenees">');
    }
})();
</script>
"""

config = MemiConfig(
    done_html='<img class="home-map" src="/static/map-pyrenees.png" alt="The Pyrenees">',
    analytics_html=(
        '<script data-goatcounter="https://memi-py.goatcounter.com/count"'
        ' async src="//gc.zgo.at/count.js"></script>'
    ) + HOME_CARD_HTML,
    title="memi pyrenees",
    subtitle="name the peaks, wildlife and lakes",
    # Search and link previews (see memi_engine/seo.py): what Google shows
    # for the home page and for each category's landing page.
    description="Free picture quiz about the Pyrenees: name the peaks, lakes, valleys, passes, parks, wildlife and plants of France, Spain and Andorra.",
    home_title="memi pyrenees — picture quiz: peaks, lakes and wildlife",
    category_title="{category} picture quiz — {title}",
    category_description="{category}: {count} cards to name from memory. {description}",
    category_intro="{count} cards in this category. Look at each picture and try to name it before you reveal the answer.",
    category_descriptions=DESCRIPTIONS,
    # IndexNow (Bing and others): public by design, served at /<key>.txt.
    indexnow_key="1b0213ab077d4c96906655385846cb2a",
    wikipedia_lang="en",
    # Details panel beside the card on reveal: the Wikipedia intro and a map.
    layout="enriched",
    favicon_color="#2f6b3d",
    sponsor_url="https://github.com/sponsors/filias",
    sponsor_text="sponsor",
    # The memi.games landing page, then every other public edition (memi
    # mallorca is private), in the landing page's order.
    related_sites=[
        {"name": "memi.games", "url": "https://memi.games"},
        {"name": "memi world", "url": "https://world.memi.games"},
        {"name": "memi portugal", "url": "https://pt.memi.games"},
        {"name": "memi lisboa", "url": "https://lx.memi.games"},
        {"name": "memi slovensko", "url": "https://sk.memi.games"},
        {"name": "memi united states", "url": "https://us.memi.games"},
        {"name": "memi kraków", "url": "https://kr.memi.games"},
        {"name": "memi romania", "url": "https://ro.memi.games"},
    ],
    about_html="""
        <p>memi pyrenees is a memory practice game about the Pyrenees &mdash;
        the mountain range straddling France, Spain and Andorra. Peaks,
        wildlife, lakes, valleys and passes: there's always something to
        remember.</p>

        <h2>How to play</h2>
        <p>Pick a category, look at the image, and try to name it before
        revealing the answer. No accounts, no scores, no time limits.</p>
        <ul>
            <li><strong>clues:</strong> toggle progressive letter hints.</li>
            <li><strong>know more:</strong> appears on reveal and opens the
            Wikipedia article for the item.</li>
            <li><strong>report:</strong> flag a card if the image doesn't match
            the answer.</li>
        </ul>

        <h2>Why it works</h2>
        <p>This is a simple form of <em>active recall</em> &mdash; pulling a
        name out of memory instead of re-reading it. Retrieval practice builds
        more durable memory than re-exposure alone, and because each prompt is a
        picture it also leans on the <em>picture superiority effect</em>. Short,
        frequent sessions beat long ones.</p>

        <p>Map on the home page:
        <a href="https://commons.wikimedia.org/wiki/File:Pyrenees_topographic_map-en.svg">Pyrenees
        topographic map</a> by Eric Gaba (Sting) and RedWolf, Wikimedia Commons,
        <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>
        (its high ground, traced).</p>
    """,
)

instance_static = os.path.join(os.path.dirname(__file__), "..", "static")
app = create_app(config, instance_static=instance_static)

if __name__ == "__main__":
    app.run(debug=True, port=8090)
