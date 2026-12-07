# Google recovery: working list (Dec 7, 2026)

Hank asked to work through the six recovery moves from the Dec 7 scoreboard. Background: reports/google-drop-2026-11-30.md. Rule for all of it: see the December core update freeze in reports/DEEP_DIVE_PROCEDURE.md.

## 1. First-hand experience on the pages that used to win
Status: **waiting on Hank's answers** (interview questions sent Dec 7).
- Hank's real ownership: a 2007 G500 (current), two Jeep LJs, an 80 Series, a 60 Series, four 4Runners (2002, 2007, 2016, 2024 current) and an FJ Cruiser.
- Where that's genuine first-hand material: **G-Class best years** and the G500 guide, **LJ**, **best boxy SUVs** (he's owned half the list), and the 4Runner, 80 Series, 60 Series and FJ Cruiser pages. "3rd gen 4runner weight" is still at position 1.
- Where Hank has no ownership (Patrol best years, YJ specs, GX 550 battery, JB74 tires): no invented experience. Use reader-rig owners (with permission and credit) or attributed owner reports instead.
- Format: a "From Hank's garage" box per page (what broke on his truck, what he'd check before buying, cost of what he fixed, his photos), in his words, plus his photos from the photos/ folder.

## 2. Deepen the indexed guides before adding new ones
Status: **queued Dec 7**. 44 indexed repair guides that earned 8+ impressions before the drop (Search Console, Oct 22–Nov 20) and are still under 600 words now lead `second_pass.queue` in reports/deep-dive-queue.json (kind "indexed"), by those impressions. The daily deep dive takes 3–4 a day, so about two weeks. Top of the list: GX 550 12V battery (71 impressions), GX 460 coolant valley leak (42), JK Unlimited death wobble (35), GX 550 tire rotation/TPMS (29), Y60 swivel hub rebuild (27).

## 3. Answer the questions people still search
Status: **partly done Dec 7**. Search Console Nov 22–Dec 5 shows what still surfaces: jimny gvm upgrade 15 (pos 54), gladiator oil change interval 14 + 12 for "2026 …" (pos 66–80), 3rd gen 4runner weight 9 (**pos 1**), ford bronco service intervals 6, ineos grenadier service 4, suzuki jimny years to avoid 3 (pos 23), toyota fj cruiser maintenance schedule 3, land cruiser 100 vs 80 3, wrangler oil change interval 3.
- The pages already answer these in the first lines and descriptions; the low positions are a trust problem more than a wording problem.
- Done: titles now name the question on the Gladiator and JL maintenance pages ("Oil Change Interval & Maintenance Schedule") and the Grenadier one ("Service Schedule & Maintenance Intervals"), via data/seo_overrides.json.
- The Jimny JB74 GVM guide (253 words) is in the deepen queue (item 2).
- Not done: no JB74 years page exists ("suzuki jimny years to avoid" lands on the Samurai & Jimny best-years page). A new page waits until after the freeze.

## 4. Real links and mentions
Status: **drafts for Hank** (below). Nothing is sent without his OK.
- DVA Mechanics: ask Alex for one link from dvamechanics.com (e.g. their Grenadier resources or blog) to our Grenadier family page, as part of the brand-sponsor arrangement.
- Reader-rig and Featured Build owners: when a feature goes live, ask the owner to link it from their site or link-in-bio page (Riverhouse Land Rover first).
- Forum answers: the weekly forum helper keeps drafting replies that Hank posts himself; link only where the guide answers the question.

### Draft: DVA link ask (Hank sends)
To: alex@dvamechanics.com
Subject: One small ask on the Grenadier pages

Hi Alex,

DVA is now the presented-by sponsor across every Grenadier page on BoxyTrucks (the family page, all the model and repair guides), running free through April 1.

One thing would help us both: a link from dvamechanics.com to our Grenadier guide (boxytrucks.com/models/grenadier/), wherever it fits for your customers, like a resources or "useful links" spot. Google still treats us as a young site, and a link from the Grenadier specialist tells it these pages are worth showing, which puts more Grenadier owners in front of your card.

No pressure if it doesn't fit your site.

Thanks,
Hank
BoxyTrucks.com

## 5. No big structural changes during the December rollout
Status: **in place Dec 7**. The freeze is written into reports/DEEP_DIVE_PROCEDURE.md, and reports/changelog.md logs every change that could move a number.

## 6. Consolidate thin guides only if the December update passes with no recovery
Status: **held**. Decision point: 2 weeks after Google's Search Status Dashboard marks the December 2026 core update complete. If daily impressions are still under 200, plan the consolidation (fold remaining thin guides into each truck's problems page with 301 redirects), get Hank's OK, and ship it in one logged change.
