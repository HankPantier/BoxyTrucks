"""Short links for social captions (Hank, Dec 9, 2026: every Reel caption points to its own page).

ensure(prefix, fam, gen, link) registers boxytrucks.com/r/<code> -> link in data/shortlinks.json
(build.py turns each code into a redirect with utm_campaign=<code>) and returns the display text.
"""
import json
import re
from pathlib import Path

F = Path(__file__).resolve().parent.parent / 'data' / 'shortlinks.json'


def _path(link):
    return re.sub(r'^https?://(www\.)?boxytrucks\.com', '', link.split('?')[0])


def ensure(prefix, fam, gen, link, src='instagram'):
    d = json.load(open(F))
    to = _path(link)
    for code in [f'{prefix}-{gen}', f'{prefix}-{fam}-{gen}'] + [f'{prefix}-{gen}-{i}' for i in range(2, 40)]:
        cur = d.get(code)
        cur_to = cur.get('to') if isinstance(cur, dict) else cur
        if cur is None:
            d[code] = {'to': to, 'src': src}
            json.dump(d, open(F, 'w'), indent=1, ensure_ascii=False)
            return f'boxytrucks.com/r/{code}'
        if cur_to == to:
            return f'boxytrucks.com/r/{code}'
    raise ValueError(f'no free short code for {prefix} {fam}/{gen}')


def caption_line(prefix, fam, gen, link):
    """Replaces 'link in bio' in captions: the typed short link, with the bio as the tap-through."""
    return f'{ensure(prefix, fam, gen, link)} (or tap the link in bio)'
