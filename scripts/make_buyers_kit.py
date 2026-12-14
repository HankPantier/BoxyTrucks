"""Buyer's Kit: a paid, printable PDF per truck generation (spec: docs/superpowers/specs/2026-12-14-buyers-kit-design.md).

  python3 scripts/make_buyers_kit.py land-cruiser/80-series [...]
  python3 scripts/make_buyers_kit.py --batch 10

Writes kits/<family>-<gen>.pdf, -cover.png and .listing.json. kits/ is git-ignored: paid files are never published.
"""
import glob, json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from deepdive_lib import load_page, load_extra  # noqa: E402

SITE_URL = 'https://boxytrucks.com'
KITS = ROOT / 'kits'
REQUIRED = ('checks', 'values', 'problems')  # spec sheet and hero photo are optional; their sections drop out


def _family(fam):
    d = json.load(open(ROOT / 'data' / f'{fam}.json'))
    return d['family']


def all_gens():
    out = []
    for f in sorted(glob.glob(str(ROOT / 'data' / '*.json'))):
        try:
            d = json.load(open(f))
        except Exception:
            continue
        if not isinstance(d, dict) or 'family' not in d:
            continue
        fam = d['family']
        for g in fam.get('generations', []):
            if g.get('has_page'):
                k = f"{fam['slug']}/{g['slug']}"
                if k not in out:
                    out.append(k)
    return out


def blocklist_files():
    b = json.load(open(ROOT / 'social' / 'photo-blocklist.json'))
    return set((b.get('files') or {}).keys())


def _hero(fam, page):
    blocked = blocklist_files()
    photos = page.get('photos') or []
    files = [page.get('hero_photo')] + [p.get('file') for p in photos]
    for f in files:
        if f and f'{fam}/{f}' not in blocked and (ROOT / 'site' / 'img' / fam / f).exists():
            meta = next((p for p in photos if p.get('file') == f), {})
            credit = ' · '.join(x for x in (meta.get('credit'), meta.get('source')) if x)
            return str(ROOT / 'site' / 'img' / fam / f), credit
    return None, ''


def kit_data(g):
    fam, gen = g.split('/')
    page, _ = load_page(g)
    try:
        extra, _ = load_extra(g)
    except FileNotFoundError:
        extra = {}
    meta = next((x for x in _family(fam).get('generations', []) if x.get('slug') == gen), {})
    hero, hero_credit = _hero(fam, page)
    sheet = ROOT / 'social' / 'specsheets' / 'img' / f'specsheet-{fam}-{gen}.jpg'
    first = []
    for it in (page.get('baseline_service') or {}).get('items', []):
        first.append({'item': it.get('item'), 'spec': it.get('spec'), 'note': it.get('note')})
    sources, seen = [], set()
    for s in (page.get('sources') or []) + (extra.get('sources') or []) + ((extra.get('fitment') or {}).get('sources') or []):
        if s.get('url') and s['url'] not in seen:
            seen.add(s['url']); sources.append({'name': s.get('name'), 'url': s['url']})
    return {
        'fam': fam, 'gen': gen,
        'name': meta.get('name') or page.get('title'), 'years': meta.get('years', ''),
        'hero': hero, 'hero_credit': hero_credit,
        'specsheet': str(sheet) if sheet.exists() else None,
        'timeline': extra.get('timeline') or [],
        'values': extra.get('values'),
        'checks': page.get('buying_checks') or [],
        'problems': [{k: r.get(k) for k in ('title', 'symptoms', 'diff', 'cost')} for r in (page.get('repairs') or [])],
        'recalls': (extra.get('recalls') or {}).get('items') or [],
        'fitment': extra.get('fitment'),
        'first_service': first,
        'first_service_intro': (page.get('baseline_service') or {}).get('intro'),
        'sources': sources,
        'page_url': f'{SITE_URL}/models/{fam}/{gen}/',
    }


def kit_ready(d):
    missing = [k for k in REQUIRED if not d.get(k)]
    return (not missing, missing)


def _plain(t):
    import re
    sys.path.insert(0, str(ROOT))
    import build
    s = build.confirm_plain(build.LINK_PLAIN(t if t is not None else ''))
    s = re.sub(r'\*\*(.+?)\*\*', r'\1', s)
    return s.replace('…', '...')


def kit_html(d):
    from jinja2 import Environment, FileSystemLoader, select_autoescape
    env = Environment(loader=FileSystemLoader(str(ROOT / 'templates')), autoescape=select_autoescape(['html']))
    env.filters['p'] = _plain
    return env.get_template('kit.html').render(d=d)
