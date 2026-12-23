> **Dec 23, 2026: Instagram Reels lose their caption on the web share flow (21 Reels from Dec 15–23 went up blank).** After EVERY Reel, open the post and read the caption. If it is blank, add it with ... → Edit: click the caption box, type it with real keystrokes (computer `type`; newlines are fine), then Done (in the 1288 frame: Edit dialog caption box ≈ (900,234), Done ≈ (1046,166)). A JS paste changes the box but does NOT save. Never type until a script has confirmed the Edit dialog's caption box is focused: keys typed onto the post page trigger Instagram shortcuts (one opened "Delete post?" on Dec 23; Cancel). Reload and confirm the caption shows.

# Buyer's Kit procedure

> **Buyer's Kit rule (Hank, Dec 14, 2026): every post ends with that truck's Buyer's Kit on Gumroad, when one is on sale.**
> Get the line with `python3 scripts/kit_links.py <fam>/<gen> <source>` (sources: youtube, instagram, tiktok, pinterest, x); it prints nothing when that truck has no live kit in data/kits.json.
> - **Captions, descriptions, pinned comments:** make that line the last paragraph (`with_kit()` in scripts/kit_links.py does it). Exception (Hank, Dec 21, 2026): on years-to-avoid Instagram captions the kit line goes right after the first line (`with_kit(..., top=True)`, built in by scripts/make_years_shorts.py), so it shows before Instagram's "more" cut.
> - **Videos and slideshows:** social/reels/make_reel.js adds a closing kit card automatically when the spec has `kit: "fam/gen"` or a `models/<fam>/<gen>` path in `url`/`link`. Check the last frame before posting.
> - **Pinterest:** the pin's link is the truck's Gumroad URL (`?utm_source=pinterest&utm_medium=social&utm_campaign=buyers-kit`) instead of the site.
> - A post covering several trucks (comparisons, stacks) ends with the kit of the first truck named, plus boxytrucks.com/buyers-kits.
> - **Dec 15, 2026 (Hank: "offer the PDF directly from our social media"):** Instagram and TikTok captions can't hold clickable links, so `kit_links.py` gives them a short link that redirects straight to the Gumroad page: `boxytrucks.com/r/kit-<gen>` (Instagram) and `boxytrucks.com/r/kit-<gen>-tt` (TikTok). build.py writes these for every live kit automatically (codes in `kit_code()`). YouTube and Pinterest keep the full Gumroad URL.
> - **Pinned comments:** on YouTube, the pinned comment of every Short for a truck with a kit ends with the kit line (edit the existing pinned comment rather than adding a second one). On TikTok, pin a comment with the short link.
> - **When a new kit goes live**, go back to that truck's years-to-avoid posts (social/shorts-years.json and posts.json) and add the kit line to the YouTube description and pinned comment, the Instagram caption and a TikTok pinned comment. Years posts are our best format and their viewers are shopping.
> - Profiles: YouTube channel's first link is the Gumroad shop (it shows in the channel header); the Instagram bio says "Buyer's Kits from $5 + free guides below" (pay what you want since Dec 23, 2026) and /links shows every live kit. Add the Gumroad shop as a second Instagram bio link from the phone app (the web editor can't change links).


One pay-what-you-want PDF per generation (from $5 since Dec 23, 2026; was $12), sold on Gumroad (shop: boxytruckster.gumroad.com, payouts at $100).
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
Per product: name = listing `title`, price: pay what you want, minimum $5 (Amount 5 + "Allow customers to pay what they want" on), description = listing `description`, cover = `-cover.png`, file = the PDF.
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
