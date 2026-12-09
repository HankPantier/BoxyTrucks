# Weekly site audit — Dec 9, 2026

Fifth weekly audit. Previous: reports/site-audit-2026-12-02.md. Social and revenue numbers come from Monday's scoreboard (reports/scoreboard.md, Dec 7), so they aren't repeated in full here.

## Numbers
**GA4, Dec 2–8 vs Nov 25–Dec 1** (internal-traffic filter)
- **Sessions 150 (vs 171, −12%).** Engaged 70 (vs 69). Engagement rate 47% (vs 40%). Average engagement 1 m 39 s (vs 47 s).
- By channel:
  - Direct 56 (vs 49), 41% engaged, 3 m 19 s.
  - AI Assistant 48 (vs 58), 35% engaged, 12 s.
  - Organic Social 25 (vs 28), 68% engaged.
  - Organic Search 20 (vs 29), 70% engaged.
  - Unassigned 4.
- Views 461 (vs 346), from 136 active users; 134 of 137 users were first visits.
- Top pages:

  | Page | Views | Users | Avg engagement |
  |---|---|---|---|
  | / | 29 | 20 | 20 s |
  | /submit/ | 12 | 10 | 1 m 04 s |
  | /links/ | 11 | 10 | **3 s** |
  | /market-report/2026-11/ | 8 | 8 | 2 s |
  | Defender 90/110 years | 8 | 7 | 8 s |
  | /tires/ | 8 | 3 | |
  | Patrol Y61 | 7 | 7 | 51 s |
  | /models/ | 6 | 6 | |
  | G-Class | 6 | 3 | |

  /tires/ fell from 81 views by 1 user to 8 by 3 users, but it still counts every picker change as a view (fixed today; see Done).
- Events:
  - **newsletter_signup 4** and newsletter_confirmed 6: the first signups ever, all this week (0 the week before).
  - form_start 15, form_submit 4, rig_submission 1.
  - **affiliate_click 0** (2 the week before, 8 on Nov 18).
  - Home A/B test: version B (truck cards) was viewed 17 times with 9 card clicks; version A was viewed 5 times with 1 click. That's a small sample, but it points B's way.
- Revenue $0.

**Search Console**
- Last 7 days (Dec 1–7): **6 clicks, 501 impressions**, average position 56.4. The 7 days before: 5 clicks, 418 impressions.
- Daily impressions since the Nov 21 drop: Nov 28: 80, Nov 29: 62, Nov 30: 106, Dec 1: 80, Dec 2: 65, Dec 3: 37, Dec 4: 74, Dec 5: 62, Dec 6: 108, Dec 7: 75. That's flat at 37–108 a day, against about 1,000 a day before Nov 21. **No recovery yet.**
- 28 days: 165 clicks, 12.9K impressions, nearly all from before Nov 21.
- This week's clicks came from 5 tire sub-pages, each at position 1–21 (200 Series, Prado 120, K5 1st gen and LX570 tires; the L460 transfer-box guide at 13; the home page). Tire sub-pages are where Google still sends clicks.
- Most impressions with no click: Gladiator JT maintenance (47 at position 72.8). That page's title and description already answer "oil change interval", so the problem is the site-wide drop, not the page.
- Indexing queue: 74 confirmed indexed, 160 requested, 165 waiting, 46 deliberately noindexed. Today's request run hit "Quota Exceeded" on the first URL (Roxy's new page).

**Social (from the Dec 7 scoreboard plus this week)**
- Followers:
  - Instagram 140 (+36 in the week to Dec 7).
  - YouTube 14 (+6).
  - TikTok 3.
  - Pinterest 0.
- Views on tracked posts: 59.8K lifetime, +20.5K in the week to Dec 7.
- "Years to avoid" is still the best format on every platform: 613 average YouTube views vs 241 for tires and 169 for Fix it. The Prado 120 years Reel got 3,467 Instagram views and 20 follows.
- Posted this week (Dec 9):
  - Roxy reader rig (YouTube and Instagram).
  - "Which would you buy?" #01, Grenadier vs 70 Series (YouTube and Instagram).
  - Fix it #08.
  - Tire #38.
- **TikTok and Pinterest uploads are blocked.** Their upload pages never finish loading for the Chrome extension, even after a restart, so every TikTok and pin since Dec 7 is waiting in social-upload.

**Revenue:** $0. Amazon showed 12 clicks and 0 orders in 30 days (scoreboard). CJ, Sovrn and eBay Partner Network all need your sign-in to read. DVA Mechanics is on a free run to Apr 1, 2027.

**Newsletter:** Dispatch No. 03 went out today to 5 subscribers. It was the full branded HTML version with photos. No. 02's Kit draft held only the plain version (text and links, no photos), so that is likely what was sent.

**Crawl of site/:** 3,131 HTML files, 2,148 of them noindexed.
- 0 broken internal links.
- 0 [CONFIRM]/[TODO] placeholders.
- 0 duplicate titles.
- Only fo-verify.html lacks a description, and it's a verification file.
- 5 indexable pages under 250 words, all hubs or utility pages: /deals/, /owning/, /about/affiliate-disclosure/, /which-4x4/, /buying/. That's fine for what they are.

## What changed since Dec 2
- Done from last week's list:
  - /links/ now leads with the 3 newest posts.
  - Home truck cards are running as an A/B test.
  - A checklist signup under the tire picker.
  - Your garage notes on the G-Class and Land Cruiser best-years pages.
  - FJ40 disc kit comparison.
  - Buy box and signup on /engine-swaps/toyota-diesel-swap/ and on the Defender 90/110 tires page.
  - Repair guides deepened most days (4 a run).
  - The weekly for-sale picks.
  - Roxy reader rig.
  - "Which would you buy?" Shorts started.
  - Photo carousel on galleries.
- Newsletter signups went from 0 to 4 in the first week that the tire-picker signup and the welcome flow were both live.
- Affiliate clicks went from 2 to 0. The buy boxes are on the right pages, but nobody is clicking them.

## 10 best next moves
**Traffic**
1. **Tire sub-pages are the only Google pages still earning clicks** (5 of this week's 6 clicks, at positions 1–21). Deepen the 10 tire pages with the most impressions: add owner photos where we have licensed ones, "what it takes" detail and 2+ sources. This follows the recovery rules (deepen, don't add). Effort: 2–3 a day inside the daily deep dive. *I can do this; it needs your OK to switch the deep-dive queue from repair guides to tire pages for a week.*
2. **Keep requesting indexing at about 10 a day.** Roxy's page and today's 4 deepened guides lead tomorrow's run. Effort: runs daily. *Running.*

**Audience**
3. **TikTok and Pinterest are stalled**: the upload pages block the Chrome extension. TikTok had grown to 166 views per post. Options:
   - (a) you upload by hand from social-upload. I can make a one-page list of files and captions.
   - (b) TikTok's own scheduler, or Pinterest's bulk upload from a CSV, if you'd rather set those up.
   - (c) drop Pinterest. It has 0 followers and has sent 0 sessions.

   *Needs your pick.*
4. **/links/ still loses people in 3 seconds** (11 views, 3 s), even with the newest posts on top. Most visitors come from Instagram Reels about a specific truck. Make each Reel's link go straight to its own page through the /r/ short links (already built for some), and put the short link in every caption. Effort: 1 hour plus a caption rule. *I can do this.*

**New content**
5. **More "Which would you buy?" comparisons and years Shorts, not more pages.** Years Shorts are the best performer, and the first compare Short went out today. Next pairs, from existing compare pages: 80 vs 100 Series, LX470 vs 100 Series, G500 vs Defender 110. Effort: 1 a week, already scheduled. *Running.*

**Better content**
6. **AI-assistant visitors stay 12 seconds** (48 sessions, 35% engaged). The top AI landing pages (Toyota diesel swap, Delica, Trooper, Defender tires, Y61) now have buy boxes and signups, but the visits are still short. Put a two-line answer box at the top of each one, saying what it is and the key number, so people who arrive from an AI answer see the answer at once. Effort: 1 hour for the 5 pages. *I can do this.*
7. **Home page: make the A/B winner permanent.** B (truck cards) got 9 clicks from 17 views, against 1 from 5 for A. Another week gives a firmer read. Effort: 10 minutes. *I'll check next week and switch if B still leads.*

**Revenue**
8. **Affiliate clicks are at 0.** Buy boxes exist on the top pages, but the tire pages are where Google still sends people, and their buy box links to generic tire listings. Link each tire size in the "Every lift" table to its tire listing (Amazon or a tire retailer), so the click sits next to the answer. Effort: half a day; template plus data. *I can do this.*
9. **Sign-ins to read revenue:** CJ, Sovrn and eBay Partner Network, plus Bing Webmaster Tools, where the signed-in Bing account has no sites. Without them, the scoreboard can't show whether anything earned. *Needs you.*
10. **Newsletter: 4 signups and 5 subscribers.** Add the checklist signup to the end of every reader-rig page and to the "Which would you buy?" compare pages. Those are the pages social traffic lands on. Effort: 30 minutes. *I can do this.*

## Done this run
- **Tire picker no longer inflates page views.** It used to rewrite the URL (`history.replaceState`) on every selection, which GA4 counted as a page view each time (81 of 346 views on Dec 2). The URL now stays put, and a "Link to this result" link carries the shareable `?t=` address. Shared links still open the right truck.
- Checked the Gladiator JT maintenance page against its top query ("gladiator oil change interval"). The title and description already answer it, so no change.
- Crawl: no broken links, placeholders or missing tags to fix.
