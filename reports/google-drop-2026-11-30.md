# Google drop, Nov 21, 2026: diagnosis and fixes (Nov 30)

## What happened
- Search Console daily impressions: ~1,190 on Nov 20 → 591 on Nov 21 → 37–80 a day since. Clicks: 18 → 2 → 0–2 a day.
- Week over week: 81 → 3 clicks, ~6,450 → 363 impressions. Nov 1–20 vs Nov 21–28: 223 → 5 clicks, 16K → 954 impressions.
- The drop is site-wide and roughly even across page types. Top pages lost 90–98% of impressions (G-Class best years 457 → 27; best boxy SUVs 609 → 12). Where a page still appears, its position is about the same (G-Class best years 8.0 → 6.4). That pattern means pages stopped showing for most queries, not that they slipped a few places.
- **Not a technical problem:** 1.41K pages are still indexed and `site:` search works. There's no manual action, robots.txt and canonicals are correct, pages are `index, follow`, crawl stats are healthy (98% 200s, 118 ms), and Bing traffic held (13 sessions).

## Most likely cause
**Google's November 2026 core update (rolled out Nov 10–24)** re-scored the site, and the verdict landed on Nov 21. That was the day after the biggest publishing burst since launch: **248 new pages on Nov 20–21** (71 templated maintenance-schedule pages plus dozens of repair guides from ~60 deep-dive commits in one day). What the core update would have seen:
- **Thin, templated pages made up most of the site.** 875 repair guides (60% of the sitemap) with a median of 321 words; 675 were under 400 words. 932 pages went up on a single day (Oct 28).
- **Duplication between guides and sub-pages.** The 7,000–9,000-word generation guides repeated their own tires, years and problems sub-pages word for word (found Nov 9; only 3 generations had been fixed).
- **Fake freshness.** Every build stamped every page's `dateModified` and every sitemap `<lastmod>` with the build date, so ~1,500 pages claimed to change every day.
- New domain (Oct 2026): sites this young often get an early "honeymoon" and then are reassessed by the next core update.

Sources on the update dates: [Search Engine Roundtable, Nov 24: done rolling out](https://www.seroundtable.com/google-november-2026-core-update-done-42571.html) · [Relevant Audience: dates](https://www.relevantaudience.com/seo/google-november-2026-core-update-rollout/). A December 2026 core update has already been announced, and that's the next chance to recover.

## Fixes shipped Nov 30 (Hank approved all four)
1. **520 thin repair guides noindexed** (`data/repair_noindex.json`, now 623 paths). These are guides under 400 words with no clicks and under 15 impressions in the 90 days to Nov 28. The 95 guides that earn impressions stay indexed. Noindexed pages stay live and linked (noindex, follow) and are out of the sitemap, which went from 1,471 to 950 URLs. Today's 6 new deep-dive guides (345–459 words) were noindexed under the same rule.
2. **SPLIT rolled out to every generation.** Guides now summarise tires, years and problems in 2–3 lines and link to the sub-page, instead of repeating it. Example: XJ guide 9,319 → 8,543 words.
3. **Honest dates.** `dateModified` and sitemap `<lastmod>` now change only when a page's content hash changes (`data/page_dates.json`, seeded from the history of `site/page-hashes.json`).
4. **Bulk publishing stopped.** The "Daily deep dive" task is paused. Recovery rules are now at the top of `reports/DEEP_DIVE_PROCEDURE.md`: at most 2 new guides a day; a new guide stays noindexed until it has 600+ words and 2+ sources; deepen before adding; no new maintenance pages. 16 noindexed URLs were removed from the indexing queue.

## Still to do (in order)
1. **Make the top pages stronger.** These pages earned the clicks: G-Class best years, best boxy SUVs, Patrol best years, YJ specs, LJ series, GX550 battery, JB74 tires. Add first-hand experience to each: Hank's G500 photos and notes, owner quotes, "what I'd buy" verdicts. Core updates reward visible experience.
2. **Deepen indexed guides** with the most impressions to 600+ words (part numbers, torque values, mistakes to avoid) before adding anything new.
3. **Watch daily impressions** in Search Console (Performance → 28 days, daily view). Recovery usually comes at the next core update, not gradually. The weekly scoreboard tracks it.
4. If nothing moves after the December core update, consider consolidating the remaining thin guides into each truck's problems page and 301-redirecting them.
