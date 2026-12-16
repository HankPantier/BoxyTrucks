# Weekly site audit — Dec 16, 2026

Sixth weekly audit. Previous: reports/site-audit-2026-12-09.md.

**GA4 and Search Console were not read this run.** Opening Chrome was waiting on an approval prompt when the run was interrupted, so the site numbers below come from Monday's scoreboard (reports/scoreboard.md, Dec 14: GA4 Dec 7–13, Search Console Dec 6–12). The next scoreboard (Dec 21) will carry fresh numbers.

## Numbers
**Site (from the Dec 14 scoreboard)**
- Search: 7 clicks, 658 impressions, average position 57.8. Daily impressions Dec 6–12 averaged 94, against 64 the week before and about 1,000 a day before Nov 21. **A small lift, no recovery.**
- GA4: 435 views, 129 users, 146 sessions, 45% engaged. Sources: direct 55, ChatGPT 44, Instagram 18, Google 8, Bing 6, Perplexity 5.
- /r/ short links in Reel captions: **8 sessions, all from Instagram** (was 2).
- Events: newsletter_signup 2, **affiliate_click 0 for the second week**, Amazon 0 clicks in 30 days.
- Buyer's Kit clicks were not measurable yet: the kit links went live on Dec 14–15.

**Revenue**
- 20 Buyer's Kits are live on Gumroad (10 on Dec 14 and 10 on Dec 15). Gumroad sales were not read this run (browser).
- Amazon, CJ and eBay Partner Network: $0 or unread (CJ and EPN need your sign-in). Sovrn denied us on Dec 14.

**Social (Dec 14 scoreboard plus this week's queue files)**
- Followers: Instagram 166, YouTube 17, TikTok 3, Pinterest 0, X 0.
- Lifetime views on tracked posts: 71,009 (+11,175 in the week to Dec 14).
- Posted since Dec 10:
  - 13 Fix it.
  - 5 tire Shorts.
  - 1 "Which would you buy?" (#02, FJ Cruiser vs 4Runner, today).
  - **0 years-to-avoid Shorts.** #16–18 are queued; 8 are on hold for photos.
- Newsletter: **Dispatch No. 04 went out today** to 5 subscribers, with Buyer's Kit links on its pick cards.

**Crawl of site/ (3,379 HTML files, 2,393 noindexed)**
- 0 broken internal links.
- 0 [CONFIRM]/[TODO] placeholders.
- 0 duplicate titles.
- Only fo-verify.html lacks a description, and it's a verification file.
- The same 5 hub pages are under 250 words (/deals/, /owning/, /about/affiliate-disclosure/, /which-4x4/, /buying/). That's fine for what they are.

**Indexing queue:** 74 confirmed indexed, 198 requested, 152 waiting, 46 deliberately noindexed. Today's request run did not happen (Chrome approval prompt).

## What changed since Dec 9
- Done from last week's list:
  - Tire-week deep dives.
  - /r/ short links in every Reel caption.
  - "In short" answers on the top AI landing pages.
  - An Amazon link on each tire-size row.
  - A checklist signup on reader-rig and compare pages.
  - Buy boxes on the Toyota diesel swap and Defender 90/110 tires pages.
- New since Dec 9:
  - 20 Buyer's Kits live on Gumroad, linked from every model page, tires page, maintenance page and problems page for those generations.
  - Kit links on the for-sale picks page and in the newsletter.
  - Kit Reels on Instagram, kit posts on X (3 a day; on hold today because X was signed in as @webhank), and kit pins on Pinterest.

## Done this run
- **Buyer's Kit links on 3 page types that had none.** A crawl found that the 168 repair guides for generations with a live kit, all 21 family best-years pages and all 17 compare pages had no kit link. Best-years and compare pages are buying-intent pages, and repair guides are where Google and ChatGPT still send people. They now carry a compact "Buying one?" kit strip (cover thumbnail, name, $12 button):
  - in the sidebar of each repair guide;
  - under the buy box on best-years pages, one row per live kit in the family;
  - above the signup on compare pages, one row per truck.

  Clicks fire the same GA4 `buyers_kit_click` event as the model-page hero, with placements `repair-side`, `best-years` and `compare`, and the UTMs match (utm_content = placement), so Gumroad referrers line up with GA4.

## 10 best next moves
**Revenue**
1. **Measure the kits.** They went live Dec 14–15 and are now linked from about 400 pages. On Monday, read Gumroad (views, sales, referrers) next to GA4 `buyers_kit_click` by placement. Then put more of the kit-link effort into whichever placement wins. Effort: part of Monday's scoreboard. *Needs Chrome on Monday.*
2. **The other 47 kits.** 20 of 67 are live. The daily 3:05 Gumroad run lists 10 a day, so all are done by about Dec 21. *Running.*
3. **Affiliate clicks are at 0 for two weeks**, and the kits now outrank Amazon as the revenue bet. Keep the buy boxes, but stop spending new effort on Amazon links until the kits have a week of data. *Your call; my pick.*

**Traffic**
4. **Keep the daily indexing requests going, and deepen rather than add.** Google is still at about 94 impressions a day against about 1,000 before Nov 21. Recovery rules stay: deepen existing pages, request indexing on them, publish no thin new pages. *Running (missed today).*

**Audience**
5. **Years-to-avoid Shorts: 0 posted since Dec 10.** It is still the best format (498 average YouTube views vs 134 for Fix it). #16–18 are queued, the first goes out tomorrow, and 8 are on hold for licensed off-road photos. Effort: the photo hunt runs nightly at 8:17. *Running; your own photos of a G500, GX460 or 4Runner would unhold some.*
6. **YouTube and TikTok still send 0 site visits.** Instagram /r/ links work (8 sessions). On YouTube, the pinned comment link is the only path; making the first line of each description the /r/ link (not the long page URL) costs nothing to try. Effort: a template change. *I can do this next.*

**New content**
7. **"Keep only one" Land Cruiser lineup (F1)** goes out Dec 18, and service Shorts for the Gladiator and Bronco on Dec 21–22. *Scheduled.*

**Better content**
8. **Repair guides: deepen 3 a day with sourced detail** (3 done today: LX470 AHC, TJ rear main seal, 4Runner 6th-gen brake squeal). These are the pages that now carry kit links in the sidebar. *Running.*

**Questions for you**
9. **X:** today's three kit posts (LR3, CJ-5, Prado 90) are waiting because X was signed in as @webhank. Can it be left on @boxytrucks?
10. **Sign-ins to read revenue:** CJ and eBay Partner Network still ask for your sign-in, and Bing Webmaster Tools still has no sites. Worth doing once the kits have data, so Monday's scoreboard shows all revenue in one place.
