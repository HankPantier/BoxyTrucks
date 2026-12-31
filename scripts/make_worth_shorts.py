"""Evening Short (6:23 pm ET), Hank Dec 21, 2026 ("oh i like the 'what it's worth'"): "What's it worth?" series.

  python3 scripts/make_worth_shorts.py queue        # (re)build social/shorts-worth.json + reel specs, keeping posted items
  python3 scripts/make_worth_shorts.py render N     # render the next N queued videos that don't exist yet

Each Short: hook -> project / driver / excellent price ranges (with the month they were checked) -> the sourced
one-line summary of what moves the price -> CTA to the guide's values section -> Buyer's Kit card (added by make_reel.js).
Facts come only from data/extra/<family>/<gen>.json "values" (the same data as the site's "What it's worth" section).
Trucks with a live Buyer's Kit go first. Photos only from that generation's licensed page photos; every frame is
checked before posting (CADENCE.md rules).
"""
import json, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_links  # noqa: E402
from make_tire_shorts import ROOT, ORDER, TAGS, first_sentence, label  # noqa: E402

QUEUE = ROOT / 'social' / 'shorts-worth.json'
KITS = json.loads((ROOT / 'data' / 'kits.json').read_text()).get('kits', {})
SERIES = "What's it worth"
SHORT = {'Project / needs work': 'Project', 'Needs work': 'Project', 'Driver': 'Driver', 'Excellent / low-mile': 'Excellent'}


def items():
    out = {}
    for fj in sorted((ROOT / 'data').glob('*.json')):
        d = json.loads(fj.read_text())
        if not isinstance(d, dict) or 'family' not in d:
            continue
        fam = d['family']
        for g in fam.get('generations', []):
            px = ROOT / 'data' / 'pages' / fam['slug'] / f'{g["slug"]}.json'
            page = json.loads(px.read_text()) if px.exists() else (d.get('page') if (d.get('page') or {}).get('slug') == g['slug'] else None)
            xx = ROOT / 'data' / 'extra' / fam['slug'] / f'{g["slug"]}.json'
            if not page or not xx.exists():
                continue
            v = json.loads(xx.read_text()).get('values') or {}
            rng = [r for r in v.get('ranges') or [] if r.get('range') and r.get('cond')]
            if len(rng) < 2 or not v.get('checked') or not v.get('intro'):
                continue
            if not (ROOT / 'site' / 'models' / fam['slug'] / g['slug'] / 'index.html').exists():
                continue
            photos = [p for p in page.get('photos', []) if (ROOT / 'site' / 'img' / fam['slug'] / p['file']).exists()]
            hero = next((p for p in photos if p['file'] == page.get('hero_photo')), None)
            photos = ([hero] if hero else []) + [p for p in photos if p is not hero]
            if len(photos) < 2:
                continue
            out.setdefault(fam['slug'], []).append((fam, g, page, v, rng[:3], photos))
    return out


def spec_for(fam, g, page, v, rng, photos):
    lab = label(fam, page, g)
    art = 'an' if lab[:1].upper() in 'AEIOU' else 'a'
    fg = f"{fam['slug']}/{g['slug']}"
    url = f'boxytrucks.com/models/{fg}'
    ph = lambda i: f'site/img/{fam["slug"]}/{photos[i % len(photos)]["file"]}'
    sc = [{'photo': ph(0), 'pos': page.get('hero_focus') or '50% 55%', 'dur': 2.0, 'align': 'top', 'hook': True,
           'eyebrow': f'Prices checked {v["checked"]}', 'title': f"What's {art} {lab} worth?", 'zoom': [1.0, 1.18]}]
    for i, r in enumerate(rng, start=1):
        sc.append({'photo': ph(i), 'pos': '50% 55%', 'dur': 2.4, 'eyebrow': r['cond'], 'title': r['range'], 'zoom': [1.05, 1.15]})
    sc.append({'photo': ph(len(sc)), 'pos': '50% 55%', 'dur': 3.6, 'eyebrow': 'What moves the price', 'title': '',
               'body': (first_sentence(v['intro'], 170) if len(first_sentence(v['intro'], 170)) >= 60 else first_sentence(v['intro'] + ' ' + (v.get('note') or ''), 170)), 'zoom': [1.05, 1.15]})
    sc.append({'photo': ph(len(sc)), 'pos': '50% 50%', 'dur': 3.0, 'eyebrow': url, 'title': 'Values, years and what to check.',
               'body': 'Follow for a new truck every day.', 'cta': True, 'zoom': [1.04, 1.12]})
    used = []
    for s in sc:
        f = s['photo'].rsplit('/', 1)[1]
        p_ = next((p for p in photos if p['file'] == f), None)
        if p_ and p_.get('credit'):
            c = p_['credit'] + (f' / {p_["source"]}' if p_.get('source') and p_['source'].lower() not in p_['credit'].lower() and p_['source'] not in ('Wikimedia Commons',) else '')
            if c not in used:
                used.append(c)
    gid = f'worth-{fam["slug"]}-{g["slug"]}'
    spec = {'out': f'social/posts/shorts/{gid}.mp4', 'url': url, 'kit': fg, 'credit': 'Photos: ' + ' · '.join(used), 'scenes': sc}
    link = f'https://boxytrucks.com/models/{fg}/#values'
    lines = '\n'.join(f'• {r["cond"]}: {r["range"]}' for r in rng)
    short = ' / '.join(f'{SHORT.get(r["cond"], r["cond"])} {r["range"]}' for r in rng)
    tag = TAGS.get(fam['slug'], '#4x4')
    intro = first_sentence(v['intro'], 400)
    def utm(src):
        return f'https://boxytrucks.com/models/{fg}/?utm_source={src}&utm_medium=social#values'
    return gid, spec, {
        'id': gid, 'fam': fam['slug'], 'gen': g['slug'], 'label': lab, 'has_kit': fg in KITS, 'spec': f'social/reels/shorts/{gid}.json',
        'video': spec['out'], 'link': link,
        'yt_title': f"What's {art} {lab} worth? Project, driver and excellent prices"[:100],
        'yt_description': kit_links.with_kit(f'{lab} values, checked {v["checked"]}:\n{lines}\n\n{intro}\n\nThe full guide, with years to avoid and what to check: {utm("youtube")}\n\n'
                                             f'Subscribe for a new boxy truck every day.\n\n{spec["credit"]}', fg, 'youtube'),
        'tt_description': kit_links.with_kit(f"What's {art} {lab} worth? {short} (checked {v['checked']}). Follow for a new truck every day ", fg, 'tiktok'),
        'tt_hashtags': [tag, '#offroad', '#carbuying'],
        'ig_caption': kit_links.with_kit(f"What's {art} {lab} worth?\n\n{lines}\n(checked {v['checked']})\n\n{intro}\n\nWhat would you pay for one?\n\nFollow for a new truck every day.\n\n{spec['credit']}\n\n"
                                         + ' '.join([tag, '#offroad', '#carbuying', '#overland']), fg, 'instagram', top=True),
        'pin_title': f"What's {art} {lab} worth? Prices for project, driver and excellent trucks"[:100],
        'pin_description': f'{lab} values (checked {v["checked"]}): {short}. {intro}'[:480],
        'pin_link': utm('pinterest'),
        'status': 'queued'}


def queue():
    old = {q['id']: q for q in json.loads(QUEUE.read_text())} if QUEUE.exists() else {}
    byfam = items()
    for f in byfam:  # live kits first within each family
        byfam[f].sort(key=lambda t: f"{t[0]['slug']}/{t[1]['slug']}" not in KITS)
    (ROOT / 'social' / 'reels' / 'shorts').mkdir(parents=True, exist_ok=True)
    order = [f for f in ORDER if f in byfam] + sorted(f for f in byfam if f not in ORDER)
    rows, i = [], 0
    while any(byfam[f] for f in order):
        f = order[i % len(order)]; i += 1
        if not byfam[f]:
            continue
        gid, spec, row = spec_for(*byfam[f].pop(0))
        prev = old.get(gid)
        if prev and prev.get('status') == 'posted':
            rows.append(prev); continue
        (ROOT / row['spec']).write_text(json.dumps(spec, indent=1, ensure_ascii=False))
        if prev:
            row.update({k: v for k, v in prev.items() if k in ('status', 'hold_reason', 'series', 'series_no') and v})
        rows.append(row)
    rows.sort(key=lambda r: (r.get('status') == 'hold', r.get('status') != 'posted' and not r.get('has_kit')))
    QUEUE.write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    print(f'{len(rows)} worth Shorts queued ({sum(r["status"] == "posted" for r in rows)} posted, {sum(1 for r in rows if r.get("has_kit"))} with a live kit)')


def render(n):
    rows = json.loads(QUEUE.read_text())
    todo = [r for r in rows if r['status'] not in ('posted', 'hold') and not (ROOT / r['video']).exists()][:n]
    k = sum(1 for r in rows if r['status'] == 'posted' or r.get('series_no'))
    for r in todo:
        if not r.get('series_no'):
            k += 1
            r['series'], r['series_no'] = SERIES, k
            r['ig_caption'] = f"{SERIES} #{k:02d} · " + r['ig_caption']
            r['tt_description'] = f'#{k:02d} ' + r['tt_description']
            if len(r['yt_title']) < 95:
                r['yt_title'] = f'#{k:02d} ' + r['yt_title']
        spec = json.loads((ROOT / r['spec']).read_text()); spec['badge'] = f"#{r['series_no']:02d}"
        (ROOT / r['spec']).write_text(json.dumps(spec, indent=1, ensure_ascii=False))
        QUEUE.write_text(json.dumps(rows, indent=1, ensure_ascii=False))
        subprocess.run(['node', str(ROOT / 'social' / 'reels' / 'make_reel.js'), str(ROOT / r['spec'])], check=True)
        mb = (ROOT / r['video']).stat().st_size / 1e6
        print(f'{r["id"]}: {mb:.1f} MB' + ('  (OVER 10 MB: TikTok web upload will refuse)' if mb > 10 else ''))


if __name__ == '__main__':
    {'queue': lambda: queue(), 'render': lambda: render(int(sys.argv[2]) if len(sys.argv) > 2 else 2)}[sys.argv[1]]()
