# Buyer's Kit Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Generate a paid, print-ready Buyer's Kit PDF for every truck generation with a page. Then sell it through Gumroad, linked from that generation's pages and its Shorts.

**Architecture:**
- A new script, `scripts/make_buyers_kit.py`, assembles one generation's kit data from the same page and extra JSON that `build.py` uses.
- It renders that data through a Jinja template and prints a Letter PDF with Playwright, following the pattern of `scripts/make_checklists.py`.
- `data/kits.json` maps each generation to its Gumroad URL. `build.py` shows a kit card only where a URL exists, and the social scripts add a kit line the same way.

**Tech Stack:** Python 3, Jinja2 (via build.py's env), Playwright (sync, Chromium), pytest.

**Spec:** `docs/superpowers/specs/2026-12-14-buyers-kit-design.md`

## Global Constraints

- **Price:** $12, sold on Gumroad. Hank owns the account; Claude never creates accounts or enters payment or tax details.
- **Content:** every fact comes from the site's own data, credited as on the page. No invented prices, intervals, torques or part numbers.
- **Photos:** only licensed site photos with credits, and none listed in `social/photo-blocklist.json`.
- **Site rules:** no paywall, no new top-level nav, no display ads.
- **Paid PDFs are never published:** they go to `kits/` at repo root, which is git-ignored, never to `site/`.
- **Scope:** every generation with `has_page: true` (70 today), released in batches of about 10, most-viewed first.
- **Tracking:** the GA4 event for the card is `buyers_kit_click`. Don't use `kit_click`, which the Amazon tool list in `_inspect_kit.html` already uses.

## Review Focus

1. **A paid PDF leaking into a public path.** Expect: `kits/` is git-ignored, and nothing under `site/` links to or contains a kit PDF. Test in Task 3.
2. **A generation missing values, buying_checks, fitment or a spec-sheet image.** Expect: `kit_ready` reports what's missing and the batch skips that generation; it never renders an empty section heading. Test in Task 1.
3. **Raw site markup in the PDF:** `[[g-class/w463|W463]]` links, `**bold**`, or HTML entities. Expect: plain text via `build.LINK_PLAIN`/`build.confirm_plain`, as make_checklists does. Test in Task 2.
4. **Long repair or check text pushed off the page or cut short.** Expect: it wraps, with `break-inside: avoid` per item, and never shows "…". Test in Task 2.
5. **Stale value ranges shown as current.** Expect: the values section always prints its `checked` month and source line. Test in Task 2.

---

### Task 1: Assemble kit data

**Files:**
- Create: `scripts/make_buyers_kit.py`
- Test: `tests/test_buyers_kit.py`

**Interfaces:**
- Consumes: `deepdive_lib.load_page(g)` → `(page_dict, handle)` and `deepdive_lib.load_extra(g)` → `(extra_dict, handle)`, where `g` is `"<family>/<gen>"`. Also the spec-sheet image at `social/specsheets/img/specsheet-<family>-<gen>.jpg` when present, and the family JSON's generation entry (`name`, `years`, `has_page`).
- Produces: `kit_data(g: str) -> dict`, with keys `fam, gen, name, years, hero, hero_credit, specsheet, timeline, values, checks, problems, recalls, fitment, first_service, sources, page_url`. Also `kit_ready(d: dict) -> tuple[bool, list[str]]` and `all_gens() -> list[str]` (has_page only).

- [ ] **Step 1: Write the failing tests**

```python
def test_kit_data_80_series():
    d = kit_data('land-cruiser/80-series')
    page, _ = load_page('land-cruiser/80-series')
    assert d['name'] and d['years']
    assert d['checks'] == page['buying_checks']
    assert d['values']['ranges'] and d['values']['checked']
    assert d['page_url'] == 'https://boxytrucks.com/models/land-cruiser/80-series/'
    assert d['hero'].split('/')[-1] not in blocklist_files()

def test_kit_ready_reports_missing():
    d = kit_data('land-cruiser/80-series'); d['values'] = None; d['checks'] = []
    ok, missing = kit_ready(d)
    assert not ok and set(missing) >= {'values', 'checks'}

def test_all_gens_only_pages():
    gs = all_gens()
    assert 'land-cruiser/80-series' in gs and len(gs) == len(set(gs))
```

- [ ] **Step 2: Run them and confirm they fail.** Run `python3 -m pytest tests/test_buyers_kit.py -v`. Expected: ImportError for `kit_data`.
- [ ] **Step 3: Implement `kit_data`, `kit_ready`, `all_gens` and `blocklist_files() -> set[str]` in `scripts/make_buyers_kit.py`.**
  - `problems` comes from the page's `repairs` list (title, symptoms, diff, cost).
  - `first_service` comes from `baseline_service` plus extra `maintenance`.
  - `timeline` is the best-years timeline that `gen_years.html` uses.
  - Hero: the page's `hero_photo` unless it's blocklisted, then the first non-blocklisted photo.
  - `kit_ready` requires `checks`, `values`, `problems` and `specsheet`.
- [ ] **Step 4: Run the tests again.** Expected: PASS.
- [ ] **Step 5: Commit.** `git add scripts/make_buyers_kit.py tests/test_buyers_kit.py && git commit -m "Buyer's Kit: assemble kit data per generation"`

### Task 2: Render kit HTML

**Files:**
- Create: `templates/kit.html` (a standalone print document, not extending `base.html`)
- Modify: `scripts/make_buyers_kit.py`
- Test: `tests/test_buyers_kit.py`

**Interfaces:**
- Consumes: `kit_data(g)` from Task 1.
- Produces: `kit_html(d: dict) -> str`.

- [ ] **Step 1: Write the failing tests**

```python
SECTIONS = ['Spec sheet', 'Which years to buy', "What it's worth", 'Inspection checklist',
            'Known problems', 'Recalls', 'Tires that fit', 'First services after you buy', 'Sources']

def test_kit_html_sections_and_plain_text():
    h = kit_html(kit_data('land-cruiser/80-series'))
    for s in SECTIONS: assert s in h
    assert '[[' not in h and '**' not in h and '…' not in h
    assert 'checked' in h.lower() and 'October 2026' in h   # values date shown

def test_kit_html_skips_empty_sections():
    d = kit_data('land-cruiser/80-series'); d['recalls'] = []
    assert 'Recalls' not in kit_html(d)
```

- [ ] **Step 2: Run them and confirm they fail.**
- [ ] **Step 3: Implement `kit_html` and `templates/kit.html`.**
  - Section order and names: exactly `SECTIONS`, after a cover page with the truck name, years, hero photo and credit.
  - Reuse the CSS look from make_checklists.py: Letter page, BoxyTrucks wordmark, check boxes on checks, `break-inside: avoid` on list items.
  - Images: absolute `file://` paths.
  - Text: pass all body text through `build.confirm_plain(build.LINK_PLAIN(...))`.
  - Footer on each page: "boxytrucks.com · Buyer's Kit · <name>", and the photo credits.
- [ ] **Step 4: Run the tests again.** Expected: PASS.
- [ ] **Step 5: Commit.**

### Task 3: PDF, cover image and batch CLI

**Files:**
- Modify: `scripts/make_buyers_kit.py`, `.gitignore` (add `kits/`)
- Test: `tests/test_buyers_kit.py`

**Interfaces:**
- Consumes: `kit_html`, `kit_ready`, `all_gens`.
- Produces: `make_kit(g: str) -> Path`. It writes `kits/<family>-<gen>.pdf` and `kits/<family>-<gen>-cover.png` (a 1280×720 render of the cover, for Gumroad).
- Produces the CLI: `python3 scripts/make_buyers_kit.py <family>/<gen> [...]`, or `--batch N`, which takes the next N ready generations without a PDF, in `reports/kit-order.json` order (most-viewed first).

- [ ] **Step 1: Write the failing tests**

```python
def test_make_kit_writes_private_pdf():
    p = make_kit('land-cruiser/80-series')
    assert p.exists() and p.parent.name == 'kits' and p.stat().st_size > 50_000
    assert (p.parent / 'land-cruiser-80-series-cover.png').exists()
    assert subprocess.run(['git', 'check-ignore', str(p)], cwd=ROOT).returncode == 0
    assert not list((ROOT / 'site').rglob('*buyers-kit*.pdf'))
```

- [ ] **Step 2: Run it and confirm it fails.**
- [ ] **Step 3: Implement `make_kit`, the CLI and `reports/kit-order.json`.**
  - Print the PDF with Playwright: `format='Letter'`, `print_background=True`.
  - Render the cover PNG by screenshotting the cover section only.
  - Build `reports/kit-order.json` from `social/metrics/posts.json` views by generation; generations with no Shorts come last, alphabetically.
- [ ] **Step 4: Run the test again** (expected PASS), **then** `python3 scripts/make_buyers_kit.py land-cruiser/80-series`, open the PDF and look at every page for overflow and missing images.
- [ ] **Step 5: Commit** (the code, `.gitignore` and kit-order.json; no PDFs).

### Task 4: Gumroad listing copy

**Files:**
- Modify: `scripts/make_buyers_kit.py`
- Test: `tests/test_buyers_kit.py`

**Interfaces:**
- Produces: `kit_listing(d: dict) -> dict`, with keys `title`, `price` (12), `summary` and `description`. `make_kit` also writes it to `kits/<family>-<gen>.listing.json`.

- [ ] **Step 1: Write the failing test**

```python
def test_listing_only_states_kit_facts():
    d = kit_data('land-cruiser/80-series'); L = kit_listing(d)
    assert L['price'] == 12 and d['name'] in L['title'] and "Buyer's Kit" in L['title']
    assert all(s.lower() in L['description'].lower() for s in ['inspection checklist', 'years to buy'])
    assert not re.search(r'\$\d', L['description'].replace('$12', ''))   # no prices beyond the kit's own
```

- [ ] **Step 2: Run it and confirm it fails.**
- [ ] **Step 3: Implement `kit_listing`.**
  - Title: `"<name> (<years>) Buyer's Kit"`.
  - Description: one plain paragraph that lists the sections actually present in this kit, plus "Printable PDF, Letter size. Every fact is sourced; the full guide stays free at <page_url>."
- [ ] **Step 4: Run the test again.** Expected: PASS.
- [ ] **Step 5: Commit.**

### Task 5: Kit card on the site

**Files:**
- Create: `data/kits.json` (`{}` to start), `templates/_kit_card.html`
- Modify: `build.py` (load kits.json into a `kit_for(fam_slug, gen_slug) -> dict|None` global), `templates/gen_years.html`, `templates/gen_problems.html`, and the buying-checks section of `templates/gen_page.html`
- Test: `tests/test_buyers_kit.py`

**Interfaces:**
- Consumes: `data/kits.json` shape `{"<family>/<gen>": {"url": "https://<seller>.gumroad.com/l/<id>", "price": 12}}`.
- Produces: `kit_for()`, plus the card markup: one line ("Buying one? The <name> Buyer's Kit puts the checks, years to avoid, values and tires in one printable PDF.") and a button "Buyer's Kit · $12 ↗" with `data-track="buyers_kit_click"` and `rel="noopener"`.

- [ ] **Step 1: Write the failing test.** Render `gen_years.html` through build's env for 80 Series twice:
  - with kits.json `{}`: assert `'buyers_kit_click' not in html`.
  - with a temp entry: assert the URL and `$12` appear exactly once.
- [ ] **Step 2: Run it and confirm it fails.**
- [ ] **Step 3: Implement `kit_for` and `_kit_card.html`, then include it** in the three templates right after the buying checks, the years table and the problems list. Hide it at print.
- [ ] **Step 4: Run the test, then `timeout 900 python3 build.py`.** Check one page at 400px width with a local server: no horizontal scroll.
- [ ] **Step 5: Commit.**

### Task 6: Kit line in Shorts and pins

**Files:**
- Create: `scripts/kit_links.py`
- Modify: `scripts/make_tire_shorts.py`, `scripts/make_repair_shorts.py`, `scripts/make_years_shorts.py` (where yt_description, ig_caption and yt_comment drafts are written)
- Test: `tests/test_buyers_kit.py`

**Interfaces:**
- Produces: `kit_line(g: str, utm_source: str) -> str | None`. It returns `"Buying one? The Buyer's Kit ($12): <url>?utm_source=<src>&utm_medium=social&utm_campaign=buyers-kit"`, or `None` when kits.json has no URL.

- [ ] **Step 1: Write the failing test:** returns `None` for an unknown generation, and the exact string above for a temp kits.json entry.
- [ ] **Step 2: Run it and confirm it fails.**
- [ ] **Step 3: Implement it, then append the line** (when it isn't None) to the yt_description and ig_caption text, and as the last paragraph of drafted pinned comments, in the three renderers.
- [ ] **Step 4: Run the tests.**
- [ ] **Step 5: Commit.**

### Task 7: Procedure and first batch

**Files:**
- Create: `social/KIT_PROCEDURE.md`
- Modify: `social/metrics/revenue.json` (a Gumroad row each week)

- [ ] **Step 1: Write the procedure.**
  - The batch command.
  - The page-by-page PDF check (overflow, plates, blocklisted photos).
  - How listings go to Gumroad: Claude in Hank's signed-in tab only with his OK for that batch, otherwise Hank from `kits/*.listing.json`.
  - Adding URLs to `data/kits.json`, then rebuilding, committing and pushing.
  - The weekly revenue row.
- [ ] **Step 2: Run batch 1:** `python3 scripts/make_buyers_kit.py --batch 10`. Check every page of every PDF, and list skipped generations with their missing fields.
- [ ] **Step 3: Hand Hank the 10 PDFs, covers and listing copy** (SendUserFile) for Gumroad.
- [ ] **Step 4: Commit** the procedure and skip list.
