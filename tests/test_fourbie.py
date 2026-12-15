import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def _ns():
    src = (ROOT / 'build.py').read_text()
    ns = {}
    exec(src[src.index('_FB_MAKE ='):src.index('def _add_cab')], ns)
    return ns

def test_fb_url_model_level():
    fb = _ns()['fb_url']
    assert fb('https://www.autotempest.com/results?make=toyota&model=landcruiser&minyear=1991&maxyear=1997').startswith('https://fourbieexchange.com/listings/toyota/land-cruiser?')
    assert fb('https://www.autotempest.com/results?make=mercedesbenz&model=gclass&keywords=6x6').startswith('https://fourbieexchange.com/listings/mercedes-benz/g-class?')
    assert fb('https://www.autotempest.com/results?keywords=pinzgauer').startswith('https://fourbieexchange.com/listings/steyr-puch/pinzgauer?')
    # unmapped model falls back to the make page; unknown make gives nothing
    assert fb('https://www.autotempest.com/results?make=ford&model=broncoii').startswith('https://fourbieexchange.com/listings/ford?')
    assert fb('https://www.autotempest.com/results?make=acura&model=slx') is None
    assert 'utm_source=boxytrucks' in fb('https://www.autotempest.com/results?make=jeep&model=wrangler')

def test_every_family_lists_fourbie_in_resources():
    for f in (ROOT / 'data' / 'resources').glob('*.json'):
        other = json.loads(f.read_text()).get('other', [])
        assert any('fourbieexchange.com/listings/' in o['url'] for o in other), f.name

def test_built_pages_link_fourbie_without_copying():
    page = ROOT / 'site' / 'models' / 'land-cruiser' / '80-series' / 'index.html'
    if not page.exists():
        return
    html = page.read_text()
    assert 'fourbieexchange.com/listings/toyota/land-cruiser' in html and 'data-listing="fourbie"' in html
    # linking only: no Fourbie-hosted images on our pages
    assert not re.search(r'<img[^>]+fourbie', html, re.I)
