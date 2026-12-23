"""1000x1500 Pinterest pin per live Buyer's Kit -> social/kit-pins/<stem>.jpg"""
import json, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts')); sys.path.insert(1, str(ROOT))
from make_buyers_kit import kit_data, _short_years
OUT = ROOT / 'social' / 'kit-pins'

def html(d):
    bg = f"background:url('file://{d['hero']}') center/cover" if d['hero'] else 'background:#141513'
    cred = f"Photo: {d['hero_credit']}" if d['hero_credit'] else ''
    return f"""<html><body style="margin:0;width:1000px;height:1500px;font-family:Helvetica,Arial;color:#F4F1EA;background:#141513;position:relative;overflow:hidden">
<div style="position:absolute;left:0;right:0;top:0;height:860px;{bg}"></div>
<div style="position:absolute;left:0;right:0;top:0;height:860px;background:linear-gradient(180deg,rgba(20,21,19,.55) 0,rgba(20,21,19,0) 30%,rgba(20,21,19,0) 70%,#141513 100%)"></div>
<div style="position:absolute;left:64px;top:60px;font-weight:700;letter-spacing:.18em;font-size:28px">BOXY<span style="color:#C9A24A">TRUCKS</span></div>
<div style="position:absolute;left:64px;right:64px;top:780px">
<div style="font-family:Courier New,monospace;letter-spacing:.14em;color:#C9A24A;font-size:30px;text-transform:uppercase">Buyer's Kit · {_short_years(d['years'])}</div>
<div style="font-size:92px;font-weight:700;line-height:1;letter-spacing:-.02em;margin-top:16px">{d['name']}</div>
<div style="font-size:36px;line-height:1.45;margin-top:30px;opacity:.92">Which years to buy · What it's worth · Inspection checklist · Known problems · Recalls · Tires · First services</div>
<div style="margin-top:40px;display:inline-block;background:#C9A24A;color:#141513;font-weight:700;font-size:40px;padding:20px 34px;border-radius:10px">Printable PDF · from $5</div></div>
<div style="position:absolute;left:64px;bottom:40px;font-size:20px;opacity:.6">{cred}</div></body></html>"""

def make(gs):
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t, sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1000, 'height': 1500})
        for g in gs:
            f = Path(t) / 'p.html'; f.write_text(html(kit_data(g))); pg.goto(f.as_uri()); pg.wait_for_timeout(400)
            o = OUT / f"{g.replace('/', '-')}.jpg"; pg.screenshot(path=str(o), type='jpeg', quality=88); print(o)
        b.close()

if __name__ == '__main__':
    make(sys.argv[1:] or [g for g, k in json.loads((ROOT / 'data/kits.json').read_text())['kits'].items() if k.get('url')])
