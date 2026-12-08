#!/usr/bin/env python3
"""Publish the Hawara labyrinth December 2026 update article (8 December 2026).

Idempotent. Builds the page from the Ramses II article template (same layout as
the balloon and Ramses articles), writes seo-build/hawara-update-2026-12-article.json,
registers it in travel-guide-data.js, adds a hub card + ItemList entry, a sitemap
entry, and links the August Hawara article to this update.
Does NOT run the legacy generate-travel-guide.js (it would re-serialise pages).

Run from the repository root:
    python3 seo-build/seo-2026-12/add_hawara_update.py
"""
import json, re, os, html as H

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SITE = 'https://egyptvillastours.com'
TODAY = '2026-12-08'
TODAY_LONG = '8 December 2026'
SLUG = 'hawara-labyrinth-update-december-2026'
URL = f'{SITE}/egypt-travel-guide/{SLUG}/'
ORIG_SLUG = 'hawara-labyrinth-excavation-2026'
ORIG = f'/egypt-travel-guide/{ORIG_SLUG}/'
IMG = '/optimized-assets/travel-guide/hawara-labyrinth-update-2026-12-1600.jpg'
IMG_CARD = '/optimized-assets/travel-guide/hawara-labyrinth-update-2026-12-800.webp'
WA = 'https://wa.me/201204421652'
X = lambda href, label: f'<a href="{href}" rel="noopener" target="_blank">{label}</a>'

ART = {
    'slug': SLUG,
    'title': 'Hawara Labyrinth Update: What Seven Months of Digging Has Shown',
    'seoTitle': 'Hawara Labyrinth Update (Dec 2026): Dig, Scans & Metal Object',
    'exactSeoTitle': True,
    'description': 'Seven months into the Hawara labyrinth excavation: the megalithic wall, new scan papers, the 40m metallic object and what has still not been published.',
    'dek': 'The trench is open, the wall is out and the scans are louder than ever. What has changed at Hawara since the summer — and what still hasn’t.',
    'image': IMG,
    'imageAlt': 'The eroded mudbrick pyramid of Amenemhat III at Hawara in the Fayum at sunset, with worked stone blocks in the foreground.',
    'imageCaption': 'The pyramid of Amenemhat III at Hawara. The 2026 trench lies in the labyrinth area south of it.',
    'readTime': '8 min read',
    'datePublished': TODAY,
    'dateModified': TODAY,
    'updated': TODAY,
    'sections': [],
    'tips': [
        'Hawara is in the Fayum, a day trip from Cairo — not Luxor.',
        'The active trench is not a visitor area.',
        'Treat scan claims separately from excavated finds.',
        'Pair Hawara with the Grand Egyptian Museum, then fly south to Luxor.',
    ],
    'ctaTitle': 'Add Luxor to your Egypt trip',
    'ctaBody': 'Send your dates and party size. We can arrange a West Bank stay, airport pickup and private guided days at the Valley of the Kings.',
}

BODY = f"""<p>This is a follow-up to our August report, <a href="{ORIG}">Hawara Labyrinth Excavation 2026: Walls Found Beside the Pyramid</a>. Start there for Herodotus, Petrie and the scans.</p>
<p>Three months on, the short version is this.</p>
<p>The <strong>Hawara labyrinth excavation</strong> is still running. The megalithic wall is still the headline. And there is still no published excavation report.</p>
<p>Almost everything that happened this autumn happened around the trench, not in it: new photographs, new scan papers, two hours of recordings, and a research station that so far exists only as a drawing.</p>
<p>Here is what changed — and what didn’t.</p>
<hr>
<h2>The Hawara dig started before the announcement</h2>
<p>Egypt’s Ministry of Tourism and Antiquities confirmed the fieldwork on 7 May 2026. The work did not start that day.</p>
<p>Visitors on a March 2026 tour of Hawara with Egyptian guide Mohamed Ibrahim filmed the team already at work. That footage was released in July as <em>Hawara Rising Part Two</em>, with new photographs of the wall from Yousef Sayed Bdaway, by the US-based Archaeological Rescue Foundation.</p>
<p>The Arabic-language notices from 7 May are more specific than the English coverage. They describe a mission of the <strong>Supreme Council of Antiquities</strong> and the Fayoum antiquities area, digging at the Labyrinth site to settle what is left of it. Oversight runs through Dr Hisham El-Leithy, Secretary-General of the Supreme Council; Mohamed Abdel Badie, head of the Egyptian Antiquities sector; and Dr Sami El-Derdiri, head of Middle Egypt antiquities. The mission is led by <strong>Ashraf Sobhi</strong>, Director General of Fayoum Antiquities.</p>
<p>That is a fully Egyptian, fully official chain of command. Any confirmed find will come out through it.</p>
<h2>The megalithic wall: what the photographs show</h2>
<p>The summer images show large dressed stone blocks exposed in a trench south of the pyramid, in the ground long assigned to the labyrinth.</p>
<p>Supporters call it the first wall of the lost labyrinth. More cautious writers describe the same pictures as big worked blocks in the labyrinth area — which is where you would expect them either way.</p>
<p>Both readings can be true. Petrie recorded foundations and a vast bed of stone chips here in 1888. A wall in that ground proves there is architecture below the surface. It does not yet tell you whose, how deep it goes, or whether a sealed lower level survives under it.</p>
<p>No depth, plan or date for the wall has been published.</p>
<h2>Still no Hawara excavation report</h2>
<p>This is the biggest fact of the autumn. It is also the least dramatic.</p>
<p>As of early December 2026 we can find no excavation report, no Ministry announcement of finds and no published plan of the trench. Independent Egypt guides updated in November say the same. The last official word is still the May confirmation that work had begun.</p>
<p>Silence is not a cover-up. Egyptian missions often publish months or years after a season. But it does mean every claim you will see online about what lies under Hawara — rooms, levels, objects — still comes from scans and interpretation, not from the trench.</p>
<h2>Hawara labyrinth scans: the paper trail grows</h2>
<p>While the trench went quiet, the scan argument got louder — and better documented.</p>
<ul>
<li><strong>2010 — electromagnetic survey.</strong> Geophysicists from Egypt’s National Research Institute of Astronomy and Geophysics (NRIAG), the institute behind the 2008 survey, published VLF-EM and resistivity results from the labyrinth mortuary temple area in <em>Near Surface Geophysics</em>.</li>
<li><strong>2024 — resistivity and groundwater.</strong> A Tanta University and NRIAG team surveyed the pyramid, the labyrinth area and the farmland beside it for the <em>Delta Journal of Science</em>. Their focus is water: how seepage is raising the water level under the site.</li>
<li><strong>December 2025 — satellite radar.</strong> Mark Carlotto’s paper in the <em>Journal of Scientific Exploration</em> reports radar returns on both sides of the Bahr Wahbi canal, south of the pyramid, which he reads as a possible underground structure — and perhaps a later settlement built from and over the labyrinth. Satellite radar reads only the upper layers of dry ground, so anything deep is inferred, not imaged directly.</li>
<li><strong>August 2026 — the Harrogate Recordings.</strong> More than two hours of <strong>Tim Akers</strong> walking through his 2015 satellite scan of Hawara — the source of the metallic-object claim — were released by the Archaeological Rescue Foundation.</li>
</ul>
<p>Radar engineer Filippo Biondi, whose Giza claims made headlines in 2025, has said similar geometry appears at Hawara. In June he met Louis De Cordier and the Archaeological Rescue Foundation in Bologna to discuss the Hawara mission.</p>
<p>More papers is not more proof. It is more ground that a trench can now check.</p>
<h2>The metallic object at Hawara: status unchanged</h2>
<p>This is still the question most people search for. The answer has not moved.</p>
<p>The roughly 40-metre anomaly in the 2015 satellite interpretation has not been reached, sampled or photographed. Nobody in the official mission has announced it. The new recordings explain the scan in far more detail. They do not add a single measurement from the ground.</p>
<p>Until a trench reaches that depth, the <strong>Hawara metallic object</strong> is what it was in August: a scan signature at the centre of a plan.</p>
<h2>Groundwater is the real gatekeeper</h2>
<p>Every team agrees on one thing. The water under Hawara decides how deep anyone can go.</p>
<p>The 2024 study links the rising water to surface water soaking in around the site, with cultivated land right up to its edge. The Mataha Foundation names saline groundwater and modern agriculture as active threats. The Archaeological Rescue Foundation’s plan, published in early 2026, proposes diversion channels, planting and controlled pumping to bring the level down.</p>
<p>None of that has been announced as started. Without it, a deep dig risks flooding the very chambers it is looking for.</p>
<h2>A field station that exists only as a drawing</h2>
<p>In August, Louis De Cordier — who led the 2008 Mataha expedition and now runs the Mataha Foundation’s <em>Mission Hawara</em> — proposed a <strong>Hawara Field Research Station</strong>: a mobile on-site base for field archaeology, geophysics, remote sensing, AI and conservation, built to move to other sites later.</p>
<p>The images circulating online are AI-rendered concepts. There is no building at Hawara. Treat it as a proposal, not news from the site.</p>
<h2>Hawara labyrinth: August vs December 2026</h2>
<table>
<thead><tr><th scope="col"></th><th scope="col">August 2026</th><th scope="col">December 2026</th></tr></thead>
<tbody>
<tr><th scope="row">Excavation</th><td>Official dig confirmed 7 May; megalithic wall exposed</td><td>Same trench and wall; on-site footage shows work under way in March</td></tr>
<tr><th scope="row">Excavation report</th><td>None</td><td>Still none</td></tr>
<tr><th scope="row">Metallic object</th><td>Scan signature, not dug</td><td>Unchanged</td></tr>
<tr><th scope="row">Scans</th><td>Mataha 2008, Merlin Burrows 2015</td><td>Plus the 2010 and 2024 geophysics papers, Carlotto’s radar paper and the Harrogate Recordings</td></tr>
<tr><th scope="row">Groundwater</th><td>Main obstacle</td><td>Still the main obstacle; drainage proposed, not announced</td></tr>
<tr><th scope="row">New proposals</th><td>—</td><td>Hawara Field Research Station (concept only)</td></tr>
</tbody>
</table>
<h2>What to watch for next</h2>
<ol>
<li>A Ministry statement or season report giving a plan, depth and date for the wall.</li>
<li>Any announced drainage or pumping at the site.</li>
<li>A trench going below the first course of blocks.</li>
<li>Anything at all from the centre of the scanned plan.</li>
</ol>
<p>We will update this page when any of them happens.</p>
<h2>Visiting Hawara in 2027</h2>
<p>Hawara is open as an archaeological site in the Fayum. Recent guides list tickets from EGP 150 for foreign adults and hours of about 8am–5pm, and say the pyramid’s flooded interior is closed. Confirm on the day. The trench is a working excavation, not a visitor area.</p>
<p>The Fayum is a day trip from Cairo. If Hawara is part of a bigger trip, pair it with the Grand Egyptian Museum, then fly or take the train south to Luxor for the Valley of the Kings. Our <a href="/egypt-travel-guide/grand-egyptian-museum-luxor-itinerary-2026-27/">Cairo, GEM and Luxor itinerary</a> shows how the days fit together.</p>
<h2>FAQ: the Hawara labyrinth in December 2026</h2>
<h3>Has the Hawara labyrinth been found?</h3>
<p>Large worked stones and walling have been exposed in a 2026 trench beside the pyramid. No complete labyrinth, no lower level and no excavation report have been published.</p>
<h3>When did the Hawara excavation start?</h3>
<p>On-site footage shows work under way in March 2026. Egypt’s Ministry of Tourism and Antiquities confirmed the fieldwork on 7 May 2026.</p>
<h3>Who is excavating Hawara?</h3>
<p>An Egyptian mission of the Supreme Council of Antiquities and the Fayoum antiquities area, led by Ashraf Sobhi, Director General of Fayoum Antiquities. Foundations such as Mataha and the Archaeological Rescue Foundation campaign and share updates; confirmed finds will come from the Ministry.</p>
<h3>Has the metallic object under Hawara been found?</h3>
<p>No. It is an anomaly in a 2015 satellite-scan interpretation. Nothing has been excavated at the centre of the scanned plan.</p>
<h3>Who is Tim Akers?</h3>
<p>The analyst behind the 2015 Merlin Burrows satellite scan of Hawara, which described a large buried rectangle with a central metallic anomaly of about 40 metres. His full account was released as the Harrogate Recordings in August 2026.</p>
<h3>Why is the Hawara dig so slow?</h3>
<p>Groundwater. The water level under the site is high and rising, and deep work needs it brought down first.</p>
<h3>Can I visit the Hawara excavation?</h3>
<p>You can visit the Hawara site and pyramid. The active trench is controlled by Egyptian antiquities and is not open to visitors.</p>
<h2>Plan the rest of your Egypt trip</h2>
<p>Hawara is in the Fayum, not Luxor. When you continue south, stay on Luxor’s West Bank, about 15 minutes from the Valley of the Kings and the balloon take-off. <a href="/villas/">Compare our Luxor villas</a> or <a href="/tours/">add a private tour to your stay</a>. <a href="{WA}">Message us on WhatsApp</a> to check availability.</p>
<section class="sources"><h2>Sources and further reading</h2><ul>
<li><a href="{ORIG}">Royal Nile Villas: Hawara Labyrinth Excavation 2026 — Walls Found Beside the Pyramid</a> (31 August 2026)</li>
<li>{X('https://www.youm7.com/story/2026/5/7/%D8%AD%D9%81%D8%A7%D8%A6%D8%B1-%D9%81%D9%89-%D9%85%D9%86%D8%B7%D9%82%D8%A9-%D9%87%D9%88%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D8%A3%D8%AB%D8%B1%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D9%81%D9%8A%D9%88%D9%85/7405509', 'Youm7: Excavations at the Hawara archaeological area in Fayoum')} (Arabic, 7 May 2026)</li>
<li>{X('https://www.vetogate.com/5650671', 'Vetogate: Fayoum Antiquities — excavations continue at Hawara to reveal the Labyrinth')} (Arabic, 7 May 2026)</li>
<li>{X('https://archaeologicalrescue.org/category/current-projects/', 'Archaeological Rescue Foundation: Hawara Updates 1–4')} (May–August 2026)</li>
<li>{X('https://doi.org/10.3997/1873-0604.2010004', 'Khalil, Massoud et al.: VLF-EM study of the labyrinth mortuary temple complex at Hawara')}, <em>Near Surface Geophysics</em> 8 (2010)</li>
<li>{X('https://djs.journals.ekb.eg/article_396440.html', 'Elshazly, Massoud et al.: Archaeological prospection and groundwater hazard assessment of the Hawara Pyramid')}, <em>Delta Journal of Science</em> 49(2) (2024)</li>
<li>{X('https://doi.org/10.31275/20253579', 'Carlotto: Space-based ground penetrating radar imaging of a possible underground structure at Hawara')}, <em>Journal of Scientific Exploration</em> 39(4) (December 2025)</li>
<li>{X('https://www.matahafoundation.org/', 'Mataha Foundation: Mission Hawara')}</li>
</ul></section>
<p><em>Published {TODAY_LONG}. Seven months in: the trench is open. The wall is out. The report, the water and the object are still waiting.</em></p>
"""
ART['bodyHtml'] = BODY
ART['whatsappMessage'] = 'Hello, I read your Hawara labyrinth update and would like to plan a Luxor stay.'


def rd(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def wr(p, s):
    open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(s)


def must_sub(pattern, repl, s, count=1, flags=re.S):
    new, n = re.subn(pattern, lambda m: repl, s, count=count, flags=flags)
    assert n == count, f'pattern not found: {pattern[:60]}'
    return new


# 1. JSON + data registry
json.dump(ART, open(os.path.join(ROOT, 'seo-build/hawara-update-2026-12-article.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
data = rd('seo-build/travel-guide-data.js')
if 'hawara-update-2026-12-article.json' not in data:
    data = data.replace("const ARTICLES = [\n", "const ARTICLES = [\n  require('./hawara-update-2026-12-article.json'),\n", 1)
    assert 'hawara-update-2026-12-article.json' in data
    wr('seo-build/travel-guide-data.js', data)

# 2. Article page from the Ramses II template
tpl = rd('egypt-travel-guide/ramses-ii-statues-discovery-luxor/index.html')
e = H.escape
t, d = e(ART['seoTitle'], quote=True), e(ART['description'], quote=True)
img_abs = SITE + IMG
page = tpl
page = must_sub(r'<title>.*?</title><meta content="[^"]*" name="description"/><link href="[^"]*" rel="canonical"/>',
                f'<title>{t}</title><meta content="{d}" name="description"/><link href="{URL}" rel="canonical"/>', page)
page = must_sub(r'<meta content="[^"]*" property="og:title"/>.*?property="og:image:alt"/>',
                f'<meta content="{t}" property="og:title"/><meta content="{d}" property="og:description"/><meta content="{URL}" property="og:url"/><meta content="{img_abs}" property="og:image"/><meta content="1600" property="og:image:width"/><meta content="900" property="og:image:height"/><meta content="{e(ART["imageAlt"], quote=True)}" property="og:image:alt"/>', page)
page = must_sub(r'<meta content="[^"]*" name="twitter:title"/>.*?name="twitter:image"/>',
                f'<meta content="{t}" name="twitter:title"/><meta content="{d}" name="twitter:description"/><meta content="{img_abs}" name="twitter:image"/>', page)
ld = [
    {"@context": "https://schema.org", "@type": "Article", "headline": ART['title'], "description": ART['description'],
     "image": img_abs, "datePublished": TODAY, "dateModified": TODAY,
     "author": {"@type": "Organization", "name": "Royal Nile Villas"},
     "publisher": {"@type": "Organization", "name": "Royal Nile Villas", "url": SITE, "@id": SITE + "/#organization"},
     "mainEntityOfPage": URL,
     "isBasedOn": SITE + ORIG,
     "about": [{"@type": "Place", "name": "Hawara", "sameAs": "https://en.wikipedia.org/wiki/Hawara"},
               {"@type": "Place", "name": "Labyrinth of Egypt", "sameAs": "https://en.wikipedia.org/wiki/Labyrinth_of_Egypt"},
               {"@type": "Person", "name": "Amenemhat III", "sameAs": "https://en.wikipedia.org/wiki/Amenemhat_III"}]},
    {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Egypt Travel Guide", "item": SITE + "/egypt-travel-guide/"},
        {"@type": "ListItem", "position": 3, "name": ART['title'], "item": URL}]},
]
page = must_sub(r'<script type="application/ld\+json">.*?</script>',
                '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', page)
page = must_sub(r'<img alt="[^"]*" class="ev-hero-image"[^>]*/>',
                f'<img alt="{e(ART["imageAlt"], quote=True)}" class="ev-hero-image" decoding="async" fetchpriority="high" height="900" src="{IMG}" width="1600"/>', page)
page = must_sub(r'<span class="kicker">Egypt Travel Guide · [^<]*</span><h1>.*?</h1><p class="dek">.*?</p><p class="meta">.*?</p>',
                f'<span class="kicker">Egypt Travel Guide · {ART["readTime"]}</span><h1>{e(ART["title"])}</h1><p class="dek">{e(ART["dek"])}</p><p class="meta">Published {TODAY_LONG} · Updated {TODAY_LONG}</p>', page)
page = must_sub(r'› Ramses II statues found</nav>', '› Hawara labyrinth update</nav>', page)
page = must_sub(r'<div class="article-body">.*?<a class="back" href="/egypt-travel-guide/">',
                f'<div class="article-body"><p><em>{e(ART["imageCaption"])}</em></p>{BODY}<a class="back" href="/egypt-travel-guide/">', page)
tips = ''.join(f'<li>{e(x)}</li>' for x in ART['tips'])
wa_text = 'Hello%2C%20I%20read%20your%20Hawara%20labyrinth%20update%20and%20would%20like%20to%20plan%20a%20Luxor%20stay.'
page = must_sub(r'<aside class="aside">.*?</aside>',
                f'<aside class="aside"><section class="aside-card"><span class="kicker">Before you go</span><ul class="tips">{tips}</ul></section><section class="aside-card cta"><h2>{e(ART["ctaTitle"])}</h2><p>{e(ART["ctaBody"])}</p><a class="btn" href="{WA}?text={wa_text}" rel="noopener" target="_blank">Check availability →</a></section></aside>', page)
for leftover in ('Ramses', 'Ramesses', 'ramses-ii', 'Behbeit', 'Nefertari'):
    assert leftover not in page, 'template leftover: ' + leftover
os.makedirs(os.path.join(ROOT, f'egypt-travel-guide/{SLUG}'), exist_ok=True)
wr(f'egypt-travel-guide/{SLUG}/index.html', page)

# 3. Hub card + ItemList
hub = rd('egypt-travel-guide/index.html')
if SLUG not in hub:
    card = (f'<a class="card" href="/egypt-travel-guide/{SLUG}/"><img alt="The pyramid of Amenemhat III at Hawara at sunset" loading="lazy" '
            f'src="{IMG_CARD}" width="800" height="450"/><div class="card-content">'
            f'<span class="kicker">{TODAY_LONG} · {ART["readTime"]}</span><h2>{e(ART["title"])}</h2><p>{e(ART["dek"])}</p><span class="read">Read article →</span></div></a>')
    hub = must_sub(r'<div class="cards">', '<div class="cards">' + card, hub)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', hub, re.S)
    items = json.loads(m.group(1))
    lst = next(x for x in items if x.get('@type') == 'ItemList')
    lst['itemListElement'].insert(0, {"@type": "ListItem", "position": 1, "name": ART['title'], "url": URL})
    for i, it in enumerate(lst['itemListElement'], 1):
        it['position'] = i
    hub = hub[:m.start(1)] + json.dumps(items, ensure_ascii=False) + hub[m.end(1):]
    wr('egypt-travel-guide/index.html', hub)

# 4. Link the August article to this update (and record the modification)
orig_path = f'egypt-travel-guide/{ORIG_SLUG}/index.html'
orig = rd(orig_path)
if SLUG not in orig:
    note = (f'<p class="update-note"><strong>December 2026 update:</strong> seven months into the dig, '
            f'there is still no excavation report and the metallic object has not been reached. '
            f'<a href="/egypt-travel-guide/{SLUG}/">Read what has changed since August →</a></p>\n')
    first = '<p>After years of denials, the <strong>Hawara labyrinth</strong> is being excavated.</p>'
    orig = must_sub(re.escape(first), note + first, orig)
    orig = must_sub(r'This page will be updated as the Hawara labyrinth excavation publishes new official finds\.',
                    f'Latest: <a href="/egypt-travel-guide/{SLUG}/">our December 2026 Hawara update</a>. This page will be updated as the Hawara labyrinth excavation publishes new official finds.', orig)
    orig = must_sub(r'<p class="meta">Published 2026-08-31 · Updated 2026-08-31</p>',
                    f'<p class="meta">Published 2026-08-31 · Updated {TODAY}</p>', orig)
    orig = must_sub(r'"dateModified": "2026-08-31"', f'"dateModified": "{TODAY}"', orig)
    if '.update-note{' not in orig:
        orig = must_sub(r'</style>', '.update-note{border-left:3px solid var(--primary);background:var(--bg-warm);padding:14px 18px;border-radius:0 12px 12px 0}.update-note a{color:var(--primary);text-decoration:underline;text-underline-offset:4px}</style>', orig)
    wr(orig_path, orig)

# 5. Sitemap
sm = rd('sitemap.xml')
if SLUG not in sm:
    hub_entry = re.search(r'<url><loc>https://egyptvillastours.com/egypt-travel-guide/</loc><lastmod>[^<]*</lastmod>(.*?)</url>', sm)
    assert hub_entry
    new_hub = f'<url><loc>{SITE}/egypt-travel-guide/</loc><lastmod>{TODAY}</lastmod>{hub_entry.group(1)}</url>'
    new_art = f'\n<url><loc>{URL}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>'
    sm = sm.replace(hub_entry.group(0), new_hub + new_art, 1)
    sm = re.sub(r'(<loc>https://egyptvillastours.com/egypt-travel-guide/hawara-labyrinth-excavation-2026/</loc><lastmod>)[^<]*', r'\g<1>' + TODAY, sm, count=1)
    wr('sitemap.xml', sm)
print('Hawara update article ready:', URL)
