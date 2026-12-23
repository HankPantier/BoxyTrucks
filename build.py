#!/usr/bin/env python3
"""Build the BoxyTrucks static prototype from data/ into site/.

data/<family>.json            family landing + the family's flagship example page
data/pages/<family>/<gen>.json  a full guide for any other generation
data/resources/<family>.json    YouTube / Instagram / forums / other references
"""
import datetime
import json, subprocess
import os
from collections import defaultdict
import re
from urllib.parse import quote_plus
from pathlib import Path
from markupsafe import Markup, escape
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).parent
DATA = ROOT / 'data'
SITE = ROOT / 'site'

SITE_URL = 'https://boxytrucks.com/'
SUBMIT_EMAIL = 'boxytrucks@gmail.com'
RIG_ENDPOINT = 'https://boxytrucks-rigs.vercel.app/api/rig'  # rig-api/ on Vercel (Hank, Nov 5, 2026); replaced FormSubmit
# TODO: Google Analytics — paste the GA4 measurement ID (G-XXXXXXX) here to enable tracking on every page.
# Newsletter: paste the provider's form action once an account exists, e.g. Buttondown
# 'https://buttondown.com/api/emails/embed-subscribe/<username>' (field 'email'). Empty = sign-up hidden.
NEWSLETTER = {'provider': 'kit', 'action': 'https://app.kit.com/forms/10110095/subscriptions', 'field': 'email_address'}
GA_MEASUREMENT_ID = 'G-XHC493ES9X'
SITE_NAME = 'BoxyTrucks'
INSTAGRAM_URL = 'https://www.instagram.com/boxytrucks/'
X_URL = 'https://x.com/boxytrucks'
YOUTUBE_URL = 'https://www.youtube.com/@BoxyTrucks'
TIKTOK_URL = 'https://www.tiktok.com/@boxytrucks'
LAUNCH_DATE = '2026-10-22'
PERSON = {'@type': 'Person', 'name': 'Hank', 'url': 'https://boxytrucks.com/about/', 'jobTitle': 'Founder and editor, BoxyTrucks'}
PUBLISHER = {'@type': 'Organization', 'name': 'BoxyTrucks', 'url': 'https://boxytrucks.com/', 'logo': {'@type': 'ImageObject', 'url': 'https://boxytrucks.com/img/logo.png', 'width': 512, 'height': 512}, 'sameAs': ['https://www.instagram.com/boxytrucks/', 'https://x.com/boxytrucks', 'https://www.youtube.com/@BoxyTrucks', 'https://www.tiktok.com/@boxytrucks']}

SEARCH_NAMES = json.loads((Path(__file__).parent / 'data' / 'search_names.json').read_text())
BEST_Q_EARLY = re.compile(r'best (model )?years?|which years?|years? (to|should I) (buy|avoid)', re.I)
TIRE_Q = re.compile(r'biggest tire|largest tire|tire (size|fit)', re.I)
REGEAR_Q = re.compile(r're-?gear|gear ratio', re.I)
PROBLEM_Q = re.compile(r'problem|reliab|avoid|issue|fail|break|rust|leak|worry|weak|known|deal with|due', re.I)
TITLE_OVERRIDES = {'hummer/h1': "Hummer H1 (1992–2006): Buyer's Guide, Prices & Problems"}


def sname(fs, g, fallback=''):
    return SEARCH_NAMES['gens'].get(f'{fs}/{g["slug"] if isinstance(g, dict) else g}') or fallback


def fname(fs, short=False):
    return SEARCH_NAMES['family_short' if short else 'family'].get(fs, '')


def syears(y):
    """'1990–1997' -> '1990–97'; '2025–present' kept; anything messier -> leading range or ''."""
    m = re.match(r'\s*(\d{4})\s*[–-]\s*(\d{4}|present)', str(y or ''))
    if not m:
        m2 = re.match(r'\s*(\d{4})', str(y or ''))
        return ''
    a, b = m.group(1), m.group(2)
    if b == 'present':
        return f'{a}–present'
    return f'{a}–{b[2:]}' if a[:2] == b[:2] else f'{a}–{b}'


DESC_OVERRIDE = {
    'models/suzuki/jimny-jb74/tires.html': 'Biggest tire (tyre) size on a Suzuki Jimny JB74 (2018–present): stock 215/75R15, what fits with a lift, bolt pattern, offset and the lift kits that work.',
    'repairs/lexus/gx550/12v-battery-test-jump-start-or-replace.html': 'Where the Lexus GX 550 12V battery is (under the engine compartment cover), how to jump-start it, and the LN4, 80 Ah, 689 CCA battery to replace it with.',
    'models/lexus/lx470/years.html': 'Best Lexus LX 470 years: 2003–05 (five-speed automatic, new dash). Cheaper runner-up: 2000–02. 2006–07 add VVT-i but a costly air-injection system.',
    'models/unimog/unimog-u1300l/specs.html': 'Unimog U1300L (435) fluids: gearbox 75W-85 GL-4 to MB 235.4 (ex-Bundeswehr: 10W engine oil, MB 231.3); diffs GL-5 75W-90, about 2.5 L each.',
}


def fit_title(*cands, brand=True):
    """First candidate within 60 chars, with ' | BoxyTrucks' appended when that still fits."""
    for c in cands:
        if c and len(c) <= 60:
            return f'{c} | BoxyTrucks' if brand and len(c) + 13 <= 60 else c
    c = cands[-1]
    return c[:60].rsplit(' ', 1)[0]


def fit_desc(t):
    return t if len(t) <= 158 else t[:157].rsplit(' ', 1)[0].rstrip(',;:') + '…'


def repair_title(slug, gs, rt, model):
    sn = sname(slug, gs) or model
    t = re.sub(r'\s*\([^)]*\)', '', rt).strip().rstrip('.')
    for c in (f'{sn}: {t} (DIY Guide)', f'{sn}: {t}'):
        if len(c) <= 60:
            return c
    room = 60 - len(sn) - 2
    if room < 18:
        sn, room = sn.split(' (')[0], 60 - len(sn.split(' (')[0]) - 2
    words, out = t.split(), ''
    for w in words:
        if len(out) + len(w) + 1 > room:
            break
        out = f'{out} {w}'.strip()
    out = re.sub(r'(?:\s+(?:and|or|the|a|an|of|to|on|for|with|at|in|from|&|/|–|-))+$', '', out).rstrip(',;:')
    return f'{sn}: {out}'


def gen_title(slug, g, fam, page):
    if f'{slug}/{g["slug"]}' in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[f'{slug}/{g["slug"]}']
    sn = sname(slug, g) or mlabel(fam['maker'], page.get('title') or g['name'])
    y = syears(g.get('years'))
    yy = f' ({y})' if y else ''
    return fit_title(f"{sn}{yy} Buyer's Guide & Problems", f"{sn}{yy} Buyer's Guide", f"{sn} Buyer's Guide & Problems", f"{sn} Buyer's Guide")


def yjoin(ys, n=3):
    """Compact list of flagged years for titles/descriptions: '2002, 2004–06 and 2008'."""
    out = []
    for y in ys[:n]:
        y = re.sub(r'\b(\d{2})(\d{2})\s*[–-]\s*\1(\d{2})\b', r'\1\2–\3', str(y).strip())
        if y not in out: out.append(y)
    return ', '.join(out[:-1]) + ' and ' + out[-1] if len(out) > 1 else (out[0] if out else '')


def gen_desc(slug, g, fam, page, x):
    sn = sname(slug, g) or mlabel(fam['maker'], page.get('title') or g['name'])
    rng = ((x or {}).get('values') or {}).get('ranges') or []
    drv = next((r['range'] for r in rng if 'driver' in r.get('cond', '').lower()), rng[1]['range'] if len(rng) > 1 else (rng[0]['range'] if rng else ''))
    y = syears(g.get('years')) or g.get('years', '')
    tl = (x or {}).get('timeline') or []
    buy = yjoin([t['year'] for t in tl if t.get('flag') == 'buy'], 2)
    avoid = yjoin([t['year'] for t in tl if t.get('flag') == 'avoid'], 2)
    if buy or avoid:
        verdict = ' '.join(filter(None, [f'Best years: {buy}.' if buy else '', f'Avoid: {avoid}.' if avoid else '']))
        return fit_desc(f"{sn} ({y}). {verdict} Common problems and fixes, " + (f"prices ({drv} for a driver), " if drv else '') + "specs and tire sizes, from owners and specialists.")
    return fit_desc(f"{sn} ({y}): the best years to buy and the ones to avoid, common problems to check, " + (f"what they sell for ({drv} for a driver), " if drv else '') + "specs, tire sizes and DIY repairs. Sourced from owners and specialists.")
DEFAULT_OG_IMAGE = 'img/home/lc80-georgia.jpg'
SITEMAP = []
INDEXNOW_KEY = 'df5e9f5700c975efa4ebdb9e75a3fa77'  # public by design: IndexNow verifies ownership by fetching /<key>.txt
# Families are shown everywhere in alphabetical order of the name people use for them.
SHORT_NAME = {'4runner': '4Runner', 'g-class': 'G-Class', 'grenadier': 'Grenadier', 'jeep': 'Jeep',
              'land-cruiser': 'Land Cruiser', 'land-rover': 'Land Rover', 'lexus': 'Lexus LX & GX', 'range-rover': 'Range Rover',
              'nissan-patrol': 'Nissan Patrol', 'scout': 'International Scout', 'bronco': 'Ford Bronco',
              'chevrolet': 'Chevrolet / GMC', 'suzuki': 'Suzuki', 'pajero': 'Mitsubishi Pajero', 'trooper': 'Isuzu Trooper', 'hummer': 'Hummer', 'unimog': 'Mercedes Unimog', 'pinzgauer': 'Pinzgauer', 'delica': 'Mitsubishi Delica', 'niva': 'Lada Niva', 'ramcharger': 'Dodge Ramcharger'}
FAMILY_ORDER = sorted(SHORT_NAME, key=lambda k: SHORT_NAME[k].lower())
NAV_FAMS = []
# Main nav (Hank, Nov 6, 2026): Garage split into Buying and Owning; Field Notes and Deals promoted to the top level.
# Same number of top-level items as before (Which 4x4?, Mods & builders and For sale moved into the dropdowns).
NAV = [
    {'key': 'models', 'label': 'MODELS', 'href': 'models/index.html'},
    {'key': 'buying', 'label': 'BUYING', 'href': 'buying/index.html', 'all': 'All buying help →',
     'act': ['buying', 'kits', 'quiz', 'best', 'bestyears', 'compare', 'checklists', 'inspection', 'importing', 'sale', 'garage'], 'children': [
        {'key': 'quiz', 'label': 'Which 4x4 should I buy?', 'href': 'which-4x4/index.html'},
        {'key': 'kits', 'label': 'Buyer’s Kits (printable PDFs)', 'href': 'buyers-kits/index.html'},
        {'key': 'best', 'label': 'Buyer’s guides', 'href': 'best/index.html'},
        {'key': 'bestyears', 'label': 'Best years to buy', 'href': 'garage/index.html#best-years'},
        {'key': 'compare', 'label': 'Compare', 'href': 'compare/index.html'},
        {'key': 'checklists', 'label': 'Inspection checklists', 'href': 'inspection-checklists/index.html'},
        {'key': 'inspection', 'label': 'Pre-purchase inspection', 'href': 'pre-purchase-inspection/index.html'},
        {'key': 'importing', 'label': 'Importing', 'href': 'importing/index.html'},
        {'key': 'sale', 'label': 'For sale', 'href': 'for-sale/index.html'},
    ]},
    {'key': 'owning', 'label': 'OWNING', 'href': 'owning/index.html', 'all': 'All owner help →',
     'act': ['owning', 'repairs', 'tires', 'recalls', 'swaps', 'mods', 'resources'], 'children': [
        {'key': 'repairs', 'label': 'Repair guides', 'href': 'repairs/index.html'},
        {'key': 'tires', 'label': 'Tire fitment', 'href': 'tires/index.html'},
        {'key': 'recalls', 'label': 'Recall tracker', 'href': 'recalls/index.html'},
        {'key': 'mods', 'label': 'Mods & builders', 'href': 'mods/index.html'},
        {'key': 'swaps', 'label': 'Engine swaps', 'href': 'engine-swaps/index.html'},
        {'key': 'resources', 'label': 'Resources', 'href': 'resources/index.html'},
    ]},
    {'key': 'notes', 'label': 'FIELD NOTES', 'href': 'field-notes/index.html'},
    {'key': 'deals', 'label': 'DEALS', 'href': 'deals/index.html'},
    {'key': 'submit', 'label': 'SHOW US YOUR RIG', 'href': 'submit/index.html', 'cta': True},
]
GARAGE_KEYS = {'deals', 'notes', 'garage', 'repairs', 'tires', 'compare', 'resources', 'recalls', 'importing', 'checklists', 'best', 'swaps'}
LATER = [
    {'name': 'Cult & military', 'models': ['Lada Niva', 'UAZ-469', 'Pinzgauer', 'Unimog', 'Volvo C303']},
    {'name': 'More classics', 'models': ['Dodge Ramcharger', 'International Travelall', 'Toyota Hilux Surf']},
]
BUILDERS = [
    {'name': 'Jack Wagon Overlanding', 'what': 'G-Class · overland parts & builds', 'url': 'https://jackwagonoverlanding.com/'},
    {'name': 'Expedition Motor Company', 'what': 'G-Class · ex-military 250 GD / Wolf restorations', 'url': 'https://www.expeditionmotorcompany.com/'},
    {'name': 'ICON 4x4', 'what': 'Land Cruiser · restomods', 'url': 'https://www.icon4x4.com/'},
    {'name': 'The FJ Company', 'what': 'Land Cruiser · restorations', 'url': 'https://www.fj.co/'},
    {'name': 'Arkonik', 'what': 'Defender · restomods', 'url': 'https://www.arkonik.com/'},
]
STORIES = [
    {'img': 'lc-dune.jpg', 'alt': 'A white Toyota Land Cruiser 200 Series climbing a desert dune at sunset', 'tag': 'LAND CRUISER 200 · EXPEDITION PORTAL', 'title': 'Staples in Tents: the 200 Series built for Mexico, Baja and, next, the Arctic Ocean', 'href': 'https://expeditionportal.com/feature-vehicle-staples-in-tents-200-series-toyota-land-cruiser/'},
    {'img': 'defender-desert.jpg', 'alt': 'The open cockpit of a vintage Land Rover looking out over desert sand', 'tag': 'SERIES IIA · HUCKBERRY JOURNAL', 'title': 'Panama to Mexico in a 1968 Series IIA: Sinuhe Xavier’s rain-soaked scene report', 'href': 'https://huckberry.com/journal/posts/sinuhe-xavier-scene-report-costa-rica'},
    {'img': 'lc-desert.jpg', 'alt': 'Land Cruiser 70 Series troop carriers parked among desert boulders', 'tag': 'LAND CRUISER 70 · OVERLAND JOURNAL', 'title': 'Why the 70 Series is still the overlander’s truck, and how to build one without overdoing it', 'href': 'https://overlandjournal.com/pages/principles-of-overlanding-building-a-70-series-land-cruiser'},
]
HOME_CREDITS = ['Darina Rodionova', 'Hasse Lossius', 'Kristina', 'Caspian Dahlström', 'Charlota Blunarova']
ALIASES = {('land-cruiser', '60-series'): ('land-cruiser', 'fj60')}
LINK_RE = re.compile(r'\[\[([a-z0-9-]+)/([a-z0-9-]+)\|([^\]]+)\]\]')
LINK_PLAIN = lambda t: LINK_RE.sub(lambda m: m.group(3), str(t or ''))


from urllib.parse import urlparse, quote, parse_qsl, urlencode, urlunparse


import html as _html
AFFILIATES = []


def _tire_dia(sz):
    """Overall diameter in inches from '265/75R16', 'P225/75R15', '31x10.50R15', '33-in', '32–33 in'. None if unparseable."""
    t = str(sz or '')
    m = re.search(r'(\d{3})/(\d{2})\s*Z?R\s*(\d{2})', t)
    if m:
        w, a, r = map(int, m.groups()); return round(2 * w * a / 100 / 25.4 + r, 1)
    m = re.search(r'\b(\d{2}(?:\.\d)?)\s*[xX]\s*\d', t) or re.search(r'\b(\d{2}(?:\.\d)?)(?:\s*[–-]\s*\d{2})?\s*(?:in\b|-in\b|"|″|-inch)', t)
    if m:
        d = float(m.group(1)); return d if 26 <= d <= 44 else None
    return None


def tire_math(stock, max_tire):
    """Speedometer and effective-gearing change for each size in the fitment table vs the factory tire (pure arithmetic)."""
    base = next((d for d in (_tire_dia(s) for s in (stock or [])) if d), None)
    if not base:
        return None
    rows, seen = [], set()
    for m in max_tire or []:
        d = _tire_dia(m.get('size'))
        if not d or d in seen or abs(d - base) < 0.3:
            continue
        seen.add(d)
        pct = (d - base) / base
        rows.append({'lift': m.get('lift'), 'size': m.get('size'), 'dia': d, 'pct': round(pct * 100, 1),
                     'speedo': round(60 / (1 + pct), 1), 'rpm': round(-pct / (1 + pct) * 100, 1)})
    return {'base': base, 'stock': next(s for s in stock if _tire_dia(s)), 'rows': rows} if rows else None


def load_affiliates():
    # Fail the build loudly: a silent [] here turns off every affiliate tag on the site (happened Nov 3, 2026).
    f = DATA / 'affiliates.json'
    if not f.exists():
        return []
    progs = json.loads(f.read_text()).get('programs', [])
    if not any(p.get('template') or p.get('params') for p in progs):
        raise SystemExit('affiliates.json loaded but has no active programs: refusing to build without affiliate tags')
    return progs


def _html_dom(u):
    return urlparse(u).netloc.lower().replace('www.', '')


def affiliate_rewrite(html, programs):
    active = [p for p in programs if p.get('template') or p.get('params')]
    if not active:
        return html, False
    hit = False
    def rep(m):
        nonlocal hit
        url = _html.unescape(m.group(2))
        host = urlparse(url).netloc.lower().replace('www.', '')
        for p in active:
            if any(host == d or host.endswith('.' + d) for d in p['domains']):
                hit = True
                if p.get('params'):
                    pu = urlparse(url)
                    q = [(k, v) for k, v in parse_qsl(pu.query, keep_blank_values=True) if k not in p['params']]
                    new = urlunparse(pu._replace(query=urlencode(q + list(p['params'].items()))))
                else:
                    new = p['template'].replace('{url}', quote(url, safe='')).replace('{raw}', url)
                new = new.replace('&', '&amp;')
                tail = m.group(3)
                if 'rel="' in tail:
                    tail = tail.replace('rel="', 'rel="sponsored nofollow ', 1)
                else:
                    tail = ' rel="sponsored nofollow noopener"' + tail
                return f'{m.group(1)}{new}"{tail}'
        return m.group(0)
    out = re.sub(r'(<a\b[^>]*?href=")(https?://[^"]+)"([^>]*>)', rep, html)
    return out, hit


AMZ_SKIP_SUP = ('amazon', 'service centre', 'service center', 'dealer')
AMZ_SKIP_NAME = ('catalog', 'diagram', 'parts list', 'service centre')


INSPECT_KIT = [
    {'name': 'Bluetooth OBD-II scanner', 'q': 'BlueDriver Bluetooth Pro OBDII scan tool', 'why': 'Reads stored and pending codes, and shows the readiness monitors. If several say "not ready", someone may have cleared the codes just before you arrived.', 'obd': True},
    {'name': 'Paint thickness gauge', 'q': 'paint thickness gauge car', 'why': 'Thick readings on one panel mean body filler or a respray, which usually means an accident or rust repair the seller hasn’t mentioned.'},
    {'name': 'Inspection borescope camera', 'q': 'automotive inspection borescope camera', 'why': 'Fits through drain holes into frame rails, rockers and sills, where these trucks rust from the inside out.'},
    {'name': 'Bright LED flashlight', 'q': 'rechargeable LED inspection flashlight', 'why': 'For the underside: leaks at the axle seals, transfer case and rear main, and the frame behind the rear wheels.'},
    {'name': 'Telescoping inspection mirror', 'q': 'telescoping inspection mirror automotive', 'why': 'Shows the back of the engine, the top of the fuel tank and the inner fenders without crawling under.'},
    {'name': 'Compression tester', 'q': 'engine compression tester kit', 'why': 'On a high-mileage or long-parked engine, uneven compression is the cheapest way to spot a tired engine before you pay for it. Diesels need a diesel-rated tester.'},
]


def deal_chips(html, deals, root):
    """Add a small 'code' chip after every in-content link to a shop with an active reader deal."""
    head, sep, body = html.partition('<main>')
    if not sep:
        return html
    main, sep2, tail = body.partition('</main>')
    for d in deals:
        doms = '|'.join(re.escape(x) for x in d.get('domains', []))
        if not doms:
            continue
        pat = re.compile(r'(<a\b[^>]*href="[^"]*(?:' + doms + r')[^"]*"[^>]*>.*?</a>)(?!<a class="deal-chip")', re.S)
        chip = f'<a class="deal-chip" href="{root}deals/index.html#{d["id"]}" data-deal="{d["id"]}" title="{_html.escape(d["discount"])} at {_html.escape(d["shop"])} with code {_html.escape(d["code"])}">{_html.escape(d["discount"])}: {_html.escape(d["code"])}</a>'
        skip = re.compile(r'\b(?:' + '|'.join(re.escape(w) for w in d.get('chip_skip', [])) + r')\b', re.I) if d.get('chip_skip') else None
        def _chip(m, chip=chip, skip=skip):
            if 'data-deal-click' in m.group(1) or (skip and skip.search(re.sub(r'<[^>]+>', ' ', m.group(1)))):
                return m.group(1)
            return '<span class="deal-wrap">' + m.group(1) + chip + '</span>'
        main = pat.sub(_chip, main)
    return head + sep + main + sep2 + tail


def inspect_kit(years=''):
    m = re.search(r'(19|20)\d\d', str(years or ''))
    pre_obd = bool(m) and int(m.group(0)) < 1996 and not re.search(r'(199[6-9]|20\d\d)', str(years or ''))
    return [dict(k, url='https://www.amazon.com/s?k=' + quote_plus(k['q'])) for k in INSPECT_KIT if not (pre_obd and k.get('obd'))]


TIRE_RE = re.compile(r'(?<![\d.])(?:LT|P)?(\d{3})/(\d{2})\s?R\s?(\d{2})(?!\d)|(?<![\d.])(\d{2})\s?[xX×]\s?(\d{1,2}(?:\.\d{1,2})?)\s?R\s?(\d{2})(?!\d)')


def tire_sizes(*texts):
    """Distinct tire sizes in the order they appear, each with Tire Rack, Mavis and Amazon search links."""
    out, seen = [], set()
    for t in texts:
        for m in TIRE_RE.finditer(str(t or '')):
            if m.group(1):
                w, r, d = m.group(1), m.group(2), m.group(3)
                size, tr = f'{w}/{r}R{d}', f'https://www.tirerack.com/tires/TireSearchResults.jsp?width={w}/&ratio={r}&diameter={d}'
                mv = f'https://www.mavis.com/tire-results/{w}{r}{d}/'
            else:
                h, wd, d = m.group(4), m.group(5), m.group(6)
                wd = f'{float(wd):.2f}'
                if not (27 <= int(h) <= 42):
                    continue
                size, tr = f'{h}x{wd}R{d}', f'https://www.tirerack.com/tires/TireSearchResults.jsp?width={h}X&ratio={wd}&diameter={d}'
                mv = f'https://www.mavis.com/tire-results/{h}{wd.replace(".", "")}{d}/'
            if size in seen:
                continue
            seen.add(size)
            out.append({'size': size, 'tirerack': tr, 'mavis': mv, 'amazon': 'https://www.amazon.com/s?k=' + quote_plus(size + ' tire')})
    return out


def amz_q(pt, vehicle=''):
    """Amazon search query for a listed part, or '' when it isn't a retail product."""
    name = str(pt.get('name') or '')
    sup = str(pt.get('supplier') or '').lower()
    low = name.lower()
    if any(k in sup for k in AMZ_SKIP_SUP) or any(k in low for k in AMZ_SKIP_NAME) or re.search(r'\bsearch\b', low + ' ' + sup):
        return ''
    q = re.split(r';| — listed| - listed|, listed| — confirm|, confirm', name)[0]
    if q.count('(') > q.count(')'):
        q = q[:q.rfind('(')]
    q = re.sub(r'\b(genuine|oem|kit for)\b', '', q, flags=re.I)
    q = q.replace('&', 'and').replace('—', ' ').replace('–', '-')
    q = re.sub(r'\s+', ' ', q).strip(' ,·-')
    has_pn = re.search(r'[A-Za-z]*\d[\w./-]{3,}', q)
    if not has_pn and vehicle and vehicle.lower() not in q.lower():
        q = f'{q} {vehicle}'
    return q


CONFIRM_RE = re.compile(r'\s*\[(CONFIRM[^\]]*)\]')

def _confirm_txt(m):
    t = m.group(1).strip()
    t = re.sub(r'\s+', ' ', t).replace('CONFIRM', 'confirm', 1)
    t = t if t != 'confirm' else 'confirm in your manual'
    return t[0].lower() + t[1:].lower() if t.isupper() or t.startswith('confirm ') else t

def confirm_plain(text):
    text = re.sub(r'\s*\[TO RESEARCH[^\]]*\]', ' —', str(text))
    return CONFIRM_RE.sub(lambda m: f' ({_confirm_txt(m)})', str(text))

def confirm_html(html):
    parts = re.split(r'(<script\b.*?</script>|<[^>]+>)', html, flags=re.S)
    out = []
    for seg in parts:
        if seg.startswith('<script'):
            out.append(confirm_plain(seg))
        elif seg.startswith('<'):
            out.append(confirm_plain(seg) if 'CONFIRM' in seg else seg)
        else:
            out.append(CONFIRM_RE.sub(lambda m: f' <span class="chk" title="Not checked against a factory source: confirm before you rely on it">{_confirm_txt(m)}</span>', seg))
    return ''.join(out)


def repair_slug(title, used):
    t = re.sub(r'\(.*?\)', '', str(title)).lower().replace('&', 'and')
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    t = '-'.join(t.split('-')[:9]) or 'repair'
    base, n = t, 2
    while t in used:
        t = f'{base}-{n}'; n += 1
    used.add(t)
    return t


def mlabel(maker, title):
    if maker == 'International' and str(title).startswith('Scout Motors'):  # the new Scout is Volkswagen's, not International's
        return title
    return title if str(title).lower().startswith(maker.lower()) else f'{maker} {title}'


_CAB_MAKE = {'mercedesbenz': 'Mercedes-Benz', 'landrover': 'Land Rover', 'gmc': 'GMC', 'ineos': 'Ineos'}
_CAB_MODEL = {'k5blazer': 'K5 Blazer', 'broncoii': 'Bronco II', 'h2sut': 'H2 SUT', 'scoutii': 'Scout II', 'trooperii': 'Trooper',
              'cj5': 'CJ-5', 'cj7': 'CJ-7', 'cj8': 'CJ-8', 'grandcherokee': 'Grand Cherokee', 'grandwagoneer': 'Grand Wagoneer',
              'grandwagoneerl': 'Grand Wagoneer L', 'wranglerunlimited': 'Wrangler Unlimited', 'defender110': 'Defender 110',
              'defender130': 'Defender 130', 'defender90': 'Defender 90', 'rangerover': 'Range Rover', 'lr3': 'LR3', 'lr4': 'LR4',
              'seriesi': 'Series I', 'seriesii': 'Series II', 'seriesiii': 'Series III', 'gx460': 'GX 460', 'gx470': 'GX 470',
              'gx550': 'GX 550', 'lx450': 'LX 450', 'lx470': 'LX 470', 'lx570': 'LX 570', 'lx600': 'LX 600', 'gclass': 'G-Class',
              'fjcruiser': 'FJ Cruiser', 'landcruiser': 'Land Cruiser', 'slx': 'SLX', 'h1': 'H1', 'h2': 'H2', '4runner': '4Runner'}
_CAB_KEYWORD = {'g63': 'G63', '4x4': 'G550 4x4', '6x6': 'G63 6x6'}
CAB_FIRST_YEAR = 1981  # Cars & Bids only lists 1981-and-newer cars


def cab_url(at_url):
    """Cars & Bids search (live auctions + past results) built from a generation's AutoTempest link."""
    import urllib.parse as up
    q = dict(up.parse_qsl(up.urlparse(at_url or '').query))
    make, model, kw = q.get('make'), q.get('model'), q.get('keywords')
    lo, hi = q.get('minyear'), q.get('maxyear')
    if not (make or kw) or model == 'megacruiser' or (hi and int(hi) < CAB_FIRST_YEAR):
        return None
    words = [_CAB_MAKE.get(make, (make or '').title())]
    if kw in _CAB_KEYWORD and model == 'gclass':
        words = ['Mercedes', _CAB_KEYWORD[kw]]
    elif model:
        words.append(_CAB_MODEL.get(model, model.title()))
    elif kw:
        words.append(kw.title())
    elif make == 'landrover':
        words.append('Series')
    params = {'q': ' '.join(w for w in words if w)}
    if lo:
        params['start_year'] = max(int(lo), CAB_FIRST_YEAR)
    if hi:
        params['end_year'] = hi
    return 'https://carsandbids.com/search?' + up.urlencode(params)


# Fourbie Exchange (fixed-price 4x4 marketplace): model-level listing pages, /listings/<make>/<model>.
# Linking only: we never copy their photos or ad text (reports/collab-targets-2026-12-15.md, Dec 15).
_FB_MAKE = {'chevrolet': 'chevrolet', 'dodge': 'dodge', 'ford': 'ford', 'hummer': 'hummer', 'ineos': 'ineos',
            'international': 'international-harvester', 'isuzu': 'isuzu', 'jeep': 'jeep', 'lada': 'lada',
            'landrover': 'land-rover', 'lexus': 'lexus', 'mercedesbenz': 'mercedes-benz', 'mitsubishi': 'mitsubishi',
            'nissan': 'nissan', 'suzuki': 'suzuki', 'toyota': 'toyota'}
_FB_MODEL = {'k5blazer': 'blazer', 'suburban': 'suburban', 'ramcharger': 'ramcharger', 'bronco': 'bronco',
             'h1': 'h1', 'h2': 'h2', 'h2sut': 'h2', 'grenadier': 'grenadier', 'scout': 'scout', 'scoutii': 'scout',
             'trooper': 'trooper', 'trooperii': 'trooper', 'cherokee': 'cherokee', 'comanche': 'comanche',
             'gladiator': 'gladiator', 'grandcherokee': 'grand-cherokee', 'grandwagoneer': 'wagoneer',
             'grandwagoneerl': 'wagoneer', 'wagoneer': 'wagoneer', 'wrangler': 'wrangler', 'wranglerunlimited': 'wrangler',
             'niva': 'niva', 'defender': 'defender', 'defender90': 'defender', 'defender110': 'defender',
             'defender130': 'defender', 'discovery': 'discovery', 'lr3': 'lr3', 'lr4': 'lr4', 'rangerover': 'range-rover',
             'seriesi': 'series', 'seriesii': 'series', 'seriesiii': 'series', 'gx460': 'gx', 'gx470': 'gx', 'gx550': 'gx',
             'lx450': 'lx', 'lx470': 'lx', 'lx570': 'lx', 'lx600': 'lx', 'gclass': 'g-class', 'unimog': 'unimog',
             'delica': 'delica', 'montero': 'montero', 'pajero': 'pajero', 'patrol': 'patrol', 'jimny': 'jimny',
             'samurai': 'samurai', '4runner': '4runner', 'fjcruiser': 'fj-cruiser', 'landcruiser': 'land-cruiser'}
FB_UTM = 'utm_source=boxytrucks&utm_medium=referral&utm_campaign=for-sale'


def fb_url(at_url):
    """Fourbie Exchange listings for the same make/model as a generation's AutoTempest link (model level; no year filter)."""
    import urllib.parse as up
    q = dict(up.parse_qsl(up.urlparse(at_url or '').query))
    make, model, kw = q.get('make'), q.get('model'), (q.get('keywords') or '')
    if 'pinzgauer' in kw:
        return f'https://fourbieexchange.com/listings/steyr-puch/pinzgauer?{FB_UTM}'
    fm = _FB_MAKE.get(make)
    if not fm:
        return None
    path = fm + ('/' + _FB_MODEL[model] if model in _FB_MODEL else '')
    return f'https://fourbieexchange.com/listings/{path}?{FB_UTM}'


def _add_cab(o):
    if isinstance(o, dict):
        if o.get('at_url') and not o.get('cab_url'):
            u = cab_url(o['at_url'])
            if u:
                o['cab_url'] = u
        if o.get('at_url') and not o.get('fb_url'):
            u = fb_url(o['at_url'])
            if u:
                o['fb_url'] = u
        for v in o.values():
            _add_cab(v)
    elif isinstance(o, list):
        for v in o:
            _add_cab(v)
    return o


def hank_videos():
    """Hank's own posted videos keyed by the site page they link to ('repairs/.../' or 'models/.../').
    Source: social/hank/*/posted.json (needs yt_url, link, video). Makes a 540x960 poster in site/img/hank-video/."""
    import subprocess
    out = {}
    for fp in sorted((ROOT / 'social' / 'hank').glob('*/posted.json')):
        x = jload(fp) or {}
        m = re.search(r'(?:shorts/|v=|youtu\.be/)([A-Za-z0-9_-]{11})', x.get('yt_url', ''))
        if not (m and x.get('link') and x.get('video')):
            continue
        yid, src = m.group(1), ROOT / x['video']
        thumb = f"img/hank-video/{x['id']}.jpg"
        tpath = ROOT / 'site' / thumb
        dur = 0.0
        if src.exists():
            try:
                dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(src)], capture_output=True, text=True).stdout.strip() or 0)
            except Exception:
                pass
            if not tpath.exists():
                tpath.parent.mkdir(parents=True, exist_ok=True)
                subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(x.get('thumb_at', 2)), '-i', str(src), '-frames:v', '1',
                                '-vf', 'scale=540:960:force_original_aspect_ratio=increase,crop=540:960', '-q:v', '4', str(tpath)])
        if not tpath.exists():
            continue
        secs = int(round(dur))
        title = x.get('title') or "From Hank's garage"
        link = x['link'].strip('/') + '/'
        jl = {'@context': 'https://schema.org', '@type': 'VideoObject', 'name': title,
              'description': x.get('description') or f"{title}. Filmed by Hank on his own truck for BoxyTrucks.",
              'thumbnailUrl': [SITE_URL + thumb], 'uploadDate': (x.get('posted') or '2026-11-01') + 'T12:00:00-05:00',
              'embedUrl': f'https://www.youtube.com/embed/{yid}', 'url': x['yt_url'],
              'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL}}
        if secs:
            jl['duration'] = f'PT{secs // 60}M{secs % 60}S' if secs >= 60 else f'PT{secs}S'
        out.setdefault(link, []).append({'yt_id': yid, 'url': x['yt_url'], 'title': title, 'thumb': thumb,
                                         'alt': f"Video still: {title}", 'dur_label': f'{secs // 60}:{secs % 60:02d}' if secs else '', 'jsonld': jl})
    return out


def jload(p):
    try:
        return _add_cab(json.loads(Path(p).read_text()))
    except Exception as e:
        print('  ! could not read', p, e)
        return None


def load():
    fams, flagship, pages, resources = {}, {}, {}, {}
    for slug in FAMILY_ORDER:
        d = jload(DATA / f'{slug}.json')
        if not d:
            continue
        fam = d['family']; fam['slug'] = slug; fam['short'] = SHORT_NAME.get(slug, fam['name'])
        fams[slug] = fam
        pages[slug] = {}
        if d.get('page'):
            flagship[slug] = d['page']['slug']
            pages[slug][d['page']['slug']] = d['page']
        pdir = DATA / 'pages' / slug
        if pdir.exists():
            for f in sorted(pdir.glob('*.json')):
                p = jload(f)
                if p and isinstance(p, dict):
                    p['slug'] = f.stem
                    pages[slug][f.stem] = p
        imgdir = SITE / 'img' / slug
        for p in pages[slug].values():
            if p.get('hero_photo') and not (imgdir / p['hero_photo']).exists():
                p['hero_photo'] = None
            p['photos'] = [ph for ph in p.get('photos', []) if (imgdir / ph.get('file', '')).exists()]
            if not p.get('hero_photo') and p['photos']:
                p['hero_photo'] = p['photos'][0]['file']
            xf = DATA / 'extra' / slug / f"{p['slug']}.json"
            p['x'] = (jload(xf) or {}) if xf.exists() else {}
        apply_social_manual(pages)
        for g in fam['generations']:
            g['has_page'] = g['slug'] in pages[slug]
        missing = [g['slug'] for g in fam['generations'] if not g['has_page']]
        if missing:
            print(f'  · holding back {slug}: no page yet for {", ".join(missing)}')
            del fams[slug], pages[slug]
            flagship.pop(slug, None)
            continue
        if fam.get('hero_photo') and not (imgdir / fam['hero_photo']).exists():
            fam['hero_photo'] = None
        if not fam.get('hero_photo'):
            fam['hero_photo'] = next((p['hero_photo'] for p in pages[slug].values() if p.get('hero_photo')), None)
        r = jload(DATA / 'resources' / f'{slug}.json') if (DATA / 'resources' / f'{slug}.json').exists() else None
        manual = (jload(DATA / 'resources_manual.json') or {}).get(slug, {})
        r = r or {}
        for k, v in manual.items():
            r[k] = list(v) + list(r.get(k, []))
        resources[slug] = merge_resources(slug, fam, pages[slug], r)
    return fams, flagship, pages, resources


def apply_social_manual(pages):
    sm = jload(DATA / 'social_manual.json') or {}
    for key, items in sm.items():
        fs, gs = key.split('/')
        p = pages.get(fs, {}).get(gs)
        if p is None:
            continue
        have = {s.get('url', '').rstrip('/') for s in p.get('social', [])}
        p['social'] = [s for s in items if s['url'].rstrip('/') not in have] + p.get('social', [])


def merge_resources(slug, fam, fpages, r):
    out = {'youtube': [], 'instagram': [], 'forums': [], 'other': []}
    seen = set()

    def add(kind, item):
        key = (item.get('url') or item.get('name', '')).lower().rstrip('/')
        if not key or key in seen:
            return
        seen.add(key); out[kind].append(item)
    for k in out:
        for it in r.get(k, []) or []:
            add(k, it)
    for p in fpages.values():
        for s in p.get('social', []) or []:
            kind = 'youtube' if s.get('kind') == 'YT' else 'instagram'
            add(kind, {'name': s.get('name'), 'url': s.get('url'), 'focus': s.get('focus', '').capitalize()})
    for b in fam.get('forums', []) or []:
        add('forums', b)
    for p in fpages.values():
        for b in p.get('forums', []) or []:
            add('forums', b)
    return out


def gen_ld(fam, g, page):
    from datetime import date
    img = [SITE_URL + f'img/{fam["slug"]}/{ph["file"]}' for ph in page.get('photos', [])][:4]
    strip = lambda t: LINK_RE.sub(lambda m: m.group(3), str(t or ''))
    lead = strip((page.get('story') or [{}])[0].get('paragraphs', [''])[0])
    art = {'@context': 'https://schema.org', '@type': 'Article', 'headline': f'{mlabel(fam["maker"], page["title"])}: history, buying guide, repairs and FAQs',
           'description': strip(page.get('verdict', g['summary'])), 'abstract': lead[:500], 'image': img,
           'datePublished': '2026-10-22', 'dateModified': date.today().isoformat(),
           'author': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL},
           'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL},
           'mainEntityOfPage': SITE_URL + f'models/{fam["slug"]}/{g["slug"]}.html',
           'about': {'@type': 'Car', 'name': mlabel(fam["maker"], page["title"]), 'brand': {'@type': 'Brand', 'name': fam['maker'] if fam['maker'] != 'Lexus' else 'Lexus'}, 'model': page['title'], 'vehicleModelDate': g.get('years', '')}}
    out = [art]
    if page.get('faq'):
        out.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': strip(f['a'])}} for f in page['faq']]})
    return out



# ---- pretty URLs: every page is built as <name>/index.html and linked as <name>/ ----
from urllib.parse import urljoin as _urljoin
AVATARS = {}
def avatar_key(u):
    u = u.split('?')[0].split('#')[0].rstrip('/')
    u = re.sub(r'/(videos|featured|streams|shorts|about)$', '', u)
    u = re.sub(r'^https://(www\.)?', 'https://www.', u)
    if 'instagram.com' in u or '/@' in u:
        u = u.lower()
    return u

def pretty_path(path):
    """'/models/jeep/tj.html#faq' -> '/models/jeep/tj/#faq'; '/x/index.html' -> '/x/'."""
    frag = ''
    for sep in ('#', '?'):
        if sep in path:
            i = path.index(sep); path, frag = path[:i], path[i:] + frag
    if path.rsplit('/', 1)[-1] == '404.html' and path.count('/') <= 1:
        pass
    elif path.endswith('/index.html'):
        path = path[:-10]
    elif path == 'index.html':
        path = ''
    elif path.endswith('.html'):
        path = path[:-5] + '/'
    return path + frag

def pretty_out(out):
    if out.endswith('index.html') or out == '404.html':
        return out
    return out[:-5] + '/index.html'

_ATTR_RE = re.compile(r'\b(href|src|action)="([^"]*)"')
_SKIP = ('http:', 'https:', '//', 'mailto:', 'tel:', 'data:', 'javascript:', '#', 'sms:')
def prettify_html(html, old_out):
    base = '/' + old_out
    def fix(m):
        attr, url = m.group(1), m.group(2)
        if not url or url.startswith(_SKIP) or '{{' in url or "'" in url:
            return m.group(0)
        u = _urljoin(base, url.replace('&amp;', '&')).replace('&', '&amp;')
        return f'{attr}="{pretty_path(u)}"'
    html = _ATTR_RE.sub(fix, html)
    # absolute site URLs (canonical, og:url, JSON-LD, form redirects)
    html = re.sub(re.escape(SITE_URL) + r'([^"\s<>]*?\.html)', lambda m: SITE_URL + pretty_path(m.group(1)).lstrip('/'), html)
    return html


# ---------- responsive images ----------
RESP_WIDTHS = (480, 800, 1280)
RESP_DIR = 'img/_r'
RESP = {}  # '/img/x/y.jpg' -> [(url, width), ...] plus the original

def ensure_variants():
    """Make WebP copies of every site image at a few widths (cached; only missing ones are built)."""
    try:
        from PIL import Image
    except ImportError:
        print('  Pillow not installed: responsive images skipped')
        return
    made = 0
    for f in sorted((SITE / 'img').rglob('*')):
        if f.suffix.lower() not in ('.jpg', '.jpeg', '.png') or '/_r/' in f.as_posix() or '/avatars/' in f.as_posix():
            continue
        rel = f.relative_to(SITE / 'img').as_posix()
        try:
            with Image.open(f) as im:
                ow, oh = im.size
                cands = []
                for w in RESP_WIDTHS:
                    if w >= ow * 0.9:
                        continue
                    out = SITE / RESP_DIR / f'{rel.rsplit(".", 1)[0]}-{w}.webp'
                    if not out.exists() or out.stat().st_mtime < f.stat().st_mtime:
                        out.parent.mkdir(parents=True, exist_ok=True)
                        rim = im.convert('RGB').resize((w, round(oh * w / ow)), Image.LANCZOS)
                        rim.save(out, 'WEBP', quality=72, method=4)
                        made += 1
                    cands.append((f'/{RESP_DIR}/{rel.rsplit(".", 1)[0]}-{w}.webp', w))
                cands.append(('/img/' + rel, ow))  # the original is the largest option
                RESP['/img/' + rel] = cands
        except Exception as e:
            print('  variant failed', rel, e)
    print(f'  responsive images: {len(RESP)} images, {made} variants built')

_IMG_RE = re.compile(r'<img\b[^>]*>')
def responsive_imgs(html):
    def fix(m):
        tag = m.group(0)
        if 'srcset=' in tag:
            return tag
        sm = re.search(r'\ssrc="(/img/[^"]+)"', tag)
        if not sm or sm.group(1) not in RESP:
            return tag
        srcset = ', '.join(f'{u} {w}w' for u, w in RESP[sm.group(1)])
        if 'fetchpriority="high"' in tag or 'class="hero' in tag:
            sizes = '100vw'
        else:
            sizes = '(max-width: 760px) 100vw, (max-width: 1200px) 60vw, 720px'
        return tag[:-1].rstrip('/').rstrip() + f' srcset="{srcset}" sizes="{sizes}" decoding="async">'
    return _IMG_RE.sub(fix, html)

def redirect_stub(target_url):
    _canon = target_url if target_url.startswith('http') else f'{SITE_URL}{target_url.lstrip("/")}'
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved — BoxyTrucks</title>'
            f'<link rel="canonical" href="{_canon}"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0; url={target_url}">'
            f'<script>location.replace("{target_url}"+location.hash)</script></head>'
            f'<body><a href="{target_url}">This page has moved.</a></body></html>')

try:
    SEO_OVERRIDES = json.loads((DATA / 'seo_overrides.json').read_text())
except Exception:
    SEO_OVERRIDES = {}

try:
    REPAIR_NOINDEX = set(json.loads((DATA / 'repair_noindex.json').read_text()).get('paths', []))
except Exception:
    REPAIR_NOINDEX = set()

def main():
    global AVATARS
    try:
        AVATARS = json.loads((DATA / 'avatars.json').read_text())
    except Exception:
        AVATARS = {}
    ensure_variants()
    fams, flagship, pages, resources = load()
    for _fs, _gp in pages.items():
        for _gs, _p in _gp.items():
            _used = set()
            for _r in (_p or {}).get('repairs', []) or []:
                _r['slug'] = repair_slug(_r.get('title', ''), _used)
    _cmp_early = defaultdict(list)
    for _f in sorted((DATA / 'compare').glob('*.json')) if (DATA / 'compare').exists() else []:
        _c = json.loads(_f.read_text())
        for _m in _c['models']:
            _cmp_early[_m].append({'slug': _c['slug'], 'title': _c['title']})
    _buyers_early, _swaps_early = defaultdict(list), defaultdict(list)
    for _f in sorted((DATA / 'buyers').glob('*.json')) if (DATA / 'buyers').exists() else []:
        _b = jload(_f) or {}
        for _pk in _b.get('picks') or []:
            if _b.get('slug') and {'slug': _b['slug'], 'title': _b['title']} not in _buyers_early[_pk.get('model', '')]:
                _buyers_early[_pk.get('model', '')].append({'slug': _b['slug'], 'title': _b['title']})
    for _f in sorted((DATA / 'swaps').glob('*.json')) if (DATA / 'swaps').exists() else []:
        _sw = jload(_f) or {}
        if not _sw.get('sections'):
            continue
        for _t in _sw.get('trucks') or []:
            _swaps_early[_t.get('model', '')].append({'slug': _sw['slug'], 'title': _sw['title']})
    reading = jload(DATA / 'reading.json') or {}
    global AFFILIATES
    AFFILIATES = load_affiliates()
    SPONSORS = json.loads((DATA / 'sponsors.json').read_text()) if (DATA / 'sponsors.json').exists() else {}
    suppliers_cfg = jload(DATA / 'suppliers.json') or {}
    fam_list = [fams[s] for s in FAMILY_ORDER if s in fams]
    NAV_FAMS[:] = [{'slug': f['slug'], 'label': SHORT_NAME.get(f['slug'], f['name'])} for f in fam_list]
    env = Environment(loader=FileSystemLoader(str(ROOT / 'templates')), autoescape=True)

    def gen_exists(fs, gs):
        return fs in fams and any(g['slug'] == gs for g in fams[fs]['generations'])

    # ---- Boxy Trucks Field Notes: data/notes/*.md (YAML front matter + Markdown). Only status: published builds,
    #      unless NOTES_DRAFTS=1 is set for a local preview. ----
    import yaml
    import markdown as _markdown
    NOTES = []
    for _f in sorted((DATA / 'notes').glob('*.md')) if (DATA / 'notes').exists() else []:
        _mm = re.match(r'^---\n(.*?)\n---\n(.*)$', _f.read_text(), re.S)
        if not _mm:
            continue
        _n = yaml.safe_load(_mm.group(1)) or {}
        if _n.get('status') != 'published' and not os.environ.get('NOTES_DRAFTS'):
            continue
        def _nl(m):
            fs, gs = ALIASES.get((m.group(1), m.group(2)), (m.group(1), m.group(2)))
            return f'[{m.group(3)}](/models/{fs}/{gs}/)' if gen_exists(fs, gs) else m.group(3)
        _h = _markdown.markdown(LINK_RE.sub(_nl, _mm.group(2)), extensions=['extra', 'smarty'])
        _h = re.sub(r'<a href="(https?://[^"]+)"', r'<a class="inline-link" href="\1" target="_blank" rel="noopener"', _h)
        _h = re.sub(r'<a href="(/[^"]*)"', r'<a class="inline-link" href="\1"', _h)
        _d = _n['date'] if isinstance(_n['date'], datetime.date) else datetime.date.fromisoformat(str(_n['date']))
        _n.update(slug=_n.get('slug') or re.sub(r'^\d{4}-\d{2}-\d{2}-', '', _f.stem), body=Markup(_h), date=_d.isoformat(),
                  date_h=f'{_d:%B} {_d.day}, {_d.year}', date_s=f'{_d:%b} {_d.day}', rfc822=_d.strftime('%a, %d %b %Y 12:00:00 -0500'),
                  read_min=max(1, round(len(re.sub(r'<[^>]+>', ' ', _h).split()) / 230)))
        NOTES.append(_n)
    NOTES.sort(key=lambda n: n['date'], reverse=True)
    env.globals['latest_notes'] = [n for n in NOTES if n.get('category') != 'rig'][:3]
    env.globals['latest_rig'] = next((n for n in NOTES if n.get('category') == 'rig'), None)
    # Reader rigs on their generation pages (Hank, Nov 24, 2026): data/rigs/*.json -> "fam/gen" -> cards
    READER_RIGS = {}
    for _rf in sorted((DATA / 'rigs').glob('*.json')) if (DATA / 'rigs').exists() else []:
        _r = jload(_rf) or {}
        if _r.get('status') != 'published' or not _r.get('page_photos'):
            continue
        _note = next((n for n in NOTES if n.get('category') == 'rig' and n['slug'] == _r.get('note_slug')), None)
        READER_RIGS.setdefault(f"{_r['family']}/{_r['gen']}", []).append({
            'title': _r.get('page_title') or f"{_r.get('year', '')} {_r.get('truck_name', '')}".strip(),
            'owner': _r.get('owner'), 'instagram': _r.get('instagram'), 'based_in': _r.get('based_in'),
            'blurb': _r.get('page_blurb'), 'disclosure': _r.get('page_disclosure'),
            'photos': _r['page_photos'], 'note_href': f"field-notes/{_note['slug']}/index.html" if _note else None})
    env.globals['READER_RIGS'] = READER_RIGS

    # ---- Reader deals (data/deals.json): live only with a code and inside start..end ----
    _today = datetime.date.today().isoformat()
    DEALS = [d for d in (jload(DATA / 'deals.json') or {}).get('deals', [])
             if d.get('code') and d.get('start', '0000') <= _today <= d.get('end', '9999')]
    for d in DEALS:
        _e = datetime.date.fromisoformat(d['end']) if d.get('end') else None
        d['end_h'] = f'{_e:%B} {_e.day}, {_e.year}' if _e else ''
    def deal_for(fam_slug=None):
        return next((d for d in DEALS if fam_slug and fam_slug in d.get('families', [])), None) or next((d for d in DEALS if '*' in d.get('families', [])), None)
    env.globals['deal_for'] = deal_for
    env.globals['deals_on'] = bool(DEALS)
    env.globals['active_deals'] = DEALS

    VERDICTS = {k: v for k, v in (json.loads((ROOT / 'data/verdicts.json').read_text()) if (ROOT / 'data/verdicts.json').exists() else {}).items() if not k.startswith('_')}
    def render(tpl, out, root, **ctx):
        # Hand-written search snippets for pages that rank 6-7 with no clicks (site audit Nov 18, 2026): lead with the answer.
        if out in DESC_OVERRIDE:
            ctx['description'] = DESC_OVERRIDE[out]
        ctx.setdefault('verdict', VERDICTS.get(out))  # Hank's first-hand "What I'd buy" lines (data/verdicts.json)
        def lk(text):
            if text is None:
                return ''
            s = str(escape(text))
            def rep(m):
                fs, gs, t = m.group(1), m.group(2), m.group(3)
                fs, gs = ALIASES.get((fs, gs), (fs, gs))
                return f'<a class="inline-link" href="{root}models/{fs}/{gs}.html">{t}</a>' if gen_exists(fs, gs) else t
            return Markup(LINK_RE.sub(rep, s))
        env.filters['lk'] = lk
        env.filters['md_inline'] = lambda t: Markup(re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', str(Markup.escape(t or ''))))
        env.filters['striplk'] = lambda t: LINK_RE.sub(lambda m: m.group(3), str(t or ''))
        def mark(color, w=34, bg='#0E0F0E'):
            return Markup(f'<svg viewBox="0 0 64 64" width="{w}" aria-hidden="true"><path d="M1 1 H63 V63 H53 A13 13 0 0 0 27 63 H1 Z" fill="none" stroke="{color}" stroke-width="2.6"/><rect x="1" y="33" width="62" height="2.4" fill="{color}"/><circle cx="40" cy="63" r="9.5" fill="{color}"/><circle cx="40" cy="63" r="3.5" fill="{bg}"/></svg>')
        env.globals['affiliates_on'] = any(p.get('template') or p.get('params') for p in AFFILIATES)
        env.globals['avatar'] = lambda u: (lambda a: f'/img/{a}' if a else None)(AVATARS.get(avatar_key(u or '')))
        env.globals['mlabel'] = mlabel
        env.globals['fname'] = fname
        env.globals['pg_fams'] = {'4runner','bronco','chevrolet','ramcharger','trooper','hummer','lexus','land-cruiser','jeep','g-class','range-rover','land-rover','suzuki'}  # Parts Geek (CJ) carries these US-market makes
        env.globals['OWNED_PHOTO'] = {'g-class/g500': ('g-class', 'hank-g500-front-woods.jpg', 'My 2007 G500.'), 'g-class/w463': ('g-class', 'hank-g500-front-woods.jpg', 'My 2007 G500.')}
        env.globals['HANK_VIDEOS'] = hank_videos()
        env.globals['OWNED'] = {'land-cruiser/80-series': 'owned a 1996 80 Series', 'g-class/g500': 'owns a 2007 G500', 'g-class/w463': 'owns a 2007 G500', 'jeep/tj-unlimited': 'owned a 2004 and a 2005 LJ', 'land-cruiser/fj60': 'owned a 1985 FJ60',
                                   # Dec 21, 2026: the rest of the garage on the About page, for the visible byline
                                   '4runner/3rd-gen': 'owned a 2002 4Runner', '4runner/4th-gen': 'owned a 2007 4Runner', '4runner/5th-gen': 'owns a 2024 and owned a 2016 4Runner', 'land-cruiser/fj-cruiser': 'owned an FJ Cruiser'}
        # "Watch on YouTube" CTA (Hank, Nov 6, 2026): link the truck's own posted Short when there is one, else the channel.
        _yt = {}
        try:
            for _r in json.loads((ROOT / 'social' / 'shorts.json').read_text()):
                if _r.get('yt_url') and _r.get('fam') and _r.get('gen'):
                    _yt.setdefault(f"{_r['fam']}/{_r['gen']}", _r['yt_url'])
        except Exception:
            pass
        # Nov 9, 2026 (Search Console: sub-pages "crawled, not indexed" because they copy the guide). Pilot: on these guides the
        # year-by-year, wheels & tires and buying-checks sections become short summaries that link to the sub-page, so each topic
        # has one home. Roll out to every generation if these get indexed (scheduled check ~Nov 23).
        # Nov 30, 2026 (Hank approved after the Nov 21 Google drop): rolled out to every generation, so no guide repeats its
        # tires / years / problems sub-pages word for word. The template still falls back to the full section when a sub-page doesn't exist.
        class _All:
            def __contains__(self, k): return True
        env.globals['SPLIT'] = _All()
        env.globals['yt_short'] = lambda fam, gen: _yt.get(f'{fam}/{gen}')
        env.globals['YT_CHANNEL'] = 'https://www.youtube.com/@BoxyTrucks'
        env.globals['newsletter'] = NEWSLETTER
        _kj = json.loads((ROOT / 'data/kits.json').read_text()).get('kits', {}) if (ROOT / 'data/kits.json').exists() else {}
        env.globals['KITS_LIVE'] = sum(1 for _v in _kj.values() if _v.get('url'))
        env.globals['nl_truck'] = lambda fs, g: (sname(fs, g) if fs and isinstance(g, dict) and g.get('slug') and (SITE / f'checklists/{fs}-{g["slug"]}.pdf').exists() else '')
        env.globals['nl_cl'] = lambda fs, g: (f'/checklists/{fs}-{g["slug"]}.pdf' if fs and isinstance(g, dict) and g.get('slug') and (SITE / f'checklists/{fs}-{g["slug"]}.pdf').exists() else '')
        env.globals['amz_q'] = amz_q
        env.globals['inspect_kit'] = inspect_kit
        def sponsor_for(fam_slug, gen_slug=None):
            today = datetime.date.today().isoformat()
            for sp in SPONSORS.get('sponsors', []):
                if sp.get('start', '0000') > today or sp.get('end', '9999') < today:
                    continue
                if fam_slug in sp.get('families', []) or (gen_slug and f'{fam_slug}/{gen_slug}' in sp.get('gens', [])):
                    return sp
            return None
        env.globals['sponsor_for'] = sponsor_for
        KITS = json.loads((ROOT / 'data/kits.json').read_text()).get('kits', {}) if (ROOT / 'data/kits.json').exists() else {}
        def kit_for(fam_slug, gen_slug):
            k = KITS.get(f'{fam_slug}/{gen_slug}') if gen_slug else None
            return k if k and k.get('url') else None
        env.globals['kit_for'] = kit_for
        env.globals['live_kits'] = sorted(({**k, 'fam': g.split('/')[0], 'gen': g.split('/')[1], 'stem': g.replace('/', '-')} for g, k in KITS.items() if k.get('url')), key=lambda k: k.get('live', ''), reverse=True)
        # Brand sponsor band (Dec 4, 2026: DVA Mechanics on every Grenadier page). Only sponsors with brand: true and a live date range.
        _m = re.match(r'(?:models|repairs)/([a-z0-9-]+)[/.]', out)
        ctx.setdefault('brand_sp', (lambda s: s if s and s.get('brand') else None)(sponsor_for(_m.group(1))) if _m else None)
        env.globals['amazon_on'] = any(p['name'] == 'Amazon Associates' and p.get('params') for p in AFFILIATES)
        env.globals['repair_folded'] = lambda fs, gs: [x.split('/')[-1] for x in REPAIR_NOINDEX if x.startswith(f'{fs}/{gs}/')]
        env.globals.update(img=lambda fs, f: f'{root}img/{fs}/{f}',
                           gen_href=lambda fs, gs: (lambda a: f'{root}models/{a[0]}/{a[1]}.html' if gen_exists(*a) else None)(ALIASES.get((fs, gs), (fs, gs))),
                           mark=mark, mark2=lambda: mark('#141513', 18, '#F7F4EE'), nav=NAV, nav_fams=NAV_FAMS, garage_keys=GARAGE_KEYS, instagram_url=INSTAGRAM_URL, x_url=X_URL, youtube_url=YOUTUBE_URL, tiktok_url=TIKTOK_URL)
        path = pretty_path(out)
        canonical = SITE_URL + path
        _ov = SEO_OVERRIDES.get(path)  # data/seo_overrides.json: hand-tuned titles for near-page-one pages (Nov 24, 2026)
        if _ov:
            if _ov.get('title'): ctx['title'] = _ov['title']
            if _ov.get('description'): ctx['description'] = _ov['description']
        og_img = ctx.pop('og_image', None) or DEFAULT_OG_IMAGE
        ld = ctx.pop('jsonld', [])
        for _x in ld:
            if _x.get('@type') in ('Article', 'HowTo'):
                if not isinstance(_x.get('author'), dict) or _x['author'].get('@type') != 'Person':
                    _x['author'] = PERSON
                _x['publisher'] = PUBLISHER
                _x.setdefault('datePublished', LAUNCH_DATE)
                _x.setdefault('dateModified', datetime.date.today().isoformat())
                if not _x.get('image'):
                    _x['image'] = SITE_URL + og_img
            if _x.get('@type') == 'Organization':
                _x.update({k: v for k, v in PUBLISHER.items() if k != '@type'})
        crumbs = ctx.pop('crumbs', None)
        if crumbs:
            ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE_URL + u} for i, (n, u) in enumerate(crumbs)]})
        seo = {'canonical': canonical, 'og_image': SITE_URL + og_img, 'og_type': ctx.pop('og_type', 'website'),
               'jsonld': [Markup(json.dumps(x, ensure_ascii=False).replace('</', '<\\/')) for x in ld], 'ga': GA_MEASUREMENT_ID, 'site_name': SITE_NAME}
        if not ctx.get('noindex'):
            SITEMAP.append(canonical)
        html = env.get_template(tpl).render(root=root, families=fams, fam_list=fam_list, flagship=flagship, seo=seo, **ctx)
        html, _ = affiliate_rewrite(html, AFFILIATES)
        if DEALS and tpl not in ('deals.html',):
            html = deal_chips(html, DEALS, root)
        html = prettify_html(html, out)
        html = responsive_imgs(html)
        if 'TO RESEARCH' in html:
            html = re.sub(r'\s*\[TO RESEARCH[^\]]*\]', ' —', html)
        if 'CONFIRM' in html:
            html = confirm_html(html)
        new_out = pretty_out(out)
        if new_out != out:  # keep the old .html address working
            (SITE / out).parent.mkdir(parents=True, exist_ok=True)
            (SITE / out).write_text(redirect_stub('/' + pretty_path(out)))
        dest = SITE / new_out
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html)

    def credits_of(plist):
        names = []
        for p in plist:
            for ph in (p or {}).get('photos', []):
                c = ph.get('credit')
                if c and c not in names and 'TO RESEARCH' not in c:
                    names.append(c)
        return ', '.join(names) + (' via Unsplash, Pexels and Wikimedia Commons' if names else '')

    for slug, fam in fams.items():
        fp = pages[slug]
        res = resources[slug]
        main_page = fp.get(flagship.get(slug)) if flagship.get(slug) else None
        fam_cmp = list({c['slug']: c for g in fam['generations'] for c in _cmp_early.get(f'{slug}/{g["slug"]}', [])}.values())
        fam_has_recalls = any(((fp.get(g['slug']) or {}).get('x') or {}).get('recalls', {}).get('items') or ((fp.get(g['slug']) or {}).get('x') or {}).get('recalls', {}).get('tsbs') for g in fam['generations'])
        render('family.html', f'models/{slug}/index.html', '../../', fam=fam, page=main_page, res=res, fam_cmp=fam_cmp, fam_has_recalls=fam_has_recalls, og_image=(f'img/{slug}/{fam["hero_photo"]}' if fam.get('hero_photo') else None), crumbs=[('Models', 'models/'), (f'{mlabel(fam["maker"], fam["name"])}', f'models/{slug}/')], jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': f'{mlabel(fam["maker"], fam["name"])}', 'description': fam['verdict'], 'url': SITE_URL + f'models/{slug}/', 'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': f'{mlabel(fam["maker"], fam["name"])} {g["name"]}', 'url': SITE_URL + f'models/{slug}/{g["slug"]}.html'} for i, g in enumerate(fam['generations'])]}}], reading=[dict(r, gen=k.split('/')[1]) for k, v in reading.items() if k.startswith(slug + '/') for r in v], active='models',
               title=fit_title(f'{fname(slug) or mlabel(fam["maker"], fam["name"])}: Generations, Best Years & Problems', f'{fname(slug, True)}: Every Generation & Best Years', f'{fname(slug, True)}: Every Generation'),
               description=fit_desc(f'{fname(slug) or mlabel(fam["maker"], fam["name"])} ({fam.get("years", "")}): every generation, the best years to buy and the ones to avoid, common problems, prices, specs and tire sizes. ' + (fam.get('verdict') or '')), credits=credits_of(fp.values()))
        for g in fam['generations']:
            page = fp.get(g['slug'])
            if page:
                yt = [s for s in page.get('social', []) if s.get('kind') == 'YT']
                ig = [s for s in page.get('social', []) if s.get('kind') != 'YT']
                x = page.get('x') or {}
                has = lambda *ks: any(page.get(k) for k in ks)
                hx = lambda k: bool(x.get(k)) and (k != 'recalls' or bool(x['recalls'].get('items') or x['recalls'].get('tsbs') or x['recalls'].get('lookup') in ('US', 'UK')))
                toc = [(grp, [(i, l) for i, l, ok in items if ok]) for grp, items in [
                    ('Overview', [('story', 'The story', has('story')), ('timeline', 'Year by year', hx('timeline'))]),
                    ('Specs & capability', [('engineering', 'How it’s built', has('engineering')), ('variants', 'Variants & engines', has('generations_table')),
                                            ('capability', 'Capability numbers', hx('capability')), ('fitment', 'Wheels & tires', hx('fitment')),
                                            ('production', 'Production & editions', hx('production'))]),
                    ('Buying one', [('values', 'What they cost', hx('values')), ('buying', 'What to check', has('buying_checks')),
                                    ('identify', 'Spotting the real thing', hx('identify')), ('recalls', 'Recalls & bulletins', hx('recalls')),
                                    ('import', 'Importing & legality', hx('import')), ('sale', 'For sale now', has('searches'))]),
                    ('Owning one', [('service', 'After you buy it', bool((page.get('baseline_service') or {}).get('items'))), ('repairs', 'Common repairs', has('repairs')),
                                    ('docs', 'Manuals & documentation', hx('docs')), ('faq', 'Questions, answered', has('faq'))]),
                    ('Building one', [('mods', 'Modifications', has('mods')), ('community', 'Clubs & events', hx('community')), ('resources', 'Channels & forums', True)]),
                ]]
                toc = [(grp, items) for grp, items in toc if items]
                _rc = x.get('recalls') or {}
                _key = f'{slug}/{g["slug"]}'
                has_specs = bool(page.get('plate') or (page.get('baseline_service') or {}).get('items'))
                _tl = x.get('timeline') or []
                _bestq = next((f for f in page.get('faq', []) if BEST_Q_EARLY.search(f['q'])), None)
                has_problems = len(page.get('buying_checks') or []) + len(page.get('repairs') or []) >= 5
                has_years = bool(_bestq) or any(t.get('flag') in ('buy', 'avoid') for t in _tl)
                has_tires = bool((x.get('fitment') or {}).get('max_tire'))
                has_maint = bool((x.get('maintenance') or {}).get('schedule'))
                # which FAQ answers have their home on a sub-page (used by the SPLIT pilot to link instead of repeating them)
                _fh = {}
                _gb = f'models/{slug}/{g["slug"]}/'
                for _f2 in page.get('faq', []):
                    if has_tires and (TIRE_Q.search(_f2['q']) or REGEAR_Q.search(_f2['q'])):
                        _fh[_f2['q']] = ('the tires page', _gb + 'tires.html')
                    elif has_years and _bestq and _f2['q'] == _bestq['q']:
                        _fh[_f2['q']] = ('the best-years page', _gb + 'years.html')
                for _f2 in [f for f in page.get('faq', []) if PROBLEM_Q.search(f['q']) and not TIRE_Q.search(f['q'])][:6]:
                    if has_problems and _f2['q'] not in _fh:
                        _fh[_f2['q']] = ('the problems page', _gb + 'problems.html')
                has_lockers = bool(re.search(r'\blocker', json.dumps({k: page.get(k) for k in ('buying_checks', 'repairs', 'faq', 'engineering', 'plate')}), re.I))
                tools = [(f'Specs, fluids & intervals', f'models/{slug}/{g["slug"]}/specs.html') if has_specs else None,
                         ('Maintenance schedule', f'models/{slug}/{g["slug"]}/maintenance.html') if has_maint else None,
                         ('Common problems to check', f'models/{slug}/{g["slug"]}/problems.html') if has_problems else None,
                         ('Years to avoid & best years', f'models/{slug}/{g["slug"]}/years.html') if has_years else None,
                         ('Biggest tire at every lift', f'models/{slug}/{g["slug"]}/tires.html') if has_tires else None,
                         ('Recalls in the tracker', f'recalls/index.html#{slug}-{g["slug"]}') if (_rc.get('items') or _rc.get('tsbs')) else None,
                         (f'Best {fam["short"]} years to buy', f'models/{slug}/best-years.html'),
                         ('Printable inspection checklist', 'inspection-checklists/index.html') if (SITE / f'checklists/{slug}-{g["slug"]}.pdf').exists() else None]
                tools = [t for t in tools if t]
                further = ([('Compare', c['title'], f'compare/{c["slug"]}.html') for c in _cmp_early.get(_key, [])]
                           + [("Buyer’s guide", b['title'], f'best/{b["slug"]}.html') for b in _buyers_early.get(_key, [])]
                           + [('Engine swap', w['title'], f'engine-swaps/{w["slug"]}.html') for w in _swaps_early.get(_key, [])])
                # "The short version" card at the top of the guide (Nov 10, 2026): best/avoid years, stock tire, problems, prices
                _quick = []
                _buy = [t['year'] for t in _tl if t.get('flag') == 'buy'][:3]
                _avoid = [t['year'] for t in _tl if t.get('flag') == 'avoid'][:3]
                if _buy:
                    _quick.append(('Sweet spot', ', '.join(_buy), f'models/{slug}/{g["slug"]}/years.html' if has_years else None, 'Why'))
                if _avoid:
                    _quick.append(('Years to watch', ', '.join(_avoid), f'models/{slug}/{g["slug"]}/years.html' if has_years else None, 'Why'))
                _fit = (x.get('fitment') or {}).get('max_tire') or []
                if _fit and _fit[0].get('size'):
                    _quick.append((f'Biggest tire ({_fit[0].get("lift", "stock").lower()})', _fit[0]['size'], f'models/{slug}/{g["slug"]}/tires.html' if has_tires else None, 'With a lift'))
                if page.get('buying_checks'):
                    _quick.append(('Check before buying', f'{len(page["buying_checks"])} known problems', f'models/{slug}/{g["slug"]}/problems.html' if has_problems else '#buying', 'The list'))
                _rng = ((x.get('values') or {}).get('ranges') or [])
                if _rng:
                    _mid = _rng[len(_rng) // 2]
                    _quick.append((f'Price ({_mid["cond"].lower()})', _mid['range'], '#values', 'All prices'))
                hero_alt = next((ph['alt'] for ph in page.get('photos', []) if ph['file'] == page.get('hero_photo')), f'{page.get("title", g["name"])} off road')
                page.setdefault('title', g['name'])
                render('gen_page.html', f'models/{slug}/{g["slug"]}.html', '../../', fam=fam, page=page, quick=_quick, has_years_page=has_years, has_tires_page=has_tires, has_problems_page=has_problems, faq_home=_fh, gen_years=g.get('years', ''), gen_slug=g['slug'], has_lockers=has_lockers, toc=toc, hero_alt=hero_alt, tools=tools, further=further, has_specs=has_specs,
                       og_image=(f'img/{slug}/{page["hero_photo"]}' if page.get('hero_photo') else None), og_type='article', crumbs=[('Models', 'models/'), (f'{mlabel(fam["maker"], fam["name"])}', f'models/{slug}/'), (page['title'], f'models/{slug}/{g["slug"]}.html')], jsonld=gen_ld(fam, g, page),
                       part_search=suppliers_cfg.get(slug, []), cmp_links=_cmp_early.get(f'{slug}/{g["slug"]}', []),
                       yt=yt, ig=ig, res=res, reading=reading.get(f'{slug}/{g["slug"]}', []), active='models', title=gen_title(slug, g, fam, page),
                       description=gen_desc(slug, g, fam, page, x), credits=credits_of([page]))
                if page.get('plate') or (page.get('baseline_service') or {}).get('items'):
                    _m = mlabel(fam['maker'], page['title'])
                    _svc = (page.get('baseline_service') or {}).get('items') or []
                    _qa = []
                    for _lab, _rx in (('Engine oil', r'engine oil|^oil'), ('Transmission', r'transmission|gearbox|atf'), ('Differentials', r'diff|axle'), ('Transfer case', r'transfer')):
                        _its = [i for i in _svc if re.search(_rx, i.get('item', ''), re.I) and i.get('spec') and not any(i['item'] == q.get('item') for q in _qa)]
                        for _it in (_its[:2] if _lab == 'Differentials' else _its[:1]):
                            _qa.append({'label': (_it['item'].split(' (')[0].replace(' & ', ' and ') if _lab == 'Differentials' else _lab), 'item': _it['item'], 'spec': LINK_RE.sub(lambda m: m.group(3), _it['spec'])})
                    _eng = next((e for e in page.get('engineering', []) if e.get('k', '').upper() in ('ENGINES', 'ENGINE') and e.get('v')), None)
                    if _eng and _qa:  # GSC Dec 3: "jeep yj engine options" lands on specs pages
                        _qa.insert(0, {'label': 'Engine options', 'item': 'engines', 'spec': LINK_RE.sub(lambda m: m.group(3), _eng['v'])})
                    _sn2 = sname(slug, g) or _m
                    _qa_ld = [{'@type': 'Question', 'name': (f'What engines did the {_sn2} come with?' if q['label'] == 'Engine options' else f'How much oil does a {_sn2} take?' if q['label'] == 'Engine oil' else f'What fluid does the {_sn2} {q["label"].lower()} take?'), 'acceptedAnswer': {'@type': 'Answer', 'text': q['spec']}} for q in _qa]
                    render('specs.html', f'models/{slug}/{g["slug"]}/specs.html', '../../../', fam=fam, g=g, p=page, x=x, model=_m, quick_ans=_qa, og_image=(f'img/{slug}/{page["hero_photo"]}' if page.get('hero_photo') else None),
                           gen_href=f'../../../models/{slug}/{g["slug"]}.html', active='models', og_type='article',
                           crumbs=[('Models', 'models/'), (f'{mlabel(fam["maker"], fam["name"])}', f'models/{slug}/'), (page['title'], f'models/{slug}/{g["slug"]}/'), ('Specs & fluids', f'models/{slug}/{g["slug"]}/specs/')],
                           jsonld=[{'@context': 'https://schema.org', '@type': 'Article', 'headline': f'{_m} specs, fluids and service intervals', 'url': SITE_URL + f'models/{slug}/{g["slug"]}/specs/', 'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL}}] + ([{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': _qa_ld}] if _qa_ld else []),
                           title=fit_title(f'{sname(slug, g) or _m} Specs, Fluid Capacities & Oil Type', f'{sname(slug, g) or _m} Specs & Fluid Capacities', f'{sname(slug, g) or _m} Specs'),
                           description=f'{_m} ({g.get("years", "")}) spec sheet, fluid capacities, oil grades, service intervals, wheel and tire sizes and parts numbers, on one printable page.'[:158], credits='')
                if has_maint:
                    _mm = mlabel(fam['maker'], page['title'])
                    _sm = sname(slug, g) or _mm
                    render('gen_maintenance.html', f'models/{slug}/{g["slug"]}/maintenance.html', '../../../', fam=fam, g=g, p=page, x=x, model=_mm,
                           og_image=(f'img/{slug}/{page["hero_photo"]}' if page.get('hero_photo') else None),
                           gen_href=f'../../../models/{slug}/{g["slug"]}.html', active='models', og_type='article',
                           crumbs=[('Models', 'models/'), (f'{mlabel(fam["maker"], fam["name"])}', f'models/{slug}/'), (page['title'], f'models/{slug}/{g["slug"]}/'), ('Maintenance schedule', f'models/{slug}/{g["slug"]}/maintenance/')],
                           jsonld=[{'@context': 'https://schema.org', '@type': 'Article', 'headline': f'{_mm} maintenance schedule', 'url': SITE_URL + f'models/{slug}/{g["slug"]}/maintenance/', 'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL}}],
                           title=fit_title(f'{_sm} Maintenance Schedule & Service Intervals', f'{_sm} Maintenance Schedule', f'{_sm} Service Intervals'),
                           description=(x['maintenance'].get('description') or f'{_mm} ({g.get("years", "")}) maintenance schedule: what to service and when, severe-service intervals, age items, fluids and capacities.')[:158], credits='')
                _sn = sname(slug, g) or mlabel(fam['maker'], page['title'])
                _model = mlabel(fam['maker'], page['title'])
                _gh = f'../../../models/{slug}/{g["slug"]}.html'
                _y = syears(g.get('years')) or g.get('years', '')
                _og = (f'img/{slug}/{page["hero_photo"]}' if page.get('hero_photo') else None)
                _sub_crumbs = lambda lab, seg: [('Models', 'models/'), (f'{mlabel(fam["maker"], fam["name"])}', f'models/{slug}/'), (page['title'], f'models/{slug}/{g["slug"]}/'), (lab, f'models/{slug}/{g["slug"]}/{seg}/')]
                _sib = lambda skip: [l for l in [('Common problems', f'models/{slug}/{g["slug"]}/problems.html', 'problems') if has_problems else None,
                                                ('Years to avoid', f'models/{slug}/{g["slug"]}/years.html', 'years') if has_years else None,
                                                ('Biggest tire', f'models/{slug}/{g["slug"]}/tires.html', 'tires') if has_tires else None,
                                                ('Specs & fluids', f'models/{slug}/{g["slug"]}/specs.html', 'specs') if has_specs else None] if l and l[2] != skip]
                _ck = (SITE / f'checklists/{slug}-{g["slug"]}.pdf').exists()
                if has_problems:
                    _n = len(page.get('buying_checks') or [])
                    _flags = [t for t in _tl if t.get('flag') in ('avoid', 'recall')]
                    _qs = [f for f in page.get('faq', []) if PROBLEM_Q.search(f['q']) and not TIRE_Q.search(f['q'])][:6]
                    _ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': f'{_sn} problems: what to check before you buy', 'url': SITE_URL + f'models/{slug}/{g["slug"]}/problems/',
                            'about': {'@type': 'Car', 'name': _model}}]
                    if _qs:
                        _ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': LINK_RE.sub(lambda m: m.group(3), f['a'])}} for f in _qs]})
                    render('gen_problems.html', f'models/{slug}/{g["slug"]}/problems.html', '../../../', fam=fam, g=g, p=page, has_lockers=has_lockers, rc=_rc, flags=_flags, qs=_qs, checklist=_ck, has_years=has_years,
                           sn=_sn, model=_model, gen_href=_gh, crumb='Problems', eyebrow=f'Common problems · {_y}', sibs=[l[:2] for l in _sib('problems')],
                           h1=f'{_sn} problems: {_n} things to check' if _n else f'{_sn} problems and common repairs',
                           lede=f'The problems owners and specialists flag most on the {_model}, the repairs they end up doing and what those cost, plus the years and recalls to watch. Sourced, not scraped.',
                           og_image=_og, og_type='article', active='models', crumbs=_sub_crumbs('Problems', 'problems'), jsonld=_ld,
                           title=fit_title(f'{_sn} Problems: {_n} Common Issues to Check' if _n else f'{_sn} Problems & Common Repairs', f'{_sn} Problems & What to Check', f'{_sn} Problems'),
                           description=fit_desc(f'{_sn} ({_y}) problems: the {_n or len(page.get("repairs") or [])} issues owners and specialists flag most, what the fixes cost, DIY repair guides, recalls and the years to watch.'), credits='')
                if has_years:
                    _summary = []
                    for fl, lab in (('buy', 'Best years'), ('avoid', 'Years to avoid'), ('recall', 'Check recalls')):
                        for t in [t for t in _tl if t.get('flag') == fl][:3]:
                            _summary.append({'flag': fl, 'label': lab, 'years': t['year'], 'why': t['change'][:170].rsplit(' ', 1)[0] + ('…' if len(t['change']) > 170 else '')})
                    _avl = [t['year'] for t in _tl if t.get('flag') == 'avoid']; _byl = [t['year'] for t in _tl if t.get('flag') == 'buy']
                    _yav = yjoin(_avl, 1) if _avl and len(str(_avl[0])) <= 12 else ''; _ybuy = yjoin(_byl, 1) if _byl and len(str(_byl[0])) <= 12 else ''
                    _ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': f'{_sn} years to avoid and the best years to buy', 'url': SITE_URL + f'models/{slug}/{g["slug"]}/years/', 'about': {'@type': 'Car', 'name': _model}}]
                    if _bestq:
                        _ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f'What are the best {_sn} years to buy, and which should you avoid?', 'acceptedAnswer': {'@type': 'Answer', 'text': LINK_RE.sub(lambda m: m.group(3), _bestq['a'])}}]})
                    render('gen_years.html', f'models/{slug}/{g["slug"]}/years.html', '../../../', fam=fam, g=g, p=page, rc=_rc, answer=(_bestq or {}).get('a'), summary=_summary, timeline=_tl,
                           values=x.get('values'), search=(page.get('searches') or [None])[0], sn=_sn, model=_model, gen_href=_gh, crumb='Years to avoid', eyebrow=f'Best years · {_y}',
                           sibs=[l[:2] for l in _sib('years')], h1=f'{_sn} years to avoid, and the best years to buy',
                           lede=f'Every {_model} model year: which ones owners and specialists recommend, which have documented problems, which carry recalls, and what they sell for now.',
                           og_image=_og, og_type='article', active='models', crumbs=_sub_crumbs('Years to avoid', 'years'), jsonld=_ld,
                           title=fit_title(*([f'{_sn} Years to Avoid ({_yav}) & Best Years ({_ybuy})', f'{_sn} Years to Avoid ({_yav}), Best ({_ybuy})'] if _yav and _ybuy else []),
                                           *([f'{_sn} Years to Avoid ({_yav}) & Best Years'] if _yav else []), *([f'{_sn} Best Years ({_ybuy}) & Years to Avoid'] if _ybuy else []),
                                           f'{_sn} Years to Avoid & Best Years to Buy', f'{_sn} Years to Avoid & Best Years', f'{_sn} Years to Avoid'),
                           description=fit_desc((f'Avoid {yjoin(_avl, 2)}. ' if _avl else '') + (f'Best years: {yjoin(_byl, 2)}. ' if _byl else '') + f'{_sn} ({_y}) years to avoid and the best years to buy, year by year: what changed, the problem years, recalls and what a good one costs.'), credits='')
                if has_tires:
                    _f = x['fitment']
                    _tq = next((f for f in page.get('faq', []) if TIRE_Q.search(f['q'])), None)
                    _rq = next((f for f in page.get('faq', []) if REGEAR_Q.search(f['q'])), None)
                    _mods = [m for m in page.get('mods', []) if re.search(r'SUSPENSION|LIFT|LEVEL|WHEEL|TIRE|BUMP|GEAR', m.get('cat', ''), re.I) and m.get('who')]
                    _top = _f['max_tire'][0]
                    _ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': f'{_sn} biggest tire size, stock and lifted', 'url': SITE_URL + f'models/{slug}/{g["slug"]}/tires/', 'about': {'@type': 'Car', 'name': _model}}]
                    if _tq:
                        _ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f"What's the biggest tire that fits a {_sn} without a lift?", 'acceptedAnswer': {'@type': 'Answer', 'text': LINK_RE.sub(lambda m: m.group(3), _tq['a'])}}]})
                    render('gen_tires.html', f'models/{slug}/{g["slug"]}/tires.html', '../../../', fam=fam, g=g, p=page, f=_f, tmath=tire_math(_f.get('stock'), _f.get('max_tire')), shop_sizes=tire_sizes(*[t.get('size') for t in (_f.get('max_tire') or [])], *(_f.get('stock') or []), *[t.get('note') for t in (_f.get('max_tire') or [])]), answer=(_tq or {}).get('a'), regear=(_rq or {}).get('a'), mods=_mods,
                           sn=_sn, model=_model, gen_href=_gh, crumb='Biggest tire', eyebrow=f'Tire fitment · {_y}', sibs=[l[:2] for l in _sib('tires')],
                           h1=f'{_sn} biggest tire size: stock and lifted',
                           lede=(f'What Scout Motors has published about tires for the {_model}, and what the show trucks have run, until production specs arrive.' if g['slug'] == 'scout-motors' else f'The biggest tire owners run on a {_model} at every lift height, with the trimming it takes, the wheel specs you need and the lift kits that get you there.'),
                           og_image=_og, og_type='article', active='models', crumbs=_sub_crumbs('Biggest tire', 'tires'), jsonld=_ld,
                           title=fit_title(f'{_sn} Biggest Tire Size: Stock & Lifted', f'{_sn} Biggest Tire Size', f'{_sn} Tire Size'),
                           description=fit_desc(f'Biggest tire on a {_sn} ({_y}): {_top.get("lift", "stock")} {_top.get("size", "")}, plus what fits with a lift, bolt pattern, offset and the lift kits that work.'), credits='')
            else:
                render('gen_stub.html', f'models/{slug}/{g["slug"]}.html', '../../', fam=fam, g=g, crumbs=[('Models', 'models/'), (f'{mlabel(fam["maker"], fam["name"])}', f'models/{slug}/'), (g['name'], f'models/{slug}/{g["slug"]}.html')], reading=reading.get(f'{slug}/{g["slug"]}', []), active='models',
                       title=f'{mlabel(fam["maker"], fam["name"])} {g["name"]} — BoxyTrucks', description=g['summary'], credits='')


    # ---------- best-years pages (one per family) and comparison pages ----------
    compares = []
    for f in sorted((DATA / 'compare').glob('*.json')) if (DATA / 'compare').exists() else []:
        c = json.loads(f.read_text())
        if all(gen_exists(*m.split('/')) for m in c['models']):
            compares.append(c)
    def model_info(key, root):
        fs, gs = key.split('/')
        fam, p = fams[fs], pages[fs].get(gs) or {}
        name = mlabel(fam['maker'], p.get('title') or next(g['name'] for g in fam['generations'] if g['slug'] == gs))
        return {'key': key, 'name': name, 'href': f'{root}models/{fs}/{gs}.html', 'img': (f'{root}img/{fs}/{p["hero_photo"]}' if p.get('hero_photo') else None)}
    BEST_Q = re.compile(r'best (model )?years?|which years?|years? (to|should I) (buy|avoid)', re.I)
    COMPARE_BY_GEN = defaultdict(list)
    for c in compares:
        for m in c['models']:
            COMPARE_BY_GEN[m].append(c)
    by_fam = []
    for slug in FAMILY_ORDER:
        if slug not in fams: continue
        fam = fams[slug]
        gens = []
        for g in fam['generations']:
            p = pages[slug].get(g['slug'])
            if not p: continue
            tl = (p.get('x') or {}).get('timeline') or []
            ans = next((f['a'] for f in p.get('faq', []) if BEST_Q.search(f['q'])), None)
            gens.append({'slug': g['slug'], 'title': p.get('title', g['name']), 'years': g['years'], 'answer': ans, 'yp': (SITE / f'models/{slug}/{g["slug"]}/years.html').exists(), 'pp': (SITE / f'models/{slug}/{g["slug"]}/problems.html').exists(),
                         'flags': [t for t in tl if t.get('flag') in ('buy', 'avoid', 'recall')]})
        label = mlabel(fam['maker'], fam['name'])
        n_buy = sum(1 for g in gens if any(t['flag'] == 'buy' for t in g['flags']))
        NUMW = {1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five', 6: 'Six', 7: 'Seven', 8: 'Eight', 9: 'Nine', 10: 'Ten', 11: 'Eleven', 12: 'Twelve'}
        lead = ((f'{len(gens)} generations of the {label}, and for each one the model years owners and specialists ' if len(gens) > 1 else f'For the {label}: the model years owners and specialists ') +
                f'recommend, the ones with documented problems, and the recalls to check. '
                + (f'{NUMW.get(n_buy, n_buy)} of them {"has" if n_buy == 1 else "have"} a clear sweet spot; the rest are best bought on condition.' if n_buy and n_buy < len(gens) else
                   ('Every generation has a clear sweet spot.' if len(gens) > 1 else 'There is a clear sweet spot.') if n_buy else 'None has a single standout year, so buy on condition and history.'))
        fam_compares = [c for c in compares if any(m.startswith(slug + '/') for m in c['models'])]
        _rel_buy = [(g['title'], [t['year'] for t in g['flags'] if t['flag'] == 'buy']) for g in gens]
        _rel_buy = [(t, ys) for t, ys in _rel_buy if ys]
        _rel_avoid = [(g['title'], [t['year'] for t in g['flags'] if t['flag'] == 'avoid']) for g in gens]
        _rel_avoid = [(t, ys) for t, ys in _rel_avoid if ys]
        _short = fname(slug, True) or label
        _rel_a = ('It depends on the generation. The years owners and specialists recommend are ' + '; '.join(f'{t}: {", ".join(ys)}' for t, ys in _rel_buy) + '.') if _rel_buy else ''
        _avd_a = ('The years with documented problems are ' + '; '.join(f'{t}: {", ".join(ys)}' for t, ys in _rel_avoid) + '. Years whose only issue is a recall are fine if the recall work was done.') if _rel_avoid else ''
        faq_ld = [{'@type': 'Question', 'name': f'What are the best {g["title"]} years to buy?', 'acceptedAnswer': {'@type': 'Answer', 'text': LINK_RE.sub(lambda m: m.group(3), g['answer'])}} for g in gens if g['answer']]
        if _avd_a: faq_ld.insert(0, {'@type': 'Question', 'name': f'What {_short} years should I avoid?', 'acceptedAnswer': {'@type': 'Answer', 'text': _avd_a}})
        if _rel_a: faq_ld.insert(0, {'@type': 'Question', 'name': f'What year {_short} is most reliable?', 'acceptedAnswer': {'@type': 'Answer', 'text': _rel_a}})
        # Dec 2, 2026 (Hank: "i like the first hand notes"): show Hank's own-truck notes on the family best-years page too.
        _own_owned = {'land-cruiser/80-series': 'owned a 1996 80 Series', 'g-class/g500': 'owns a 2007 G500', 'jeep/tj-unlimited': 'owned a 2004 and a 2005 LJ'}
        _own_g = next((g for g in gens if f"{slug}/{g['slug']}" in _own_owned), None)
        _own = {'g': {'slug': _own_g['slug']}, 'owned': _own_owned[f"{slug}/{_own_g['slug']}"], 'notes': (pages[slug].get(_own_g['slug']) or {}).get('owner_notes') or [], 'title': _own_g['title']} if _own_g else None
        render('best_years.html', f'models/{slug}/best-years.html', '../../', fam=fam, gens=gens, lead=lead, compares=fam_compares, active='models', rel_buy=_rel_buy, rel_avoid=_rel_avoid, short=_short, own=_own,
               crumbs=[('Models', 'models/'), (label, f'models/{slug}/'), ('Best years', f'models/{slug}/best-years.html')],
               jsonld=([{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': faq_ld}] if faq_ld else []),
               title=({'g-class': 'G-Wagon Years to Avoid (2002–04) & Best Years (2005–08)'}.get(slug) or fit_title(f'{fname(slug, True)} Years to Avoid (and the Best Years to Buy)', f'{fname(slug, True)} Years to Avoid (and the Best to Buy)', f'{fname(slug, True)} Years to Avoid & Best Years')),
               description=fit_desc((f'Best {_short} years: ' + '; '.join(f'{t} {yjoin(ys, 2)}' for t, ys in _rel_buy[:3]) + '. ' if _rel_buy else '') + (f'Avoid: ' + '; '.join(f'{t} {yjoin(ys, 2)}' for t, ys in _rel_avoid[:2]) + '. ' if _rel_avoid else '') + f'{fname(slug)} years to avoid and the best to buy, with the problems and recalls behind each call.'),
               credits='')
        by_fam.append({'slug': slug, 'label': label})
    for c in compares:
        ms = [model_info(m, '../') for m in c['models']]
        names = {m['key']: m['name'] for m in ms}
        render('compare.html', f'compare/{c["slug"]}.html', '../', c=c, ms=ms, names=names, active='compare', og_type='article',
               og_image=(ms[0]['img'][3:] if ms[0]['img'] else None),
               crumbs=[('Compare', 'compare/'), (c['title'], f'compare/{c["slug"]}.html')],
               jsonld=[{'@context': 'https://schema.org', '@type': 'Article', 'headline': c['title'], 'description': c['description'], 'url': SITE_URL + f'compare/{c["slug"]}/',
                        'publisher': {'@type': 'Organization', 'name': SITE_NAME}},
                       {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': LINK_RE.sub(lambda m: m.group(3), f['a'])}} for f in c.get('faqs', [])]}],
               title=fit_title(c.get('seo_title') or f'{c["title"]}: Which to Buy?', f'{c["title"]}: Which to Buy?', c['title']), description=fit_desc(c['description']), credits='')
    for c in compares:
        c['fam_label'] = ' vs '.join(dict.fromkeys(mlabel(fams[m.split('/')[0]]['maker'], fams[m.split('/')[0]]['name']) for m in c['models']))
    render('compare_hub.html', 'compare/index.html', '../', compares=compares, by_fam=by_fam, active='compare', crumbs=[('Compare', 'compare/')],
           jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Compare', 'url': SITE_URL + 'compare/'}],
           title='Compare boxy 4x4s head to head — BoxyTrucks', description='80 vs 100 Series, JK vs JL, Wrangler vs Bronco, Defender vs Grenadier vs G-Class: sourced head-to-heads and the best years to buy.', credits='')


    # ---------- tire fitment tool ----------
    _clean = lambda t: LINK_RE.sub(lambda m: m.group(3), re.sub(r'\s*\[CONFIRM[^\]]*\]', '', str(t or ''))).strip()
    tf_rows = []
    for slug in FAMILY_ORDER:
        if slug not in fams: continue
        fam = fams[slug]
        for g in fam['generations']:
            p = pages[slug].get(g['slug'])
            ft = ((p or {}).get('x') or {}).get('fitment') or {}
            if not p or not ft.get('max_tire'): continue
            tf_rows.append({'fs': slug, 'gs': g['slug'], 'fam': mlabel(fam['maker'], fam['name']), 'name': p.get('title', g['name']), 'years': g['years'],
                            'stock': [_clean(x) for x in ft.get('stock', [])][:2], 'bolt': _clean((ft.get('wheel') or {}).get('bolt_pattern')),
                            'tires': [{'lift': _clean(t['lift']), 'size': _clean(t['size']), 'note': _clean(t.get('note'))} for t in ft['max_tire']]})
    if tf_rows:
        tf_fams = [{'slug': s, 'label': next(r['fam'] for r in tf_rows if r['fs'] == s)} for s in dict.fromkeys(r['fs'] for r in tf_rows)]
        tf_first = next((r for r in tf_rows if r['fs'] == 'land-cruiser' and r['gs'] == '80-series'), tf_rows[0])
        render('tires.html', 'tires/index.html', '../', rows=tf_rows, fams=tf_fams, first=tf_first, active='tires',
               data_json=Markup(json.dumps(tf_rows, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')),
               crumbs=[('Tire fitment', 'tires/')],
               jsonld=[{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'BoxyTrucks tire fitment tool', 'url': SITE_URL + 'tires/', 'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}],
               title='Biggest Tire Without a Lift: Every Boxy 4x4 Listed',
               description='Pick your truck and lift height to see the biggest tire owners and specialists run on every Land Cruiser, G-Class, Jeep, Bronco, 4Runner and more.', credits='')


    # ---- Field Notes pages, index and RSS ----
    FN_AUTHOR = {'@type': 'Person', 'name': 'Hank', 'url': 'https://boxytrucks.com/about/', 'jobTitle': 'Founder and editor, BoxyTrucks'}  # Field Notes: first name only (Hank, Nov 3, 2026)
    if True:  # index + feed always build, so the Garage menu link never 404s
        (SITE / 'field-notes').mkdir(parents=True, exist_ok=True)
        for i, n in enumerate(NOTES):
            u = SITE_URL + f'field-notes/{n["slug"]}/'
            _ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': n['title'], 'description': n.get('dek', ''), 'url': u,
                   'mainEntityOfPage': u, 'datePublished': n['date'], 'dateModified': str(n.get('updated') or n['date']), 'author': FN_AUTHOR, 'publisher': PUBLISHER,
                   'image': SITE_URL + (n.get('image') or DEFAULT_OG_IMAGE), 'isPartOf': {'@type': 'Blog', 'name': 'Boxy Trucks Field Notes', 'url': SITE_URL + 'field-notes/'}}
            if n.get('about'):
                _ld['about'] = [{'@type': 'Thing', 'name': a} for a in n['about']]
            render('note.html', f'field-notes/{n["slug"]}/index.html', '../../', active='notes', n=n, more=[m for m in NOTES if m is not n][:3],
                   title=fit_title(n.get('seo_title') or n['title'], n['title']), description=fit_desc(n.get('dek', '')), credits=n.get('image_credit', ''),
                   og_image=n.get('image'), og_type='article', jsonld=[_ld], crumbs=[('Field Notes', 'field-notes/'), (n['title'], f'field-notes/{n["slug"]}/')])
        _rigs = [n for n in NOTES if n.get('category') == 'rig']
        if _rigs:
            render('notes_index.html', 'field-notes/show-us-your-rig/index.html', '../../', active='notes', notes=_rigs, fn_cat='rig',
                   fn_h1='Show Us Your Rig', fn_lead=Markup('Readers’ boxy 4x4s, the builds and the trips, in their own words. Want yours here? <a class="inline-link" href="/submit/">Send us your rig</a>.'),
                   title='Show Us Your Rig: readers’ boxy 4x4 builds — BoxyTrucks', description='Reader-submitted boxy 4x4s: the builds, the parts and the trips, in the owners’ own words. Send yours to be featured.',
                   credits='', crumbs=[('Field Notes', 'field-notes/'), ('Show Us Your Rig', 'field-notes/show-us-your-rig/')])
        render('notes_index.html', 'field-notes/index.html', '../', active='notes', notes=NOTES,
               title='Boxy Trucks Field Notes: 4x4 news, with an opinion', description='Short takes from Hank on the boxy 4x4 news that matters to buyers and owners: concepts, recalls, new models and what they mean if you’re shopping.',
               credits='', jsonld=[{'@context': 'https://schema.org', '@type': 'Blog', 'name': 'Boxy Trucks Field Notes', 'url': SITE_URL + 'field-notes/', 'author': FN_AUTHOR, 'publisher': PUBLISHER,
                                    'blogPost': [{'@type': 'BlogPosting', 'headline': n['title'], 'url': SITE_URL + f'field-notes/{n["slug"]}/', 'datePublished': n['date']} for n in NOTES]}],
               crumbs=[('Field Notes', 'field-notes/')])
        _x = lambda t: _html.escape(str(t or ''), quote=False)
        items = ''.join(f'<item><title>{_x(n["title"])}</title><link>{SITE_URL}field-notes/{n["slug"]}/</link><guid>{SITE_URL}field-notes/{n["slug"]}/</guid><pubDate>{n["rfc822"]}</pubDate><description>{_x(n.get("dek"))}</description></item>' for n in NOTES[:20])
        (SITE / 'field-notes' / 'feed.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Boxy Trucks Field Notes</title><link>{SITE_URL}field-notes/</link><description>4x4 news, with an opinion, from BoxyTrucks.</description><language>en-us</language>{items}</channel></rss>\n')

    render('deals.html', 'deals/index.html', '../', active='deals', deals=DEALS, noindex=not DEALS,
           title='Reader deals: discount codes for boxy 4x4 parts | BoxyTrucks', description='Discount codes for BoxyTrucks readers from the parts shops and specialists we link to, by truck: what each code covers and when it ends.',
           credits='', crumbs=[('Reader deals', 'deals/')])
    render('garage.html', 'garage/index.html', '../', active='garage', by_fam=by_fam, n_compare=len(compares), n_tires=len(tf_rows) if tf_rows else 0,
           crumbs=[('Garage', 'garage/')],
           jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Garage', 'url': SITE_URL + 'garage/'}],
           title='The Garage: repairs, tires and best years — BoxyTrucks',
           description='The BoxyTrucks garage: DIY repair guides, the tire fitment tool, head-to-head comparisons, the best years to buy and the best owner resources.', credits='')

    def href(root, slug, gen):
        return f'{root}models/{slug}/{gen}.html'

    garage, faqs = [], []
    for slug in FAMILY_ORDER:
        if slug in flagship:
            p = pages[slug][flagship[slug]]
            label = mlabel(fams[slug]['maker'], p['title']).upper()
            if p.get('repairs'):
                r = dict(p['repairs'][0]); r['model'] = label; r['href'] = f'repairs/{slug}/{p["slug"]}/{p["repairs"][0]["slug"]}.html'
                garage.append(r)

    covered = ', '.join(SHORT_NAME.get(f['slug'], f['name']) for f in fam_list)
    faqs = [
        {'model': 'ABOUT', 'q': 'What is BoxyTrucks?',
         'a': 'An independent guide to the square-shouldered 4x4s people actually take off-road: where each generation came from, how it\'s built, what to check before you buy, the repairs owners end up doing, and the suppliers, builders, forums and channels worth knowing. Think Wikipedia meets an overland magazine, written by enthusiasts for hands-on owners.',
         'href': 'models/index.html', 'cta': 'BROWSE THE MODELS'},
        {'model': 'COVERAGE', 'q': 'Which trucks do you cover?',
         'a': f'Right now: {covered}, with a full guide for every generation. More are on the list at the bottom of the models page; if yours isn\'t there yet, tell us.',
         'href': 'models/index.html', 'cta': 'SEE EVERY GENERATION'},
        {'model': 'SOURCES', 'q': 'Where does the information come from?',
         'a': 'Owner\'s and factory service manuals, specialist shops, parts suppliers, long-running owner forums and reputable press. Every guide lists its sources at the bottom. Specs vary by year, market and engine, so always confirm fluids, torque figures and part numbers for your VIN before you start.',
         'href': 'about/disclaimer.html', 'cta': 'READ THE DISCLAIMER'},
        {'model': 'PARTS', 'q': 'How do I find the right parts for my truck?',
         'a': 'Nearly every repair, and every item in each guide\'s “After you buy it” service list, links to the parts you need at suppliers owners trust for that truck, usually with an Amazon search alongside. (Recall checks and a few dealer-only jobs have no parts links.) Use the part numbers, check fitment against your VIN, and when in doubt call the supplier.',
         'href': 'repairs/index.html', 'cta': 'BROWSE ALL REPAIRS'},
        {'model': 'BUYING', 'q': 'Can I buy a truck here?',
         'a': 'No, we don\'t sell anything. Each guide to a truck you can buy links straight to live AutoTempest searches, Fourbie Exchange listings, and Bring a Trailer and Cars & Bids auctions for that generation, and the buying checks tell you what to look at before you hand over money.',
         'href': 'for-sale/index.html', 'cta': 'SEE WHAT\'S FOR SALE'},
        {'model': 'YOUR RIG', 'q': 'Can my truck be featured?',
         'a': 'Yes. Send your truck, the build list and your best off-pavement photos through Show Us Your Rig. The good ones become Featured Builds on the home page and their model page, always credited to you.',
         'href': 'submit/index.html', 'cta': 'SHOW US YOUR RIG'},
        {'model': 'MONEY', 'q': 'How does BoxyTrucks pay for itself?',
         'a': 'Some parts and gear links are affiliate links, including Amazon: if you buy through them we may earn a small commission at no cost to you. It never decides which parts or suppliers we recommend, and we\'re not affiliated with any manufacturer.',
         'href': 'about/affiliate-disclosure.html', 'cta': 'AFFILIATE DISCLOSURE'},
        {'model': 'CORRECTIONS', 'q': 'I spotted a mistake. How do I tell you?',
         'a': 'Use the Show Us Your Rig form and put the correction in the story box, with a source if you have one. Owners know these trucks better than anyone, and we fix errors fast.',
         'href': 'submit/index.html', 'cta': 'SEND A CORRECTION'},
    ]

    suppliers, seen = list(BUILDERS), {b['name'].lower() for b in BUILDERS}
    for slug in FAMILY_ORDER:
        for p in pages.get(slug, {}).values():
            for m in p.get('mods', []):
                for w in m.get('who', []):
                    if w['name'].lower() in seen or w['name'].startswith('['):
                        continue
                    seen.add(w['name'].lower())
                    suppliers.append({'name': w['name'], 'url': w.get('url'), 'what': f'{fams[slug]["name"]} · {m["cat"].lower()}'})

    home_res = []
    for slug in FAMILY_ORDER:
        if slug in resources:
            r = resources[slug]
            for kind, lab in (('youtube', 'YT'), ('instagram', 'IG')):
                if r[kind]:
                    it = r[kind][0]
                    home_res.append({'kind': lab, 'name': it['name'], 'url': it['url'], 'focus': fams[slug]['name'].upper()})

    render('home.html', 'index.html', '', active='home', jsonld=[{'@context': 'https://schema.org', '@type': 'WebSite', 'name': SITE_NAME, 'url': SITE_URL, 'description': 'An enthusiast guide to boxy 4x4s: history, buying checks, repairs, parts and mods for every generation.', 'potentialAction': {'@type': 'SearchAction', 'target': {'@type': 'EntryPoint', 'urlTemplate': SITE_URL + 'search/?q={search_term_string}'}, 'query-input': 'required name=search_term_string'}}, {'@context': 'https://schema.org', '@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL, 'logo': SITE_URL + 'img/home/lc80-georgia.jpg', 'sameAs': [INSTAGRAM_URL, X_URL, YOUTUBE_URL, TIKTOK_URL]}, {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in faqs]}], title="BoxyTrucks: Buyer's Guides to Boxy 4x4s & SUVs",
           description="Buyer's guides to boxy 4x4s and SUVs: Land Cruiser, 4Runner, G-Wagon, Defender, K5 Blazer, Bronco, Jeep XJ and more. Best years, problems, DIY repairs and specs.",
           garage=garage[:8], faqs=faqs, stories=STORIES, suppliers=suppliers, socials=home_res,
           credits=', '.join(HOME_CREDITS) + ' and others via Unsplash and Pexels')
    render('models.html', 'models/index.html', '../', active='models', crumbs=[('Models', 'models/')], jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Models', 'url': SITE_URL + 'models/'}], title='Models — BoxyTrucks', description='Every boxy 4x4 we cover, family by family and generation by generation: Land Cruiser, G-Class, Defender, Jeep, Bronco, Patrol, Scout and more.', later=LATER, credits='')

    def gen_order(slug):
        return [g['slug'] for g in fams[slug]['generations']]
    rep_groups, mod_groups, res_groups = [], [], []
    for slug in FAMILY_ORDER:
        if slug not in fams:
            continue
        fam = fams[slug]
        for gs in gen_order(slug):
            p = pages[slug].get(gs)
            if not p:
                continue
            h = href('../', slug, gs)
            if p.get('repairs'):
                rep_groups.append({'maker': f'{mlabel(fam["maker"], fam["name"])}', 'fam_short': fam['short'], 'model': p['title'], 'href': h, 'repairs': p['repairs'], 'id': f'{slug}-{gs}', 'fam': slug, 'gen': gs})
            if p.get('mods'):
                mod_groups.append({'maker': f'{mlabel(fam["maker"], fam["name"])}', 'model': p['title'], 'href': h, 'mods': p['mods'], 'fam': slug, 'gen': gs, 'order': len(mod_groups)})
        res_groups.append({'maker': fam['maker'], 'name': fam['name'], 'short': fam['short'], 'href': f'../models/{slug}/index.html', 'res': resources[slug]})

    n_repair_pages = 0
    for slug in FAMILY_ORDER:
        if slug not in fams:
            continue
        fam = fams[slug]
        for gs in gen_order(slug):
            p = pages[slug].get(gs)
            if not p or not p.get('repairs'):
                continue
            model = mlabel(fam['maker'], p['title'])
            reps = p['repairs']
            for r in reps:
                rt = LINK_PLAIN(r.get('title', ''))
                steps = [x.strip() for x in re.split(r'(?<=[.!?])\s+(?=[A-Z])', LINK_PLAIN(r.get('fix', ''))) if len(x.strip()) > 3]
                tools = [x.strip() for x in str(r.get('tools', '')).split('·') if x.strip()]
                url = SITE_URL + f'repairs/{slug}/{gs}/{r["slug"]}/'
                howto = {'@context': 'https://schema.org', '@type': 'HowTo', 'name': f'{rt}: {model}', 'url': url,
                         'description': LINK_PLAIN(r.get('symptoms', ''))[:300],
                         'tool': [{'@type': 'HowToTool', 'name': t[:120]} for t in tools[:12]],
                         'supply': [{'@type': 'HowToSupply', 'name': pt.get('name', '')} for pt in (r.get('parts') or [])][:12],
                         'step': [{'@type': 'HowToStep', 'position': i + 1, 'text': st} for i, st in enumerate(steps)],
                         'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL}}
                others = [o for o in reps if o is not r]
                render('repair.html', f'repairs/{slug}/{gs}/{r["slug"]}.html', '../../../', fam=fam, p=p, r=r, gs=gs, noindex=(f'{slug}/{gs}/{r["slug"]}' in REPAIR_NOINDEX), og_image=(f'img/{slug}/{p["hero_photo"]}' if p.get('hero_photo') else None), model=model, steps=steps, others=others,
                       gen_href=f'../../../models/{slug}/{gs}.html', fam_slug=slug, gen_slug=gs, active='repairs', has_specs=bool(p.get('plate') or (p.get('baseline_service') or {}).get('items')), og_type='article', part_search=suppliers_cfg.get(slug, []),
                       crumbs=[('Repair guides', 'repairs/'), (model, f'models/{slug}/{gs}/'), (rt, f'repairs/{slug}/{gs}/{r["slug"]}/')],
                       jsonld=[howto], title=(r.get('seo_title') or repair_title(slug, gs, rt, model)),
                       description=(f'{model}: ' + LINK_PLAIN(r.get('symptoms', '')))[:158], credits='')
                n_repair_pages += 1
    print(f'  repair pages: {n_repair_pages}')
    rc_groups, rc_recent, n_items, n_tsbs = [], [], 0, 0
    for slug in FAMILY_ORDER:
        if slug not in fams:
            continue
        fam = fams[slug]
        for gs in gen_order(slug):
            p = pages[slug].get(gs)
            if not p:
                continue
            rc = (p.get('x') or {}).get('recalls') or {}
            items, tsbs = rc.get('items') or [], rc.get('tsbs') or []
            if not items and not tsbs:
                continue
            model = mlabel(fam['maker'], p['title'])
            h = f'../models/{slug}/{gs}.html'
            rc_groups.append({'fam': slug, 'gen': gs, 'model': model, 'href': h, 'items': items, 'tsbs': tsbs})
            n_items += len(items); n_tsbs += len(tsbs)
            for r in items:
                m = re.search(r'(\d\d)V(\d{3})', r.get('ref', '') or '')
                if m:
                    _yy = int(m.group(1)); rc_recent.append(((2000 + _yy) if _yy < 60 else (1900 + _yy), int(m.group(2)), dict(r, model=model, href=h)))
    rc_recent = [r for *_, r in sorted(rc_recent, key=lambda t: (t[0], t[1]), reverse=True)[:12]]
    render('recalls.html', 'recalls/index.html', '../', active='recalls', groups=rc_groups, recent=rc_recent, n_items=n_items, n_tsbs=n_tsbs,
           fam_opts=[{'slug': f, 'label': mlabel(fams[f]['maker'], fams[f]['name'])} for f in FAMILY_ORDER if f in fams and any(g['fam'] == f for g in rc_groups)],
           crumbs=[('Garage', 'garage/'), ('Recall tracker', 'recalls/')],
           jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Recall tracker', 'url': SITE_URL + 'recalls/'}],
           title='Recall tracker: every recall for boxy 4x4s, by model — BoxyTrucks', description=f'{n_items} recalls and {n_tsbs} service bulletins for Land Cruisers, G-Wagens, Defenders, Jeeps, Broncos and more, by generation, with links to NHTSA.', credits='')
    im_cards = []
    for slug in FAMILY_ORDER:
        if slug not in fams:
            continue
        fam = fams[slug]
        for gs in gen_order(slug):
            p = pages[slug].get(gs)
            imp = ((p or {}).get('x') or {}).get('import') if p else None
            if imp and imp.get('paragraphs'):
                im_cards.append({'fam': mlabel(fam['maker'], fam['name']), 'model': mlabel(fam['maker'], p['title']), 'href': f'../models/{slug}/{gs}.html', 'text': imp['paragraphs'][0]})
    from datetime import date as _d
    _t = _d.today()
    render('importing.html', 'importing/index.html', '../', active='importing', cards=im_cards, year=_t.year, cutoff=f'{_t.strftime("%B")} {_t.year - 25}', updated=_t.strftime('%B %Y'),
           crumbs=[('Garage', 'garage/'), ('Importing', 'importing/')],
           jsonld=[{'@context': 'https://schema.org', '@type': 'Article', 'headline': 'How to import a boxy 4x4 into the US: the 25-year rule, duty and state registration', 'url': SITE_URL + 'importing/', 'dateModified': _t.isoformat(), 'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL}}],
           title='Importing a 4x4 to the US: 25-year rule, duty, registration', description='How to import a Land Cruiser, Defender, Patrol or G-Wagen into the US: the NHTSA 25-year rule, EPA 21-year exemption, 2026 duty rates and state registration.', credits='')
    axles = jload(DATA / 'quiz_axles.json') or {}
    def _money(t):
        out = []
        for m in re.finditer(r'\$\s?([\d.,]+)\s?(k)?(?:\s?[–-]\s?\$?([\d.,]+)\s?(k)?)?', t or ''):
            k1 = bool(m.group(2) or (m.group(3) and m.group(4)))
            out.append(float(m.group(1).replace(',', '').rstrip('.')) * (1000 if k1 else 1))
            if m.group(3):
                out.append(float(m.group(3).replace(',', '').rstrip('.')) * (1000 if m.group(4) else 1))
        return out
    qz = []
    for slug in FAMILY_ORDER:
        if slug not in fams:
            continue
        fam = fams[slug]
        for g in fam['generations']:
            p = pages[slug].get(g['slug'])
            if not p:
                continue
            x = p.get('x') or {}
            rows = (x.get('values') or {}).get('ranges') or []
            drv = next((r for r in rows if 'driver' in (r.get('cond', '') or '').lower()), None) or next((r for r in rows if 'used' in (r.get('cond', '') or '').lower()), None) or (rows[1] if len(rows) > 1 else (rows[0] if rows else None))
            _rng = lambda r: _money(str(r.get('range', '')).split(' + ')[0])
            nums = _rng(drv) if drv else []
            allnums = [n for r in rows for n in _rng(r)]
            if not nums and not allnums:
                continue
            ym = re.search(r'(19|20)\d\d', g.get('years', ''))
            y0 = int(ym.group(0)) if ym else None
            if not y0:
                continue
            imp = ' '.join((x.get('import') or {}).get('paragraphs') or [])
            first = (imp.split('. ')[0] if imp else '').lower()
            us = not ('never sold' in first or 'never been sold' in first or 'was never sold' in first or 'sold new only in' in first)
            diffs = [int(m.group(1)) for r in (p.get('repairs') or []) for m in [re.match(r'\s*(\d)', str(r.get('diff', '')))] if m]
            buys = [t['year'] for t in (x.get('timeline') or []) if t.get('flag') == 'buy']
            avoids = sum(1 for t in (x.get('timeline') or []) if t.get('flag') == 'avoid')
            after = sum(len(m.get('who') or []) for m in (p.get('mods') or []))
            tank = None
            for c in x.get('capability') or []:
                if 'fuel' in c.get('k', '').lower() and 'tank' in c.get('k', '').lower() or c.get('k', '').lower().startswith('fuel capacity'):
                    _g = re.search(r'([\d.]+)\s*(?:US )?gal', c.get('v', ''))
                    _l = re.search(r'([\d.]+)\s*L\b', c.get('v', ''))
                    tank = float(_g.group(1)) if _g else (round(float(_l.group(1)) / 3.785, 1) if _l else None)
                    break
            qz.append({'k': f'{slug}/{g["slug"]}', 'name': mlabel(fam['maker'], p['title']), 'years': g.get('years', ''), 'y0': y0,
                       'lo': min(nums) if nums else min(allnums), 'hi': max(nums) if nums else max(allnums), 'top': max(allnums) if allnums else None,
                       'us': us, 'axle': axles.get(f'{slug}/{g["slug"]}'), 'diff': round(sum(diffs) / len(diffs), 1) if diffs else None,
                       'buy': buys[:2], 'avoid': avoids, 'after': after, 'tank': tank, 'rep': (axles.get('_rep') or {}).get(f'{slug}/{g["slug"]}', (axles.get('_rep') or {}).get(slug, 0)), 'verdict': LINK_PLAIN(p.get('verdict', ''))[:220], 'href': f'/models/{slug}/{g["slug"]}/',
                       'img': (f'/img/{slug}/{p["hero_photo"]}' if p.get('hero_photo') else None)})
    render('quiz.html', 'which-4x4/index.html', '../', active='quiz', data_json=Markup(json.dumps(qz, ensure_ascii=False).replace('</', '<\\/')), n=len(qz),
           crumbs=[('Which boxy 4x4?', 'which-4x4/')],
           jsonld=[{'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'Which boxy 4x4? quiz', 'url': SITE_URL + 'which-4x4/', 'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any', 'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'description': 'Answer five questions about budget, use and how hands-on you are, and get a shortlist of boxy 4x4s that fit.', 'publisher': PUBLISHER}],
           title='Which 4x4 Should I Buy? 5-Question Boxy SUV Quiz', description=f'Answer five questions about budget, use, wrenching and imports and get a shortlist from {len(qz)} boxy 4x4 generations, with prices and best years.', credits='')
    def _gen_info(k):
        try:
            _f, _g = k.split('/')
        except ValueError:
            return None
        if _f not in fams or _g not in pages.get(_f, {}):
            return None
        _p = pages[_f][_g]
        return {'name': mlabel(fams[_f]['maker'], _p['title']), 'href': f'../models/{_f}/{_g}.html', 'img': (f'../img/{_f}/{_p["hero_photo"]}' if _p.get('hero_photo') else None)}
    buyers = [jload(f) for f in sorted((DATA / 'buyers').glob('*.json'))] if (DATA / 'buyers').exists() else []
    buyers = [b for b in buyers if b and b.get('picks')]
    for b in buyers:
        picks = []
        for pk in sorted(b['picks'], key=lambda q: q.get('rank', 99)):
            gi = _gen_info(pk.get('model', ''))
            if not gi:
                print(f'  ! buyers/{b["slug"]}: unknown model {pk.get("model")}')
                continue
            picks.append(dict(pk, **gi, id=pk['model'].replace('/', '-'), checklist=(SITE / f'checklists/{pk["model"].replace("/", "-")}.pdf').exists()))
        render('buyer.html', f'best/{b["slug"]}.html', '../', b=b, picks=picks, active='best', og_type='article', more=[o for o in buyers if o is not b],
               crumbs=[('Garage', 'garage/'), ("Buyer's guides", 'best/'), (b['title'], f'best/{b["slug"]}/')],
               jsonld=[{'@context': 'https://schema.org', '@type': 'ItemList', 'name': b['title'], 'url': SITE_URL + f'best/{b["slug"]}/', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': q['name'], 'url': SITE_URL + q['href'].replace('../', '').replace('.html', '/')} for i, q in enumerate(picks)]}]
                      + ([{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': LINK_PLAIN(f['a'])}} for f in b['faqs']]}] if b.get('faqs') else []),
               title=f'{b["title"]} — BoxyTrucks', description=b.get('description', ''), credits='')
    # ---------- Boxy SUVs hub: every generation, grouped new / used / classic ----------
    _axles = json.loads((DATA / 'quiz_axles.json').read_text()) if (DATA / 'quiz_axles.json').exists() else {}
    _bx = {'new': [], 'used': [], 'classic': []}
    _checked = 'October 2026'
    for _fs in FAMILY_ORDER:
        if _fs not in fams: continue
        _fam = fams[_fs]
        for _g in _fam['generations']:
            _p = pages[_fs].get(_g['slug'])
            if not _p: continue
            _x = _p.get('x') or {}
            _rng = (_x.get('values') or {}).get('ranges') or []
            _price = next((r['range'] for r in _rng if 'driver' in r.get('cond', '').lower()), _rng[1]['range'] if len(_rng) > 1 else '')
            _yrs = str(_g.get('years', ''))
            _ys = [int(v) for v in re.findall(r'(?<!\d)(19\d\d|20\d\d)(?!\d)', _yrs)]
            _end = 9999 if re.search(r'present|announced|revealed', _yrs, re.I) else (max(_ys) if _ys else 0)
            if re.search(r'announced|revealed', _yrs, re.I):
                continue
            _grp = 'new' if _end == 9999 else ('classic' if _end and _end < 1990 else 'used')
            _row = {'name': sname(_fs, _g) or mlabel(_fam['maker'], _p.get('title') or _g['name']), 'maker': _fam['maker'], 'years': syears(_yrs) or _yrs,
                    'price': '' if _grp == 'new' else _price, 'axle': _axles.get(f'{_fs}/{_g["slug"]}', ''), 'href': f'models/{_fs}/{_g["slug"]}.html',
                    'img': (f'img/{_fs}/{_p["hero_photo"]}' if _p.get('hero_photo') else None),
                    'years_href': f'models/{_fs}/{_g["slug"]}/years.html' if (SITE / f'models/{_fs}/{_g["slug"]}/years.html').exists() else None,
                    'prob_href': f'models/{_fs}/{_g["slug"]}/problems.html' if (SITE / f'models/{_fs}/{_g["slug"]}/problems.html').exists() else None,
                    'start': min(_ys) if _ys else 0}
            _bx[_grp].append(_row)
    for _k in _bx:
        _bx[_k].sort(key=lambda r: (-r['start'], r['name']))
    _groups = [{'id': 'new', 'title': 'New boxy SUVs you can buy today', 'rows': _bx['new'],
                'lead': 'Still in production. Some are sold in the US and some are import-only for now; each guide says which.'},
               {'id': 'used', 'title': 'Used boxy SUVs worth buying', 'rows': _bx['used'],
                'lead': 'Modern enough to daily, old enough to be bargains (some of them, anyway). Check the years to avoid before you shop.'},
               {'id': 'classic', 'title': 'Classic boxy 4x4s', 'rows': _bx['classic'],
                'lead': 'The originals, built before 1990. Buy the best one you can afford; rust and old repairs cost more than the purchase price.'}]
    _sfa_new = [r['name'] for r in _bx['new'] if r['axle'] == 'sfa']
    _cheap = sorted([r for r in _bx['used'] if r['price']], key=lambda r: int((re.findall(r'\$(\d+)', r['price']) or ['999'])[0]))[:6]
    _faqs = []
    if _sfa_new:
        _faqs.append({'q': 'Which new boxy SUVs still have a solid front axle?', 'a': 'Of the boxy 4x4s still in production that we cover: ' + ', '.join(_sfa_new) + '. Most new SUVs, boxy or not, use independent front suspension.'})
    if _cheap:
        _faqs.append({'q': 'What is the cheapest boxy 4x4 worth buying?', 'a': 'On driver-quality prices from our ' + _checked + ' checks, the most affordable used boxy 4x4s are ' + '; '.join(f"{r['name']} ({r['price']})" for r in _cheap) + '. Check the years to avoid and the problems page for each before you buy.'})
    _byname = {r['name']: r for g_ in _bx.values() for r in g_}
    def _pick(*names):
        for n in names:
            for k, r in _byname.items():
                if n.lower() == k.lower(): return r
        return None
    _picks = []
    for lab, names, why in [
        ('Boxiest new SUV', ('W463A G-Wagon (2019+)',), 'The G-Class is still the squarest shape on sale, and it keeps three locking differentials.'),
        ('New, with a solid front axle', ('Ineos Grenadier',), 'Body-on-frame, solid axles front and rear, and built to be fixed in the field.'),
        ('New and sensible', ('Land Cruiser 250',), 'Toyota went back to a boxy shape for the 250, with a ladder frame and full-time 4WD.'),
        ('Best used buy', ('100 Series Land Cruiser', '100 Series'), 'A V8 Land Cruiser that is still affordable, with known problems that are well documented.'),
        ('Classic icon', ('Land Cruiser FJ40',), 'The original boxy Toyota. Buy the most solid one you can afford.')]:
        r = _pick(*names)
        if r: _picks.append({'label': lab, 'name': r['name'], 'href': r['href'], 'img': r['img'], 'why': why, 'price': r['price'], 'years': r['years'], 'years_href': r['years_href']})
    _faqs.insert(0, {'q': 'What is the boxiest SUV you can buy?', 'a': 'New, the boxiest shapes on sale are the Mercedes G-Class, the Ineos Grenadier and the Jeep Wrangler, with the Toyota Land Cruiser 250 and Lexus GX 550 as the boxiest mainstream choices. Used, the Land Cruiser 60, 80 and 100 Series, the old Land Rover Defender 90/110 and the W463 G-Class are the classic square shapes. All ' + str(sum(len(v) for v in _bx.values())) + ' are compared in the table on this page.'})
    _faqs.append({'q': 'What makes an SUV "boxy"?', 'a': 'Upright pillars, flat glass, short overhangs and a square roofline: shapes set by function (headroom, visibility, a roof rack that actually fits) rather than a wind tunnel. Most also share a separate ladder frame and real low-range four-wheel drive.'})
    _total = sum(len(v) for v in _bx.values())
    render('boxy_suvs.html', 'best/boxy-suvs.html', '../', groups=_groups, faqs=_faqs, total=_total, picks=_picks, checked=_checked, active='best', og_type='article',
           crumbs=[('Garage', 'garage/'), ("Buyer's guides", 'best/'), ('Boxy SUVs', 'best/boxy-suvs/')],
           jsonld=[{'@context': 'https://schema.org', '@type': 'Article', 'headline': 'Boxy SUVs: every boxy 4x4 you can buy, new and used', 'url': SITE_URL + 'best/boxy-suvs/'},
                   {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Boxy SUVs', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': r['name'], 'url': SITE_URL + r['href'].replace('.html', '/')} for i, r in enumerate([r for g_ in _groups for r in g_['rows']])]},
                   {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in _faqs]}],
           title="Boxy SUVs: Every Boxy 4x4 You Can Buy, New & Used",
           description=fit_desc(f'Every boxy SUV and 4x4, new and used: {_total} trucks from the Land Cruiser, Defender and G-Wagon to the Bronco, Scout and Jimny, with prices, solid-axle status and years to avoid.'), credits='')
    _gifts = jload(DATA / 'gifts.json') if (DATA / 'gifts.json').exists() else None
    if _gifts:  # holiday gift guide (Hank, Nov 6, 2026)
        _gc = sum(len(x['items']) for x in _gifts['groups'])
        render('gifts.html', f'best/{_gifts["slug"]}.html', '../', g=_gifts, count=_gc, active='best', og_type='article',
               crumbs=[('Garage', 'garage/'), ("Buyer's guides", 'best/'), ('Gift guide', f'best/{_gifts["slug"]}/')],
               jsonld=[{'@context': 'https://schema.org', '@type': 'ItemList', 'name': _gifts['title'], 'url': SITE_URL + f'best/{_gifts["slug"]}/',
                        'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': it['name']} for i, it in enumerate([it for x in _gifts['groups'] for it in x['items']])]}],
               title=_gifts['seo_title'], description=fit_desc(_gifts['description']), credits='')
    if buyers:
        render('list_hub.html', 'best/index.html', '../', active='best', crumbs=[('Garage', 'garage/'), ("Buyer's guides", 'best/')],
               h={'title': 'Buyer’s guides', 'eyebrow': f'{len(buyers)} guides · prices checked October 2026', 'lead': 'Shortlists for the questions buyers actually ask: what to get on a budget, for a first truck, for overlanding, for the rocks, and the classics worth keeping. Every pick links to its full guide.',
                  'items': [{'href': 'boxy-suvs.html', 'title': 'Boxy SUVs: every boxy 4x4, new and used', 'eyebrow': 'The full list', 'text': 'Every boxy 4x4 we cover in one table: still on sale, used and classic, with prices, front axle type and the years to avoid.'}] + ([{'href': f'{_gifts["slug"]}.html', 'title': 'Gifts for 4x4 owners', 'eyebrow': 'Holiday gift guide', 'text': _gifts['lead']}] if _gifts else []) + [{'href': f'{b["slug"]}.html', 'title': b['title'], 'eyebrow': f'{len(b["picks"])} picks', 'text': (b.get('lead') or [''])[0]} for b in buyers]},
               title="Buyer's guides: the best boxy 4x4s by budget and use — BoxyTrucks", description='The best boxy 4x4s under $15k and $30k, for a first truck, overlanding, rock crawling and classics, with prices and best years.', credits='')
    # Buying / Owning hubs (Hank, Nov 6, 2026: nav split from Garage)
    _hubtext = {
        'quiz': ('5 questions', 'Answer five questions about budget, use and how hands-on you are, and get a shortlist of boxy 4x4s that fit.'),
        'kits': ('Printable PDFs, pay what you want from $5', "One printable PDF per truck: which years to buy, what it's worth, a tick-box inspection checklist, the known problems and what they cost, recalls and tires."),
        'best': ('Shortlists', 'The best boxy 4x4s under $15k and $30k, for a first truck, overlanding, rock crawling and the classics, plus the holiday gift guide.'),
        'bestyears': ('Every truck', 'The years to buy and the years to avoid for every boxy 4x4 we cover, with the reasons.'),
        'compare': ('Head to head', 'Side-by-side comparisons of the trucks people cross-shop: specs, prices, problems and a verdict.'),
        'checklists': ('Free printables', 'A model-specific checklist to take to the test drive, so nothing gets missed.'),
        'inspection': ('Before you pay', 'How a pre-purchase inspection works, what it should cover and the tools that help.'),
        'importing': ('25-year rule', 'Bringing a Defender, Land Cruiser or G-Wagen into the US: the rules, the paperwork and the traps.'),
        'sale': ('Live listings', 'Boxy 4x4s for sale now, with links to AutoTempest, Fourbie Exchange, Bring a Trailer and Cars & Bids for every model.'),
        'repairs': ('804 guides', 'Step-by-step DIY repairs for the common failures on every truck: difficulty, time, tools and parts.'),
        'tires': ('Every truck', 'The biggest tire on a stock truck and at every lift height, with wheel specs and where to buy.'),
        'recalls': ('By VIN', 'Every safety recall for the trucks we cover, and how to check if yours was done.'),
        'mods': ('Builders and parts', 'The shops, builders and parts suppliers worth knowing, by truck.'),
        'swaps': ('Engine swaps', 'The popular engine swaps for each truck, what they cost and what goes wrong.'),
        'resources': ('Clubs and forums', 'The forums, clubs, YouTube channels and manuals owners actually use.'),
    }
    for _hk, _ht, _hl in (('buying', 'Buying a boxy 4x4', 'Everything for choosing, checking and paying for a boxy 4x4: shortlists, best years, comparisons, inspection checklists and live listings.'),
                          ('owning', 'Owning a boxy 4x4', 'Everything for keeping one running and making it better: repair guides, tire fitment, recalls, builders and the communities worth joining.')):
        _hn = next(n for n in NAV if n['key'] == _hk)
        render('list_hub.html', f'{_hk}/index.html', '../', active=_hk, crumbs=[(_ht, f'{_hk}/')],
               h={'title': _ht, 'eyebrow': f"{len(_hn['children'])} sections", 'lead': _hl, 'parent': False,
                  'items': [{'href': '../' + c['href'], 'title': c['label'], 'eyebrow': _hubtext.get(c['key'], ('', ''))[0], 'text': _hubtext.get(c['key'], ('', ''))[1]} for c in _hn['children']]},
               title=f'{_ht}: guides and tools — BoxyTrucks', description=_hl, credits='')
    swaps = [jload(f) for f in sorted((DATA / 'swaps').glob('*.json'))] if (DATA / 'swaps').exists() else []
    swaps = [x for x in swaps if x and x.get('sections')]
    for sw in swaps:
        trucks = []
        for t in sw.get('trucks', []):
            gi = _gen_info(t.get('model', '')) or {}
            trucks.append({'name': gi.get('name') or t.get('model', ''), 'href': gi.get('href'), 'note': t.get('note', ''), 'model': t.get('model', '')})
        render('swap.html', f'engine-swaps/{sw["slug"]}.html', '../', s=sw, trucks=trucks, active='swaps', og_type='article', more=[o for o in swaps if o is not sw],
               crumbs=[('Garage', 'garage/'), ('Engine swaps', 'engine-swaps/'), (sw['title'], f'engine-swaps/{sw["slug"]}/')],
               jsonld=[{'@context': 'https://schema.org', '@type': 'Article', 'headline': sw['title'], 'url': SITE_URL + f'engine-swaps/{sw["slug"]}/', 'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL}}]
                      + ([{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': LINK_PLAIN(f['a'])}} for f in sw['faqs']]}] if sw.get('faqs') else []),
               title=f'{sw["title"]}: kits and costs', description=sw.get('description', ''), credits='')
    if swaps:
        render('list_hub.html', 'engine-swaps/index.html', '../', active='swaps', crumbs=[('Garage', 'garage/'), ('Engine swaps', 'engine-swaps/')],
               h={'title': 'Engine swaps', 'eyebrow': f'{len(swaps)} swap guides', 'lead': 'The swaps that boxy 4x4 owners actually do: which trucks they go into, the kits and adapters, what it costs, and the emissions and registration catches.',
                  'items': [{'href': f'{x["slug"]}.html', 'title': x['title'], 'eyebrow': x.get('engine', ''), 'text': (x.get('lead') or [''])[0]} for x in swaps]},
               title='Engine swaps for boxy 4x4s: LS, Coyote, Cummins, 1HZ, OM606', description='LS, Coyote, Cummins, Toyota diesel and Mercedes diesel swaps for Land Cruisers, Broncos, Defenders, Jeeps and more: kits, costs and emissions.', credits='')
    render('hub.html', 'repairs/index.html', '../', crumbs=[('Repair guides', 'repairs/')], jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Repair guides', 'url': SITE_URL + 'repairs/'}], active='repairs', title='Repair guides — BoxyTrucks', description='DIY repair guides for boxy 4x4s by model: symptoms, tools, steps and the parts you need, from Land Cruisers to Defenders and Jeeps.', credits='',
           hub={'kind': 'repairs', 'eyebrow': 'From the garage', 'title': 'Repair guides', 'lead': 'The jobs owners actually do, rated for a competent home mechanic — symptoms, the fix, tools and parts. Pick a truck.', 'groups': rep_groups})
    render('hub.html', 'mods/index.html', '../', crumbs=[('Mods & builders', 'mods/')], jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Mods & builders', 'url': SITE_URL + 'mods/'}], active='mods', title='Mods & builders — BoxyTrucks', description='Who makes the parts and who builds the trucks: suspension, armor, lockers and full builds for every boxy 4x4 we cover, sorted by model.', credits='',
           hub={'kind': 'mods', 'eyebrow': 'Mods & builders', 'title': 'Who builds them right', 'lead': 'Suspension, armor, racks, restorations and full builds — the suppliers and shops each platform’s owners actually trust.', 'groups': mod_groups, 'suppliers': suppliers, 'builders': BUILDERS})
    render('hub.html', 'resources/index.html', '../', crumbs=[('Resources', 'resources/')], jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Resources', 'url': SITE_URL + 'resources/'}], active='resources', title='Resources — BoxyTrucks', description='The best YouTube channels, Instagram accounts, owner forums and reference sites for every boxy 4x4 we cover, sorted by model.', credits='',
           hub={'kind': 'resources', 'eyebrow': 'Resources', 'title': 'Channels, accounts, forums & references', 'lead': 'The YouTube channels, Instagram accounts, message boards and reference sources worth your time, filed by truck. Suggestions welcome.', 'groups': res_groups})
    # ---- Boxy market report (monthly, BaT results) and weekly for-sale picks (Hank, Nov 24, 2026) ----
    def _gen_link(fs, gs, sub=None):
        if gs and gen_exists(fs, gs):
            if sub and (SITE / 'models' / fs / gs / f'{sub}.html').exists():
                return f'models/{fs}/{gs}/{sub}.html'
            return f'models/{fs}/{gs}.html'
        return f'models/{fs}/index.html' if fs in fams else None
    def _dh(d):
        d = datetime.date.fromisoformat(str(d)[:10]); return f'{d:%B} {d.day}, {d.year}'
    MARKET = []
    for _mf in sorted((DATA / 'market').glob('*.json'), reverse=True) if (DATA / 'market').exists() else []:
        _r = jload(_mf)
        for _gr in _r['groups']:
            _gr['href'] = _gen_link(_gr['fam'], _gr.get('gen'))
        for _n in _r['notable']:
            _n['href'] = _gen_link(_n['fam'], _n.get('gen')); _n['date_h'] = _dh(_n['date'])
        _r['collected_h'] = _dh(_r['collected'])
        _tot = {'listed': sum(g['listed'] for g in _r['groups']), 'sold': sum(g['sold'] for g in _r['groups'])}
        _r['totals'] = _tot
        MARKET.append(_r)
        render('market_report.html', f'market-report/{_r["month"]}/index.html', '../../', r=_r, groups=_r['groups'], totals=_tot, active='sale',
               crumbs=[('For sale', 'for-sale/'), ('Market report', f'market-report/{_r["month"]}/')], og_type='article',
               jsonld=[{'@context': 'https://schema.org', '@type': 'Article', 'headline': f'What boxy 4x4s actually sold for: {_r["title"]}', 'url': SITE_URL + f'market-report/{_r["month"]}/',
                        'datePublished': _r['collected'], 'about': 'Used 4x4 auction prices'},
                       {'@context': 'https://schema.org', '@type': 'Dataset', 'name': f'BoxyTrucks boxy 4x4 auction prices, {_r["title"]}', 'description': f'Median sale prices, sell-through and ranges for {_tot["listed"]} Bring a Trailer auctions of boxy 4x4s that ended {_r["window"]}.',
                        'url': SITE_URL + f'market-report/{_r["month"]}/', 'creator': PUBLISHER, 'temporalCoverage': _r['window']}],
               title=fit_title(f'Boxy 4x4 Auction Prices, {_r["title"]}: G-Wagen, Land Cruiser, Defender, Bronco', f'Boxy 4x4 Auction Prices: {_r["title"]}'),
               description=fit_desc(f'What {_tot["listed"]} G-Wagens, Land Cruisers, Defenders, Broncos, Jeeps and more did on Bring a Trailer, {_r["window"]}: median sale price, sell-through and the top sales, by generation.'), credits='')
    if MARKET:
        (SITE / 'market-report').mkdir(exist_ok=True)
        (SITE / 'market-report' / 'index.html').write_text(redirect_stub(f'/market-report/{MARKET[0]["month"]}/'))
    PICKS = None
    _pf = sorted((DATA / 'for-sale').glob('*.json'), reverse=True) if (DATA / 'for-sale').exists() else []
    if _pf:
        PICKS = jload(_pf[0])
        _kits_all = json.loads((ROOT / 'data/kits.json').read_text()).get('kits', {}) if (ROOT / 'data/kits.json').exists() else {}
        for _p in PICKS['picks']:
            _p['href'] = _gen_link(_p['fam'], _p.get('gen'), 'problems')
            _k = _kits_all.get(f"{_p['fam']}/{_p.get('gen')}") if _p.get('gen') else None
            if _k and _k.get('url'):
                _p['kit_url'] = _k['url'] + '?utm_source=boxytrucks&utm_medium=referral&utm_campaign=for-sale-picks'; _p['kit_price'] = _k.get('price', '5+')
            _pg = pages.get(_p['fam'], {}).get(_p.get('gen') or '') or {}
            _hf = _pg.get('hero_photo')
            if _hf:
                _ph = next((x for x in _pg.get('photos', []) if x.get('file') == _hf), {})
                _p['photo'] = f"img/{_p['fam']}/{_hf}"
                _p['photo_credit'] = _ph.get('credit', '')
                _p['photo_alt'] = f"A {mlabel(fams[_p['fam']]['maker'], _pg.get('title', ''))} (example photo, not the truck for sale)"
            _e = datetime.datetime.fromisoformat(_p['ends'].replace('Z', '+00:00')).astimezone(datetime.timezone(datetime.timedelta(hours=-5)))
            _p['ends_h'] = f'{_e:%a %b} {_e.day}, {_e.strftime("%I:%M %p").lstrip("0")} ET'
        PICKS['bids_as_of_h'] = _dh(PICKS['bids_as_of'])
    env.globals['FS_PICKS'] = PICKS
    env.globals['LATEST_MARKET'] = MARKET[0] if MARKET else None
    render('hub.html', 'for-sale/index.html', '../', crumbs=[('For sale', 'for-sale/')], jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'For sale', 'url': SITE_URL + 'for-sale/'}], active='sale', title='For sale — BoxyTrucks', description='Find a boxy 4x4 for sale: ready-made AutoTempest, Fourbie Exchange, Bring a Trailer and Cars & Bids searches for every generation, from FJ40s to Grenadiers.', credits='',
           hub={'kind': 'sale', 'eyebrow': 'The one you’ll own someday', 'title': 'For sale now', 'lead': 'Live AutoTempest searches across the major marketplaces, Fourbie Exchange listings from private sellers and 4x4 dealers, plus Bring a Trailer and Cars & Bids auctions and results, for every generation we cover. (Fourbie links show the whole model, not one generation; Cars & Bids lists 1981 and newer.)'})
    # keep old /watch/ URL working
    (SITE / 'watch').mkdir(exist_ok=True)
    (SITE / 'watch' / 'index.html').write_text('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=/resources/"><meta name="robots" content="noindex"><link rel="canonical" href="https://boxytrucks.com/resources/"><title>Moved to Resources — BoxyTrucks</title><a href="/resources/">Resources</a>')

    gens_json = json.dumps({s: [{'slug': g['slug'], 'name': g['name'], 'years': g['years']} for g in fams[s]['generations']] for s in fams})
    _q = json.loads((ROOT / 'social' / 'queue.json').read_text()) if (ROOT / 'social' / 'queue.json').exists() else []
    _recent = [i for i in sorted(_q, key=lambda i: (i.get('posted') or '', i['n'] if isinstance(i.get('n'), int) else 0), reverse=True) if i.get('status') == 'posted' and i.get('link') and (SITE / i['link'] / 'index.html').exists()][:3]
    # /links/ "what you just watched" grid (Hank, Nov 14, 2026: IG had 72 profile visits but 3 link taps, so make /links/ obviously
    # "the guide for the truck you just watched"). Every posted item from every feed, newest first, with a thumbnail of the post itself.
    def _links_feed():
        def _items(path):
            fp = ROOT / path
            if not fp.exists():
                return []
            d = json.loads(fp.read_text())
            return d['items'] if isinstance(d, dict) else d
        def _rel(u):
            u = (u or '').split('?')[0]
            for pre in ('https://boxytrucks.com/', 'http://boxytrucks.com/', '/'):
                if u.startswith(pre):
                    u = u[len(pre):]
            return u if (not u or u.endswith('/')) else u + '/'
        def _photo(spec):
            try:
                return json.loads((ROOT / spec).read_text())['scenes'][0]['photo']
            except Exception:
                return None
        out = []
        for x in _items('social/shorts.json'):
            if x.get('status') == 'posted':
                out.append({'id': x['id'], 'date': x.get('posted', ''), 'kind': 'Tire sizes', 'title': f"{x['label']}: biggest tire that fits", 'href': _rel(x.get('link')), 'src': _photo(x.get('spec', ''))})
        for x in _items('social/shorts-years.json'):
            if x.get('status') == 'posted':
                out.append({'id': x['id'], 'date': x.get('posted', ''), 'kind': 'Years to avoid', 'title': f"{x['label']}: years to avoid", 'href': _rel(x.get('link')), 'src': _photo(x.get('spec', ''))})
        for x in _items('social/specsheets/queue.json'):
            if x.get('status') == 'posted':
                out.append({'id': x['id'], 'date': x.get('posted', ''), 'kind': 'Spec sheet', 'title': f"{x['label']} spec sheet", 'href': _rel(x.get('link')), 'src': x.get('image')})
        for fp in sorted((ROOT / 'social' / 'hank').glob('*/posted.json')):
            x = json.loads(fp.read_text())
            if x.get('link'):
                out.append({'id': x['id'], 'date': x.get('posted', ''), 'kind': "From Hank's garage", 'title': x.get('title', ''), 'href': _rel(x['link']), 'src': x.get('video'), 'hank': True, 'at': x.get('thumb_at', 2)})
        for x in _items('social/queue.json'):
            if x.get('status') == 'posted' and x.get('link'):
                _cap = (x.get('caption') or '').strip()
                _first = _cap.split('\n')[0].strip().rstrip('.') if _cap else ''
                _note = next((n for n in NOTES if _rel(x['link']) == f"field-notes/{n['slug']}/"), None)
                _hank = "From Hank's garage" in _cap
                out.append({'id': f"q{x['n']}", 'date': x.get('posted', ''), 'kind': 'Field Note' if _note else ("From Hank's garage" if _hank else 'Buyer’s guide'),
                            'title': x.get('title') or (_note or {}).get('title') or _first, 'href': _rel(x['link']), 'hank': _hank,
                            'src': x.get('image') or (x.get('images') or [None])[0] or x.get('video')})
        for n in NOTES:
            if n.get('category') == 'rig' and n.get('image'):
                out.append({'id': 'note-' + n['slug'], 'date': str(n.get('date', '')), 'kind': 'Reader rig', 'title': n.get('title', ''), 'href': f"field-notes/{n['slug']}/", 'src': 'site/' + n['image']})
        # Same-day ties (2-3 posts a day): within a source, later list entries were posted later, so keep that order.
        for _i, _it in enumerate(out):
            _it['seq'] = _i - (100000 if _it['kind'] == 'Spec sheet' else 0)  # spec sheets are Pinterest-only; same-day Reels come first
        seen, feed = set(), []
        for it in sorted(out, key=lambda i: (i['date'], i['seq']), reverse=True):
            if not it['href'] or it['id'] in seen or not (SITE / it['href'] / 'index.html').exists():
                continue
            seen.add(it['id'])
            feed.append(it)
            if len(feed) == 24:
                break
        tdir = SITE / 'links' / 'thumbs'
        tdir.mkdir(parents=True, exist_ok=True)
        from PIL import Image
        for it in feed:
            dst = tdir / f"{it['id']}.jpg"
            src = it.pop('src', None)
            if not dst.exists() and src:
                sp = ROOT / src
                try:
                    if sp.suffix.lower() in ('.mp4', '.mov'):
                        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(it.get('at', 2)), '-i', str(sp), '-frames:v', '1', str(dst)], check=True)
                        im = Image.open(dst)
                    else:
                        im = Image.open(sp)
                    im = im.convert('RGB')
                    w, h = im.size
                    tw = min(w, int(h * 4 / 5))
                    th = min(h, int(tw * 5 / 4))
                    left, top = (w - tw) // 2, (h - th) // 2
                    im.crop((left, top, left + tw, top + th)).resize((300, 375)).save(dst, quality=80)
                except Exception as e:
                    print('links thumb failed', it['id'], e)
            it['thumb'] = f"links/thumbs/{it['id']}.jpg" if dst.exists() else None
        return feed
    _feed = _links_feed()
    _guides = sorted([{'name': mlabel(fams[_f]['maker'], pages[_f][_g]['title']), 'href': f'models/{_f}/{_g}/'} for _f in fams for _g in pages.get(_f, {}) if pages[_f][_g] and (SITE / 'models' / _f / _g / 'index.html').exists()], key=lambda g: g['name'])
    render('links.html', 'links/index.html', '../', active='', recent=_recent, feed=_feed, guides=_guides, hide_newsletter=True, noindex=True,
           title='BoxyTrucks Links', description='Links from the BoxyTrucks Instagram and X: the latest posts, the which-4x4 quiz, free inspection checklists and the newsletter.', credits='')
    render('submit.html', 'submit/index.html', '../', active='submit', crumbs=[('Show Us Your Rig', 'submit/')], title='Show Us Your Rig — BoxyTrucks', description='Show Us Your Rig: send photos and the story of your boxy 4x4 build for a feature on BoxyTrucks. Off-road shots preferred.', credits='Hasse Lossius via Unsplash', gens_json=gens_json, submit_email=SUBMIT_EMAIL, rig_endpoint=RIG_ENDPOINT, site_url=SITE_URL)
    render('privacy.html', 'about/privacy.html', '../', active='', title='Privacy — BoxyTrucks', description='What BoxyTrucks collects, why, and who processes it: Google Analytics, the submission form, affiliate cookies and GitHub hosting.', credits='', crumbs=[('Privacy', 'about/privacy.html')])
    _ngens = sum(1 for _fs in pages for _gs, _pg in pages[_fs].items() if _pg)
    _nreps = sum(len((_pg or {}).get('repairs') or []) for _fs in pages for _pg in pages[_fs].values())
    _nshops = len({_html_dom(pt.get('url', '')) for _fs in pages for _pg in pages[_fs].values() for r in ((_pg or {}).get('repairs') or []) for pt in (r.get('parts') or []) if pt.get('url')} - {''})
    render('partner.html', 'partner/index.html', '../', active='', crumbs=[('Partner with us', 'partner/')], sponsors=SPONSORS, n_gens=_ngens, n_fams=len(fams), n_repairs=_nreps, n_shops=_nshops,
           title='Partner with BoxyTrucks — sponsorship for 4x4 specialists', description='Sponsorship packages for parts suppliers and specialists: put your shop on the guides and repair pages for the trucks you know best.', credits='')
    def _media_kit():
        md = ROOT / 'social' / 'metrics'
        site_m = json.loads((md / 'site.json').read_text()) if (md / 'site.json').exists() else []
        fol = json.loads((md / 'followers.json').read_text()) if (md / 'followers.json').exists() else []
        posts = json.loads((md / 'posts.json').read_text()) if (md / 'posts.json').exists() else []
        weeks = sorted({x['week'] for x in site_m})
        mk = {}
        if weeks:
            lw = weeks[-1]
            cur = {x['metric']: x for x in site_m if x['week'] == lw and x['metric'] != 'affiliate_clicks_page'}
            def v(k):
                return cur[k]['value'] if k in cur else None
            fmt = lambda n: f"{n:,}" if isinstance(n, int) else (n if n is not None else '—')
            mk.update(search_clicks=fmt(v('search_clicks')), search_impressions=fmt(v('search_impressions')),
                      pages_indexed=fmt(v('pages_indexed')), users=fmt(v('users')),
                      search_period=cur.get('search_clicks', {}).get('period', ''), ga_period=cur.get('users', {}).get('period', ''))
            first = [x for x in site_m if x['metric'] == 'search_clicks' and x['week'] != weeks[0]]
            first = first[0] if first else None
            if first and v('search_clicks') and first['value'] and first['week'] != lw:
                mk['search_growth'] = f"up from {first['value']:,}"
                mk['first_week'] = datetime.date.fromisoformat(first['week']).strftime('%b %-d')
            names = {'sessions_google': 'Google', 'sessions_chatgpt': 'ChatGPT', 'sessions_instagram': 'Instagram', 'sessions_youtube': 'YouTube', 'sessions_x': 'X', 'sessions_pinterest': 'Pinterest', 'sessions_reddit': 'Reddit'}
            mk['sources'] = sorted([{'name': n, 'value': v(k)} for k, n in names.items() if v(k)], key=lambda s: -s['value'])
            mk['updated'] = datetime.date.fromisoformat(lw).strftime('%B %-d, %Y')
        fw = sorted({x['week'] for x in fol})
        pn = {'instagram': 'Instagram', 'youtube': 'YouTube', 'pinterest': 'Pinterest', 'x': 'X', 'tiktok': 'TikTok'}
        if fw:
            mk['followers'] = [{'name': pn.get(x['platform'], x['platform']), 'followers': f"{x['followers']:,}"} for x in fol if x['week'] == fw[-1] and x['platform'] in ('instagram', 'youtube') ]
        latest = {}
        for x in posts:
            k = (x.get('post_id'), x.get('platform'))
            if k not in latest or x.get('snapshot', '') >= latest[k].get('snapshot', ''):
                latest[k] = x
        lp = list(latest.values())
        mk['social_views'] = f"{sum(int(x.get('views') or 0) for x in lp):,}"
        by = {}
        for x in lp:
            by[x.get('platform')] = by.get(x.get('platform'), 0) + int(x.get('views') or 0)
        mk['platforms'] = [{'name': pn.get(k, k), 'views': f"{n:,}"} for k, n in sorted(by.items(), key=lambda t: -t[1]) if n]
        mk['top'] = [{'title': x.get('title'), 'platform': x.get('platform_name') or pn.get(x.get('platform'), ''), 'views': f"{int(x.get('views') or 0):,}", 'url': x.get('url')} for x in sorted(lp, key=lambda x: -int(x.get('views') or 0))[:5]]
        return mk
    render('media_kit.html', 'media-kit/index.html', '../', active='', crumbs=[('Partner with us', 'partner/'), ('Media kit', 'media-kit/')], mk=_media_kit(),
           n_gens=_ngens, n_fams=len(fams), n_repairs=_nreps, n_shops=_nshops, contact=SPONSORS.get('contact', 'boxytrucks@gmail.com'), ig=INSTAGRAM_URL, yt=YOUTUBE_URL,
           title='BoxyTrucks media kit: audience, reach and partnerships', description='BoxyTrucks media kit: Google search reach, readers, social views and followers, top posts, and ways for 4x4 brands to partner. Updated weekly.', credits='')
    render('about.html', 'about/index.html', '../', active='', title='About BoxyTrucks: how we research and make money', description='Who makes BoxyTrucks, how every guide is sourced, how best years are chosen, how we make money and how to send corrections.', credits='',
           crumbs=[('About', 'about/')], n_gens=_ngens, n_fams=len(fams), n_repairs=_nreps,
           jsonld=[{'@context': 'https://schema.org', '@type': 'AboutPage', 'name': 'About BoxyTrucks', 'url': SITE_URL + 'about/', 'mainEntity': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE_URL, 'email': 'boxytrucks@gmail.com', 'sameAs': [INSTAGRAM_URL, X_URL, YOUTUBE_URL, TIKTOK_URL], 'founder': dict(PERSON, description='Has owned two Jeep LJs, a 60 and an 80 Series Land Cruiser, an FJ Cruiser, four 4Runners and a 2007 Mercedes G500; building websites since 2001.', homeLocation={'@type': 'Place', 'name': 'Upstate South Carolina'})}}])
    render('disclaimer.html', 'about/disclaimer.html', '../', active='', title='Disclaimer — BoxyTrucks', description='BoxyTrucks specs, fluids and repair guides are for general information: verify against your manual or a qualified mechanic.', credits='', crumbs=[('Disclaimer', 'about/disclaimer.html')])
    render('cookies.html', 'about/cookies.html', '../', active='', title='Cookies — BoxyTrucks', description='The cookies BoxyTrucks sets (Google Analytics only), how long they last, and how to accept, refuse or change your choice.', credits='', crumbs=[('Cookies', 'about/cookies.html')])
    render('disclosure.html', 'about/affiliate-disclosure.html', '../', active='', title='Affiliate disclosure — BoxyTrucks', description='How BoxyTrucks uses affiliate links, including Amazon Associates, what we earn from them and why it never changes what we recommend.', credits='', crumbs=[('Affiliate disclosure', 'about/affiliate-disclosure.html')])
    render('newsletter_thanks.html', 'newsletter/thanks.html', '../', noindex=True, hide_newsletter=True, title='Check your inbox — BoxyTrucks', description='One more step: confirm your subscription to The Boxy Dispatch.', credits='')
    cl_items = []
    for _slug in FAMILY_ORDER:
        if _slug not in fams:
            continue
        for _g in fams[_slug]['generations']:
            _pdf = f'checklists/{_slug}-{_g["slug"]}.pdf'
            _pg = pages[_slug].get(_g['slug'])
            if _pg and (SITE / _pdf).exists():
                cl_items.append({'fam': mlabel(fams[_slug]['maker'], fams[_slug]['name']), 'model': _pg['title'], 'href': '/' + _pdf, 'id': f'{_slug}-{_g["slug"]}'})
    from itertools import groupby as _gb
    cl_groups = [(k, list(v)) for k, v in _gb(cl_items, key=lambda c: c['fam'])]
    render('checklists.html', 'inspection-checklists/index.html', '../', active='checklists', groups=cl_groups, n=len(cl_items), hide_newsletter=True,
           crumbs=[('Garage', 'garage/'), ('Inspection checklists', 'inspection-checklists/')],
           jsonld=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Pre-purchase inspection checklists for boxy 4x4s', 'url': SITE_URL + 'inspection-checklists/', 'description': 'Printable, model-specific pre-purchase inspection checklists.', 'isAccessibleForFree': True, 'publisher': PUBLISHER}],
           title='Free 4x4 pre-purchase inspection checklists — BoxyTrucks', description=f'{len(cl_items)} printable pre-purchase inspection checklists: Land Cruiser, G-Wagen, Defender, Jeep, Bronco and more. Model-specific checks, years, recalls.', credits='')
    _kits = json.loads((ROOT / 'data/kits.json').read_text()).get('kits', {}) if (ROOT / 'data/kits.json').exists() else {}
    bk_items = []
    for _g, _k in _kits.items():
        if not _k.get('url'):
            continue
        _f, _s = _g.split('/')
        bk_items.append({**_k, 'fam': _f, 'gen': _s, 'stem': f'{_f}-{_s}'})
    bk_items.sort(key=lambda k: k['name'])
    if bk_items:
        render('buyers_kits.html', 'buyers-kits/index.html', '../', active='kits', kits=bk_items, hide_newsletter=True,
               crumbs=[('Garage', 'garage/'), ("Buyer's Kits", 'buyers-kits/')],
               title="Buyer's Kits: printable used 4x4 buying guides — BoxyTrucks", description=f"{len(bk_items)} printable Buyer's Kits for boxy 4x4s: years to buy, values, inspection checklist, known problems, recalls and tires in one PDF. Pay what you want, from $5.", credits='')
    _insp_path = DATA / 'inspectors.json'
    _insp = json.loads(_insp_path.read_text()) if _insp_path.exists() else {}
    inspectors = []
    for _slug in FAMILY_ORDER:
        _shops = (_insp.get('families') or {}).get(_slug) or []
        if _shops and _slug in fams:
            inspectors.append(({'slug': _slug, 'label': mlabel(fams[_slug]['maker'], fams[_slug]['name'])}, _shops))
    _ins_faq = [
        ('Is a pre-purchase inspection worth it on a used 4x4?', 'Yes. Frame rust, transfer case and locker problems are common on older 4x4s and expensive to fix, and most of them can be found in an hour by someone who knows where to look.'),
        ('Who should inspect a Land Cruiser, G-Wagen or Defender?', 'A specialist in that truck if there is one within reach. If the truck is far away, a nationwide mobile inspection service such as Lemon Squad can send a mechanic; give them the model-specific checklist.'),
        ('What should I check on a used 4x4 before buying?', 'Frame and body rust from the inside, every 4WD mode and each locker, leaks at the axles, knuckles and transfer case, steering and suspension play, signs of hard off-road use, the quality of any modifications, and stored codes and fluids.'),
    ]
    render('inspection.html', 'pre-purchase-inspection/index.html', '../', active='checklists', on_ins=True, inspectors=inspectors, sn='used 4x4',
           history={'name': 'carVertical vehicle history report', 'url': 'https://www.carvertical.com/us', 'note': 'Accident, odometer, title and damage-photo records from registries, insurers and repair shops. Cheaper than Carfax, though Carfax has more service records.'},
           crumbs=[('Garage', 'garage/'), ('Pre-purchase inspection', 'pre-purchase-inspection/')],
           jsonld=[{'@context': 'https://schema.org', '@type': 'Article', 'headline': 'Get a used 4x4 inspected before you buy', 'url': SITE_URL + 'pre-purchase-inspection/', 'description': 'How to get a pre-purchase inspection on a used Land Cruiser, G-Wagen, Defender, Jeep or other boxy 4x4: specialists, mobile inspectors, VIN checks and what to check.'},
                   {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ins_faq]}],
           title='Pre-Purchase Inspection for a Used 4x4: How & Who | BoxyTrucks', description='How to get a used 4x4 inspected before you buy: specialists by truck, mobile inspectors, free VIN checks, the tools to bring and what to check.', credits='')
    render('newsletter_welcome.html', 'newsletter/welcome.html', '../', noindex=True, cl_groups=cl_groups, track_event='newsletter_confirmed', hide_newsletter=True, title="You're in — BoxyTrucks", description='Welcome to The Boxy Dispatch, the weekly BoxyTrucks email.', credits='')
    render('submit_thanks.html', 'submit/thanks.html', '../', active='submit', noindex=True, track_event='rig_submission', hide_newsletter=True, title='Thanks — BoxyTrucks', description='Thanks for sending your rig to BoxyTrucks. We read every submission and will be in touch if we feature it.', credits='')

    render('404.html', '404.html', '', noindex=True, hide_newsletter=True, title='Not found — BoxyTrucks', description='That page took a wrong turn. Search the guides or pick a model family.', credits='')

    # site search index
    strip = lambda t: LINK_RE.sub(lambda m: m.group(3), str(t or ''))
    idx = []
    def add(kind, title, url, model, text, codes=''):
        if not url.startswith('http'): url = pretty_path(url)
        # resolve [CONFIRM …] tags per entry, before truncating, so a cut-off tag can't swallow its neighbours
        e = {'k': kind, 't': confirm_plain(strip(title)), 'u': url, 'm': model, 'x': confirm_plain(strip(text))[:400]}
        if codes:
            e['c'] = codes  # chassis/engine codes: matched by search, not shown
        idx.append(e)
    for _t, _u, _x in [('Repair guides', 'repairs/index.html', 'DIY repair guides by model: symptoms, tools, steps, parts, difficulty, fix'),
                       ('Tire fitment tool', 'tires/index.html', 'biggest tire without a lift, with a lift, tire size, fitment, wheels, bolt pattern'),
                       ('Recall tracker', 'recalls/index.html', 'recalls, service bulletins, TSB, NHTSA, VIN check, by model'),
                       ('Compare', 'compare/index.html', 'head to head comparisons, vs, versus, which to buy'),
                       ('Which boxy 4x4? quiz', 'which-4x4/index.html', 'which 4x4 should I buy, shortlist, quiz, budget, overlanding, rock crawling, daily driver'),
                       ("Buyer’s guides", 'best/index.html', 'best 4x4 under $15k, under $30k, first 4x4, overlanding, rock crawling, classics, buying guide'),
                       ('Inspection checklists', 'inspection-checklists/index.html', 'printable pre-purchase inspection checklist, PPI, test drive, what to check'),
                       ('Pre-purchase inspection', 'pre-purchase-inspection/index.html', 'PPI, pre-purchase inspection, mechanic, specialist, mobile inspector, Lemon Squad, VIN check, history report'),
                       ('Engine swaps', 'engine-swaps/index.html', 'engine swap, LS swap, Coyote, Cummins, diesel swap, 1HZ, OM606, OM617'),
                       ('Importing a 4x4 into the US', 'importing/index.html', 'import, 25-year rule, EPA exemption, duty, registration, JDM, legal'),
                       ('Mods & builders', 'mods/index.html', 'modifications, suppliers, builders, lift kits, armor, racks, restomods'),
                       ('Resources', 'resources/index.html', 'YouTube channels, Instagram accounts, forums, references'),
                       ('For sale', 'for-sale/index.html', 'for sale, buy, AutoTempest, Fourbie Exchange, Bring a Trailer, Cars & Bids, listings, auctions'),
                       ('Show Us Your Rig', 'submit/index.html', 'submit your truck, build, photos, feature, corrections')]:
        add('Tool', _t, _u, 'BoxyTrucks', _x)
    for c in compares:
        add('Compare', c['title'], f'compare/{c["slug"]}.html', c.get('fam_label', ''), 'vs versus comparison which to buy ' + ' '.join(m.split('/')[1].replace('-', ' ') for m in c['models']) + ' ' + c.get('description', ''))
    for b in buyers:
        add("Buyer’s guide", b['title'], f'best/{b["slug"]}.html', 'Buyer’s guides', 'best buying guide ' + b.get('description', ''))
    for sw in swaps:
        add('Engine swap', sw['title'], f'engine-swaps/{sw["slug"]}.html', sw.get('engine', ''), 'engine swap ' + sw.get('description', ''))
    for slug in FAMILY_ORDER:
        if slug not in fams: continue
        fam = fams[slug]
        add('Family', f'{mlabel(fam["maker"], fam["name"])}', f'models/{slug}/index.html', f'{mlabel(fam["maker"], fam["name"])}', ' '.join(fam.get('intro', [])) + ' ' + fam['verdict'])
        for g in fam['generations']:
            p = pages[slug].get(g['slug'])
            model = mlabel(fam['maker'], p['title'] if p else g['name'])
            u = f'models/{slug}/{g["slug"]}.html'
            codes = ' '.join(g.get('codes', []))
            add('Model guide', model, u, model, codes + ' ' + g['summary'] + ' ' + (p.get('verdict', '') if p else ''))
            if not p: continue
            x_ = p.get('x') or {}
            if p.get('plate') or (p.get('baseline_service') or {}).get('items'):
                add('Specs', f'{model} specs, fluids & service intervals', f'models/{slug}/{g["slug"]}/specs.html', model, 'specs spec sheet fluid capacities oil capacity coolant gear oil service intervals wheel tire size bolt pattern lug torque parts numbers printable', codes)
            if (x_.get('fitment') or {}).get('max_tire'):
                if (SITE / f'models/{slug}/{g["slug"]}/problems.html').exists():
                    add('Problems', f'{model} problems to check', f'models/{slug}/{g["slug"]}/problems.html', model, 'common problems, issues, reliability, what to check before you buy, known faults: ' + '; '.join(c.get('head', '') for c in (p.get('buying_checks') or [])), codes)
                if (SITE / f'models/{slug}/{g["slug"]}/years.html').exists():
                    add('Best years', f'{model} years to avoid and best years', f'models/{slug}/{g["slug"]}/years.html', model, 'years to avoid, best years to buy, worst years, which year, model year changes', codes)
                add('Tire fitment', f'Biggest tire for the {model}', f'models/{slug}/{g["slug"]}/tires.html' if (SITE / f'models/{slug}/{g["slug"]}/tires.html').exists() else f'tires/index.html?t={slug}/{g["slug"]}', model, 'biggest tire without a lift, with a lift, max tire size, fitment: ' + '; '.join(f'{t.get("lift")}: {t.get("size")}' for t in x_['fitment']['max_tire']), codes)
            if (x_.get('recalls') or {}).get('items') or (x_.get('recalls') or {}).get('tsbs'):
                add('Recalls', f'{model} recalls & service bulletins', f'recalls/index.html#{slug}-{g["slug"]}', model, 'recall recalls TSB service bulletin NHTSA: ' + '; '.join(r.get('title', '') for r in (x_['recalls'].get('items') or []) + (x_['recalls'].get('tsbs') or [])), codes)
            for r in p.get('repairs', []):
                add('Repair', r['title'], f'repairs/{slug}/{g["slug"]}/{r["slug"]}/', model, r.get('symptoms', '') + ' ' + r.get('tools', ''), codes)
            for f in p.get('faq', []):
                add('Question', f['q'], u + '#faq', model, f['a'], codes)
            for m in p.get('mods', []):
                add('Mods', m['cat'].title() + ' — ' + ', '.join(w['name'] for w in m.get('who', [])), u + '#mods', model, m['why'], codes)
            for s in (p.get('baseline_service') or {}).get('items', []):
                add('Service', s['item'], u + '#service', model, 'fluid capacity interval ' + s.get('spec', '') + ' ' + s.get('interval', '') + ' ' + s.get('note', ''), codes)
        for kind, items in resources[slug].items():
            for it in items:
                add('Resource', it['name'], it['url'], f'{mlabel(fam["maker"], fam["name"])}', (it.get('focus') or it.get('note') or '') + ' ' + {'youtube': 'YouTube channel', 'instagram': 'Instagram account', 'forums': 'Forum', 'other': 'Reference'}[kind])
    for s in suppliers:
        if s.get('url'):
            add('Supplier', s['name'], s['url'], s.get('what', ''), s.get('what', ''))
    (SITE / 'search-index.json').write_text(json.dumps(idx, ensure_ascii=False, separators=(',', ':')))
    render('search.html', 'search/index.html', '../', active='search', title='Search — BoxyTrucks', description='Search model guides, repairs, owner questions, suppliers and resources.', credits='', noindex=True)

    from datetime import date
    today = date.today().isoformat()
    urls = sorted(set(SITEMAP))
    (SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
    # ---- Short links for captions and Stories (Nov 24, 2026): boxytrucks.com/r/<code> -> page + UTM, one code per post ----
    import sys as _sys
    _sys.path.insert(0, str(ROOT / 'scripts'))
    from kit_links import kit_shortlinks as _kit_shortlinks
    _all_short = {**_kit_shortlinks(), **(jload(DATA / 'shortlinks.json') or {})}
    for _code, _sl in _all_short.items():
        _to = _sl['to'] if isinstance(_sl, dict) else _sl
        _src = (_sl.get('src') if isinstance(_sl, dict) else None) or 'instagram'
        _sep = '&' if '?' in _to else '?'
        _dest = f"{_to}{_sep}utm_source={_src}&utm_medium=social&utm_campaign={_code}"
        (SITE / 'r' / _code).mkdir(parents=True, exist_ok=True)
        (SITE / 'r' / _code / 'index.html').write_text(redirect_stub(_dest))
    (SITE / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /submit/thanks/\nDisallow: /newsletter/\nDisallow: /checklists/\nDisallow: /r/\n\nSitemap: {SITE_URL}sitemap.xml\n')

    # ---- llms.txt / llms-full.txt (regenerated from the data on every build, so CI keeps them current) ----
    def _t(x):
        return re.sub(r'\s+', ' ', LINK_RE.sub(lambda m: m.group(3), str(x or ''))).strip()
    def _txt(x):
        if isinstance(x, (list, tuple)):
            return ' '.join(_txt(i) for i in x)
        if isinstance(x, dict):
            return ' '.join(_txt(v) for v in x.values())
        return _t(x)
    gurl = lambda slug, g: SITE_URL + f'models/{slug}/{g}/'
    L = [f'# {SITE_NAME}', '',
         '> An enthusiast guide to boxy, body-on-frame 4x4s for hands-on owners: history, buying checks, '
         'DIY repairs with parts, service baselines, wheel and tire fitment, recalls, values and mods, '
         'one guide per generation. Facts are sourced on each page.', '',
         'Fluid specs, capacities and torque figures are general guidance: always verify against the factory '
         f'manual for the exact vehicle (see {SITE_URL}about/disclaimer/). Parts links may be affiliate links.', '',
         f'Full text of every model guide: {SITE_URL}llms-full.txt', '']
    for slug in FAMILY_ORDER:
        if slug not in fams: continue
        fam = fams[slug]
        L += [f'## {mlabel(fam["maker"], fam["name"])}', '',
              f'- [{mlabel(fam["maker"], fam["name"])} overview]({SITE_URL}models/{slug}/): {_t(fam["verdict"])}']
        for g in fam['generations']:
            p = pages[slug].get(g['slug'])
            if not p: continue
            L.append(f'- [{mlabel(fam["maker"], p["title"])} ({g.get("years", "")})]({gurl(slug, g["slug"])}): {_t(g["summary"])}')
        L.append('')
    # Quick answers (Nov 24, 2026): the verdicts AI assistants get asked for most, with the page to cite
    QA = ['## Quick answers: best years and biggest tires', '']
    for slug in FAMILY_ORDER:
        if slug not in fams: continue
        fam = fams[slug]
        for g in fam['generations']:
            p = pages[slug].get(g['slug'])
            if not p: continue
            _nm = mlabel(fam['maker'], p['title'])
            _bq = next((f for f in p.get('faq', []) if BEST_Q_EARLY.search(f['q'])), None)
            _tq2 = next((f for f in p.get('faq', []) if TIRE_Q.search(f['q'])), None)
            if _bq:
                QA.append(f'- {_nm}, best years and years to avoid: {_t(_bq["a"])} ({gurl(slug, g["slug"])}years/)')
            if _tq2:
                QA.append(f'- {_nm}, biggest tire: {_t(_tq2["a"])} ({gurl(slug, g["slug"])}tires/)')
    QA.append('')
    L += QA
    L += ['## Site', '',
          f'- [Repair guides]({SITE_URL}repairs/): step-by-step DIY repairs, one page each, by model',
          f'- [Specs & fluids]({SITE_URL}models/land-cruiser/100-series/specs/): every generation has a printable specs, fluids and service page at /models/<family>/<generation>/specs/',
          f'- [Problems]({SITE_URL}models/land-cruiser/80-series/problems/): most generations have a common-problems page at /models/<family>/<generation>/problems/ (what to check, repair costs, recalls)',
          f'- [Years to avoid]({SITE_URL}models/4runner/4th-gen/years/): year-by-year best and worst years at /models/<family>/<generation>/years/',
          f'- [Biggest tire]({SITE_URL}models/4runner/5th-gen/tires/): biggest tire at every lift, wheel specs and lift kits at /models/<family>/<generation>/tires/',
          f'- [Recall tracker]({SITE_URL}recalls/): recalls and service bulletins for every generation, latest US recalls first',
          f'- [Importing]({SITE_URL}importing/): the US 25-year rule, EPA exemption, 2026 duty and state registration',
          f'- [Which boxy 4x4?]({SITE_URL}which-4x4/): five-question shortlist tool',
          f'- [Buyer\'s guides]({SITE_URL}best/): best boxy 4x4s by budget and use',
          f'- [Engine swaps]({SITE_URL}engine-swaps/): LS, Coyote, Cummins, Toyota and Mercedes diesel swaps',
          f'- [Inspection checklists]({SITE_URL}inspection-checklists/): printable pre-purchase checklists for every generation',
          f'- [Pre-purchase inspection]({SITE_URL}pre-purchase-inspection/): how to get a used 4x4 inspected, specialists by truck, VIN checks and what to check',
          f'- [About]({SITE_URL}about/): how BoxyTrucks researches and makes money',
          f'- [Instagram @boxytrucks]({INSTAGRAM_URL}): our posts and reader builds',
          f'- [X @boxytrucks]({X_URL}): buying tips and new guides',
          f'- [YouTube @BoxyTrucks]({YOUTUBE_URL}): short buying-guide videos',
          f'- [TikTok @boxytrucks]({TIKTOK_URL}): short buying-guide videos',
          f'- [Mods & builders]({SITE_URL}mods/): suppliers and builders, by model',
          f'- [Resources]({SITE_URL}resources/): YouTube, Instagram, forums and references, by model',
          f'- [For sale]({SITE_URL}for-sale/): AutoTempest, Fourbie Exchange, Bring a Trailer and Cars & Bids searches for every generation',
          f'- [Disclaimer]({SITE_URL}about/disclaimer/)', f'- [Privacy]({SITE_URL}about/privacy/)',
          f'- [Affiliate disclosure]({SITE_URL}about/affiliate-disclosure/)', '']
    (SITE / 'llms.txt').write_text('\n'.join(L))

    F = [f'# {SITE_NAME}: full model guides', '', f'Source: {SITE_URL} · generated {today}', '',
         'Verify every fluid, capacity and torque figure against the factory manual for the exact vehicle. '
         f'Disclaimer: {SITE_URL}about/disclaimer/', '']
    for slug in FAMILY_ORDER:
        if slug not in fams: continue
        fam = fams[slug]
        F += ['', f'# {mlabel(fam["maker"], fam["name"])} ({fam.get("years", "")})', f'URL: {SITE_URL}models/{slug}/', '',
              _txt(fam.get('intro', [])), '', f'Verdict: {_t(fam["verdict"])}']
        for g in fam['generations']:
            p = pages[slug].get(g['slug'])
            if not p: continue
            x = p.get('x') or {}
            F += ['', f'## {mlabel(fam["maker"], p["title"])} ({g.get("years", "")})', f'URL: {gurl(slug, g["slug"])}',
                  f'Codes: {", ".join(g.get("codes", []))}', '', f'Verdict: {_t(p.get("verdict"))}', '']
            for st in p.get('story', []):
                if st.get('heading'): F.append(f'### {_t(st["heading"])}')
                F += [_t(par) for par in st.get('paragraphs', [])] + ['']
            if p.get('plate'):
                F += ['### Data plate'] + [f'- {_t(i["k"]).title()}: {_t(i["v"])}' for i in p['plate']] + ['']
            if p.get('engineering'):
                F += ['### Engineering', _t(p.get('engineering_intro'))] + [f'- {_t(i["k"]).title()}: {_t(i["v"])}' + (f' ({_t(i["note"])})' if i.get('note') else '') for i in p['engineering']] + ['']
            if p.get('generations_table'):
                F += ['### Versions'] + ['- ' + ' · '.join(_t(v) for v in r.values() if v) for r in p['generations_table']] + ['']
            if x.get('timeline'):
                F += ['### Year-by-year'] + [f'- {_t(r["year"])}: {_t(r["change"])}' + (f' [{r["flag"]}]' if r.get('flag') in ('buy', 'avoid') else '') for r in x['timeline']] + ['']
            if x.get('capability'):
                F += ['### Capability'] + [f'- {_t(r["k"])}: {_t(r["v"])}' + (f' ({_t(r["note"])})' if r.get('note') else '') for r in x['capability']] + ['']
            fit = x.get('fitment') or {}
            if fit:
                F.append('### Wheels and tires')
                if fit.get('stock'): F.append(f'- Stock tires: {", ".join(fit["stock"])}')
                for k, v in (fit.get('wheel') or {}).items(): F.append(f'- {k.replace("_", " ").title()}: {_t(v)}')
                for r in fit.get('max_tire', []): F.append(f'- Biggest tire, {_t(r.get("lift"))} lift: {_t(r.get("size"))}' + (f' ({_t(r["note"])})' if r.get('note') else ''))
                F.append('')
            if p.get('buying_checks'):
                F += ['### Buying checks'] + [f'- {_t(c["head"])}: {_t(c["body"])}' for c in p['buying_checks']] + ['']
            if p.get('repairs'):
                F.append('### Common repairs')
                for r in p['repairs']:
                    F += [f'#### {_t(r["title"])}', f'Difficulty {_t(r.get("diff"))} · time {_t(r.get("time"))} · cost {_t(r.get("cost"))}',
                          f'Symptoms: {_t(r.get("symptoms"))}', f'Fix: {_txt(r.get("fix"))}', f'Tools: {_t(r.get("tools"))}', '']
            bs = p.get('baseline_service') or {}
            if bs.get('items'):
                F += ['### Baseline service', _t(bs.get('intro'))] + [f'- {_t(i["item"])}: {_t(i.get("spec"))}' + (f' · {_t(i["interval"])}' if i.get('interval') else '') + (f' ({_t(i["note"])})' if i.get('note') else '') for i in bs['items']] + ['']
            if p.get('faq'):
                F.append('### FAQ')
                for q in p['faq']: F += [f'Q: {_t(q["q"])}', f'A: {_t(q["a"])}', '']
            srcs = list(p.get('sources', [])) + list(x.get('sources', []))
            if srcs:
                F += ['### Sources'] + [f'- {_t(s_["name"])}: {s_["url"]}' for s_ in srcs if s_.get('url')] + ['']
    (SITE / 'llms-full.txt').write_text(confirm_plain(re.sub(r'\n{3,}', '\n\n', '\n'.join(F))))

    # IndexNow key file + per-page content hashes (CI compares them with the live site to ping only changed pages)
    import hashlib
    (SITE / f'{INDEXNOW_KEY}.txt').write_text(INDEXNOW_KEY)
    hashes = {}
    for u in sorted(set(SITEMAP)):
        f = SITE / (u[len(SITE_URL):] + 'index.html')
        if f.exists():
            # Hash the visible text of <main> plus the title and description only, so site-wide template, CSS,
            # nav or script changes don't make every page look "changed" and resubmit the whole site to Bing.
            html = f.read_text()
            m = re.search(r'<main\b.*?</main>', html, re.S)
            main = re.sub(r'<(script|style)\b.*?</\1>', ' ', m.group(0) if m else html, flags=re.S)
            main = re.sub(r'<p class="byline">.*?</p>', ' ', main, flags=re.S)  # byline carries the date; keep it out of the hash
            text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', main)).strip()
            _t1 = re.search(r'<title>(.*?)</title>', html, re.S)
            _d1 = re.search(r'<meta name="description" content="([^"]*)"', html)
            head = (_t1.group(1) if _t1 else '') + '|' + (_d1.group(1) if _d1 else '')
            hashes[u] = hashlib.sha1((head + '|' + text).encode()).hexdigest()[:16]
    hashes['_v'] = 2  # content-only hashing (Nov 5, 2026)
    (SITE / 'page-hashes.json').write_text(json.dumps(hashes, indent=0))

    # ---- Honest modified dates (Nov 30, 2026, after the Nov 21 Google drop) ----
    # Every build used to stamp every page's JSON-LD dateModified and sitemap <lastmod> with today's date, so Google saw
    # ~1,500 pages "updated" every day. Now a page's date only moves when its content hash changes. data/page_dates.json
    # keeps {url: [hash, date]}; local builds commit it, CI reuses it.
    _pd_file = DATA / 'page_dates.json'
    _pd = jload(_pd_file) or {}
    _today = datetime.date.today().isoformat()
    _mod = {}
    for u, h in hashes.items():
        if u == '_v':
            continue
        prev = _pd.get(u)
        _mod[u] = prev[1] if prev and prev[0] == h else _today
        _pd[u] = [h, _mod[u]]
    _pd_file.write_text(json.dumps(dict(sorted(_pd.items())), indent=0))
    _dm = re.compile(r'"dateModified": "' + _today + '"')
    for u, d in _mod.items():
        f = SITE / (u[len(SITE_URL):] + 'index.html')
        if not f.exists():
            continue
        h0 = f.read_text()
        _dd = datetime.date.fromisoformat(d)
        h1 = h0.replace('<!--UPD-->', f'<time datetime="{d}">{_dd:%b} {_dd.day}, {_dd.year}</time>')
        if d != _today:
            h1 = _dm.sub(f'"dateModified": "{d}"', h1)
        if h1 != h0:
            f.write_text(h1)
    for f in list((SITE / 'models').rglob('index.html')) + list((SITE / 'repairs').rglob('index.html')):  # noindexed pages aren't in the sitemap
        h0 = f.read_text()
        if '<!--UPD-->' in h0:
            f.write_text(h0.replace(' · Updated <!--UPD-->', ''))
    (SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{_mod.get(u, _today)}</lastmod></url>\n' for u in sorted(set(SITEMAP))) + '</urlset>\n')

    n = sum(1 for _ in SITE.rglob('*.html'))
    full = sum(len(v) for v in pages.values())
    stubs = sum(1 for f in fams.values() for g in f['generations'] if not g['has_page'])
    print(f'built {n} pages · full guides: {full} · overview-only: {stubs}')
    for f in sorted(DATA.rglob('*.json')):
        if re.search(r'archive\.org/(details|download)/', f.read_text()):
            print(f'  ! archive.org manual link in {f.relative_to(DATA)} (cite by name, no url)')
    ph = re.compile(r'\[(TO RESEARCH|TBD|TODO|PHOTO|OWNER|STORY|ONE-PARAGRAPH)[^\]]*\]')
    for f in sorted(SITE.rglob('*.html')):
        for m in ph.finditer(f.read_text()):
            print(f'  ! placeholder left in {f.relative_to(SITE)}: {m.group(0)[:60]}')
            break


if __name__ == '__main__':
    main()
