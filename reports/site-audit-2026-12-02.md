# Weekly site audit — Dec 2, 2026

Fourth weekly audit. Previous: reports/site-audit-2026-11-25.md (partial, no GA4/Search Console), so the numbers compare with the Nov 18 audit and with the week before this one where GA4 allows. The Google drop is diagnosed in reports/google-drop-2026-11-30.md; this audit doesn't repeat that.

## Numbers
**GA4, Nov 25–Dec 1 vs Nov 18–24** (internal-traffic filter on both)
- **Sessions 171 (vs 212, −19%).** Engaged sessions 69 (vs 110). Engagement rate 40% (vs 52%). Average engagement 47 s (vs 49 s).
- By channel:
  - AI assistants 58 (vs 58, flat), 33% engaged, 22 s.
  - Direct 49 (vs 82).
  - **Organic Search 29 (vs 48, −40%)**, still the best-engaged channel at 62%, 2 m 11 s.
  - Organic Social 28 (vs 20, +40%), 54% engaged.
  - Organic Video 1, Referral 1, Unassigned 5.
- 152 of 155 users were first visits.
- Top pages by views (346 total):
  - **/tires/ 81 views from 1 user, 0 s.** The tire picker rewrites the URL with `history.replaceState` on every selection, and GA4's enhanced measurement counts each rewrite as a page view. That's 23% of the week's views, and none of them are separate visits. See move 8.
  - Home 45 views, 35 users, **2 s average** (25 s on Nov 18).
  - L460 transfer box oil change repair 9 views, 2 users, 2 m 22 s. It's one of the noindexed thin guides.
  - /submit/ 7 (3 m 11 s; Ferdinand's Red5 came through it), /models/ 7, /links/ 5 (6 s), TJ Unlimited 5 (1 m 13 s), field notes 5, Grenadier US production note 5 (3 s).
- Events: affiliate_click 2 (vs 8 in the Nov 18 audit week), rig_submission 1, form_start 6, newsletter_signup 0. Revenue $0.

**Search Console** (Performance, daily)
- Last 7 days: 5 clicks, 418 impressions, average position 43.2. The 7 days before: 56 clicks, 4.64K impressions, position 11.6. That's the Nov 21 drop working through the 7-day window.
- Daily impressions since the drop: 42–60 (Nov 22–25), 40–80 (Nov 26–29), **106 on Nov 30**, the best day since Nov 21. One day is not a trend; recovery usually comes with a core update, and a December one has been announced.
- Top queries now are small long-tail ones (3rd Gen 4Runner weight 9 impressions, Jimny GVM upgrade 5, Jimny years to avoid 3).
- Sitemap: 960 URLs, after the Nov 30 noindexing of 520 thin repair guides.
- Indexing queue: 74 confirmed indexed, 129 requested, 152 waiting, 46 deliberately noindexed. Today's request run hit "Quota Exceeded" on its first request because Dec 1's requests are still in the rolling window.

**Social** (Nov 30 snapshot plus today's posts)
- Instagram 104 followers (82 on Nov 23, +22). YouTube 8 (+2). TikTok 1. Pinterest 0. X paused.
- Hook test (social/hooks/README.md): "years to avoid" is the best format on views and retention (LR3: 482 views, 64.5% stayed), then Hank's own footage. Hooks hold people better but get shown less.
- Posted today: Years to avoid #14 (200 Series), tire Short #32 (Suburban), 5 pins, Dispatch No. 02. Five spec sheets are held for parked photos.

**Revenue:** $0. 2 affiliate clicks. The DVA Mechanics free month ended today (the card comes off in tomorrow's rebuild). Sovrn is still under review, and eBay Partner Network and carVertical still need your sign-in.

**Crawl of site/:** 3,126 HTML files, 2,165 of them noindexed.
- No broken internal links.
- No [CONFIRM…], [TODO] or [TO RESEARCH] placeholders.
- No duplicate titles.
- Every indexable page has a title and a meta description. The one exception is fo-verify.html, a verification file that doesn't need one.
- No thin indexable pages.

## What changed since the last full audit (Nov 18)
- **Google dropped the site on Nov 21** (diagnosed Nov 30). All four fixes are live: 520 thin guides noindexed, SPLIT rolled out, honest dates, and bulk publishing stopped. Daily impressions are at about 5–10% of the pre-drop level, with a small uptick on Nov 30.
- Sessions held up better than search because AI assistants (58) and social (28) didn't drop. Social is the only channel that grew.
- Deep dive: now runs under the recovery rules. Today: 4 guides deepened to 600+ words and indexed, 0 new.
- Done from earlier lists:
  - The G-Wagon years title.
  - The near-page-one descriptions.
  - Y62, K5 and Y60 deepening.
  - Red5 reader rig with a field note.
  - The weekly for-sale picks.
  - Dispatch No. 02, sent, with a branded, photo-led template for future issues.
- Dropped: restoring the /best/boxy-suvs/ title. After a site-wide drop, one title change can't be measured, so it's no longer worth doing.

## 10 best next moves
**Traffic**
1. **First-hand experience on the 7 pages that earned clicks before the drop:** G-Class best years, best boxy SUVs, Patrol best years, YJ specs, LJ series, GX550 battery and JB74 tires. Add your G500 photos and notes, owner quotes, and a "what I'd buy" verdict. Core updates reward visible experience, and this is step 1 of the Nov 30 recovery plan. Effort: 30 minutes of your notes or photos per page, then about 1 hour of my time each. *Needs you for the material.*
2. **Keep deepening, not adding.** Today's 4 guides went from thin to 600–725 words with 2–5 sources each. Next: guides that still get impressions, ranked by impressions. Effort: 4 a day. *I can do this* (on your "keep it daily" go-ahead).

**Audience**
3. **"Years to avoid" Shorts and your own footage.** These are the two best formats on every measure. Organic social was up 40% in sessions this week while search fell. *Running; your clips needed for the Thursday "From Hank's garage" slot.*
4. **/links/: 5 views at 6 s.** Put the guide for the newest post as one big card at the top. People arriving from Instagram leave almost straight away. Effort: 1 hour. *I can do this* (carried over twice).

**New content**
5. **FJ40 disc brake conversion: deepen the existing FJ40 brakes guide** rather than adding a page (recovery rules). It was the query with the most impressions and no page before the drop. Effort: half a day. *I can do this.*

**Better content**
6. **Home page engagement fell to 2 s** (35 users). Most of them are first-time visitors from AI assistants and direct links. Check what they land on, and test leading with the truck picker and the "years to avoid" list instead of the hero. Effort: 1 hour plus a week to measure. *I can do this.*
7. **Deepen the L460 transfer box guide.** It's the only noindexed guide with real engagement (2 m 22 s). Take it to 600+ words with sources and index it. Effort: 1 hour. *I can do this.*
8. **Stop the tire picker inflating page views** (81 of 346 this week). Either turn off "Page changes based on browser history events" in GA4's enhanced measurement, or I change the picker to keep its state in the URL hash. Effort: 2 minutes in GA4, or 30 minutes in code. *Needs your pick* (GA4 is an account setting).

**Revenue**
9. **Affiliate and sponsor unlocks:**
   - eBay Partner Network and carVertical sign-ins.
   - A paid month for DVA Mechanics now that the free month is over.
   - The 8 Featured Build pitches.

   Revenue is still $0 and affiliate clicks fell to 2. *Needs you.*
10. **Newsletter signups: 0 again this week.** The tire picker is the most-used page, so add one checklist signup under its result. Effort: 30 minutes. *I can do this.*

## Done this run
- No fixes were needed from the crawl (no broken links, placeholders or missing tags).
- Found the cause of the tire picker's inflated views (move 8).
