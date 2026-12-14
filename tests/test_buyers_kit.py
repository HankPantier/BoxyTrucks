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
