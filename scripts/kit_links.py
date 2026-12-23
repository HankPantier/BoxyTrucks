"""One line pointing a Short, Reel or pin at a generation's Buyer's Kit on Gumroad.
Returns None until data/kits.json has a url for that generation, so nothing is added before a kit is on sale."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KITS_JSON = ROOT / 'data' / 'kits.json'


# Short codes for boxytrucks.com/r/<code>, which redirects straight to the kit's Gumroad page (Dec 15, 2026).
# Instagram and TikTok captions can't hold clickable links, so their kit line uses a short URL people can type.
SHORT_OVERRIDES = {'sixth-gen': 'bronco', '3rd-gen': '4runner-3rd-gen', 'defender-90-110': 'defender',
                   'pinzgauer-710-712': 'pinzgauer', 'suburban-square': 'suburban', 'jimny-jb74': 'jimny',
                   'pajero-gen3': 'pajero', 'patrol-60': 'patrol-60'}
SHORT_SOURCES = {'instagram': '', 'tiktok': '-tt'}


def kit_code(g, utm_source='instagram'):
    gen = g.split('/')[-1]
    return 'kit-' + SHORT_OVERRIDES.get(gen, gen) + SHORT_SOURCES.get(utm_source, '')


def kit_shortlinks(path=None):
    """{code: {'to': gumroad url, 'src': source}} for every live kit, for build.py to write as /r/ redirects."""
    try:
        kits = json.loads(Path(path or KITS_JSON).read_text()).get('kits', {})
    except (FileNotFoundError, ValueError):
        return {}
    out = {}
    for g, k in kits.items():
        if k.get('url'):
            for src in SHORT_SOURCES:
                out[kit_code(g, src)] = {'to': k['url'], 'src': src}
    return out


def kit_line(g, utm_source, path=None):
    try:
        kits = json.loads(Path(path or KITS_JSON).read_text()).get('kits', {})
    except (FileNotFoundError, ValueError):
        return None
    k = kits.get(g) or {}
    url = k.get('url')
    if not url:
        return None
    if utm_source in SHORT_SOURCES:
        name = f"{k['name']} " if k.get('name') else ''
        return f"Buying one? The {name}Buyer's Kit, a pay-what-you-want PDF (from $5) to take to the seller: boxytrucks.com/r/{kit_code(g, utm_source)}"
    sep = '&' if '?' in url else '?'
    return f"Buying one? The Buyer's Kit (pay what you want, from $5): {url}{sep}utm_source={utm_source}&utm_medium=social&utm_campaign=buyers-kit"


def with_kit(text, g, utm_source, path=None, top=False):
    """Text with the kit line added, or unchanged when there is no kit (or it is already there).
    By default the line is the last paragraph. top=True puts it right after the first paragraph, so it shows
    before Instagram's "more" cut (used for years-to-avoid captions, our best-performing posts; Hank, Dec 21, 2026)."""
    line = kit_line(g, utm_source, path)
    if not line or "Buyer's Kit" in (text or ''):
        return text
    if top:
        head, sep, rest = (text or '').partition('\n\n')
        return f"{head}\n\n{line}" + (f"\n\n{rest}" if rest else '')
    return f"{(text or '').rstrip()}\n\n{line}"


if __name__ == '__main__':
    # python3 scripts/kit_links.py <fam>/<gen> <utm_source>  -> prints the line (or nothing)
    import sys
    print(kit_line(sys.argv[1], sys.argv[2]) or '')
