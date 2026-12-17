"""memi pyrenees — practise your memory of the Pyrenees."""

from memi_engine import MemiConfig, create_app

import memi_py.providers  # noqa: F401  (import registers the providers)

config = MemiConfig(
    default_category="landscapes:peaks",
    analytics_html=(
        '<script data-goatcounter="https://memi-py.goatcounter.com/count"'
        ' async src="//gc.zgo.at/count.js"></script>'
    ),
    title="memi pyrenees",
    subtitle="name the peaks, wildlife and lakes",
    # Search and link previews (see memi_engine/seo.py): what Google shows
    # for the home page and for each category's landing page.
    description="Free picture quiz about the Pyrenees: name the peaks, lakes, valleys, passes, parks, wildlife and plants of France, Spain and Andorra.",
    home_title="memi pyrenees — picture quiz: peaks, lakes and wildlife",
    category_title="{category} picture quiz — {title}",
    category_description="{category}: {count} cards to name from memory. {description}",
    category_intro="{count} cards in this category. Look at each picture and try to name it before you reveal the answer.",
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
    """,
)

app = create_app(config)

if __name__ == "__main__":
    app.run(debug=True, port=8090)
