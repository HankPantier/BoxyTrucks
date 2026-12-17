"""Build a branded, photo-led Boxy Dispatch email from newsletter/issue-NN.json (Hank, Dec 2, 2026:
"our newsletter needs to be branded and include photos where possible").

    python3 scripts/make_dispatch.py newsletter/issue-03.json

Writes:
  newsletter/issue-NN.html            the body to paste into Kit's HTML block (one block, Text only template)
  newsletter/issue-NN-preview.html    the same body in a bone page, for checking in a browser
  site/img/email/<date>/*.jpg         600 px-wide JPEG crops (2x = 1200 px), served from boxytrucks.com

Email rules: tables and inline styles only, 600 px wide, JPEG images (no WebP), web fonts with
Georgia / Arial / monospace fallbacks, every image has alt text and a credit line.
"""
import datetime, html, json, re, sys
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SITE_URL = 'https://boxytrucks.com/'

# Bone & Brass (site/assets/site.css)
BONE, PAPER, INK, NIGHT, GREEN, BRASS = '#ECE8DF', '#F7F4EE', '#141513', '#0E0F0E', '#22302A', '#B0915A'
STONE, HAIR, BODY, ON_DARK, ON_DARK_2 = '#5C5A52', '#CFC8B8', '#2E2F2B', '#D9D3C6', '#A8A397'
SANS = "'Inter Tight', Arial, Helvetica, sans-serif"
SERIF = "'Newsreader', Georgia, 'Times New Roman', serif"
MONO = "'IBM Plex Mono', Menlo, Consolas, 'Courier New', monospace"


def load_site():
    """The site's own loader, so pick photos match the /for-sale/ cards exactly."""
    src = (ROOT / 'build.py').read_text().split('\nif __name__')[0]
    ns = {'__file__': str(ROOT / 'build.py'), '__name__': 'build_for_dispatch'}
    exec(compile(src, 'build.py', 'exec'), ns)
    fams, _flag, pages, *_ = ns['load']()
    return fams, pages, ns


def crop(src_rel, out_rel, ratio=(3, 2), width=1200, focus=None):
    """Crop to 3:2 at 1200 px and save a JPEG under site/img/email/. Returns the public URL."""
    src = ROOT / 'site' / src_rel
    out = ROOT / 'site' / out_rel
    out.parent.mkdir(parents=True, exist_ok=True)
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    cx, cy = (0.5, 0.5)
    if focus:
        m = re.findall(r'(\d+)%', focus)
        if len(m) == 2:
            cx, cy = int(m[0]) / 100, int(m[1]) / 100
    im = ImageOps.fit(im, (width, width * ratio[1] // ratio[0]), Image.LANCZOS, centering=(cx, cy))
    im.save(out, 'JPEG', quality=80, optimize=True, progressive=True)
    return SITE_URL + out_rel


KITS = json.loads((ROOT / 'data/kits.json').read_text()).get('kits', {}) if (ROOT / 'data/kits.json').exists() else {}

def kit_link(p):
    k = KITS.get(f"{p['fam']}/{p.get('gen')}") if p.get('gen') else None
    return (k['url'] + '?utm_source=newsletter&utm_medium=email&utm_campaign=dispatch-picks') if k and k.get('url') else None

def esc(s):
    return html.escape(str(s), quote=False)


def money(n):
    return f'${n:,.0f}'


def ends_et(iso):
    e = datetime.datetime.fromisoformat(iso.replace('Z', '+00:00')).astimezone(datetime.timezone(datetime.timedelta(hours=-5)))
    return f'{e:%a %b} {e.day}, {e.strftime("%I:%M %p").lstrip("0")} ET'


def kicker(text, color=BRASS):
    return (f'<div style="font-family:{MONO};font-size:11px;letter-spacing:2px;text-transform:uppercase;'
            f'color:{color};margin:0 0 8px;">{esc(text)}</div>')


def h2(text, color=INK):
    return f'<h2 style="font-family:{SANS};font-size:26px;line-height:1.15;font-weight:600;color:{color};margin:0 0 14px;">{esc(text)}</h2>'


def para(text_html, color=BODY, size=17):
    return f'<p style="font-family:{SERIF};font-size:{size}px;line-height:1.55;color:{color};margin:0 0 14px;">{text_html}</p>'


def link_style(color=GREEN):
    return f'color:{color};text-decoration:underline;'


def button(url, label, dark=False):
    bg, fg = (BRASS, NIGHT) if dark else (GREEN, BONE)
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:6px 0 0;"><tr>'
            f'<td style="background:{bg};border-radius:2px;"><a href="{url}" style="display:inline-block;padding:12px 18px;'
            f'font-family:{MONO};font-size:12px;letter-spacing:1.5px;text-transform:uppercase;color:{fg};text-decoration:none;">'
            f'{esc(label)} &rarr;</a></td></tr></table>')


def photo(url, alt, credit, credit_color=STONE):
    return (f'<img src="{url}" width="600" alt="{html.escape(alt)}" style="display:block;width:100%;max-width:600px;height:auto;border:0;">'
            f'<div style="font-family:{MONO};font-size:10px;letter-spacing:.5px;color:{credit_color};padding:6px 0 0;">{esc(credit)}</div>')


def inline_links(s, color=GREEN):
    return re.sub(r'<a href=', f'<a style="{link_style(color)}" href=', s)


def section(inner, bg=PAPER, pad='32px 32px'):
    return f'<tr><td style="background:{bg};padding:{pad};">{inner}</td></tr>'


def build(issue_path):
    issue_path = Path(issue_path)
    I = json.loads(issue_path.read_text())
    date = I['date']
    img_dir = f'img/email/{date}'
    fams, pages, ns = load_site()
    P = json.loads((ROOT / I['picks_file']).read_text())
    by_slug = {p['url'].rstrip('/').rsplit('/', 1)[-1]: p for p in P['picks']}

    rows = []
    # Header: black band, logo, masthead, issue line
    logo = SITE_URL + 'img/email/logo-96.png'
    d = datetime.date.fromisoformat(date)
    rows.append(
        f'<tr><td style="background:{NIGHT};padding:28px 32px 26px;">'
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td width="64" valign="middle"><a href="{SITE_URL}"><img src="{logo}" width="60" height="60" alt="BoxyTrucks" style="display:block;border:0;"></a></td>'
        f'<td valign="middle" style="padding-left:14px;">'
        f'<div style="font-family:{MONO};font-size:12px;letter-spacing:3px;color:{BRASS};text-transform:uppercase;">The Boxy Dispatch</div>'
        f'<div style="font-family:{SANS};font-size:13px;color:{ON_DARK_2};padding-top:4px;">No. {I["number"]:02d} &middot; {d:%B} {d.day}, {d.year} &middot; boxytrucks.com</div>'
        f'</td></tr></table></td></tr>')

    # Lead photo: the first pick, full bleed under the masthead
    picks = [by_slug[s] for s in I['picks']]
    cards = []
    for i, p in enumerate(picks):
        pg = pages.get(p['fam'], {}).get(p.get('gen') or '') or {}
        hf = pg.get('hero_photo')
        ph = next((x for x in pg.get('photos', []) if x.get('file') == hf), {}) if hf else {}
        slug = p['url'].rstrip('/').rsplit('/', 1)[-1]
        url = crop(f'img/{p["fam"]}/{hf}', f'{img_dir}/{slug}.jpg', focus=pg.get('hero_focus')) if hf else None
        rel = f'models/{p["fam"]}/{p.get("gen")}/problems/'
        check = SITE_URL + (rel if (ROOT / 'site' / rel / 'index.html').exists() else f'models/{p["fam"]}/')
        cards.append((p, url, ph.get('credit', ''), pg.get('title', ''), check))

    # Section: For sale this week
    intro = ('For sale this week: the boxy trucks we\'d be watching. Bids are from when we sent this, '
             'so tap through for the live price. Read the checklist before you bid.')
    s = kicker('For sale this week') + h2(f'{len(cards)} auctions worth watching') + para(esc(intro))
    rows.append(section((para(esc(I.get('greeting', 'Hi,'))) if I.get('greeting') else '') + s, pad='30px 32px 8px'))
    for p, url, credit, gtitle, check in cards:
        badge = (f'<span style="font-family:{MONO};font-size:10px;letter-spacing:1.5px;color:{GREEN};border:1px solid {GREEN};'
                 f'padding:3px 6px;margin-left:8px;vertical-align:2px;">NO RESERVE</span>') if p.get('no_reserve') else ''
        body = ''
        if url:
            body += photo(url, f'A {gtitle} (example photo, not the truck for sale)', f'Same model, not this truck · {credit}')
        body += (f'<div style="padding:14px 0 0;"><span style="font-family:{MONO};font-size:15px;font-weight:500;color:{INK};">{money(p["bid"])} bid</span>{badge}</div>'
                 f'<div style="font-family:{SANS};font-size:20px;line-height:1.25;font-weight:600;color:{INK};padding:6px 0 4px;">'
                 f'<a href="{p["url"]}" style="color:{INK};text-decoration:none;">{esc(p["title"])} &#8599;</a></div>'
                 f'<div style="font-family:{MONO};font-size:12px;color:{STONE};padding:0 0 10px;">Ends {ends_et(p["ends"])}</div>'
                 + para(esc(p['context']), size=16) +
                 f'<div style="font-family:{SANS};font-size:15px;"><a href="{p["url"]}" style="{link_style()}">See the auction</a>'
                 f'<span style="color:{HAIR};"> &nbsp;|&nbsp; </span><a href="{check}" style="{link_style()}">What to check before you bid</a>'
                 + (f'<span style="color:{HAIR};"> &nbsp;|&nbsp; </span><a href="{kit_link(p)}" style="{link_style()}">Buyer\'s Kit (${KITS[p["fam"] + "/" + p["gen"]].get("price", 12)})</a>' if kit_link(p) else '') + '</div>')
        rows.append(section(body, pad='18px 32px 26px'))
    more = I.get('picks_more', 'All the picks')
    rows.append(section(button(SITE_URL + 'for-sale/#picks', more) +
                        f'<p style="font-family:{SANS};font-size:13px;color:{STONE};margin:14px 0 0;">We don\'t sell these trucks and nobody paid to be listed.</p>',
                        pad='4px 32px 34px'))

    # Reader rig: full-width photo on the dark band
    R = I.get('rig')
    if R:
        rurl = crop(R['photo'], f'{img_dir}/rig.jpg', focus=R.get('focus'))
        inner = (kicker(R.get('kicker', 'Reader rig')) + h2(R['title'], BONE) + photo(rurl, R.get('alt', R['title']), R['credit'], ON_DARK_2) +
                 '<div style="height:16px;"></div>' + para(inline_links(R['text'], BRASS), ON_DARK) + button(R['url'], R.get('cta', 'Read more'), dark=True))
        rows.append(section(inner, bg=NIGHT, pad='34px 32px 36px'))

    # Market takeaway: green band, big brass stat
    T = I.get('takeaway')
    if T:
        inner = (kicker(T.get('kicker', 'From the market report')) + h2(T['title'], BONE) +
                 f'<div style="font-family:{SANS};font-size:56px;line-height:1;font-weight:600;color:{BRASS};padding:6px 0 6px;">{esc(T["stat"])}</div>'
                 f'<div style="font-family:{MONO};font-size:12px;letter-spacing:.5px;color:{ON_DARK_2};padding:0 0 16px;">{esc(T["stat_label"])}</div>'
                 + para(esc(T['text']), ON_DARK) + button(T['url'], T.get('cta', 'Read the report'), dark=True))
        rows.append(section(inner, bg=GREEN, pad='34px 32px 36px'))

    # Optional guide / recall blocks: [{kicker, title, text (html), url, cta, photo?, credit?}]
    for G in I.get('blocks', []):
        inner = kicker(G.get('kicker', 'New on the site')) + h2(G['title'])
        if G.get('photo'):
            gurl = crop(G['photo'], f'{img_dir}/{re.sub(r"[^a-z0-9]+", "-", G["title"].lower()).strip("-")[:40]}.jpg', focus=G.get('focus'))
            inner += photo(gurl, G.get('alt', G['title']), G.get('credit', '')) + '<div style="height:14px;"></div>'
        inner += para(inline_links(G['text'])) + (button(G['url'], G.get('cta', 'Read more')) if G.get('url') else '')
        rows.append(section(inner, pad='32px 32px 34px'))
        rows.append(f'<tr><td style="background:{PAPER};padding:0 32px;"><div style="border-top:1px solid {HAIR};"></div></td></tr>')

    # Reader deal: brass-bordered coupon
    D = I.get('deal')
    if D:
        inner = (kicker(D.get('kicker', 'Reader deal')) + h2(D['title']) +
                 f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:4px 0 14px;"><tr>'
                 f'<td style="border:2px dashed {BRASS};padding:12px 20px;font-family:{MONO};font-size:22px;letter-spacing:3px;color:{INK};">{esc(D["code"])}</td></tr></table>'
                 + para(esc(D['text']), size=16) + button(D['url'], D.get('cta', 'Shop now')))
        rows.append(section(inner, pad='32px 32px 34px'))

    # Buyer's Kits: standing block in every issue (Hank, Dec 17, 2026: the kits page is our best chance at revenue)
    _live = sum(1 for k in KITS.values() if k.get('url'))
    if _live and I.get('kits_block', True):
        inner = (kicker("Buyer's Kits \u00b7 printable PDF \u00b7 $12") + h2('Take the whole guide to the seller') +
                 para(f'One printable PDF per truck, {_live} trucks so far: which years to buy, what it\'s worth, '
                      'a tick-box inspection checklist, the known problems and what they cost, recalls and tires.', size=16) +
                 button(SITE_URL + 'buyers-kits/?utm_source=newsletter&utm_medium=email&utm_campaign=buyers-kit&utm_content=dispatch-block',
                        f'See all {_live} kits'))
        rows.append(section(inner, pad='28px 32px 32px'))

    # Show us your rig + sign-off
    inner = (f'<div style="border-top:1px solid {HAIR};padding-top:26px;"></div>' + kicker('Show us your rig') +
             para(f'Send a few photos of yours off-road and a line on what you\'ve done to it: '
                  f'<a href="{SITE_URL}submit/" style="{link_style()}">boxytrucks.com/submit</a>.') +
             para(esc(I.get('signoff', 'See you next week,')) + '<br>Hank') +
             f'<div style="font-family:{MONO};font-size:11px;letter-spacing:1px;color:{STONE};text-transform:uppercase;">Hank, BoxyTrucks &middot; Upstate South Carolina</div>')
    rows.append(section(inner, pad='0 32px 30px'))
    rows.append(f'<tr><td style="background:{BONE};padding:20px 32px 24px;font-family:{SANS};font-size:12px;line-height:1.5;color:{STONE};">'
                f'Some links on BoxyTrucks are affiliate links; they never decide what we recommend. '
                f'You\'re getting this because you subscribed at boxytrucks.com. Unsubscribe in one click below.</td></tr>')

    pre = (f'<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{BONE};">'
           f'{esc(I["preview"])}&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>')
    body = (pre + f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BONE};"><tr><td align="center" style="padding:16px 8px;">'
            f'<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:{PAPER};">'
            + ''.join(rows) + '</table></td></tr></table>')
    out = issue_path.with_suffix('.html')
    out.write_text(body)
    fonts = '<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;600&family=Newsreader:opsz,wght@6..72,400&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">'
    issue_path.with_name(issue_path.stem + '-preview.html').write_text(
        f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{fonts}'
        f'<title>{esc(I["subject"])}</title></head><body style="margin:0;background:{BONE};">{body}</body></html>')
    print(f'{out} ({len(body):,} chars), images in site/{img_dir}/')


if __name__ == '__main__':
    build(sys.argv[1])
