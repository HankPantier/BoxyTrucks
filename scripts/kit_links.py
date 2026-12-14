"""One line pointing a Short, Reel or pin at a generation's Buyer's Kit on Gumroad.
Returns None until data/kits.json has a url for that generation, so nothing is added before a kit is on sale."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KITS_JSON = ROOT / 'data' / 'kits.json'


def kit_line(g, utm_source, path=None):
    try:
        kits = json.loads(Path(path or KITS_JSON).read_text()).get('kits', {})
    except (FileNotFoundError, ValueError):
        return None
    k = kits.get(g) or {}
    url = k.get('url')
    if not url:
        return None
    sep = '&' if '?' in url else '?'
    return f"Buying one? The Buyer's Kit (${k.get('price', 12)}): {url}{sep}utm_source={utm_source}&utm_medium=social&utm_campaign=buyers-kit"


def with_kit(text, g, utm_source, path=None):
    """Text with the kit line appended as its last paragraph, or unchanged when there is no kit (or it is already there)."""
    line = kit_line(g, utm_source, path)
    if not line or "Buyer's Kit" in (text or ''):
        return text
    return f"{(text or '').rstrip()}\n\n{line}"


if __name__ == '__main__':
    # python3 scripts/kit_links.py <fam>/<gen> <utm_source>  -> prints the line (or nothing)
    import sys
    print(kit_line(sys.argv[1], sys.argv[2]) or '')
