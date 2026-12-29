# Weekly spec stack (Tuesdays, 3:41 pm ET)

> **Buyer's Kit rule (Hank, Dec 14, 2026): every post ends with that truck's Buyer's Kit on Gumroad, when one is on sale.**
> Get the line with `python3 scripts/kit_links.py <fam>/<gen> <source>` (sources: youtube, instagram, tiktok, pinterest, x); it prints nothing when that truck has no live kit in data/kits.json.
> - **Captions, descriptions, pinned comments:** make that line the last paragraph (`with_kit()` in scripts/kit_links.py does it). Exception (Hank, Dec 21, 2026): on years-to-avoid Instagram captions the kit line goes right after the first line (`with_kit(..., top=True)`, built in by scripts/make_years_shorts.py), so it shows before Instagram's "more" cut.
> - **Videos and slideshows:** social/reels/make_reel.js adds a closing kit card automatically when the spec has `kit: "fam/gen"` or a `models/<fam>/<gen>` path in `url`/`link`. Check the last frame before posting.
> - **Pinterest:** the pin's link is the truck's Gumroad URL (`?utm_source=pinterest&utm_medium=social&utm_campaign=buyers-kit`) instead of the site.
> - A post covering several trucks (comparisons, stacks) ends with the kit of the first truck named, plus boxytrucks.com/buyers-kits.


> **Nov 24, 2026 mix change (weekly planning, from the Nov 23 scoreboard): Instagram gets Reels only.** Spec sheets, spec stacks and single-image posts go to Pinterest only, not Instagram, because 15 singles averaged 44 IG views and 17 carousels 58, against 2,227 for the 2 reader-rig Reels, 884 for the 3 data-hook Reels, 141 for 9 years Reels and 117 for 17 tire Reels. Targets per week: 3 reader-rig Reels (when owners submit), 2 data-hook Reels ("By the numbers #NN": one surprising, sourced number from our pages, voice B), and years-to-avoid Reels. Carousels stay only for Hank's own trucks. For this format: post to Pinterest (and YouTube Community if the procedure says so); skip Instagram, and log ig_status "skipped (Reels only, Nov 24)".


Hank, Nov 6, 2026: work comparison graphics in occasionally, a spec stack about weekly. Use 3–4 trucks when the data
allows, not just 2. Inspired by the "1993 Bronco / K5 / Ramcharger / Yukon" spec-sheet posts, done our way.

## Rules
- Facts only from the site's own data: `data/compare/<slug>.json` → `table`, or, for a 3–4 truck stack built across
  pages, each generation's page/extra data (`data/extra/<family>/<gen>.json`, specs on the gen page). Shorten wording,
  never change a number.
- Photos only from the site's licensed page photos (off-road, no wrecks), credited on the image. Blur any readable number
  plate with the spec's `blur` boxes. No brand logos or wordmarks, no press photos, no AI-looking studio side profiles.
- Footer always points to boxytrucks.com/compare; the caption links the specific compare page (or the family's
  best-years page when there's no compare page).

## Each week
1. `git pull`. Take the next row in the list below whose status isn't `posted`; write its spec in `social/stacks/` if
   it doesn't exist and render: `node social/stacks/make_stack.js social/stacks/<slug>.json`. Look at the image.
2. Post the JPG to all five platforms, verifying the account before each (stop on a wrong account, never switch):
   Instagram @boxytrucks, Pinterest boxytrucks (not X: weekly round-up only since Nov 14, 2026) (link = the compare page with utm_source=pinterest),
   TikTok @boxytrucks (photo post) and YouTube (Boxy Trucks channel) as a Community post if available, otherwise skip YouTube.
   Caption: the question in the title, one line per truck on who it suits (from the compare page verdict), "Which would
   you pick?", the link (or "link in bio" on Instagram), and photo credits.
3. Mark the row posted with the date and URLs, commit, push. Tell Hank only if something went wrong.

## Dec 1, 2026: "Which would you buy?" pin series (Hank)
Hank wants the comparison stacks as a running Pinterest series. The daily Pinterest pins run posts each rendered stack (rows with `kind: stack` in social/pins/queue.json). Render the next stack in the order below whenever none is queued, and add its row there. Skip rows marked blocked.
**Tuesday weekly run (from Dec 1):** the daily pins run now handles Pinterest. On Tuesdays, first give any stack posted to Pinterest that week without a YouTube Community post its Community post (log the URL in the row). If no stack went out that week, render and post the next one as before. Never post the same stack twice.

## Order
| # | Stack | Trucks | Source | Status |
|---|---|---|---|---|
| 1 | defender-vs-grenadier-vs-g-class | Defender, Grenadier, G-Class | compare page | posted 2026-11-10: IG https://www.instagram.com/boxytrucks/p/DfkyzeTAeiu/ · X https://x.com/boxytrucks/status/2120256658249064752 (link reply https://x.com/boxytrucks/status/2120256823873634677) · Pinterest https://www.pinterest.com/pin/1128292512945945077/ · YouTube https://www.youtube.com/post/UgkxMptah-3MAxW0EphDl3CpMhpbdHwt8Q3g · TikTok not posted: two photo-post attempts redirected to Studio but never appeared (check for late duplicates) |
| 2 | 80-series-vs-100-series | 80, 100 | compare page | posted 2026-11-17: IG https://www.instagram.com/boxytrucks/p/Df20ZWBG9uS/ · Pinterest https://www.pinterest.com/pin/1128292512946493809/ · YouTube https://www.youtube.com/post/Ugkxx83v323-oKnflzaDUNAxYZgs8iyq4U0z · X not posted (Friday round-up only) · TikTok tt_status skipped (paused, Hank Nov 17) |
| 3 | land-cruiser-250-vs-4runner-6th-gen + GX550 | LC 250, 4Runner, GX 550 | compare + gen data | posted 2026-11-24: YouTube https://www.youtube.com/post/Ugkx0TLUdDUWuCgVD9JoYATu9-KPLThJcM6u · Pinterest https://www.pinterest.com/pin/1128292512947052191/ (draft published Nov 24 by the session) · IG ig_status skipped (Reels only, Nov 24) · X not posted (Friday round-up only) · TikTok not posted (video only) |
| 4 | jk-vs-jl + Bronco | JK, JL, Bronco | compare pages | posted 2026-12-01 (spec `jk-vs-jl-vs-bronco.json`): Pinterest https://www.pinterest.com/pin/1128292512947591223/ · YouTube https://www.youtube.com/post/UgkxemPuWMoxjFi9CRrUWb4BNweIPQOJw6dj · IG ig_status skipped (Reels only, Nov 24) · X not posted (Friday round-up only) · TikTok not posted (video only) |
| 5 | gx470-vs-100-series + LX470 | GX 470, 100 Series, LX 470 | compare pages | blocked Dec 1: every GX 470 photo is parked on a street or driveway; needs an off-road GX 470 photo |
| 6 | early-bronco-vs-fj40 + CJ-5 + Scout 800 | Early Bronco, FJ40, CJ-5, Scout | compare + gen data | posted Dec 2 to Pinterest https://www.pinterest.com/pin/1128292512947648833/ as a 2-truck stack (spec `early-bronco-vs-fj40.json`; CJ-5/Scout skipped: no compare table) · YouTube Community still to do on Tuesday (Dec 8 run: not posted, browser posting blocked by a permission check after the Samurai post; still to do) |
| 7 | samurai-vs-jimny | Samurai, Jimny | compare page | posted Dec 1 to Pinterest https://www.pinterest.com/pin/1128292512947593203/ (daily pins run) · YouTube Community 2026-12-08 https://www.youtube.com/post/Ugkxz5ohDSU8tUEs2u_gEKLCXdC0H0zciQK7 |
| 8 | cherokee-xj-vs-wrangler-tj + ZJ | XJ, TJ, ZJ | compare pages | posted Dec 3 to Pinterest https://www.pinterest.com/pin/1128292512947742744/ as a 2-truck stack (spec `cherokee-xj-vs-wrangler-tj.json`; ZJ left out to keep one compare table) · YouTube Community on Tuesday (Dec 8 run: not posted, browser posting blocked by a permission check after the Samurai post; still to do) |
| 9 | fj-cruiser-vs-4runner-5th-gen + GX460 | FJ Cruiser, 4Runner, GX 460 | compare pages | posted Dec 4 to Pinterest https://www.pinterest.com/pin/1128292512947817955/ as a 2-truck stack (spec `fj-cruiser-vs-4runner-5th-gen.json`; GX 460 left out to keep one compare table) · YouTube Community on Tuesday (Dec 8 run: not posted, browser posting blocked by a permission check after the Samurai post; still to do) |
| 10 | grenadier-vs-70-series | Grenadier, 70 Series | compare page | rendered Dec 7 (Hank OK'd the parked Grenadier photo: no on-trail one exists); posted 2026-12-09 to Pinterest https://www.pinterest.com/pin/1128292512948213259/ (daily pins run) · YouTube Community 2026-12-15 https://www.youtube.com/post/UgkxHzIyFF9s_hJhZvlxSuMdIlKMUY0XgYjm · IG ig_status skipped (Reels only, Nov 24) |
| 11 | 80-series-vs-100-series-v2 | 80, 100 | compare page (v2 of stack #2, top Pinterest performer) | posted 2026-12-13 to Pinterest https://www.pinterest.com/pin/1128292512948513328/ (spec `80-series-vs-100-series-v2.json`, Toperi mud 80 + Wahiba Sands 100) · YouTube Community not posted Dec 15: same 80 vs 100 comparison already has a Community post (stack #2, Nov 17) · IG ig_status skipped (Reels only, Nov 24) |
| 12 | land-cruiser-best-years | Land Cruiser generations | /models/land-cruiser/best-years/ page data | posted 2026-12-14 to Pinterest https://www.pinterest.com/pin/1128292512948587707/ (spec `land-cruiser-best-years.json`: FJ40, 70, 80, 100; buy/avoid icons added to make_stack.js; 80 Algeria dune photo swapped for Toperi mud: parked with door open and a person) · YouTube Community 2026-12-15 https://www.youtube.com/post/UgkxVv13kBg7H8N2RYgbqe68rbnfX5PtFiSb · IG ig_status skipped (Reels only, Nov 24) |
| 13 | series-iia-early-vs-late | Land Rover Series IIA early, late | /models/land-rover/series/years/ page data | posted 2026-12-22 (spec `series-iia-early-vs-late.json`, Hank's own 88 and 109 Station Wagon photos OK'd Dec 21; plates blurred, grille badge blurred): Pinterest https://www.pinterest.com/pin/1128292512949195122/ · YouTube https://www.youtube.com/post/UgkxjZJaoMhfAj9xzCYlKsAVVlqlLsg1A0KG · IG ig_status skipped (Reels only, Nov 24) · X not posted (Friday round-up only) · TikTok not posted (video only) |
| 14 | lr3-vs-100-series + LX 470 | LR3, 100 Series, LX 470 | compare pages | Hank OK Dec 29; posted 2026-12-29 to Pinterest https://www.pinterest.com/pin/1128292512949729243/ · YouTube https://www.youtube.com/post/UgkxxdSX3itiqq_0IUCuzWqh6mwQlHjc0-r2 (Dec 29 stack session) · duplicate Pinterest pin https://www.pinterest.com/pin/1128292512949729354/ (the leftover draft got published by the stack session; awaiting Hank on deleting it) (spec `lr3-vs-100-series-vs-lx470.json`, rendered to social/posts/stack-lr3-vs-100-series-vs-lx470.jpg; photos: LR3 woodland track txomcs/Pexels, 100 dune face Andries Oudshoorn CC BY-SA 2.0, LX 470 water crossing Pareekshith Indeever/Pexels; grille wordmarks/badges, door sticker and LX plate blurred). Pinterest link = LR3 Buyer's Kit (first truck named) · IG skipped (Reels only, Nov 24) · X not posted (Friday round-up only) · TikTok not posted (video only) |
