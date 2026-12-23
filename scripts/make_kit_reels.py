"""Short vertical Reel per live Buyer's Kit: hook (cover photo), two real pages, end card. Output social/kit-reels/<stem>.mp4."""
import json, re, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts')); sys.path.insert(1, str(ROOT))
from make_buyers_kit import kit_data, _short_years
OUT = ROOT / 'social' / 'kit-reels'
W, H = 1080, 1920
CSS = "body{margin:0;width:1080px;height:1920px;background:#141513;color:#F4F1EA;font-family:Helvetica,Arial;overflow:hidden;position:relative}.lab{font-family:Courier New,monospace;letter-spacing:.14em;color:#C9A24A;font-size:34px;text-transform:uppercase}.brand{font-weight:700;letter-spacing:.18em;font-size:30px}.brand span{color:#C9A24A}"

def page_of(pdf, heading):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    for p in range(2, n + 1):
        t = subprocess.run(['pdftotext', '-q', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout.upper()
        if heading in t: return p
    return None

def slides(g, tmp):
    d = kit_data(g); stem = g.replace('/', '-'); pdf = str(ROOT / 'kits' / f'{stem}.pdf')
    yrs = _short_years(d['years']); name = d['name']
    pages = []
    for head, lab in (('INSPECTION CHECKLIST', 'The inspection checklist'), ("WHAT IT'S WORTH", "What it's worth")):
        p = page_of(pdf, head)
        if p:
            png = tmp / f'p{p}'
            subprocess.run(['pdftoppm', '-r', '110', '-f', str(p), '-l', str(p), '-png', '-singlefile', pdf, str(png)], check=True)
            pages.append((lab, str(png) + '.png'))
    bg = f"background:url('file://{d['hero']}') center/cover" if d['hero'] else 'background:#141513'
    html = [f"""<body style="{bg}"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,21,19,.7) 0,rgba(20,21,19,.15) 35%,rgba(20,21,19,.6) 60%,rgba(20,21,19,.97) 100%)"></div>
<div class="brand" style="position:absolute;left:80px;top:150px">BOXY<span>TRUCKS</span></div>
<div style="position:absolute;left:80px;right:80px;bottom:380px"><div class="lab">Buyer's Kit · {yrs}</div>
<div style="font-size:110px;font-weight:700;line-height:1;letter-spacing:-.02em;margin-top:20px">Buying a {name}?</div>
<div style="font-size:46px;margin-top:28px;opacity:.92">Everything to check before you hand over the money, in one printable PDF.</div></div></body>"""]
    for lab, png in pages:
        html.append(f"""<body><div class="brand" style="position:absolute;left:80px;top:150px">BOXY<span>TRUCKS</span></div>
<div class="lab" style="position:absolute;left:80px;top:240px">{lab}</div>
<div style="position:absolute;left:80px;right:80px;top:320px;height:1260px;overflow:hidden;border-radius:14px;background:#fff">
<img src="file://{png}" style="width:100%;display:block"><div style="position:absolute;left:0;right:0;bottom:0;height:360px;background:linear-gradient(180deg,rgba(20,21,19,0),#141513)"></div></div>
<div style="position:absolute;left:80px;right:80px;bottom:200px;font-size:44px;opacity:.9">{name} Buyer's Kit · real page</div></body>""")
    html.append(f"""<body><div class="brand" style="position:absolute;left:80px;top:150px">BOXY<span>TRUCKS</span></div>
<div style="position:absolute;left:80px;right:80px;top:520px"><div class="lab">Buyer's Kit · from $5</div>
<div style="font-size:104px;font-weight:700;line-height:1.02;letter-spacing:-.02em;margin-top:20px">{name}</div>
<div style="font-size:44px;line-height:1.4;margin-top:36px;opacity:.92">Years to buy · What it's worth · Inspection checklist · Known problems · Recalls · Tires · First services</div>
<div style="margin-top:70px;display:inline-block;background:#C9A24A;color:#141513;font-weight:700;font-size:52px;padding:26px 44px;border-radius:12px">Link in bio</div>
<div style="font-size:38px;margin-top:40px;opacity:.75">boxytrucks.com/buyers-kits</div></div></body>""")
    return html

def make(g):
    stem = g.replace('/', '-'); OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t); hs = slides(g, tmp); parts = []
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H})
            for i, h in enumerate(hs):
                f = tmp / f's{i}.html'; f.write_text(f'<html><head><style>{CSS}</style></head>{h}</html>'); pg.goto(f.as_uri()); pg.wait_for_timeout(300)
                pg.screenshot(path=str(tmp / f's{i}.png'))
            b.close()
        durs = [3.2] + [3.0] * (len(hs) - 2) + [3.6]
        for i, dur in enumerate(durs):
            o = tmp / f's{i}.mp4'
            vf = f"zoompan=z='min(zoom+0.0006,1.04)':d={int(dur*30)}:s={W}x{H}:fps=30,format=yuv420p" if i == 0 else 'format=yuv420p,loop=-1:1,trim=duration=%s' % dur
            cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', str(tmp / f's{i}.png'), '-vf', vf, '-t', str(dur), '-r', '30',
                   '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', str(o)]
            if i != 0: cmd[cmd.index('-framerate'):cmd.index('-framerate') + 2] = ['-framerate', '30']
            subprocess.run(cmd, check=True); parts.append(o)
        lst = tmp / 'l.txt'; lst.write_text(''.join(f"file '{x}'\n" for x in parts))
        a = tmp / 'v.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(a)], check=True)
        out = OUT / f'{stem}.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(a), '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest', '-c:v', 'copy', '-c:a', 'aac', str(out)], check=True)
        (tmp / 's0.png').rename(OUT / f'{stem}-hook.png') if (tmp / 's0.png').exists() else None
    return out

if __name__ == '__main__':
    for g in sys.argv[1:]: print(make(g))
