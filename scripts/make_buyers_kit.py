"""Buyer's Kit: a paid, printable PDF per truck generation (spec: docs/superpowers/specs/2026-12-14-buyers-kit-design.md).

  python3 scripts/make_buyers_kit.py land-cruiser/80-series [...]
  python3 scripts/make_buyers_kit.py --batch 10

Writes kits/<family>-<gen>.pdf, -cover.png and .listing.json. kits/ is git-ignored: paid files are never published.
"""
import glob, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts")); sys.path.insert(1, str(ROOT))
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


# Kits whose remaining photos break the social photo rules (lot/museum, campsite, parked, close-up, yard): plain cover.
# g-class/g63-amg: its only usable hero is a military Top Gear shoot (wrong look for the kit); no licensed off-road 2012-18 G 63 shot found Dec 18.
TYPE_ONLY = {'chevrolet/suburban-square', 'g-class/g63-amg', 'land-cruiser/fj25', 'trooper/trooper-2', 'jeep/wagoneer-ws', 'g-class/g63-6x6', 'bronco/bronco-ii', 'jeep/cj-8'}  # cj-8: only hero is a White House photo of a president at the wheel; suburban-square (Dec 21, Hank OK): its cover photo showed Jeep Wranglers


def _hero(fam, page, gen=None):
    if f'{fam}/{gen}' in TYPE_ONLY:
        return None, ''
    blocked = blocklist_files()
    photos = page.get('photos') or []
    files = [page.get('hero_photo')] + [p.get('file') for p in photos]
    for f in files:
        meta = next((p for p in photos if p.get('file') == f), {})
        own = 'boxytrucks' in f"{meta.get('source', '')} {meta.get('credit', '')}".lower()  # Hank's own photos need his OK first
        alt = f"{meta.get('alt', '')} {meta.get('caption', '')}".lower()
        held = re.search(r'\b(parked|street|show|lot|lawn|museum|display|crowd|event|campsite)\b', alt)  # same holds as social posts
        if f and not own and not held and f'{fam}/{f}' not in blocked and (ROOT / 'site' / 'img' / fam / f).exists():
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
    family = _family(fam)
    meta = next((x for x in family.get('generations', []) if x.get('slug') == gen), {})
    import build
    name = build.sname(fam, meta) if meta else page.get("title")  # the site's own short name, e.g. "G500 G-Wagon"
    hero, hero_credit = _hero(fam, page, gen)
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
        'name': name, 'years': meta.get('years', ''),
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


def make_kit(g):
    from playwright.sync_api import sync_playwright
    d = kit_data(g)
    KITS.mkdir(exist_ok=True)
    stem = f"{d['fam']}-{d['gen']}"
    html_path = KITS / f'{stem}.html'
    html_path.write_text(kit_html(d))
    pdf = KITS / f'{stem}.pdf'
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page()
        pg.goto(html_path.as_uri())
        pg.wait_for_load_state('networkidle')
        pg.pdf(path=str(pdf), format='Letter', print_background=True,
               margin={'top': '0.6in', 'bottom': '0.7in', 'left': '0.6in', 'right': '0.6in'},
               display_header_footer=True, header_template='<span></span>',
               footer_template=f'<div style="font-size:7pt;color:#777;width:100%;text-align:center;font-family:Helvetica,Arial">boxytrucks.com · Buyer\'s Kit · {d["name"]} · <span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        cp = b.new_page(viewport={'width': 1280, 'height': 720}, device_scale_factor=1)
        cov = KITS / f'{stem}-cover.html'; cov.write_text(_cover_html(d)); cp.goto(cov.as_uri())
        tp = b.new_page(viewport={'width': 600, 'height': 600}, device_scale_factor=1)
        th = KITS / f'{stem}-thumb.html'; th.write_text(_thumb_html(d)); tp.goto(th.as_uri()); tp.wait_for_timeout(300)
        tp.screenshot(path=str(KITS / f'{stem}-thumb.png')); th.unlink()
        cp.wait_for_load_state('networkidle')
        cp.screenshot(path=str(KITS / f'{stem}-cover.png'))
        b.close()
    html_path.unlink(); cov.unlink()
    (KITS / f'{stem}.listing.json').write_text(json.dumps(kit_listing(d), indent=1, ensure_ascii=False))
    return pdf


def _short_years(y):
    m = re.match(r'\d{4}\s*[–-]\s*(\d{4}|present)', y or '')
    return m.group(0) if m else (y or '')


def _thumb_html(d):
    """600×600 square for the Gumroad thumbnail: photo with the name over a dark band."""
    bg = f"background:url('file://{d['hero']}') center/cover;" if d['hero'] else 'background:#141513;'
    return f"""<html><body style="margin:0;width:600px;height:600px;{bg}font-family:Helvetica,Arial;position:relative">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,21,19,.55) 0,rgba(20,21,19,.05) 30%,rgba(20,21,19,.5) 55%,rgba(20,21,19,.95) 100%)"></div>
<div style="position:absolute;left:40px;top:36px;font-weight:700;letter-spacing:.18em;font-size:18px;color:#F4F1EA">BOXY<span style="color:#C9A24A">TRUCKS</span></div>
<div style="position:absolute;left:40px;right:40px;bottom:40px;color:#F4F1EA">
<div style="font-family:Courier New,monospace;letter-spacing:.14em;color:#C9A24A;font-size:18px;text-transform:uppercase">Buyer's Kit · {_short_years(d['years'])}</div>
<div style="font-size:52px;font-weight:700;line-height:1.02;letter-spacing:-.02em;margin-top:10px">{d['name']}</div></div></body></html>"""


def _cover_html(d):
    bg = f"background:url('file://{d['hero']}') center/cover;" if d['hero'] else 'background:#141513;'
    return f"""<html><body style="margin:0;width:1280px;height:720px;{bg}font-family:Helvetica,Arial;">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,21,19,.92) 0,rgba(20,21,19,.75) 52%,rgba(20,21,19,.1) 100%)"></div>
<div style="position:absolute;left:64px;top:64px;bottom:64px;width:640px;color:#F4F1EA;display:flex;flex-direction:column;justify-content:space-between">
<div style="font-weight:700;letter-spacing:.18em;font-size:20px">BOXY<span style="color:#C9A24A">TRUCKS</span></div>
<div><div style="font-family:Courier New,monospace;letter-spacing:.14em;color:#C9A24A;font-size:20px;text-transform:uppercase">Buyer's Kit · {d['years']}</div>
<div style="font-size:84px;font-weight:700;line-height:1;letter-spacing:-.02em;margin-top:12px">{d['name']}</div>
<div style="font-size:24px;margin-top:18px;opacity:.9">Years to buy · What it's worth · Inspection checklist · Known problems · Tires</div></div>
<div style="font-size:16px;opacity:.75">Printable PDF{(' · Photo: ' + d['hero_credit']) if d['hero_credit'] else ''}</div></div></body></html>"""


def _a(name):
    return 'an' if re.match(r'(8|11|18|[AEIOU])', name or '') else 'a'


def kit_listing(d):
    parts = [n for n, k in (('which years to buy', 'timeline'), ("what it's worth", 'values'), ('an inspection checklist', 'checks'),
                            ('known problems', 'problems'), ('recalls', 'recalls'), ('tires that fit', 'fitment'),
                            ('first services after you buy', 'first_service'), ('a one-page spec sheet', 'specsheet')) if d.get(k)]
    lst = ', '.join(parts[:-1]) + ' and ' + parts[-1] if len(parts) > 1 else parts[0]
    return {
        'title': f"{d['name']} ({(re.match(r'\d{4}\s*[–-]\s*(\d{4}|present)', d['years'] or '') or re.match(r'.*', d['years'] or '')).group(0).strip()}) Buyer's Kit",
        'price': '5+',
        'summary': f"Everything to check before you buy {_a(d['name'])} {d['name']}, in one printable PDF.",
        'description': (f"Looking at {_a(d['name'])} {d['name']}? This kit puts {lst} in one printable PDF you can take to the viewing. "
                        f"Printable PDF, Letter size. Every fact is sourced; the full guide stays free at {d['page_url']}"),
    }


def _order():
    p = ROOT / 'reports' / 'kit-order.json'
    gens = all_gens()
    if p.exists():
        o = [g for g in json.load(open(p)) if g in gens]
        return o + [g for g in gens if g not in o]
    return gens


if __name__ == '__main__':
    args = sys.argv[1:]
    if args[:1] == ['--batch']:
        n = int(args[1]); todo = []
        for g in _order():
            if len(todo) >= n: break
            if (KITS / f"{g.replace('/', '-')}.pdf").exists(): continue
            ok, missing = kit_ready(kit_data(g))
            if ok: todo.append(g)
            else: print('SKIP', g, 'missing:', ', '.join(missing))
        args = todo
    for g in args:
        print('made', make_kit(g))
