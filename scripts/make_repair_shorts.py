"""Repair-fix Shorts (Hank, Dec 4, 2026: "yes set that up", the 3-4 posts a day plan).

  python3 scripts/make_repair_shorts.py queue        # (re)build social/shorts-repair.json + reel specs, keeping posted items
  python3 scripts/make_repair_shorts.py render N     # render the next N queued videos that don't exist yet

Each Short: hook (the problem) -> what you notice -> the fix (two beats) -> difficulty / time -> CTA to the repair page.
Facts come only from the repair entry in data/pages/<fam>/<gen>.json (symptoms, fix, diff, time), shortened to whole
sentences, never reworded into new claims. Only indexed repair pages (not in data/repair_noindex.json) whose page exists.
Photos only from that generation's licensed page photos; the posting run still checks every frame (parked/show/plates).
"""
import json, re, subprocess, sys
import shortlink  # noqa: E402
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from make_tire_shorts import label, TAGS, ORDER  # noqa: E402

QUEUE = ROOT / 'social' / 'shorts-repair.json'
SERIES = 'Fix it'
BLOCK = set(json.loads((ROOT / 'social' / 'photo-blocklist.json').read_text())['files'])
NOINDEX = set(json.loads((ROOT / 'data' / 'repair_noindex.json').read_text()).get('paths', []))


def clean(s):
    s = re.sub(r'\[\[[^|\]]+\|([^\]]+)\]\]', r'\1', str(s or ''))
    return re.sub(r'\s+', ' ', s).strip()


def sentences(s):
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"\'])', clean(s)) if x.strip()]


def short(s, n=125):
    """First whole sentence that fits; trimmed at a word boundary only if no sentence fits."""
    for x in sentences(s):
        if len(x) <= n:
            return x
    x = clean(s)
    if len(x) <= n:
        return x
    cut = max(x.rfind(c, 0, n) for c in (',', ';', ' —', ':'))
    return (x[:cut] if cut > n // 2 else x[:n].rsplit(' ', 1)[0]).rstrip(' ,;:—') + '…'


def repair_slug(title, used):  # same as build.py
    t = re.sub(r'\(.*?\)', '', str(title)).lower().replace('&', 'and')
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    t = '-'.join(t.split('-')[:9]) or 'repair'
    base, n = t, 2
    while t in used:
        t = f'{base}-{n}'; n += 1
    used.add(t)
    return t


def page_exists(fs, gs, slug):
    return any((ROOT / 'site' / 'repairs' / fs / gs / p).exists() for p in (f'{slug}.html', f'{slug}/index.html'))


def items():
    out = {}
    for fj in sorted((ROOT / 'data').glob('*.json')):
        d = json.loads(fj.read_text())
        if not isinstance(d, dict) or 'family' not in d:
            continue
        fam = d['family']
        for g in fam.get('generations', []):
            if not g.get('has_page'):
                continue
            px = ROOT / 'data' / 'pages' / fam['slug'] / f'{g["slug"]}.json'
            page = json.loads(px.read_text()) if px.exists() else (d.get('page') if (d.get('page') or {}).get('slug') == g['slug'] else None)
            if not page:
                continue
            photos = [p for p in page.get('photos', []) if (ROOT / 'site' / 'img' / fam['slug'] / p['file']).exists() and f"{fam['slug']}/{p['file']}" not in BLOCK]
            hero = next((p for p in photos if p['file'] == page.get('hero_photo')), None)
            photos = ([hero] if hero else []) + [p for p in photos if p is not hero]
            if len(photos) < 2:
                continue
            used = set()
            for r in page.get('repairs', []):
                slug = repair_slug(r.get('title', ''), used)
                path = f'{fam["slug"]}/{g["slug"]}/{slug}'
                if any(path in x for x in NOINDEX) or not page_exists(fam['slug'], g['slug'], slug):
                    continue
                if len(sentences(r.get('fix'))) < 2 or not r.get('symptoms'):
                    continue
                out.setdefault(fam['slug'], []).append((fam, g, page, r, slug, photos))
    return out


def spec_for(fam, g, page, r, slug, photos):
    lab = label(fam, page, g)
    title = clean(re.sub(r'\s*\(.*?\)', '', r['title']))
    url = f'boxytrucks.com/repairs/{fam["slug"]}/{g["slug"]}/{slug}'
    ph = lambda i: f'site/img/{fam["slug"]}/{photos[i % len(photos)]["file"]}'
    focus = page.get('hero_focus') or '50% 55%'
    fx = [x for x in sentences(r['fix']) if len(x) <= 140]
    beats = [x for x in fx[:2]] or [short(r['fix'])]
    diff = str(r.get('diff', '')).replace(' ', '')
    tm = short(r.get('time', ''), 60) if r.get('time') else ''
    sc = [{'photo': ph(0), 'pos': focus, 'dur': 2.2, 'align': 'top', 'hook': True, 'eyebrow': f'{lab} · repair', 'title': title if len(title) <= 60 else title[:60].rsplit(' ', 1)[0] + '…', 'zoom': [1.0, 1.18]},
          {'photo': ph(0), 'pos': focus, 'dur': 3.2, 'eyebrow': 'What you notice', 'title': 'The symptoms', 'body': short(r['symptoms']), 'zoom': [1.02, 1.1]}]
    for i, b in enumerate(beats, start=1):
        sc.append({'photo': ph(i), 'pos': '50% 55%', 'dur': 3.4, 'eyebrow': 'The fix' + (f' · {i} of {len(beats)}' if len(beats) > 1 else ''), 'title': 'The fix' if i == 1 else 'Then', 'body': b, 'zoom': [1.05, 1.15]})
    if diff or tm:
        if diff and len(diff) > 8:
            # Long ratings like "2 / 5 (diagnosis, hoses, VSV) · 3 / 5 (actuator rebuild)" overflow the title line (Dec 12);
            # keep the title to the range and put the full rating, with its spaces, in the body.
            nums = re.findall(r'(\d)/5', diff)
            ttl = f'Difficulty {min(nums)}/5 to {max(nums)}/5' if len(set(nums)) > 1 else f'Difficulty {nums[0]}/5' if nums else 'Difficulty'
            sc.append({'photo': ph(len(sc)), 'pos': '50% 55%', 'dur': 2.6, 'eyebrow': 'Can you do it at home?', 'title': ttl, 'body': str(r.get('diff', '')), 'zoom': [1.04, 1.12]})
        else:
            sc.append({'photo': ph(len(sc)), 'pos': '50% 55%', 'dur': 2.6, 'eyebrow': 'Can you do it at home?', 'title': f'Difficulty {diff}' if diff else 'How long', 'body': tm, 'zoom': [1.04, 1.12]})
    sc.append({'photo': ph(len(sc) + 1), 'pos': '50% 50%', 'dur': 3.0, 'eyebrow': url, 'title': 'Tools, parts and every step.', 'body': 'Follow for a new truck every day.', 'cta': True, 'zoom': [1.04, 1.12]})
    used = []
    for s in sc:
        f = s['photo'].rsplit('/', 1)[1]
        p_ = next((p for p in photos if p['file'] == f), None)
        c = None
        if p_ and p_.get('credit'):
            c = p_['credit'] + (f' / {p_["source"]}' if p_.get('source') and p_['source'].lower() not in p_['credit'].lower() and p_['source'] not in ('Wikimedia Commons',) else '')
        if c and c not in used:
            used.append(c)
    gid = f'repair-{fam["slug"]}-{g["slug"]}-{slug}'[:120]
    spec = {'out': f'social/posts/shorts/{gid}.mp4', 'url': url, 'credit': 'Photos: ' + ' · '.join(used), 'scenes': sc}
    link = f'https://{url}/'
    tag = TAGS.get(fam['slug'], '#4x4')
    yt_title = f'{lab}: {title}'
    yt_title = yt_title if len(yt_title) <= 90 else yt_title[:90].rsplit(' ', 1)[0]
    yt_desc = (f'Full repair guide: {link}?utm_source=youtube&utm_medium=social\n\n'
               f'{title} on the {lab}. Symptoms: {short(r["symptoms"], 220)} The guide has the steps, tools, parts and sources.\n\n'
               f'Subscribe for a new boxy truck every day.\n\n{spec["credit"]}')
    return gid, spec, {'id': gid, 'fam': fam['slug'], 'gen': g['slug'], 'label': lab, 'repair': slug, 'spec': f'social/reels/shorts/{gid}.json',
                       'video': spec['out'], 'link': link, 'yt_title': yt_title, 'yt_description': yt_desc,
                       'tt_description': f'{lab}: {title}. {short(r["symptoms"], 110)} The fix, tools and parts: boxytrucks.com. Follow for a new truck every day ',
                       'tt_hashtags': [tag, '#offroad', '#diy'],
                       'ig_caption': (f'{lab}: {title}.\n\nWhat you notice: {short(r["symptoms"], 200)}\n\nThe fix: {beats[0]}\n\n'
                                      f'Every step, tool and part: {shortlink.caption_line('fix', fam['slug'], g['slug'], link)}.\n\nHave you done this one on yours?\n\nFollow for a new truck every day.\n\n{spec["credit"]}\n\n'
                                      + ' '.join([tag, '#offroad', '#diy', '#overland'])),
                       'pin_title': f'{lab}: {title}'[:100],
                       'pin_description': (f'{title} on the {lab}: the symptoms, the fix, difficulty {diff or "rated"} and the tools and parts. {short(r["symptoms"], 200)}')[:480],
                       'pin_link': f'{link}?utm_source=pinterest&utm_medium=social',
                       'status': 'queued'}


def queue():
    old = {q['id']: q for q in json.loads(QUEUE.read_text())} if QUEUE.exists() else {}
    byfam = items()
    (ROOT / 'social' / 'reels' / 'shorts').mkdir(parents=True, exist_ok=True)
    order = [f for f in ORDER if f in byfam] + sorted(f for f in byfam if f not in ORDER)
    rows, i = [], 0
    while any(byfam[f] for f in order):  # round-robin across families
        f = order[i % len(order)]; i += 1
        if not byfam[f]:
            continue
        gid, spec, row = spec_for(*byfam[f].pop(0))
        (ROOT / row['spec']).write_text(json.dumps(spec, indent=1, ensure_ascii=False))
        prev = old.get(gid)
        rows.append({**row, **{k: v for k, v in (prev or {}).items() if k.startswith(('yt_', 'tt_status', 'tt_url', 'ig_status', 'ig_url', 'pin_status', 'pin_url', 'posted', 'status', 'series', 'hold_reason', 'yt_experiment')) and (k not in ('yt_title', 'yt_description') or (prev or {}).get('yt_experiment')) and v}})
    QUEUE.write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    print(f'{len(rows)} repair shorts queued ({sum(r["status"] == "posted" for r in rows)} posted)')


def render(n):
    rows = json.loads(QUEUE.read_text())
    todo = [r for r in rows if r['status'] not in ('posted', 'held', 'hold') and not (ROOT / r['video']).exists()][:n]
    (ROOT / 'social' / 'posts' / 'shorts').mkdir(parents=True, exist_ok=True)
    k = sum(1 for r in rows if r['status'] == 'posted' or r.get('series_no'))
    for r in todo:
        if not r.get('series_no'):
            k += 1
            r['series'], r['series_no'] = SERIES, k
            if str(r.get('yt_experiment', '')).startswith('EXP-E'):
                # Experiment E (scoreboard Dec 7): hidden-detail title; the series number goes in the description.
                if not r['yt_description'].startswith('Fix it #'):
                    r['yt_description'] = f'Fix it #{k:02d}.\n\n' + r['yt_description']
            elif len(r['yt_title']) < 90:
                r['yt_title'] = f'Fix it #{k:02d}: ' + r['yt_title'] if len(r['yt_title']) + 12 <= 100 else r['yt_title']
            r['ig_caption'] = f'Fix it #{k:02d}. ' + r['ig_caption']
            r['pin_title'] = (f'Fix it #{k:02d}: ' + r['pin_title'])[:100]
        spec = json.loads((ROOT / r['spec']).read_text()); spec['badge'] = f"#{r['series_no']:02d}"
        (ROOT / r['spec']).write_text(json.dumps(spec, indent=1, ensure_ascii=False))
        QUEUE.write_text(json.dumps(rows, indent=1, ensure_ascii=False))
        subprocess.run(['node', str(ROOT / 'social' / 'reels' / 'make_reel.js'), str(ROOT / r['spec'])], check=True)
        mb = (ROOT / r['video']).stat().st_size / 1e6
        print(f'{r["id"]}: {mb:.1f} MB' + ('  (OVER 10 MB)' if mb > 10 else ''))


if __name__ == '__main__':
    {'queue': lambda: queue(), 'render': lambda: render(int(sys.argv[2]) if len(sys.argv) > 2 else 3)}[sys.argv[1]]()
