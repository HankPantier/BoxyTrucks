# Buyer's Kit procedure

One $12 PDF per generation, sold on Gumroad (shop: boxytruckster.gumroad.com, payouts at $100).
Design: docs/superpowers/specs/2026-12-14-buyers-kit-design.md. Kits are built from the same data as the site pages.

## 1. Make a batch

    python3 scripts/make_buyers_kit.py --batch 10        # next 10 in reports/kit-order.json, skips PDFs that exist
    python3 scripts/make_buyers_kit.py land-cruiser/80-series   # one kit (overwrites)

Output in `kits/` (git-ignored, never copied into site/): `<fam>-<gen>.pdf`, `-cover.png` (1280×720), `.listing.json`.
A generation missing checks, values or problems prints `SKIP … missing: …`. Fill the data (sourced, with a checked date), then rerun.

## 2. Check every page before it goes on sale

    pdftoppm -r 28 -png kits/<kit>.pdf /tmp/x/<kit>   # then a contact sheet, then zoom any page that looks off

Look for: text running off a page or cut with "…", raw `[[` or `**`, a near-empty page, a cover or spec-sheet photo that is
blocklisted (social/photo-blocklist.json), parked/show/lot shots, readable plates, wrecks, press photos.
Hank's own photos are skipped for covers automatically (they need his OK first).
Values must show "Checked <month>"; re-check prices older than about 6 months before reselling.

## 3. Put it on Gumroad

Only Hank's signed-in tab, and only with his OK for that batch. Otherwise Hank does it from the listing JSON.
Per product: name = listing `title`, price $12, description = listing `description`, cover = `-cover.png`, file = the PDF.
Never enter Hank's payment or personal details anywhere.

## 4. Switch the site card and the social line on

Add the product to `data/kits.json`:

    "land-cruiser/80-series": {"url": "https://boxytruckster.gumroad.com/l/<slug>", "price": 12, "name": "80 Series Land Cruiser", "pages": 11}

The card (templates/_kit_card.html) then shows in the buying section of the generation page, /years and /problems,
and fires GA4 `buyers_kit_click`. Rebuild, commit, push.

When posting a Short, Reel or pin for a generation that has a kit, append the kit line to the YouTube description,
the IG caption and the pinned comment:

    python3 scripts/kit_links.py land-cruiser/80-series youtube     # prints the line, or nothing if no kit
    # in Python: from kit_links import with_kit; text = with_kit(text, 'land-cruiser/80-series', 'instagram')

(This is done at post time, not inside the Shorts renderers, so their queue steps are not touched.)

## 5. Weekly revenue row

Each Monday add to social/metrics/revenue.json: Gumroad sales count, gross, net, and `buyers_kit_click` events from GA4.
Goal from Hank (Dec 14, 2026): about $250 within 3 months, as proof the idea works.
