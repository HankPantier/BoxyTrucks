import sys, json, re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import os; os.chdir(ROOT)
from deepdive_lib import load_page
from make_buyers_kit import kit_data, kit_ready, all_gens, blocklist_files

def test_kit_data_80_series():
    d = kit_data('land-cruiser/80-series')
    page, _ = load_page('land-cruiser/80-series')
    assert d['name'] and d['years']
    assert d['checks'] == page['buying_checks']
    assert d['values']['ranges'] and d['values']['checked']
    assert d['page_url'] == 'https://boxytrucks.com/models/land-cruiser/80-series/'
    # every 80 Series photo is on the social blocklist, so the kit falls back to a type-only cover
    assert d['hero'] is None or 'land-cruiser/' + d['hero'].split('/')[-1] not in blocklist_files()

def test_kit_ready_reports_missing():
    d = kit_data('land-cruiser/80-series'); d['values'] = None; d['checks'] = []
    ok, missing = kit_ready(d)
    assert not ok and set(missing) >= {'values', 'checks'}

def test_all_gens_only_pages():
    gs = all_gens()
    assert 'land-cruiser/80-series' in gs and len(gs) == len(set(gs))

from make_buyers_kit import kit_html
SECTIONS = ['Spec sheet', 'Which years to buy', "What it's worth", 'Inspection checklist',
            'Known problems', 'Recalls', 'Tires that fit', 'First services after you buy', 'Sources']

def test_kit_html_sections_and_plain_text():
    h = kit_html(kit_data('land-cruiser/80-series'))
    for s in SECTIONS: assert s in h, s
    assert '[[' not in h and '**' not in h and '…' not in h
    assert 'Checked October 2026' in h

def test_kit_html_skips_empty_sections():
    d = kit_data('land-cruiser/80-series'); d['recalls'] = []; d['specsheet'] = None
    h = kit_html(d)
    assert 'Recalls' not in h and 'Spec sheet' not in h

from make_buyers_kit import make_kit

def test_make_kit_writes_private_pdf():
    p = make_kit('land-cruiser/80-series')
    assert p.exists() and p.parent.name == 'kits' and p.stat().st_size > 50_000
    assert (p.parent / 'land-cruiser-80-series-cover.png').exists()
    assert subprocess.run(['git', 'check-ignore', '-q', str(p)], cwd=ROOT).returncode == 0
    assert not [x for x in (ROOT / 'site').rglob('*.pdf') if 'kit' in x.name and 'checklist' not in str(x)]

from make_buyers_kit import kit_listing

def test_listing_only_states_kit_facts():
    d = kit_data('land-cruiser/80-series'); L = kit_listing(d)
    assert L['price'] == 12 and d['name'] in L['title'] and "Buyer's Kit" in L['title']
    assert all(s in L['description'].lower() for s in ['inspection checklist', 'which years to buy'])
    assert not re.search(r'\$\d', L['description'])


def test_kit_card_only_with_url():
    import jinja2
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(str(ROOT / 'templates')))
    kits = {'land-cruiser/80-series': {'url': 'https://boxytruckster.gumroad.com/l/x', 'price': 12, 'name': 'Land Cruiser 80 Series', 'pages': 11},
            'jeep/cj-5': {'price': 12, 'name': 'CJ-5'}}
    env.globals['kit_for'] = lambda f, g: (lambda k: k if k and k.get('url') else None)(kits.get(f'{f}/{g}'))
    t = env.get_template('_kit_card.html')
    out = t.render(fam={'slug': 'land-cruiser'}, kit_gen='80-series')
    assert 'gumroad.com/l/x' in out and 'data-bk="buying-section"' in out and 'utm_campaign=buyers-kit' in out and '$12' in out and '11-page' in out
    assert t.render(fam={'slug': 'jeep'}, kit_gen='cj-5').strip() == ''
    assert t.render(fam={'slug': 'jeep'}, kit_gen='tj').strip() == ''


def test_kit_line(tmp_path):
    sys.path.insert(0, str(ROOT / 'scripts'))
    from kit_links import kit_line
    p = tmp_path / 'kits.json'
    p.write_text(json.dumps({'kits': {'jeep/cj-5': {'url': 'https://boxytruckster.gumroad.com/l/cj5', 'price': 12}, 'jeep/tj': {}}}))
    assert kit_line('jeep/cj-5', 'youtube', p) == "Buying one? The Buyer's Kit ($12): https://boxytruckster.gumroad.com/l/cj5?utm_source=youtube&utm_medium=social&utm_campaign=buyers-kit"
    assert kit_line('jeep/tj', 'youtube', p) is None
    assert kit_line('jeep/xj', 'youtube', p) is None


def test_with_kit(tmp_path):
    from kit_links import with_kit
    p = tmp_path / 'kits.json'
    p.write_text(json.dumps({'kits': {'jeep/cj-5': {'url': 'https://x.gumroad.com/l/cj5', 'price': 12}}}))
    t = with_kit('Caption.', 'jeep/cj-5', 'youtube', p)
    assert t.endswith('utm_campaign=buyers-kit') and t.startswith('Caption.\n\nBuying one?')
    assert with_kit(t, 'jeep/cj-5', 'youtube', p) == t
    assert with_kit('Caption.', 'jeep/tj', 'instagram', p) == 'Caption.'
    # Instagram and TikTok captions can't hold links: they get a typeable short link that redirects to Gumroad (Dec 15, 2026).
    assert with_kit('Caption.', 'jeep/cj-5', 'instagram', p).endswith('boxytrucks.com/r/kit-cj-5')
    assert with_kit('Caption.', 'jeep/cj-5', 'tiktok', p).endswith('boxytrucks.com/r/kit-cj-5-tt')


def test_kit_shortlinks(tmp_path):
    from kit_links import kit_shortlinks
    p = tmp_path / 'kits.json'
    p.write_text(json.dumps({'kits': {'bronco/sixth-gen': {'url': 'https://x.gumroad.com/l/b6'}, 'jeep/tj': {}}}))
    assert kit_shortlinks(p) == {'kit-bronco': {'to': 'https://x.gumroad.com/l/b6', 'src': 'instagram'},
                                 'kit-bronco-tt': {'to': 'https://x.gumroad.com/l/b6', 'src': 'tiktok'}}


def test_kit_hero_cta_tracked():
    import jinja2
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(str(ROOT / 'templates')))
    kits = {'land-cruiser/80-series': {'url': 'https://boxytruckster.gumroad.com/l/80-series-buyers-kit', 'price': 12, 'name': '80 Series Land Cruiser', 'pages': 10}}
    env.globals['kit_for'] = lambda f, g: (lambda k: k if k and k.get('url') else None)(kits.get(f'{f}/{g}'))
    out = env.get_template('_kit_hero.html').render(fam={'slug': 'land-cruiser'}, kit_gen='80-series', kit_place='gen-top', root='../../')
    assert 'utm_campaign=buyers-kit' in out and 'utm_content=gen-top' in out and 'utm_term=land-cruiser-80-series' in out
    assert 'buyers_kit_click' in out and 'Get the kit · $12' in out and 'id="bk-sticky"' in out
    assert env.get_template('_kit_hero.html').render(fam={'slug': 'jeep'}, kit_gen='tj', kit_place='gen-top', root='').strip() == ''
