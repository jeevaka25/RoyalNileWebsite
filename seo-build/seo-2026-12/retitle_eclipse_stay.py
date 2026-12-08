#!/usr/bin/env python3
"""Retitle the eclipse where-to-stay guide for 'hotels luxor august 2027' searches (8 December 2026).

GSC Nov 2026: page 6 clicks / 705 impressions / pos 8.4; queries such as
"hotels luxor egypt august 2027" (pos 9.7), "luxor egypt hotels august 2027" (10.6),
"luxor eclipse 2027 hotels" (7.5). Idempotent targeted string edits; also updates the
title sources (content.json, tuneup.py, travel-guide-data.js) so later scripts keep it.
Run from the repository root: python3 seo-build/seo-2026-12/retitle_eclipse_stay.py
"""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SLUG = 'where-to-stay-luxor-solar-eclipse-2027'
PAGE = f'egypt-travel-guide/{SLUG}/index.html'
TODAY, TODAY_LONG = '2026-12-08', '8 December 2026'
OLD_T, NEW_T = 'Luxor Eclipse 2027 Hotels & Where to Stay | Royal Nile', 'Luxor Hotels for the August 2027 Eclipse: Where to Stay'
OLD_H, NEW_H = ('Where to Stay in Luxor for the 2027 Solar Eclipse: West Bank, East Bank or Nile Cruise?',
                'Where to Stay in Luxor for the August 2027 Eclipse: Hotels, Villas or a Nile Cruise?')
OLD_D = 'Where to stay in Luxor for the August 2, 2027 total solar eclipse, comparing West Bank villas, East Bank hotels, cruises and viewing logistics.'
NEW_D = 'Luxor hotels for the 2 August 2027 total solar eclipse: East Bank hotels, West Bank villas or a Nile cruise, and how to book before rooms sell out.'
PAIRS = [(OLD_T, NEW_T), (OLD_T.replace('&', '&amp;'), NEW_T), (OLD_H, NEW_H), (OLD_D, NEW_D)]
FILES = [PAGE, 'egypt-travel-guide/index.html', 'egypt-travel-guide/luxor-eclipse-2027-tour-itinerary/index.html',
         'seo-build/travel-guide-data.js', 'seo-build/seo-2026-10/content.json', 'seo-build/seo-2026-09/tuneup.py']

def rw(p, fn):
    f = os.path.join(ROOT, p); s = open(f, encoding='utf-8').read(); n = fn(s)
    if n != s: open(f, 'w', encoding='utf-8').write(n); print('updated', p)

for p in FILES:
    def fn(s):
        for a, b in PAIRS: s = s.replace(a, b)
        return s
    rw(p, fn)

def page_dates(s):
    s = re.sub(r'(<p class="meta">Published 2026-08-07 · Updated )[^<]*(</p>)', r'\g<1>' + TODAY_LONG + r'\2', s, count=1)
    return re.sub(r'"dateModified": *"[^"]*"', f'"dateModified": "{TODAY}"', s, count=1)
rw(PAGE, page_dates)
rw('sitemap.xml', lambda s: re.sub(r'(<loc>https://egyptvillastours.com/egypt-travel-guide/' + SLUG + r'/</loc><lastmod>)[^<]*', r'\g<1>' + TODAY, s, count=1))

page = open(os.path.join(ROOT, PAGE), encoding='utf-8').read()
assert f'<title>{NEW_T}</title>' in page and NEW_H in page and NEW_D in page and OLD_D not in page
print('ok')
